"""Layer 4 - the result. Renders the scorecard as a markdown action sheet.

The report shows what drove each action. The full principle-by-principle record is in
scorecard.json next to it.
"""


def _pct(x):
    return "n/a" if x is None else f"{x:+.1%}"


def _price(x):
    return "n/a" if x is None else f"{x:,.2f}"


def _score(evaluation, bucket):
    return "n/a" if evaluation["score"] is None else f"{evaluation['score']:.0f} ({bucket})"


def _domain_lines(label: str, evaluation: dict, bucket: str, extra: str = "") -> list:
    if not evaluation["principles"]:
        return [f"- **{label}: not scored** - no scored principle applies to this kind of holding"]
    if evaluation["score"] is None:
        return [f"- **{label}: not scored** - no data for any of its {len(evaluation['principles'])} principles"]
    cats = " | ".join(f"{c.replace('_', ' ')} {'n/a' if s is None else s}" for c, s in evaluation["categories"].items())
    lines = [f"- **{label} {evaluation['score']:.0f}/100 - {bucket}** "
             f"(data for {evaluation['coverage']:.0%} of principle weight{extra}): {cats}"]
    for verdict, title in (("fail", "Failing"), ("mixed", "Mixed"), ("no data", "No data")):
        rows = [r for r in evaluation["principles"] if r["verdict"] == verdict]
        if rows:
            body = "; ".join(f"{r['id']} {r['name']}" + ("" if verdict == "no data" else f" ({r['evidence']})") for r in rows)
            lines.append(f"  - {title}: {body}")
    passing = [r["id"] for r in evaluation["principles"] if r["verdict"] == "pass"]
    if passing:
        lines.append(f"  - Passing: {', '.join(passing)}")
    return lines


def render(card: dict) -> str:
    rows = card["holdings"]
    ok = [r for r in rows if "error" not in r]
    act = [r for r in ok if r["decision"]["action_required"]]
    dates = sorted({r["as_of"] for r in ok})
    as_of = "no prices" if not dates else dates[0] if len(dates) == 1 else f"{dates[0]} to {dates[-1]}"
    out = [
        f"# Weekly stock review - week of {card['week_start']}",
        f"_Generated {card['generated']}. Prices as of {as_of}. Principle set `{card['principles_version']}`. "
        "This is the quantitative pass; the analysts' judgement and the final action sheet are appended below "
        "when the full review is run. Decision support, not investment advice._",
        "",
        f"**{len(act)} of {len(rows)} holdings need attention next week.**",
        "",
    ]
    for ticker, mk in card["market"].items():
        if mk:
            out.append(f"- Market backdrop: {ticker} is {'above' if mk['above_200dma'] else 'BELOW'} its 200-day "
                       f"average ({mk['close']:,.2f} vs {mk['sma200']:,.2f}), {_pct(mk['return_3m'])} over three months.")
    out += [f"- **Warning:** {w}" for w in card["warnings"]]
    out += [
        "",
        "| Ticker | Proposed action | Fundamental | Technical | Close | 1w | P&L | Weight | Data | Why it is on the list |",
        "|---|---|---|---|---|---|---|---|---|---|",
    ]
    for r in sorted(rows, key=lambda r: ("error" not in r and not r["decision"]["action_required"], r["ticker"])):
        if "error" in r:
            out.append(f"| {r['ticker']} | **DATA ERROR** | | | | | | | | {r['error']} |")
            continue
        d, t, f = r["decision"], r["technical"], r["fundamental"]
        why = "; ".join(d["why_listed"]) or "-"
        out.append(
            f"| {r['ticker']} | **{d['action']}** | {_score(f, d['fundamental_bucket'])} | "
            f"{_score(t, d['technical_bucket'])} | {t['metrics']['close']:,.2f} | {_pct(t['metrics']['return_1w'])} | "
            f"{_pct(r['pnl_pct'])} | {r['weight']:.0%} | {r['data']['status']} | {why} |"
        )
    out.append("")

    for r in ok:
        d, t, f = r["decision"], r["technical"], r["fundamental"]
        m = t["metrics"]
        out += [
            f"## {r['ticker']} - {r['name']}: {d['action']}",
            f"- **Why:** {'; '.join(d['reasons'] + d['overrides'])}",
            f"- **Thesis on file:** {r['thesis'] or '(none - add one to holdings.csv)'}",
            f"- **Judged as:** {r['kind']} ({r['kind_source']})",
        ]
        if r["data"]["verify"]:
            out.append(f"- **Verify first:** {'; '.join(r['data']['verify'])}")
        fy = f", fiscal year to {r['fy_end']}" if r.get("fy_end") else ""
        if r.get("trailing_to") and r["trailing_to"] > r["fy_end"]:
            fy += f" and trailing figures to {r['trailing_to']}"
        out += _domain_lines("Fundamental", f, d["fundamental_bucket"], fy)
        out += _domain_lines("Technical", t, d["technical_bucket"])
        flags = t["flags"] + f["flags"]
        if flags:
            out.append(f"- **Flags:** {'; '.join(flags)}")
        if m["support_20d"] is not None:
            out.append(f"- **Levels:** support {m['support_20d']:,.2f}, resistance {m['resistance_20d']:,.2f}, "
                       f"ATR stop {_price(m['atr_stop'])}; 50-day {m['sma50']:,.2f}, 200-day {m['sma200']:,.2f}")
        if d["next_week_triggers"]:
            out.append("- **Next week:** " + " | ".join(d["next_week_triggers"]))
        if d["action_required"] or r["data"]["verify"]:
            out.append("- **For the analysts:** " + ", ".join(c["id"] + " " + c["name"] for c in r["judgement_checklist"]))
        notes = d["notes"] + r["data"]["notes"]
        if notes:
            out.append(f"- **Data notes:** {'; '.join(notes)}")
        out.append("")
    return "\n".join(out)
