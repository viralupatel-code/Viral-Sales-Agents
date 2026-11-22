"""Command line: `python -m eod_agent run | rescore | convert`."""
from __future__ import annotations

import argparse
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from . import data as D
from . import news as N
from .holdings import from_statement, load_holdings
from .indicators import snapshot
from .report import summarize, write_outputs
from .scoring import composite

SNAP_KEYS_DROP = {"date"}


def _analyse_one(h, resolver, store, bench_df):
    ysym = resolver.resolve(h.symbol, h.isin, h.yahoo_symbol)
    base = {"symbol": h.symbol, "name": h.name, "sector": h.sector, "verdict": h.verdict, "qty": h.qty,
            "avg_cost": h.avg_cost, "instrument": h.instrument, "yahoo_symbol": ysym or "", "news_query": h.news_query}
    if not ysym:
        return {**base, "label": "NO DATA", "data_status": "unresolved symbol"}
    try:
        df, meta, status = store.get(ysym)
        snap = snapshot(df, bench_df)
    except Exception as ex:  # keep going: one bad symbol must not kill the run
        return {**base, "label": "NO DATA", "data_status": f"error: {ex}"[:160]}
    if not h.name or h.name == h.symbol:
        base["name"] = meta.get("longName") or meta.get("shortName") or h.symbol
    out = {**base, **{k: v for k, v in snap.items() if k not in SNAP_KEYS_DROP}, "bar_date": snap["date"],
           "data_status": status}
    if out.get("close") is not None:
        out["value"] = h.qty * out["close"]
        out["day_pnl"] = h.qty * (out["close"] - (out.get("prev_close") or out["close"]))
    return out


def _score(sig: dict) -> dict:
    if sig.get("label") == "NO DATA":
        return sig
    comp = composite(sig, sig.get("news_score") or 0.0, sig.get("verdict", ""))
    sig.update(comp)
    return sig


def cmd_run(a) -> int:
    root = Path(a.data_dir)
    root.mkdir(parents=True, exist_ok=True)
    holdings = [h for h in load_holdings(a.holdings) if h.tracked]
    if a.limit:
        holdings = holdings[: a.limit]
    sess = D.session()
    store = D.PriceStore(root, sess)
    resolver = D.SymbolResolver(root, sess)

    bench_df, _, _ = store.get(D.BENCHMARK)
    bench_snap = snapshot(bench_df)
    as_of = bench_snap["date"]
    print(f"Benchmark {D.BENCHMARK} last session: {as_of} ({bench_snap['chg_pct'] * 100:+.2f}%)")

    with ThreadPoolExecutor(max_workers=a.workers) as ex:
        signals = list(ex.map(lambda h: _analyse_one(h, resolver, store, bench_df), holdings))
    resolver.save()
    live = [s for s in signals if s.get("label") != "NO DATA"]
    print(f"Price data: {len(live)}/{len(signals)} holdings")

    if not a.no_delivery:
        dstats = D.delivery_stats(root, list(bench_df.index), sess)
        for s in live:
            ys = s.get("yahoo_symbol", "")
            if ys.endswith(".NS") and ys[:-3] in dstats and dstats[ys[:-3]]["deliv_date"] == s.get("bar_date"):
                s.update({k: v for k, v in dstats[ys[:-3]].items() if k != "deliv_date"})
        print(f"NSE delivery data: {'yes' if dstats else 'not available'}")

    if not a.no_news:
        since = N.since_previous_close(bench_df.index[-2].date())

        def get_news(s):
            q = N.build_query(s.get("name", s["symbol"]), s.get("news_query", ""))
            try:
                items = N.fetch_news(q, since)
            except Exception:
                items = []
            N.polite_sleep()
            return items

        with ThreadPoolExecutor(max_workers=3) as ex:
            for s, items in zip(live, ex.map(get_news, live)):
                s["news"] = items
                s["news_score"] = N.news_score(items)
        print(f"News: {sum(1 for s in live if s.get('news'))} holdings with headlines since {since:%d-%b %H:%M} UTC")

    signals = [_score(s) for s in signals]
    summary = summarize(signals, bench_snap, as_of)
    summary["market_session_today"] = as_of == D.today_ist().isoformat()
    out = write_outputs(Path(a.out) / as_of, signals, summary)
    print(f"Report: {out / 'report.html'}")
    print("PUSH: " + summary["push_text"])
    return 0


def cmd_rescore(a) -> int:
    d = Path(a.report_dir)
    signals = json.loads((d / "signals.json").read_text())
    ov = json.loads(Path(a.overrides).read_text()) if a.overrides else {}
    for s in signals:
        o = ov.get(s["symbol"])
        if o:
            if "news_score" in o:
                s["news_score"] = float(o["news_score"])
            if o.get("note"):
                s["news_note"] = o["note"]
        _score(s)
        if s.get("news_note"):
            s["reasons"] = [f"News (reviewed): {s['news_note']}"] + [r for r in s.get("reasons", [])
                                                                    if not r.startswith("News (reviewed)")]
    old = json.loads((d / "summary.json").read_text())
    bench = {"chg_pct": old.get("benchmark_chg_pct")}
    summary = summarize(signals, bench, old["as_of"])
    summary["market_session_today"] = old.get("market_session_today")
    if a.push_text:
        summary["push_text"] = a.push_text[:300]
    target = d.parent / old["as_of"] if d.name == "latest" else d
    write_outputs(target, signals, summary)
    print("PUSH: " + summary["push_text"])
    return 0


def cmd_convert(a) -> int:
    n = from_statement(a.statement, a.out)
    print(f"Wrote {n} holdings to {a.out}. Fill the 'verdict' column (BUY MORE / HOLD / TRIM / REDUCE / SELL) "
          f"to blend your long-term view into the signal.")
    return 0


def main(argv=None) -> int:
    p = argparse.ArgumentParser(prog="eod_agent", description="End-of-day portfolio signals")
    sub = p.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run", help="fetch data, score every holding, write the report")
    r.add_argument("--holdings", default="holdings.csv")
    r.add_argument("--out", default="reports")
    r.add_argument("--data-dir", default="data")
    r.add_argument("--workers", type=int, default=6)
    r.add_argument("--no-news", action="store_true")
    r.add_argument("--no-delivery", action="store_true")
    r.add_argument("--limit", type=int, default=0, help="only the first N holdings (testing)")
    r.set_defaults(func=cmd_run)
    s = sub.add_parser("rescore", help="apply reviewed news scores and rebuild the report")
    s.add_argument("--report-dir", default="reports/latest")
    s.add_argument("--overrides", help='JSON: {"SYMBOL": {"news_score": -1.5, "note": "why"}}')
    s.add_argument("--push-text", help="replace the generated push text")
    s.set_defaults(func=cmd_rescore)
    c = sub.add_parser("convert", help="broker holdings statement (.xlsx) -> holdings.csv")
    c.add_argument("statement")
    c.add_argument("--out", default="holdings.csv")
    c.set_defaults(func=cmd_convert)
    a = p.parse_args(argv)
    return a.func(a)


if __name__ == "__main__":
    sys.exit(main())
