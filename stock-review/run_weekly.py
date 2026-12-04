#!/usr/bin/env python3
"""Weekly orchestrator: collect -> analyse (technical + fundamental) -> decide -> report.

Usage:  python run_weekly.py [--holdings holdings.csv] [--config config.yaml] [--out reports]
Writes  reports/<date>/scorecard.json  and  reports/<date>/report.md
"""
import argparse
import json
from datetime import date, datetime, timedelta
from pathlib import Path

import pandas as pd
import yaml

from review import data, decide, fundamental, report, technical

HERE = Path(__file__).parent


def benchmark_for(ticker: str, benchmarks: dict) -> str:
    return next((b for sfx, b in benchmarks.items() if sfx != "default" and ticker.endswith(sfx)), benchmarks["default"])


def previous_card(out_dir: Path, today: date) -> dict:
    """Most recent earlier scorecard, keyed by ticker, for week-over-week comparison."""
    for p in sorted(out_dir.glob("*/scorecard.json"), reverse=True):
        if p.parent.name < str(today):
            return {r["ticker"]: r for r in json.loads(p.read_text())["holdings"]}
    return {}


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--holdings", default=HERE / "holdings.csv", type=Path)
    ap.add_argument("--config", default=HERE / "config.yaml", type=Path)
    ap.add_argument("--out", default=HERE / "reports", type=Path)
    args = ap.parse_args()

    cfg = yaml.safe_load(args.config.read_text())
    holdings = pd.read_csv(args.holdings).fillna({"thesis": "", "name": ""})
    today = date.today()
    prev = previous_card(args.out, today)
    bench_cache: dict[str, pd.DataFrame | None] = {}
    rows = []

    # Stages 1-2: collect and analyse each holding independently; one failure never stops the run.
    for h in holdings.itertuples():
        row = {"ticker": h.ticker, "name": h.name, "thesis": h.thesis,
               "quantity": float(h.quantity), "avg_cost": float(h.avg_cost)}
        try:
            px = data.prices(h.ticker)
            bt = benchmark_for(h.ticker, cfg["benchmarks"])
            if bt not in bench_cache:
                try:
                    bench_cache[bt] = data.prices(bt)
                except Exception:
                    bench_cache[bt] = None
            info = data.fundamentals(h.ticker)
            row["technical"] = technical.analyse(px, bench_cache[bt], cfg["risk"]["atr_stop_multiple"])
            row["fundamental"] = fundamental.analyse(info, cfg["fundamental_metrics"])
            row["_events"] = data.events(h.ticker)
            row["currency"] = info.get("currency") or cfg["base_currency"]
            row["benchmark"] = bt
            fx = data.fx_rate(row["currency"], cfg["base_currency"])
            row["market_value_base"] = row["quantity"] * row["technical"]["close"] * fx
            row["pnl_pct"] = round(row["technical"]["close"] / row["avg_cost"] - 1, 4) if row["avg_cost"] else None
        except Exception as e:
            row["error"] = f"{type(e).__name__}: {e}"
        rows.append(row)
        print(f"  analysed {h.ticker}" + (f"  !! {row['error']}" if "error" in row else ""))

    # Stage 3: portfolio-level view, then a decision per holding.
    total = sum(r.get("market_value_base", 0) for r in rows) or 1.0
    for r in rows:
        if "error" in r:
            continue
        r["weight"] = round(r["market_value_base"] / total, 4)
        ev = r.pop("_events")
        r["events"] = {k: str(v) for k, v in ev.items()}
        r["decision"] = decide.decide(r, r["technical"], r["fundamental"], ev, prev.get(r["ticker"]), cfg, today)

    # Stage 4: persist.
    card = {
        "generated": datetime.now().isoformat(timespec="minutes"),
        "week_start": str(today + timedelta(days=(7 - today.weekday()) % 7 or 7)),
        "base_currency": cfg["base_currency"],
        "holdings": rows,
    }
    out = args.out / str(today)
    out.mkdir(parents=True, exist_ok=True)
    (out / "scorecard.json").write_text(json.dumps(card, indent=2, default=str))
    (out / "report.md").write_text(report.render(card))
    flagged = [r["ticker"] for r in rows if r.get("decision", {}).get("action_required") or "error" in r]
    print(f"\nWrote {out}/report.md  |  needs attention: {', '.join(flagged) or 'none'}")


if __name__ == "__main__":
    main()
