"""Turns a feature snapshot (+ news + your long-term verdict) into the end-of-day indicator.

Every point awarded is recorded in `reasons`, so each signal can be audited.
"""
from __future__ import annotations

LABELS = [(40, "STRONG BULLISH"), (15, "BULLISH"), (-15, "NEUTRAL"), (-40, "BEARISH")]
VERDICT_BIAS = {"BUY MORE": 1.0, "HOLD": 0.0, "TRIM / REDUCE": -0.5, "SELL": -1.0, "EXIT (TINY)": -1.0,
                "EXIT": -1.0}
WEIGHTS = {"technical": 0.65, "news": 0.20, "fundamental": 0.15}
TECH_MAX = 10.0  # approximate max absolute technical points


def label_for(score: float) -> str:
    for cut, name in LABELS:
        if score >= cut:
            return name
    return "STRONG BEARISH"


def _pct(x):
    return f"{x * 100:+.1f}%"


def technical(s: dict) -> tuple[float, dict, list[str], list[dict]]:
    pts, reasons, alerts = {}, [], []
    c = s["close"]

    def add(key, val, why=None):
        pts[key] = pts.get(key, 0) + val
        if why:
            reasons.append(f"{why} ({val:+g})")

    def alert(kind, text, sev="info"):
        alerts.append({"type": kind, "text": text, "severity": sev})

    # 1. Trend (max +/-3)
    if s.get("sma50"):
        add("trend", 1 if c > s["sma50"] else -1, "Above 50-DMA" if c > s["sma50"] else "Below 50-DMA")
    if s.get("sma200"):
        add("trend", 1 if c > s["sma200"] else -1, "Above 200-DMA" if c > s["sma200"] else "Below 200-DMA")
        if s.get("sma50"):
            add("trend", 1 if s["sma50"] > s["sma200"] else -1,
                "50-DMA above 200-DMA" if s["sma50"] > s["sma200"] else "50-DMA below 200-DMA")
        pc = s.get("prev_close")
        if pc and s.get("sma200_prev"):
            if pc <= s["sma200_prev"] and c > s["sma200"]:
                alert("200dma_cross_up", "Closed back above 200-DMA", "good")
            elif pc >= s["sma200_prev"] and c < s["sma200"]:
                alert("200dma_cross_down", "Broke below 200-DMA", "bad")
        if s.get("sma50_prev") and s.get("sma200_prev"):
            if s["sma50_prev"] <= s["sma200_prev"] and s["sma50"] > s["sma200"]:
                alert("golden_cross", "Golden cross (50-DMA crossed above 200-DMA)", "good")
            elif s["sma50_prev"] >= s["sma200_prev"] and s["sma50"] < s["sma200"]:
                alert("death_cross", "Death cross (50-DMA crossed below 200-DMA)", "bad")

    # 2. Momentum (max +/-2)
    r = s.get("rsi14")
    if r is not None:
        if r > 75:
            add("momentum", 0.5, f"RSI {r:.0f} strong but overbought")
            alert("rsi_overbought", f"RSI {r:.0f}: overbought, chasing is risky", "warn")
        elif r >= 55:
            add("momentum", 1, f"RSI {r:.0f} bullish")
        elif r >= 45:
            add("momentum", 0)
        elif r >= 25:
            add("momentum", -1, f"RSI {r:.0f} weak")
        else:
            add("momentum", -0.5, f"RSI {r:.0f} oversold")
            alert("rsi_oversold", f"RSI {r:.0f}: oversold, a bounce is possible", "warn")
    h, hp = s.get("macd_hist"), s.get("macd_hist_prev")
    if h is not None:
        add("momentum", 1 if h > 0 else -1, "MACD positive" if h > 0 else "MACD negative")
        if hp is not None and hp <= 0 < h:
            alert("macd_cross_up", "MACD bullish crossover", "good")
        elif hp is not None and hp >= 0 > h:
            alert("macd_cross_down", "MACD bearish crossover", "bad")

    # 3. Breakout / breakdown (max +/-2)
    if s.get("high52_prev") and s["bars"] >= 120 and c > s["high52_prev"]:
        add("breakout", 2, "New 52-week high")
        alert("52w_high", "New 52-week high", "good")
    elif s.get("high20_prev") and c > s["high20_prev"]:
        add("breakout", 1, "20-day breakout")
    if s.get("low52_prev") and s["bars"] >= 120 and c < s["low52_prev"]:
        add("breakout", -2, "New 52-week low")
        alert("52w_low", "New 52-week low", "bad")
    elif s.get("low20_prev") and c < s["low20_prev"]:
        add("breakout", -1, "20-day breakdown")

    # 4. Volume (max +/-2.5): volume confirms the direction of the day
    vr, ch = s.get("vol_ratio"), s.get("chg_pct") or 0
    if vr is not None:
        if vr >= 2 and ch > 0.01:
            add("volume", 2, f"Accumulation: {vr:.1f}x volume on {_pct(ch)}")
        elif vr >= 1.5 and ch > 0:
            add("volume", 1, f"Up on {vr:.1f}x volume")
        elif vr >= 2 and ch < -0.01:
            add("volume", -2, f"Distribution: {vr:.1f}x volume on {_pct(ch)}")
        elif vr >= 1.5 and ch < 0:
            add("volume", -1, f"Down on {vr:.1f}x volume")
        if vr >= 2:
            alert("volume_spike", f"Volume {vr:.1f}x the 20-day average ({_pct(ch)})",
                  "good" if ch > 0 else "bad" if ch < 0 else "info")
    dp, da = s.get("deliv_pct"), s.get("deliv_avg20")
    if dp is not None and da is not None and dp - da >= 10:
        add("volume", 0.5 if ch >= 0 else -0.5,
            f"Delivery {dp:.0f}% vs {da:.0f}% avg ({'buying' if ch >= 0 else 'selling'} conviction)")
    if s.get("obv_slope20") is not None:
        add("volume", 0.5 if s["obv_slope20"] > 0 else -0.5,
            "OBV rising (20d)" if s["obv_slope20"] > 0 else "OBV falling (20d)")

    # 5. Relative strength vs Nifty, 3 months (max +/-1)
    rs = s.get("rs_3m")
    if rs is not None:
        if rs > 0.05:
            add("relative", 1, f"Outperforming Nifty by {rs * 100:.1f} pts (3M)")
        elif rs < -0.05:
            add("relative", -1, f"Lagging Nifty by {-rs * 100:.1f} pts (3M)")

    # Price-event alerts (no points; they are already reflected above)
    if abs(ch) >= 0.05:
        alert("big_move", f"Moved {_pct(ch)} today", "good" if ch > 0 else "bad")
    g = s.get("gap_pct")
    if g is not None and abs(g) >= 0.04:
        alert("gap", f"Gapped {_pct(g)} at open", "good" if g > 0 else "bad")
    if s.get("chandelier_stop") and c < s["chandelier_stop"]:
        alert("stop_breach", f"Closed below trailing stop {s['chandelier_stop']:.2f} (22-day high - 3xATR)", "bad")

    return sum(pts.values()), pts, reasons, alerts


def composite(snap: dict, news: float = 0.0, verdict: str = "") -> dict:
    raw, parts, reasons, alerts = technical(snap)
    tech = max(-100.0, min(100.0, raw / TECH_MAX * 100))
    news_n = max(-2.0, min(2.0, news)) / 2 * 100
    fund = VERDICT_BIAS.get((verdict or "").strip().upper(), 0.0) * 100
    score = WEIGHTS["technical"] * tech + WEIGHTS["news"] * news_n + WEIGHTS["fundamental"] * fund
    label = label_for(score)
    return {"score": round(score, 1), "label": label, "tech_score": round(tech, 1), "tech_points": parts,
            "news_score": news, "fund_bias": fund / 100, "reasons": reasons, "alerts": alerts,
            "action": action_hint(label, verdict, alerts, snap)}


def action_hint(label: str, verdict: str, alerts: list[dict], snap: dict) -> str:
    v = (verdict or "").strip().upper()
    kinds = {a["type"] for a in alerts}
    stop = snap.get("chandelier_stop")
    stop_txt = f"; trailing stop {stop:.2f}" if stop else ""
    if "stop_breach" in kinds or "52w_low" in kinds:
        if v in ("SELL", "EXIT (TINY)", "TRIM / REDUCE"):
            return "Exit signal confirmed: act on your planned sale"
        return "Review: stop breached / new low, so re-check the thesis"
    if label in ("STRONG BULLISH", "BULLISH"):
        if v == "TRIM / REDUCE":
            return "Trim into strength" + stop_txt
        if v in ("SELL", "EXIT (TINY)"):
            return "Use strength to exit"
        if v == "BUY MORE":
            return ("Add on a dip (overbought)" if "rsi_overbought" in kinds else "Add: trend confirms") + stop_txt
        return "Hold, trend intact" + stop_txt
    if label in ("STRONG BEARISH", "BEARISH"):
        if v == "BUY MORE":
            return "Wait: fundamentals good, trend weak; stagger buys"
        if v in ("SELL", "EXIT (TINY)", "TRIM / REDUCE"):
            return "Weak trend agrees with the exit plan"
        return "Caution: watch support" + stop_txt
    return "No action" + stop_txt
