"""Layer 3 - decision. Turns two domain evaluations plus the owner's risk limits into one proposed action.

The policy (buckets, matrix, limits) is in config.yaml; nothing here is a threshold.
"""
from datetime import date


def bucket(evaluation: dict, cuts: dict, names: tuple, min_coverage: float) -> str:
    """names = (best, middle, worst); cuts carries the score for the best and worst bucket."""
    score = evaluation["score"]
    if score is None or evaluation["coverage"] < min_coverage:
        return "unknown"
    hi, lo = cuts[names[0]], cuts[names[2]]
    return names[0] if score >= hi else names[2] if score <= lo else names[1]


def decide(row: dict, events: dict | None, prev: dict | None, cfg: dict, today: date, version: str) -> dict:
    pol, risk = cfg["policy"], cfg["risk"]
    tech, fund = row["technical"], row["fundamental"]
    fb = bucket(fund, pol["buckets"]["fundamental"], ("strong", "neutral", "weak"), pol["min_coverage"])
    tb = bucket(tech, pol["buckets"]["technical"], ("bullish", "neutral", "bearish"), pol["min_coverage"])
    if fund["gates_failed"]:
        fb = "weak"  # a failed gate is evidence, even when the rest of the data is thin

    data = row.get("data") or {}
    if data.get("blocking"):
        action = "MANUAL REVIEW"
        why = (f"{data['blocking'][0]} is unconfirmed, so the fundamental score may be the wrong test - "
               "settle it in holdings.csv; until then the model has no view")
    elif fb == "unknown" and not fund["principles"]:
        action = "MANUAL REVIEW"
        why = (f"no scored fundamental principle applies to {row['kind']}s - "
               "decide on the analysts' judgement, with the technical view for timing")
    elif "unknown" in (fb, tb):
        missing = " and ".join(d for d, b in (("fundamental", fb), ("technical", tb)) if b == "unknown")
        action, why = "MANUAL REVIEW", f"not enough {missing} data to score - one view alone is not enough to act on"
    else:
        action, why = pol["matrix"][fb][tb]
    from_matrix = action
    reasons = [why] + fund["gates_failed"]

    # risk limits, most severe first - these win over the matrix
    overrides = []
    if row["pnl_pct"] is not None and row["pnl_pct"] <= risk["hard_stop_pct"]:
        overrides.append(f"hard stop: {row['pnl_pct']:.0%} versus cost breaches {risk['hard_stop_pct']:.0%}")
        if action != "EXIT":
            action = "EXIT REVIEW"
    if row["weight"] > risk["max_position_weight"]:
        overrides.append(f"position is {row['weight']:.0%} of the portfolio (cap {risk['max_position_weight']:.0%})")
        if action.startswith("HOLD") or action == "MANUAL REVIEW":
            action = "TRIM TO CAP"

    upcoming = []
    for kind, d in (events or {}).items():
        days = (d - today).days
        if 0 <= days <= risk["event_window_days"]:
            upcoming.append(f"{kind.replace('_', '-')} on {d} ({days}d)")

    # week over week: only compare like with like
    changes, notes = [], []
    if prev and "decision" in prev:
        if prev.get("principles_version") != version:
            notes.append("principles changed since the last run - scores are not comparable with last week")
        else:
            for domain, cur in (("technical", tech), ("fundamental", fund)):
                old = prev.get(domain, {})
                if set(old.get("scored_ids", [])) != set(cur["scored_ids"]):
                    notes.append(f"{domain} data availability changed - score not comparable with last week")
                elif None not in (cur["score"], old.get("score")) and abs(cur["score"] - old["score"]) >= risk["score_shift_alert"][domain]:
                    changes.append(f"{domain} score {old['score']:.0f} -> {cur['score']:.0f}")
        if prev["decision"].get("action") != action:
            changes.append(f"action changed from {prev['decision'].get('action')}")

    # a doubt about the data that was not there last week is a reason to look, once
    known = set(((prev or {}).get("data") or {}).get("verify_keys") or [])
    questions = [key for key in data.get("verify_keys", []) if key not in known]

    m = tech["metrics"]
    triggers = []
    if m["support_20d"] is not None:
        triggers = [
            f"weekly close below {min(m['support_20d'], m['atr_stop']):,.2f}: downgrade one notch (act on the stop)",
            f"close above {m['resistance_20d']:,.2f} on above-average volume: upgrade one notch",
        ]
    if upcoming:
        triggers.append("decide position size BEFORE the event; do not add into it")

    attention = tech["attention"] + fund["attention"]
    # one line for the summary table: what put this holding on the list, most decisive first
    lead = [why] if action == from_matrix and action not in pol["quiet_actions"] else []
    return {
        "action": action,
        "action_required": action not in pol["quiet_actions"]
        or bool(overrides or upcoming or changes or attention or fund["gates_failed"] or questions),
        "why_listed": overrides + fund["gates_failed"] + lead + upcoming + changes + attention
        + [f"new data question: {q}" for q in questions],
        "fundamental_bucket": fb,
        "technical_bucket": tb,
        "reasons": reasons,
        "overrides": overrides,
        "upcoming_events": upcoming,
        "week_over_week": changes,
        "attention_flags": attention,
        "data_questions": questions,
        "notes": notes,
        "next_week_triggers": triggers,
    }
