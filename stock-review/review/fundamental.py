"""Stage 2b - fundamental analysis. Scores a raw fundamentals snapshot against config."""

FINANCIAL_SECTORS = {"Financial Services"}


def analyse(info: dict, metrics_cfg: dict) -> dict:
    if not info:
        return {"score": None, "metrics": {}, "coverage": 0.0, "flags": ["no fundamental data - check manually"]}
    is_fin = info.get("sector") in FINANCIAL_SECTORS
    metrics, got, total = {}, 0.0, 0.0
    weighted = 0.0
    for name, m in metrics_cfg.items():
        if is_fin and m.get("skip_financials"):
            continue
        total += m["weight"]
        val = info.get(m["field"])
        if not isinstance(val, (int, float)) or val != val:  # missing or NaN
            continue
        if m["field"] in ("trailingPE", "forwardPE") and val <= 0:  # loss-making: worst score
            pts = 0.0
        else:
            pts = max(0.0, min(1.0, (val - m["bad"]) / (m["good"] - m["bad"]))) * 100
        metrics[name] = {"value": round(float(val), 4), "score": round(pts)}
        weighted += pts * m["weight"]
        got += m["weight"]

    flags = []
    cov = got / total if total else 0.0
    if cov < 0.6:
        flags.append(f"thin fundamental data ({cov:.0%} of metric weight) - score is low-confidence")
    for name, label in (("earnings_growth", "earnings shrinking"), ("revenue_growth", "revenue shrinking")):
        if name in metrics and metrics[name]["value"] < 0:
            flags.append(label)
    if metrics.get("debt_to_equity", {}).get("value", 0) > 150:
        flags.append("high leverage (D/E > 1.5x)")
    return {
        "score": round(weighted / got, 1) if got else None,
        "metrics": metrics,
        "coverage": round(cov, 2),
        "sector": info.get("sector"),
        "industry": info.get("industry"),
        "flags": flags,
    }
