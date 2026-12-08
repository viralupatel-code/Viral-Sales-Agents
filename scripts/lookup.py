#!/usr/bin/env python3
"""Look up signals or seed companies and return only the rows and columns asked for.

Use this instead of reading a whole CSV into context.

    lookup.py signals H1 T3 M1                       # by ID
    lookup.py signals --strength Trigger --category hiring
    lookup.py signals --play B --fields ID,Signal,"Outreach hook"
    lookup.py signals --text "job post"              # substring over all columns
    lookup.py companies --name ramp
    lookup.py companies --vendor browserbase --confidence High
    lookup.py companies --text "price" --fields Company,"Use case / what they do with it"

Filters combine with AND and ignore case. Output is JSON lines after one summary
line. Default limit is 20 rows; the summary line says how many matched.
"""
import argparse
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "research" / "web-automation-buyers"

SIGNAL_DEFAULT = ["ID", "Signal", "Strength", "Half-life (days)", "Segment",
                  "How to run it", "Outreach hook", "Target persona"]
COMPANY_DEFAULT = ["Company", "Segment", "Vendor(s) used", "Industry",
                   "Use case / what they do with it", "Confidence", "Source URL", "Notes"]


def read(name):
    with open(SRC / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def has(value, needle):
    return needle.lower() in value.lower()


def emit(rows, fields, limit, columns):
    fields = [f.strip() for f in fields.split(",")] if fields else None
    if fields:
        bad = [f for f in fields if f not in columns]
        if bad:
            print(json.dumps({"error": f"unknown field(s) {bad}", "available": columns}))
            return 2
    shown = rows[:limit]
    print(json.dumps({"matched": len(rows), "shown": len(shown)}))
    for row in shown:
        keep = fields or columns
        print(json.dumps({k: row[k] for k in keep if row.get(k)}, ensure_ascii=False))
    if len(rows) > limit:
        print(json.dumps({"note": f"{len(rows) - limit} more rows: narrow the filter or raise --limit"}))
    return 0


def signals(args):
    rows = read("signals.csv")
    if args.ids:
        wanted = [i.upper() for i in args.ids]
        missing = [i for i in wanted if i not in {r["ID"] for r in rows}]
        if missing:
            print(json.dumps({"warning": f"no such signal id(s): {missing}"}))
        rows = [r for r in rows if r["ID"] in wanted]
    if args.strength:
        rows = [r for r in rows if r["Strength"].lower() == args.strength.lower()]
    if args.category:
        rows = [r for r in rows if has(r["Category"], args.category)]
    if args.segment:
        rows = [r for r in rows if r["Segment"].lower() in (args.segment.lower(), "both")]
    if args.play:
        with open(ROOT / "rules" / "playbook-rules.json", encoding="utf-8") as f:
            plays = json.load(f)["plays"]
        key = args.play.upper()
        if key not in plays:
            print(json.dumps({"error": f"unknown play {key!r}", "available": sorted(plays)}))
            return 2
        rows = [r for r in rows if r["ID"] in plays[key]["signals"]]
    if args.text:
        rows = [r for r in rows if any(has(v, args.text) for v in r.values())]
    columns = list(read("signals.csv")[0].keys())
    return emit(rows, args.fields or ",".join(SIGNAL_DEFAULT), args.limit, columns)


def companies(args):
    rows = read("companies.csv")
    if args.name:
        rows = [r for r in rows if has(r["Company"], args.name)]
    if args.vendor:
        rows = [r for r in rows if has(r["Vendor(s) used"], args.vendor)]
    if args.confidence:
        rows = [r for r in rows if r["Confidence"].lower() == args.confidence.lower()]
    if args.segment:
        rows = [r for r in rows if r["Segment"].startswith(args.segment)]
    if args.industry:
        rows = [r for r in rows if has(r["Industry"], args.industry)]
    if args.text:
        rows = [r for r in rows if any(has(v, args.text) for v in r.values())]
    columns = list(read("companies.csv")[0].keys())
    return emit(rows, args.fields or ",".join(COMPANY_DEFAULT), args.limit, columns)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="table", required=True)

    s = sub.add_parser("signals", help="the 139-signal catalogue")
    s.add_argument("ids", nargs="*", help="signal IDs such as H1 T3")
    s.add_argument("--strength", help="Gate, Trigger, Strong, Support or Suppress")
    s.add_argument("--category", help="substring of the category, e.g. hiring")
    s.add_argument("--segment", help="1 or 2 (rows marked Both always match)")
    s.add_argument("--play", help="play letter A-H")
    s.add_argument("--text", help="substring over all columns")
    s.add_argument("--fields", help="comma-separated column names")
    s.add_argument("--limit", type=int, default=20)
    s.set_defaults(func=signals)

    c = sub.add_parser("companies", help="the 192 seed companies")
    c.add_argument("--name", help="substring of the company name")
    c.add_argument("--vendor", help="substring of the vendor, e.g. browserbase")
    c.add_argument("--confidence", help="High, Medium or Low")
    c.add_argument("--segment", help="1 or 2")
    c.add_argument("--industry", help="substring of the industry")
    c.add_argument("--text", help="substring over all columns")
    c.add_argument("--fields", help="comma-separated column names")
    c.add_argument("--limit", type=int, default=20)
    c.set_defaults(func=companies)

    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
