"""Stage 3 - decision. Turns the two scores plus risk overrides into one proposed action."""
from datetime import date

# (fundamental bucket, technical bucket) -> (action, rationale)
MATRIX = {
    ("strong", "bullish"):   ("HOLD / ADD ON DIPS", "good business in an uptrend - let it run, add only near support"),
    ("strong", "neutral"):   ("HOLD", "good business, no trend edge - nothing to do"),
    ("strong", "bearish"):   ("HOLD - WATCH", "good business in a downtrend - re-test the thesis, do not add until trend turns"),
    ("neutral", "bullish"):  ("HOLD - TRAIL STOP", "average business riding momentum - protect gains with the ATR stop"),
    ("neutral", "neutral"):  ("HOLD", "nothing compelling either way"),
    ("neutral", "bearish"):  ("TRIM", "average business losing trend - reduce and tighten the stop"),
    ("weak", "bullish"):     ("SELL INTO STRENGTH", "weak business with price support - use the rally to exit in tranches"),
    ("weak", "neutral"):     ("TRIM", "weak business with no trend support - reduce"),
    ("weak", "bearish"):     ("EXIT", "weak business in a downtrend - nothing is holding this up"),
}
NO_ACTION = {"HOLD"}


def bucket(score, hi, lo, names):
    if score is None:
        return "unknown"
    return names[0] if score >= hi else names[2] if score <= lo else names[1]


def decide(h: dict, tech: dict, fund: dict, events: dict, prev: dict | None, cfg: dict, today: date) -> dict:
    b, r = cfg["buckets"], cfg["risk"]
    fb = bucket(fund["score"], b["fundamental"]["strong"], b["fundamental"]["weak"], ("strong", "neutral", "weak"))
    tb = bucket(tech["score"], b["technical"]["bullish"], b["technical"]["bearish"], ("bullish", "neutral", "bearish"))
    if fb == "unknown":
        action, why = "MANUAL REVIEW", "no usable fundamental data - technicals alone are not enough to act on"
    else:
        action, why = MATRIX[(fb, tb)]

    reasons, overrides = [why], []
    # risk overrides, most severe first - these win over the matrix
    if h["pnl_pct"] is not None and h["pnl_pct"] <= r["hard_stop_pct"]:
        overrides.append(f"hard stop: {h['pnl_pct']:.0%} vs cost breaches {r['hard_stop_pct']:.0%}")
        if action not in ("EXIT",):
            action = "EXIT REVIEW"
    if h["weight"] > r["max_position_weight"]:
        overrides.append(f"position is {h['weight']:.0%} of portfolio (cap {r['max_position_weight']:.0%})")
        if action in ("HOLD", "HOLD / ADD ON DIPS", "HOLD - WATCH", "HOLD - TRAIL STOP"):
            action = "TRIM TO CAP"

    upcoming = []
    for kind, d in events.items():
        days = (d - today).days
        if 0 <= days <= r["event_window_days"]:
            upcoming.append(f"{kind.replace('_', '-')} on {d} ({days}d)")

    shifts = []
    if prev:
        for key, cur in (("technical", tech["score"]), ("fundamental", fund["score"])):
            old = prev.get(key, {}).get("score")
            if cur is not None and old is not None and abs(cur - old) >= r["score_shift_alert"]:
                shifts.append(f"{key} score {old:.0f} -> {cur:.0f}")
        if prev.get("decision", {}).get("action") not in (None, action):
            shifts.append(f"action changed from {prev['decision']['action']}")

    lv = tech["levels"]
    triggers = [
        f"weekly close below {min(lv['support'], lv['atr_stop'])}: downgrade one notch (act on the stop)",
        f"close above {lv['resistance']} on above-average volume: upgrade one notch",
    ]
    if upcoming:
        triggers.append("decide position size BEFORE the event; do not add into it")

    return {
        "action": action,
        "action_required": action not in NO_ACTION or bool(overrides or upcoming or shifts),
        "fundamental_bucket": fb,
        "technical_bucket": tb,
        "reasons": reasons,
        "overrides": overrides,
        "upcoming_events": upcoming,
        "week_over_week": shifts,
        "next_week_triggers": triggers,
    }
