"""Builds the daily outputs: signals.csv, signals.json, summary.json, report.html and the push text."""
from __future__ import annotations

import csv
import html
import json
import shutil
from collections import Counter
from pathlib import Path

ALERT_PRIORITY = {"stop_breach": 0, "52w_low": 1, "death_cross": 2, "200dma_cross_down": 3, "52w_high": 4,
                  "golden_cross": 5, "200dma_cross_up": 6, "volume_spike": 7, "big_move": 8, "gap": 9,
                  "macd_cross_down": 10, "macd_cross_up": 11, "rsi_overbought": 12, "rsi_oversold": 13}
LABEL_ORDER = ["STRONG BULLISH", "BULLISH", "NEUTRAL", "BEARISH", "STRONG BEARISH"]
LABEL_COLOR = {"STRONG BULLISH": "#0a7d32", "BULLISH": "#5cb85c", "NEUTRAL": "#999", "BEARISH": "#e8833a",
               "STRONG BEARISH": "#c0392b", "NO DATA": "#bbb"}


def _inr(x: float) -> str:
    sign = "-" if x < 0 else "+"
    x = abs(x)
    if x >= 1e7:
        return f"{sign}Rs{x / 1e7:.2f}Cr"
    if x >= 1e5:
        return f"{sign}Rs{x / 1e5:.2f}L"
    if x >= 1e3:
        return f"{sign}Rs{x / 1e3:.1f}k"
    return f"{sign}Rs{x:.0f}"


def summarize(signals: list[dict], bench: dict | None, as_of: str) -> dict:
    live = [s for s in signals if s.get("label") not in (None, "NO DATA")]
    value = sum(s.get("value") or 0 for s in live)
    prev_value = sum((s.get("value") or 0) - (s.get("day_pnl") or 0) for s in live)
    day_pnl = sum(s.get("day_pnl") or 0 for s in live)
    counts = Counter(s["label"] for s in live)
    alerts = []
    for s in live:
        for a in s.get("alerts", []):
            alerts.append({**a, "symbol": s["symbol"], "value": s.get("value") or 0})
    alerts.sort(key=lambda a: (ALERT_PRIORITY.get(a["type"], 99), -a["value"]))
    movers = sorted(live, key=lambda s: s.get("day_pnl") or 0)
    stale = [s["symbol"] for s in live if s.get("bar_date") and s["bar_date"] < as_of]
    summary = {
        "as_of": as_of,
        "tracked": len(live),
        "no_data": [s["symbol"] for s in signals if s.get("label") == "NO DATA"],
        "stale": stale,
        "value": round(value),
        "day_pnl": round(day_pnl),
        "day_pnl_pct": (day_pnl / prev_value) if prev_value else 0.0,
        "benchmark_chg_pct": (bench or {}).get("chg_pct"),
        "advancers": sum(1 for s in live if (s.get("chg_pct") or 0) > 0),
        "decliners": sum(1 for s in live if (s.get("chg_pct") or 0) < 0),
        "label_counts": {k: counts.get(k, 0) for k in LABEL_ORDER},
        "top_gainers": [(s["symbol"], round(s["day_pnl"])) for s in reversed(movers[-5:]) if (s.get("day_pnl") or 0) > 0],
        "top_losers": [(s["symbol"], round(s["day_pnl"])) for s in movers[:5] if (s.get("day_pnl") or 0) < 0],
        "alerts": alerts,
    }
    summary["push_text"] = push_text(summary)
    return summary


def push_text(sm: dict, limit: int = 300) -> str:
    b = sm.get("benchmark_chg_pct")
    lc = sm["label_counts"]
    bull = lc["STRONG BULLISH"] + lc["BULLISH"]
    bear = lc["STRONG BEARISH"] + lc["BEARISH"]
    head = (f"EOD {sm['as_of']}: {_inr(sm['day_pnl'])} ({sm['day_pnl_pct'] * 100:+.2f}%)"
            + (f" vs Nifty {b * 100:+.2f}%" if b is not None else "")
            + f" | {bull} bullish / {bear} bearish")
    parts, seen = [], set()
    for a in sm["alerts"]:
        if a["type"] in ("rsi_overbought", "rsi_oversold", "macd_cross_up", "macd_cross_down", "gap"):
            continue
        if a["symbol"] in seen:
            continue
        seen.add(a["symbol"])
        parts.append(f"{a['symbol']}: {a['text']}")
        if len(parts) == 4:
            break
    text = head + (" | " + "; ".join(parts) if parts else "")
    return text if len(text) <= limit else text[: limit - 1] + "…"


CSV_FIELDS = ["symbol", "name", "sector", "label", "score", "tech_score", "news_score", "verdict", "action",
              "close", "chg_pct", "day_pnl", "value", "vol_ratio", "deliv_pct", "rsi14", "sma50", "sma200",
              "chandelier_stop", "pct_from_52h", "ret_1m", "ret_3m", "rs_3m", "alerts", "reasons", "top_headline",
              "yahoo_symbol", "data_status", "bar_date"]


def write_outputs(out_dir: Path, signals: list[dict], summary: dict, latest: bool = True) -> Path:
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "signals.json").write_text(json.dumps(signals, indent=1, default=str))
    (out_dir / "summary.json").write_text(json.dumps(summary, indent=1, default=str))
    (out_dir / "push.txt").write_text(summary["push_text"] + "\n")
    with open(out_dir / "signals.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=CSV_FIELDS, extrasaction="ignore")
        w.writeheader()
        for s in sorted(signals, key=lambda x: -(x.get("score") or -999)):
            row = dict(s)
            row["alerts"] = "; ".join(a["text"] for a in s.get("alerts", []))
            row["reasons"] = "; ".join(s.get("reasons", []))
            row["top_headline"] = (s.get("news") or [{}])[0].get("title", "") if s.get("news") else ""
            w.writerow(row)
    (out_dir / "report.html").write_text(render_html(signals, summary), encoding="utf-8")
    if latest:
        lat = out_dir.parent / "latest"
        if lat.exists():
            shutil.rmtree(lat)
        shutil.copytree(out_dir, lat)
    return out_dir


def _p(x, d=1):
    return "" if x is None else f"{x * 100:+.{d}f}%"


def _n(x, d=2):
    return "" if x is None else f"{x:,.{d}f}"


def render_html(signals: list[dict], sm: dict) -> str:
    e = html.escape
    lc = sm["label_counts"]
    chips = "".join(f'<span class="chip" style="background:{LABEL_COLOR[k]}">{e(k)}: {lc[k]}</span>'
                    for k in LABEL_ORDER)
    alert_rows = "".join(
        f'<tr class="{a["severity"]}"><td><b>{e(a["symbol"])}</b></td><td>{e(a["text"])}</td>'
        f'<td class="r">{_inr(a["value"])[1:]}</td></tr>' for a in sm["alerts"][:40])
    rows = []
    for s in sorted(signals, key=lambda x: -(x.get("score") if x.get("score") is not None else -999)):
        lab = s.get("label", "NO DATA")
        news = s.get("news") or []
        nh = "".join(f'<div class="nh">{"▲" if n["score"] > 0 else "▼" if n["score"] < 0 else "•"} '
                     f'<a href="{e(n["link"])}">{e(n["title"])}</a> <i>{e(n.get("source", ""))}</i></div>'
                     for n in news[:3])
        deliv = "" if s.get("deliv_pct") is None else "deliv %.0f%%" % s["deliv_pct"]
        pnl = _inr(s["day_pnl"]) if s.get("day_pnl") is not None else ""
        rows.append(
            f'<tr><td><b>{e(s["symbol"])}</b><div class="sub">{e(s.get("name", ""))}</div></td>'
            f'<td><span class="lab" style="background:{LABEL_COLOR.get(lab, "#bbb")}">{e(lab)}</span>'
            f'<div class="sub">score {_n(s.get("score"), 0)} | tech {_n(s.get("tech_score"), 0)} | news {_n(s.get("news_score"), 1)}</div></td>'
            f'<td class="r">{_n(s.get("close"))}<div class="sub">{_p(s.get("chg_pct"), 2)}</div></td>'
            f'<td class="r">{pnl}</td>'
            f'<td class="r">{_n(s.get("vol_ratio"), 1)}x<div class="sub">{deliv}</div></td>'
            f'<td class="r">{_n(s.get("rsi14"), 0)}</td>'
            f'<td class="r">{_n(s.get("chandelier_stop"))}</td>'
            f'<td>{e(s.get("verdict", ""))}<div class="sub">{e(s.get("action", ""))}</div></td>'
            f'<td class="small">{e("; ".join(s.get("reasons", [])))}{nh}</td></tr>')
    b = sm.get("benchmark_chg_pct")
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><title>EOD signals {e(sm['as_of'])}</title>
<style>body{{font-family:Arial,sans-serif;margin:16px;color:#222}}table{{border-collapse:collapse;width:100%;font-size:13px}}
td,th{{border-bottom:1px solid #e5e5e5;padding:5px 6px;vertical-align:top}}th{{background:#1f3864;color:#fff;text-align:left}}
.r{{text-align:right}}.sub{{color:#777;font-size:11px}}.small{{font-size:11px}}.lab,.chip{{color:#fff;padding:2px 6px;border-radius:3px;font-size:11px;white-space:nowrap}}
.chip{{margin-right:6px}}tr.bad td{{background:#fdecea}}tr.good td{{background:#eaf7ee}}tr.warn td{{background:#fff8e1}}.nh{{margin-top:2px}}a{{color:#1f3864}}</style></head><body>
<h2>End-of-day signals: {e(sm['as_of'])}</h2>
<p><b>Portfolio day P&amp;L:</b> {_inr(sm['day_pnl'])} ({sm['day_pnl_pct'] * 100:+.2f}%){f" &nbsp; <b>Nifty 50:</b> {b * 100:+.2f}%" if b is not None else ""}
&nbsp; <b>Tracked value:</b> {_inr(sm['value'])[1:]} &nbsp; <b>Breadth:</b> {sm['advancers']} up / {sm['decliners']} down</p>
<p>{chips}</p>
{f"<p class='sub'>No price data: {e(', '.join(sm['no_data']))}</p>" if sm['no_data'] else ""}
{f"<p class='sub'>Stale (no bar for {e(sm['as_of'])}): {e(', '.join(sm['stale']))}</p>" if sm['stale'] else ""}
<h3>Alerts</h3><table><tr><th>Stock</th><th>Alert</th><th class="r">Position</th></tr>{alert_rows or '<tr><td colspan=3>None</td></tr>'}</table>
<h3>All holdings (strongest first)</h3>
<table><tr><th>Stock</th><th>Indicator</th><th class="r">Close</th><th class="r">Day P&amp;L</th><th class="r">Volume</th>
<th class="r">RSI</th><th class="r">Trail stop</th><th>Your verdict / action</th><th>Why + news</th></tr>{''.join(rows)}</table>
<p class="sub">Indicator = 65% technicals (trend, momentum, breakouts, volume/delivery, relative strength) + 20% news + 15% your long-term verdict.
Rule-based signal, not investment advice.</p></body></html>"""
