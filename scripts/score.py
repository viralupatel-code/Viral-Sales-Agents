#!/usr/bin/env python3
"""Score one account against the signal playbook and return tier, action and plays.

The agent calls this instead of doing half-life arithmetic itself. It reads the
signal catalogue (research/web-automation-buyers/signals.csv) and the rules
(rules/playbook-rules.json), so it never disagrees with them.

Input: JSON on stdin or as the first argument.

    {"company": "Example Co",
     "signals": [{"id": "F7"}, {"id": "F2"}, {"id": "F3"}, {"id": "F5"},
                 {"id": "H1", "age_days": 10}]}

Fit (F) and suppression (N) signals go in the same list; age_days is required
for every scored signal (Trigger, Strong, Support) and optional for the rest.

Output: one compact JSON object. Run with --pretty for an indented one.
"""
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SIGNALS_CSV = ROOT / "research" / "web-automation-buyers" / "signals.csv"
RULES_JSON = ROOT / "rules" / "playbook-rules.json"


def load_catalogue():
    with open(SIGNALS_CSV, newline="", encoding="utf-8") as f:
        return {row["ID"]: row for row in csv.DictReader(f)}


def load_rules():
    with open(RULES_JSON, encoding="utf-8") as f:
        return json.load(f)


def score_account(account, catalogue=None, rules=None):
    catalogue = catalogue or load_catalogue()
    rules = rules or load_rules()
    warnings = []

    # Keep the freshest observation of each signal ID.
    seen = {}
    for item in account.get("signals", []):
        sid = str(item.get("id", "")).strip().upper()
        if sid not in catalogue:
            warnings.append(f"unknown signal id {sid!r}: ignored")
            continue
        age = item.get("age_days")
        if sid in seen:
            warnings.append(f"{sid} given more than once: kept the freshest")
            old = seen[sid]
            if old is not None and (age is None or age >= old):
                continue
        seen[sid] = age

    # Fit, 0-40. No core-workload gate means the company is out.
    fit_rules = rules["fit"]
    fit_parts = {}
    for name in ("core_workload", "engineering_led_young", "vertical_or_lookalike"):
        rule = fit_rules[name]
        if "any_of" in rule:
            matched = [s for s in rule["any_of"] if s in seen]
            hit = bool(matched)
        else:
            matched = [s for s in rule["all_of"] if s in seen]
            hit = len(matched) == len(rule["all_of"])
        fit_parts[name] = {"points": rule["points"] if hit else 0, "matched": matched}
    fit = sum(p["points"] for p in fit_parts.values())
    has_core = fit_parts["core_workload"]["points"] > 0

    scored_fit = set()
    for name in ("core_workload", "engineering_led_young", "vertical_or_lookalike"):
        rule = fit_rules[name]
        scored_fit.update(rule.get("any_of", []) + rule.get("all_of", []))
    for sid in seen:
        if catalogue[sid]["Strength"] == "Gate" and sid not in scored_fit:
            warnings.append(f"{sid} is a Gate signal the playbook's Fit formula does not score: no points given")

    # Signals, 0-60 after the cap, each decayed by its half-life.
    points = rules["signal_points"]
    breakdown = []
    triggers = []
    strong_categories = []
    for sid, age in seen.items():
        row = catalogue[sid]
        strength = row["Strength"]
        if strength not in points:
            continue
        if age is None:
            warnings.append(f"{sid} has no age_days: not scored")
            continue
        half_life = float(row["Half-life (days)"])
        value = points[strength] * 0.5 ** (float(age) / half_life)
        breakdown.append({"id": sid, "strength": strength, "age_days": age,
                          "half_life_days": int(half_life), "points": round(value, 1)})
        if strength == "Trigger":
            triggers.append((sid, float(age)))
        if strength == "Strong":
            strong_categories.append(row["Category"])
    breakdown.sort(key=lambda b: -b["points"])
    raw_signals = sum(b["points"] for b in breakdown)
    signals_total = min(raw_signals, rules["signals_cap"])

    score = fit + signals_total

    # Suppression.
    sup = rules["suppress"]
    blocked_by = []
    for sid in sup["block"]:
        if sid not in seen:
            continue
        if sid == "N3":
            # "Cold/Lost in the last 90 days with no new Trigger". Read as: a
            # Trigger newer than the loss lifts the block. If the loss has no
            # age, any Trigger inside the stacking window lifts it.
            lost_age = seen[sid]
            limit = lost_age if lost_age is not None else rules["stacking"]["trigger_within_days"]
            if any(age < limit for _, age in triggers):
                warnings.append("N3 present but a newer Trigger exists: not blocked (interpretation, see context/open-questions.md)")
                continue
        blocked_by.append(sid)
    halved_by = [sid for sid in sup["halve"] if sid in seen]
    if halved_by:
        score = score / 2
        if len(halved_by) > 1:
            warnings.append("more than one halving signal: score halved once (playbook does not say whether they compound)")
    for sid in sup["unspecified"]:
        if sid in seen:
            warnings.append(f"{sid} present: the playbook does not say whether it blocks or halves. Not applied; send to a human")

    # Stacking rule: one Trigger in the last 30 days, or three Strong signals
    # from at least two categories.
    st = rules["stacking"]
    recent_trigger = any(age <= st["trigger_within_days"] for _, age in triggers)
    strong_stack = (len(strong_categories) >= st["or_strong_count"]
                    and len(set(strong_categories)) >= st["strong_min_categories"])
    stacking_met = recent_trigger or strong_stack

    tier = next(t for t in rules["tiers"] if score >= t["min_score"])
    if not has_core:
        tier = rules["tiers"][-1]
        decision = "out: no core-workload gate (F1, F6, F7, F8, F9 or F11)"
    elif blocked_by:
        decision = "blocked: " + ", ".join(blocked_by)
    elif tier["tier"] in ("Hot", "Warm") and not stacking_met:
        decision = "hold: stacking rule not met (needs a Trigger in the last 30 days or three Strong signals from two categories)"
    elif tier["tier"] in ("Hot", "Warm"):
        decision = "outreach"
    else:
        decision = "no outreach"

    plays = [{"play": key, "name": play["name"], "signals": [s for s in play["signals"] if s in seen]}
             for key, play in rules["plays"].items() if any(s in seen for s in play["signals"])]

    return {
        "company": account.get("company"),
        "score": round(score, 1),
        "tier": tier["tier"],
        "decision": decision,
        "action": tier["action"] if decision == "outreach" else None,
        "first_touch_business_days": tier["first_touch_business_days"] if decision == "outreach" else None,
        "fit": {"points": fit, **{k: v["matched"] for k, v in fit_parts.items()}},
        "signals": {"points": round(signals_total, 1), "capped": raw_signals > rules["signals_cap"], "detail": breakdown},
        "suppress": {"blocked_by": blocked_by, "halved_by": halved_by},
        "stacking_met": stacking_met,
        "plays": plays,
        "warnings": warnings,
    }


def main(argv):
    args = [a for a in argv[1:] if a != "--pretty"]
    raw = args[0] if args else sys.stdin.read()
    try:
        account = json.loads(raw)
    except json.JSONDecodeError as exc:
        print(json.dumps({"error": f"input is not valid JSON: {exc}",
                          "expected": {"company": "name", "signals": [{"id": "H1", "age_days": 10}]}}))
        return 2
    result = score_account(account)
    if "--pretty" in argv:
        print(json.dumps(result, indent=2))
    else:
        print(json.dumps(result, separators=(",", ":")))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
