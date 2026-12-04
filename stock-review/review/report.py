"""Stage 4 - reporting. Renders the scorecard as a markdown action sheet."""


def _pct(x):
    return "n/a" if x is None else f"{x:+.1%}"


def render(card: dict) -> str:
    rows = card["holdings"]
    act = [r for r in rows if r.get("decision", {}).get("action_required")]
    out = [
        f"# Weekly stock review - week of {card['week_start']}",
        f"_Generated {card['generated']} from prices as of the last close. Quantitative pass only; "
        "the qualitative agent pass is appended below when run. Decision support, not investment advice._",
        "",
        f"**{len(act)} of {len(rows)} holdings need attention next week.**",
        "",
        "| Ticker | Action | Fund. | Tech. | Close | 1w | P&L | Weight | Why it is flagged |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    for r in sorted(rows, key=lambda r: (not r.get("decision", {}).get("action_required", True), r["ticker"])):
        if "error" in r:
            out.append(f"| {r['ticker']} | **DATA ERROR** | | | | | | | {r['error']} |")
            continue
        d, t, f = r["decision"], r["technical"], r["fundamental"]
        why = "; ".join(d["overrides"] + d["upcoming_events"] + d["week_over_week"] + t["flags"] + f["flags"]) or "-"
        fs = "n/a" if f["score"] is None else f"{f['score']:.0f} ({d['fundamental_bucket']})"
        out.append(
            f"| {r['ticker']} | **{d['action']}** | {fs} | {t['score']:.0f} ({d['technical_bucket']}) | "
            f"{t['close']} | {_pct(t['week_return'])} | {_pct(r['pnl_pct'])} | {r['weight']:.0%} | {why} |"
        )
    out.append("")
    for r in rows:
        if "error" in r:
            continue
        d, t, f = r["decision"], r["technical"], r["fundamental"]
        lv = t["levels"]
        out += [
            f"## {r['ticker']} - {r['name']}: {d['action']}",
            f"- **Rationale:** {'; '.join(d['reasons'] + d['overrides'])}",
            f"- **Thesis on file:** {r['thesis'] or '(none - add one to holdings.csv)'}",
            f"- **Technical {t['score']:.0f}/100:** close {t['close']} vs 50DMA {t['sma50']} / 200DMA {t['sma200']}, "
            f"RSI {t['rsi14']}, 3m {_pct(t['return_3m'])} (vs benchmark {_pct(t['rel_strength_3m'])})",
            f"- **Levels:** support {lv['support']}, resistance {lv['resistance']}, ATR stop {lv['atr_stop']}",
            "- **Fundamental "
            + ("n/a" if f["score"] is None else f"{f['score']:.0f}/100")
            + f" (data coverage {f['coverage']:.0%}):** "
            + (", ".join(f"{k} {v['value']:g} [{v['score']}]" for k, v in f["metrics"].items()) or "no data"),
            "- **Next week:** " + " | ".join(d["next_week_triggers"]),
            "",
        ]
    return "\n".join(out)
