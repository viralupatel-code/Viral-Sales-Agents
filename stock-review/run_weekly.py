#!/usr/bin/env python3
"""Weekly orchestrator: principles -> data -> evaluate -> decide -> report.

Usage:  python run_weekly.py [--holdings holdings.csv] [--out reports]
Writes  reports/<date>/scorecard.json  (full audit trail)  and  reports/<date>/report.md
"""
import argparse
import json
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

import pandas as pd
import yaml

from review import data, decide, metrics, principles, report

HERE = Path(__file__).parent


def benchmark_for(ticker: str, benchmarks: dict) -> str:
    return next((b for sfx, b in benchmarks.items() if sfx != "default" and ticker.endswith(sfx)), benchmarks["default"])


def previous_card(out_dir: Path, today: date) -> dict:
    """Most recent earlier scorecard, keyed by ticker, for week-over-week comparison."""
    for p in sorted(out_dir.glob("*/scorecard.json"), reverse=True):
        if p.parent.name < str(today):
            card = json.loads(p.read_text())
            return {r["ticker"]: {**r, "principles_version": card.get("principles_version")} for r in card["holdings"]}
    return {}


def data_quality(bundle: dict, tech: dict, fund: dict, kind: str, kind_source: str, ctx: dict, catalog: dict, today: date) -> dict:
    """What is known about the reliability of this holding's inputs.

    `verify` lists reasons the scores should not be relied on until someone has looked. Each has
    a short name in `verify_keys`, which is how the decision step tells a new question from one
    that was already there last week. `blocking` names the ones that put the whole fundamental
    score in question, not one principle. `notes` are for information. Nothing here changes a score.
    """
    used = set(tech["metrics_used"]) | set(fund["metrics_used"])
    fy_end, q, fm = ctx["fy_end"], catalog["quality"], fund["metrics"]
    disagreements, oddities = principles.data_checks({**tech["metrics"], **fm}, used, bundle["snapshot"], catalog)
    verify = {f"sources disagree on {d.split(':')[0]}": f"two sources disagree on {d}" for d in disagreements}
    issues = bundle["issues"]
    if kind == "fund":  # a fund has no statements to cross-check; saying so every week is noise
        issues = [i for i in issues if not i.startswith(("financial statements unavailable", "snapshot unavailable"))]
    notes = list(issues) + oddities

    # The detected kind is a guess. Question it where the source's label or the figures point elsewhere;
    # a kind the owner has set in holdings.csv is not questioned.
    if kind_source == "detected":
        expected, ratio = metrics.kind_per_source(bundle["snapshot"]), ctx.get("assets_to_revenue")
        if expected and expected != kind:
            verify["kind of holding"] = (f"scored as '{kind}' but the source's industry is '{bundle['snapshot']['industry']}' - "
                                         f"set kind to '{expected}' in holdings.csv if that is right")
        elif kind == "operating" and ratio is not None and ratio > q["lender_like_assets_to_revenue"]:
            verify["kind of holding"] = (f"scored as an ordinary company, but its assets are {ratio:.0f} times its revenue, as a "
                                         "lender's would be - set kind in holdings.csv (lender if it is one, operating to confirm)")

    gap = metrics.price_gap(bundle["prices"], q["price_gap"])
    if gap:
        verify[f"price gap on {gap[0]}"] = (
            f"price moved {gap[1]:+.0%} in one session on {gap[0]} - if that was a demerger, a split or another corporate action "
            "the source has not adjusted for, the technical readings and the P&L against cost are not comparable across it")
    last_bar = bundle["prices"].index[-1].date()
    if (today - last_bar).days > catalog["datasets"]["prices"]["stale_after_days"]:
        verify["stale prices"] = f"prices are stale - last session {last_bar}"
    if len(bundle["prices"]) < metrics.MIN_BARS:
        notes.append(f"only {len(bundle['prices'])} sessions of price history - technical principles not scored")
    if fy_end and (today - date.fromisoformat(fy_end)).days > catalog["datasets"]["statements"]["stale_after_days"]:
        verify["old statements"] = f"latest annual statements are old - fiscal year to {fy_end}"

    grown = ctx.get("share_count_change")
    priced = {n for n in used if "prices" in catalog["metrics"][n]["dataset"] and "statements" in catalog["metrics"][n]["dataset"]}
    if grown is not None and grown > q["share_count_change"] and priced:
        verify["share count changed"] = (
            f"share count is {grown:+.0%} against the balance sheet of {fy_end} (new issue, merger, bonus or "
            f"depositary-receipt ratio) - {', '.join(sorted(priced))} may set today's market value against earnings from before it")
    one_offs = ctx.get("one_off_share")
    if one_offs is not None and one_offs > q["one_off_share"] and fund["principles"]:
        verify[f"one-off items in the year to {fy_end}"] = (
            f"one-off items are {one_offs:.0%} of reported operating profit in the fiscal year to {fy_end} - return on equity, "
            "earnings growth and P/E are measured on reported profit and include them; ROCE, interest cover and leverage leave them out")
    leverage = fm.get("net_debt_to_ebitda")
    if "interest_coverage" in used and fm.get("interest_coverage") is None and leverage is not None and leverage > q["debt_without_interest_line"]:
        verify["debt with no interest line"] = (f"net debt is {principles.UNITS['x'](leverage)} EBITDA but no interest expense is "
                                                "reported - interest cover and the solvency gate could not be tested")
    for label, ev in (("fundamental", fund), ("technical", tech)):
        if ev["score"] is not None and ev["coverage"] < q["full_coverage"]:
            verify[f"thin {label} data"] = f"{label} score rests on only {ev['coverage']:.0%} of its principle weight"
    return {"status": "verify" if verify else "ok", "verify": list(verify.values()), "verify_keys": list(verify),
            "blocking": [k for k in verify if k == "kind of holding"], "notes": notes}


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--holdings", default=HERE / "holdings.csv", type=Path)
    ap.add_argument("--config", default=HERE / "config.yaml", type=Path)
    ap.add_argument("--out", default=HERE / "reports", type=Path)
    args = ap.parse_args()

    # Layer 1: the principles. A registry that does not validate is never run.
    cfg = yaml.safe_load(args.config.read_text())
    reg = principles.load(HERE / "principles")
    catalog = principles.load_catalog(HERE / "data_catalog.yaml")
    errors, _ = principles.validate(reg, catalog, set(metrics.TECHNICAL + metrics.FUNDAMENTAL))
    if errors:
        sys.exit("Principle registry is invalid - run compile_principles.py:\n  " + "\n  ".join(errors))
    units = {name: spec["unit"] for name, spec in catalog["metrics"].items()}
    verdicts, risk = cfg["policy"]["verdicts"], cfg["risk"]

    holdings = pd.read_csv(args.holdings)
    if "kind" not in holdings:
        holdings["kind"] = ""
    holdings = holdings.fillna({"thesis": "", "name": "", "kind": ""})
    holdings["ticker"] = holdings["ticker"].str.strip()
    holdings["kind"] = holdings["kind"].astype(str).str.strip().str.lower()
    bad_kinds = sorted(set(holdings["kind"]) - set(metrics.KINDS) - {""})
    if bad_kinds:
        sys.exit(f"holdings.csv: kind must be blank or one of {', '.join(metrics.KINDS)} - found {', '.join(bad_kinds)}")
    today = date.today()
    prev = previous_card(args.out, today)
    benches: dict[str, pd.DataFrame | None] = {}
    fx: dict[str, float] = {}
    rows, events, warnings = [], {}, []

    # Layers 2-3: collect and evaluate each holding independently; one failure never stops the run.
    for h in holdings.itertuples():
        row = {"ticker": h.ticker, "name": h.name, "thesis": h.thesis,
               "quantity": float(h.quantity), "avg_cost": float(h.avg_cost)}
        try:
            b = data.collect(h.ticker)
            bt = benchmark_for(h.ticker, cfg["benchmarks"])
            if bt not in benches:
                try:
                    benches[bt] = data.prices(bt)
                except Exception:
                    benches[bt] = None
                    warnings.append(f"benchmark {bt} unavailable - relative strength not scored for its holdings")
            if b["currency"] not in fx:
                fx[b["currency"]] = data.fx_rate(b["currency"], cfg["base_currency"])

            tm = metrics.technical(b["prices"], benches[bt], risk["atr_stop_multiple"])
            fm, ctx = metrics.fundamental(b, tm["close"])
            kind = h.kind or metrics.kind_of(b["statements"], b["instrument_type"])
            kind_source = "holdings.csv" if h.kind else "detected"
            tech = principles.evaluate(reg["technical"], tm, kind, units, verdicts)
            fund = principles.evaluate(reg["fundamental"], fm, kind, units, verdicts)
            tech["metrics"], fund["metrics"] = tm, fm

            row.update(
                name=h.name or b["long_name"] or h.ticker,
                currency=b["currency"], reporting_currency=b["reporting_currency"], benchmark=bt,
                as_of=str(b["prices"].index[-1].date()),
                kind=kind, kind_source=kind_source,
                industry=b["snapshot"].get("industry"), fy_end=ctx["fy_end"], trailing_to=ctx["trailing_to"],
                technical=tech, fundamental=fund,
                judgement_checklist=fund["checklist"] + tech["checklist"],
                data=data_quality(b, tech, fund, kind, kind_source, ctx, catalog, today),
                market_value_base=row["quantity"] * tm["close"] * fx[b["currency"]],
                pnl_pct=round(tm["close"] / row["avg_cost"] - 1, 4) if row["avg_cost"] else None,
            )
            events[h.ticker] = b["events"]
        except Exception as e:
            row["error"] = f"{type(e).__name__}: {e}"
        rows.append(row)
        print(f"  evaluated {h.ticker}" + (f"  !! {row['error']}" if "error" in row else ""))

    # Layer 3: portfolio view, then a decision per holding.
    ok = [r for r in rows if "error" not in r]
    total = sum(r["market_value_base"] for r in ok) or 1.0
    for r in ok:
        r["weight"] = round(r["market_value_base"] / total, 4)
        ev = events[r["ticker"]]
        r["events"] = {k: str(v) for k, v in (ev or {}).items()}
        r["decision"] = decide.decide(r, ev, prev.get(r["ticker"]), cfg, today, reg["version"])

    unverified = [r["ticker"] for r in ok if r["data"]["status"] == "verify"]
    if unverified:
        warnings.append("scores for " + ", ".join(unverified) + " rest on data that failed a check - see 'Verify first' under each")
    no_events = [r["ticker"] for r in ok if events[r["ticker"]] is None]
    if no_events:
        warnings.append("no event dates returned for " + ", ".join(no_events) + " - check results and ex-dividend dates by hand")
    if any(r["currency"] != cfg["base_currency"] for r in ok):
        warnings.append(f"weights convert foreign holdings to {cfg['base_currency']} at today's rate")

    # Layer 4: persist the result.
    card = {
        "generated": datetime.now().isoformat(timespec="minutes"),
        "week_start": str(today + timedelta(days=(7 - today.weekday()) % 7 or 7)),
        "principles_version": reg["version"],
        "base_currency": cfg["base_currency"],
        "market": {bt: metrics.market_regime(df) for bt, df in benches.items()},
        "warnings": warnings,
        "holdings": rows,
    }
    out = args.out / str(today)
    out.mkdir(parents=True, exist_ok=True)
    (out / "scorecard.json").write_text(json.dumps(card, indent=2, default=str))
    (out / "report.md").write_text(report.render(card))
    flagged = [r["ticker"] for r in rows if "error" in r or r["decision"]["action_required"]]
    print(f"\nWrote {out}/report.md  |  needs attention: {', '.join(flagged) or 'none'}")


if __name__ == "__main__":
    main()
