"""Layers 1 and 3 - the principle registry and the engine that evaluates it.

Principles are data (principles/*.yaml), not code. This module loads and validates them,
tests each one against a holding's metrics, and rolls the results up into a domain score.
The rulebook is principles/README.md.
"""
import hashlib
import operator
import string
from pathlib import Path

import yaml

DOMAINS = {"fundamental": "F-", "technical": "T-"}
KINDS = ("operating", "lender", "insurer", "fund")  # applies_to is `all`, one of these, or a list of them
OPS = {">": operator.gt, ">=": operator.ge, "<": operator.lt, "<=": operator.le, "==": operator.eq}
REQUIRED = {  # fields each role must carry, on top of id / name / role
    "score": ("category", "weight", "rule", "statement", "source", "for_action"),
    "gate": ("rule", "statement", "source", "for_action"),
    "flag": ("rule", "message", "attention"),
    "judgement": ("statement", "source", "evidence", "if_violated"),
}
UNITS = {
    "pct": lambda v: f"{v:.1%}",
    "x": lambda v: f"{v:.2f}x" if v < 99 else "99x or more",  # metrics.py caps a multiple that is off any scale at 99
    "price": lambda v: f"{v:,.2f}",
    "index": lambda v: f"{v:.0f}",
    "signal": lambda v: f"{v:+.0f}",
    "number": lambda v: f"{v:.3g}",
    "count": lambda v: f"{v:.0f}",
}


# ------------------------------------------------------------------------------- loading

def load(folder: Path) -> dict:
    """{'fundamental': [...], 'technical': [...], 'questions': {...}, 'version': 'ab12cd34'}"""
    reg, digest = {"questions": {}}, hashlib.sha256()
    for domain in DOMAINS:
        raw = (folder / f"{domain}.yaml").read_bytes()
        digest.update(raw)
        doc = yaml.safe_load(raw)
        reg[domain] = doc.get("principles") or []
        reg["questions"][domain] = doc.get("question", "")
    reg["version"] = digest.hexdigest()[:8]
    return reg


def load_catalog(path: Path) -> dict:
    return yaml.safe_load(path.read_text())


def rule_metrics(rule: dict) -> set:
    """Names of the metrics a rule reads."""
    if not isinstance(rule, dict):
        return set()
    terms = [rule.get("metric")] if rule.get("type") == "linear" else [rule.get("left"), rule.get("right")]
    return {t for t in terms if isinstance(t, str)}


def message_metrics(message: str) -> set:
    return {name for _, name, _, _ in string.Formatter().parse(message or "") if name}


def validate(reg: dict, catalog: dict, computed: set) -> tuple[list, list]:
    """(errors, warnings). `computed` is the set of metric names the code actually produces."""
    errors, warnings = [], []
    datasets, metrics = catalog.get("datasets", {}), catalog.get("metrics", {})
    used, seen = set(), set()

    for name, spec in metrics.items():
        for ds in spec["dataset"] if isinstance(spec.get("dataset"), list) else [spec.get("dataset")]:
            if ds not in datasets:
                errors.append(f"catalogue: metric `{name}` names unknown dataset `{ds}`")
        if spec.get("unit") not in UNITS:
            errors.append(f"catalogue: metric `{name}` has unknown unit `{spec.get('unit')}`")
        if not spec.get("definition"):
            errors.append(f"catalogue: metric `{name}` has no definition")
    for name in sorted(set(metrics) - computed):
        errors.append(f"catalogue: metric `{name}` is defined but no code computes it")
    for name in sorted(computed - set(metrics)):
        errors.append(f"code computes `{name}` but the catalogue does not define it")

    for domain, prefix in DOMAINS.items():
        for p in reg[domain]:
            pid = p.get("id", "<no id>")
            if not str(pid).startswith(prefix):
                errors.append(f"{pid}: id must start with {prefix}")
            if pid in seen:
                errors.append(f"{pid}: duplicate id")
            seen.add(pid)
            role = p.get("role")
            if role not in REQUIRED:
                errors.append(f"{pid}: role must be one of {', '.join(REQUIRED)}")
                continue
            for field in ("name",) + REQUIRED[role]:
                if p.get(field) in (None, ""):
                    errors.append(f"{pid}: missing `{field}`")
            scope = p.get("applies_to", "all")
            if scope != "all" and not set(scope if isinstance(scope, list) else [scope]) <= set(KINDS):
                errors.append(f"{pid}: applies_to must be `all` or drawn from {', '.join(KINDS)}")
            if role == "score" and not (isinstance(p.get("weight"), (int, float)) and p["weight"] > 0):
                errors.append(f"{pid}: weight must be a positive number")
            if role == "flag" and not isinstance(p.get("attention"), bool):
                errors.append(f"{pid}: attention must be true or false")
            if role == "judgement":
                continue

            rule = p.get("rule") or {}
            kind = rule.get("type")
            if kind == "linear":
                if not all(isinstance(rule.get(k), (int, float)) for k in ("bad", "good")) or rule["bad"] == rule["good"]:
                    errors.append(f"{pid}: linear rule needs two different numbers for bad and good")
                if rule.get("nonpositive", "worst") != "worst":
                    errors.append(f"{pid}: nonpositive can only be `worst`")
            elif kind == "compare":
                if rule.get("op") not in OPS:
                    errors.append(f"{pid}: compare op must be one of {' '.join(OPS)}")
                if not isinstance(rule.get("left"), str):
                    errors.append(f"{pid}: compare `left` must be a metric name")
            else:
                errors.append(f"{pid}: rule type must be linear or compare")
            needs = rule_metrics(rule)
            if role == "flag" and message_metrics(p.get("message")) - needs:
                errors.append(f"{pid}: message may only show metrics its own rule tests")
            for name in sorted(needs - set(metrics)):
                errors.append(f"{pid}: uses metric `{name}`, which the data catalogue does not define")
            used |= needs

    for name in sorted(set(metrics) - used):
        if not metrics[name].get("used_by"):
            warnings.append(f"catalogue: metric `{name}` is used by no principle and has no `used_by`")
    return errors, warnings


# ---------------------------------------------------------------------------- evaluating

def applies(p: dict, kind: str) -> bool:
    scope = p.get("applies_to", "all")
    return scope == "all" or kind in (scope if isinstance(scope, list) else [scope])


def _value(term, metrics: dict):
    if isinstance(term, str):
        v = metrics.get(term)
        return v if isinstance(v, (int, float)) and not isinstance(v, bool) and v == v else None
    return term


def run_rule(rule: dict, metrics: dict):
    """Linear rules give 0-100; compare rules give True/False; either gives None when data is missing."""
    if rule["type"] == "linear":
        v = _value(rule["metric"], metrics)
        if v is None:
            return None
        if rule.get("nonpositive") == "worst" and v <= 0:
            return 0.0
        return max(0.0, min(1.0, (v - rule["bad"]) / (rule["good"] - rule["bad"]))) * 100
    left, right = _value(rule["left"], metrics), _value(rule["right"], metrics)
    if left is None or right is None:
        return None
    return OPS[rule["op"]](left, right)


def show(name, metrics: dict, units: dict) -> str:
    v = _value(name, metrics)
    if not isinstance(name, str):
        return f"{name:g}"
    return "n/a" if v is None else UNITS[units.get(name, "number")](v)


def _evidence(rule: dict, metrics: dict, units: dict, outcome) -> str:
    if rule["type"] == "linear":
        return f"{rule['metric']} = {show(rule['metric'], metrics, units)}"
    left, right = rule["left"], rule["right"]
    holds = "no data:" if outcome is None else "" if outcome else "not"
    text = f"{left} {show(left, metrics, units)} {holds} {rule['op']} ".replace("  ", " ")
    if isinstance(right, str):
        return text + f"{right} {show(right, metrics, units)}"
    # a bare number is shown in the unit of the metric it is compared with: "3.1% not >= 4.0%"
    return text + (UNITS[units.get(left, "number")](right) if isinstance(left, str) else f"{right:g}")


def evaluate(principles: list, metrics: dict, kind: str, units: dict, verdicts: dict) -> dict:
    """Test every principle of one domain that applies to this kind of holding against its metrics."""
    results, flags, attention, gates_failed, checklist, used = [], [], [], [], [], set()
    for p in principles:
        if not applies(p, kind):
            continue
        role = p["role"]
        if role == "judgement":
            checklist.append({k: p[k] for k in ("id", "name", "statement", "evidence", "if_violated")})
            continue
        used |= rule_metrics(p["rule"])
        outcome = run_rule(p["rule"], metrics)
        if role == "flag":
            if outcome:
                text = p["message"].format(**metrics)
                flags.append(text)
                if p["attention"]:
                    attention.append(text)
            continue
        evidence = _evidence(p["rule"], metrics, units, outcome)
        if role == "gate":
            if outcome is False:
                gates_failed.append(f"{p['id']} {p['name']} failed ({evidence})")
            continue
        score = None if outcome is None else float(outcome) * 100 if isinstance(outcome, bool) else outcome
        verdict = ("no data" if score is None else "pass" if score >= verdicts["pass"]
                   else "fail" if score <= verdicts["fail"] else "mixed")
        results.append({"id": p["id"], "name": p["name"], "category": p["category"], "weight": p["weight"],
                        "score": None if score is None else round(score), "verdict": verdict, "evidence": evidence})

    scored = [r for r in results if r["score"] is not None]
    total = sum(r["weight"] for r in results)
    got = sum(r["weight"] for r in scored)
    categories = {}
    for cat in dict.fromkeys(r["category"] for r in results):
        rows = [r for r in scored if r["category"] == cat]
        w = sum(r["weight"] for r in rows)
        categories[cat] = round(sum(r["score"] * r["weight"] for r in rows) / w) if w else None
    return {
        "score": round(sum(r["score"] * r["weight"] for r in scored) / got, 1) if got else None,
        "coverage": round(got / total, 2) if total else 0.0,
        "categories": categories,
        "principles": results,
        "scored_ids": [r["id"] for r in scored],
        "metrics_used": sorted(used),
        "flags": flags,
        "attention": attention,
        "gates_failed": gates_failed,
        "checklist": checklist,
    }


def data_checks(metrics: dict, used: set, snapshot: dict, catalog: dict) -> tuple[list, list]:
    """(disagreements, oddities) for the metrics this holding's principles actually used.

    A disagreement is a metric computed from the statements that differs from the same figure
    in the source's own snapshot by more than the tolerance (and by more than a floor, so that
    1.2% against 1.6% is not an alarm): one of the two is wrong. An oddity is a value outside
    its plausible range: possibly true, worth a look. Both are still scored.
    """
    disagreements, oddities = [], []
    q = catalog["quality"]
    for name in sorted(used):
        spec, v = catalog["metrics"][name], metrics.get(name)
        if not isinstance(v, (int, float)):
            continue
        fmt = UNITS[spec["unit"]]
        check = spec.get("cross_check")
        other = (snapshot or {}).get(check["field"]) if check else None
        if isinstance(other, (int, float)) and other == other:
            other *= check.get("scale", 1)
            gap = abs(v - other)
            if gap > q["cross_check_tolerance"] * max(abs(v), abs(other)) and gap > q["cross_check_floor"][spec["unit"]]:
                disagreements.append(f"{name}: {fmt(v)} from the statements but {fmt(other)} in the source's snapshot")
        lo_hi = spec.get("plausible")
        if lo_hi and not lo_hi[0] <= v <= lo_hi[1]:
            oddities.append(f"{name} = {fmt(v)} is outside the usual range ({fmt(lo_hi[0])} to {fmt(lo_hi[1])})")
    return disagreements, oddities
