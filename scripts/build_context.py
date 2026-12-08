#!/usr/bin/env python3
"""Rebuild the generated views and the context index, and check they match the sources.

    build_context.py           # regenerate data/ and context/INDEX.md, then run the checks
    build_context.py --check   # change nothing; exit 1 if a generated file is stale or a check fails

Sources of truth (edit these):
    research/web-automation-buyers/*.csv, signal-playbook.md   the research
    rules/playbook-rules.json                                  scoring and play rules
    context/*.md                                               agent-facing knowledge files

Generated (do not edit by hand):
    data/signals/*, data/companies/*, context/INDEX.md
"""
import csv
import io
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "research" / "web-automation-buyers"

CATEGORY_FILES = {
    "F": "F-fit", "H": "H-hiring", "T": "T-tech-stack", "G": "G-github",
    "P": "P-product", "X": "X-pain", "M": "M-market-events", "C": "C-capital-events",
    "L": "L-people", "E": "E-engagement", "V": "V-vertical", "N": "N-suppression",
}

DATA_NOTES = {
    "data/signals/index.csv": ("One line per signal: ID, strength, half-life, segment, plays, text. No hooks or run steps.",
                               "You need to recognise which signal an observation is, or scan the whole catalogue."),
    "data/signals/triggers.csv": ("The 30 Trigger signals with run steps, hook and persona.",
                                  "Deciding what to detect first, or writing to an account on a Trigger."),
    "data/signals/by-category/": ("One file per signal category (F, H, T, G, P, X, M, C, L, E, V, N), all columns.",
                                  "Working one detection source or one category at a time."),
    "data/companies/high-confidence.csv": ("66 seed companies with a vendor case study or named testimonial.",
                                           "Looking for lookalikes (F5) or proof of a workload."),
    "data/companies/medium-confidence.csv": ("51 seed companies whose logo is on a vendor's own site, no use case.",
                                             "Checking whether an account already buys from a vendor (T3, T4)."),
    "data/companies/low-confidence.csv": ("75 seed companies from third-party listings or open-source logo walls.",
                                          "Rarely. Do not treat these as paying customers of a vendor."),
}


def read_csv(name):
    with open(SRC / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def to_csv(rows, columns):
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=columns, lineterminator="\n", extrasaction="ignore")
    writer.writeheader()
    writer.writerows(rows)
    return buf.getvalue()


def id_key(sid):
    return (sid[0], int(sid[1:]))


def expand_ids(text):
    """'T3, V1-V18, E1-E5' -> ['T3', 'V1', ..., 'V18', 'E1', ..., 'E5']"""
    out = []
    for a, b in re.findall(r"\b([A-Z]\d{1,2})(?:-([A-Z]\d{1,2}))?\b", text):
        if b:
            out += [f"{a[0]}{n}" for n in range(int(a[1:]), int(b[1:]) + 1)]
        else:
            out.append(a)
    return out


def est_tokens(text):
    return round(len(text) / 4 / 10) * 10 or 10


def front_matter(text):
    match = re.match(r"---\n(.*?)\n---\n", text, re.S)
    meta = {}
    if match:
        for line in match.group(1).splitlines():
            key, _, value = line.partition(":")
            meta[key.strip()] = value.strip()
    return meta


def build():
    signals = read_csv("signals.csv")
    companies = read_csv("companies.csv")
    rules = json.loads((ROOT / "rules" / "playbook-rules.json").read_text(encoding="utf-8"))
    playbook = (SRC / "signal-playbook.md").read_text(encoding="utf-8")

    plays_of = {}
    for key, play in rules["plays"].items():
        for sid in play["signals"]:
            plays_of.setdefault(sid, []).append(key)
    for row in signals:
        row["Plays"] = " ".join(plays_of.get(row["ID"], []))

    out = {}
    full_cols = list(signals[0].keys())
    out["data/signals/index.csv"] = to_csv(
        signals, ["ID", "Strength", "Half-life (days)", "Segment", "Plays", "Signal"])
    out["data/signals/triggers.csv"] = to_csv(
        [r for r in signals if r["Strength"] == "Trigger"],
        ["ID", "Signal", "Segment", "Half-life (days)", "Plays", "Where to detect",
         "How to run it", "Outreach hook", "Target persona"])
    for letter, stem in CATEGORY_FILES.items():
        rows = [r for r in signals if r["ID"][0] == letter]
        out[f"data/signals/by-category/{stem}.csv"] = to_csv(rows, [c for c in full_cols if c != "Category"])
    company_cols = list(companies[0].keys())
    for level in ("High", "Medium", "Low"):
        rows = [r for r in companies if r["Confidence"] == level]
        out[f"data/companies/{level.lower()}-confidence.csv"] = to_csv(
            rows, [c for c in company_cols if c != "Confidence"])

    # ---- checks -------------------------------------------------------------
    problems, notes = [], []
    ids = {r["ID"] for r in signals}
    if len(signals) != len(ids):
        problems.append("duplicate signal IDs in signals.csv")
    if len({r["Company"] for r in companies}) != len(companies):
        problems.append("duplicate company names in companies.csv")
    unknown_letters = {r["ID"][0] for r in signals} - set(CATEGORY_FILES)
    if unknown_letters:
        problems.append(f"signal ID prefixes with no category file: {sorted(unknown_letters)}")

    # Appendix tables in the playbook must agree with signals.csv.
    appendix = {}
    for line in playbook.split("## Appendix", 1)[-1].splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) == 6 and re.fullmatch(r"[A-Z]\d{1,2}", cells[0]):
            appendix[cells[0]] = cells
    if set(appendix) != ids:
        problems.append(f"appendix and signals.csv list different IDs: {sorted(set(appendix) ^ ids, key=id_key)}")
    for row in signals:
        cells = appendix.get(row["ID"])
        if cells and (cells[3], cells[4]) != (row["Strength"], row["Half-life (days)"]):
            problems.append(f"{row['ID']}: appendix says {cells[3]}/{cells[4]}, signals.csv says "
                            f"{row['Strength']}/{row['Half-life (days)']}")

    # Plays in rules JSON must match the playbook's play table.
    section5 = playbook.split("## 5.", 1)[1].split("## 6.", 1)[0]
    for line in section5.splitlines():
        match = re.match(r"\|\s*\*\*([A-H])\.\s", line)
        if not match:
            continue
        key = match.group(1)
        expected = expand_ids(line.split("|")[2])
        actual = rules["plays"].get(key, {}).get("signals", [])
        if sorted(expected) != sorted(actual):
            problems.append(f"play {key}: playbook lists {expected}, rules JSON lists {actual}")
    for key, play in rules["plays"].items():
        for sid in play["signals"]:
            if sid not in ids:
                problems.append(f"play {key} names unknown signal {sid}")

    # Every ID named in the rules must exist; suppression rules must cover the N series.
    fit = rules["fit"]
    named = (fit["core_workload"]["any_of"] + fit["engineering_led_young"]["all_of"]
             + fit["vertical_or_lookalike"]["any_of"]
             + sum(rules["suppress"].values(), []))
    for sid in named:
        if sid not in ids:
            problems.append(f"rules JSON names unknown signal {sid}")
    n_series = {r["ID"] for r in signals if r["Strength"] == "Suppress"}
    if n_series != set(sum(rules["suppress"].values(), [])):
        problems.append("rules JSON suppress lists do not cover exactly the Suppress signals")

    # The playbook's Trigger list (section 4) must match Trigger rows in the CSV.
    section4 = playbook.split("## 4.", 1)[1].split("## 5.", 1)[0]
    listed = set()
    for line in section4.splitlines():
        if line.startswith("|") and not line.startswith("|---") and "Triggers" not in line:
            listed.update(expand_ids(line.split("|")[2]))
    csv_triggers = {r["ID"] for r in signals if r["Strength"] == "Trigger"}
    if listed != csv_triggers:
        problems.append(f"Trigger list in playbook section 4 differs from signals.csv: {sorted(listed ^ csv_triggers, key=id_key)}")

    # Signal IDs mentioned in context files and the agent folder must exist.
    for path in sorted(list((ROOT / "context").glob("*.md")) + list((ROOT / "agent").rglob("*.md"))):
        if path.name == "INDEX.md":
            continue
        text = re.sub(r"\bYC [A-Z]\d\d\b", "", path.read_text(encoding="utf-8"))  # YC batch names look like IDs
        for sid in set(expand_ids(text)):
            if sid[0] in CATEGORY_FILES and sid not in ids:
                problems.append(f"{path.relative_to(ROOT)} mentions unknown signal {sid}")

    scored = [r["ID"] for r in signals if r["Strength"] in rules["signal_points"]]
    orphans = [s for s in scored if s not in plays_of]
    notes.append(f"{len(orphans)} of {len(scored)} scored signals belong to no play: "
                 + " ".join(sorted(orphans, key=id_key)))
    gates = [r["ID"] for r in signals if r["Strength"] == "Gate"]
    unscored_gates = [g for g in gates if g not in named]
    notes.append("Gate signals the Fit formula does not score: " + " ".join(unscored_gates))

    # ---- index --------------------------------------------------------------
    lines = [
        "# Context index",
        "",
        "Generated by `scripts/build_context.py`. Do not edit by hand.",
        "",
        "Load a file only when its \"Load when\" line matches what you are doing. Token counts are",
        "estimates (characters / 4), not measured with the tokenizer.",
        "",
        "## Knowledge files",
        "",
        "| File | Answers | Load when | ~Tokens |",
        "|---|---|---|---|",
    ]
    for path in sorted((ROOT / "context").glob("*.md")):
        if path.name == "INDEX.md":
            continue
        text = path.read_text(encoding="utf-8")
        meta = front_matter(text)
        for field in ("answers", "load_when"):
            if not meta.get(field):
                problems.append(f"context/{path.name} has no '{field}' in its front matter")
        lines.append(f"| `context/{path.name}` | {meta.get('answers', '')} | {meta.get('load_when', '')} | {est_tokens(text)} |")
    lines += [
        "",
        "## Data views",
        "",
        "Prefer `scripts/lookup.py` for a few rows. Read a whole view only when you need most of it.",
        "",
        "| File | Holds | Load when | Rows | ~Tokens |",
        "|---|---|---|---|---|",
    ]
    for rel, (holds, when) in DATA_NOTES.items():
        if rel.endswith("/"):
            members = [k for k in out if k.startswith(rel)]
            rows = sum(out[k].count("\n") - 1 for k in members)
            sizes = [est_tokens(out[k]) for k in members]
            lines.append(f"| `{rel}*.csv` | {holds} | {when} | {rows} | {min(sizes)}-{max(sizes)} each |")
        else:
            lines.append(f"| `{rel}` | {holds} | {when} | {out[rel].count(chr(10)) - 1} | {est_tokens(out[rel])} |")
    lines += [
        "",
        "## Sources (do not load whole)",
        "",
        "| File | What it is | ~Tokens |",
        "|---|---|---|",
    ]
    for name, what in (("signal-playbook.md", "The full playbook written for people. The context files above carry the same rules in smaller pieces."),
                       ("signals.csv", "Master signal catalogue. Query with `scripts/lookup.py signals`."),
                       ("companies.csv", "Master seed list. Query with `scripts/lookup.py companies`."),
                       ("README.md", "Research summary and caveats.")):
        text = (SRC / name).read_text(encoding="utf-8")
        lines.append(f"| `research/web-automation-buyers/{name}` | {what} | {est_tokens(text)} |")
    lines.append("")
    out["context/INDEX.md"] = "\n".join(lines)
    return out, problems, notes


def main():
    check_only = "--check" in sys.argv
    out, problems, notes = build()
    stale = []
    for rel, content in out.items():
        path = ROOT / rel
        current = path.read_text(encoding="utf-8") if path.exists() else None
        if current != content:
            stale.append(rel)
            if not check_only:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(content, encoding="utf-8")
    expected = {str(ROOT / rel) for rel in out}
    for path in (ROOT / "data").rglob("*.csv") if (ROOT / "data").exists() else []:
        if str(path) not in expected:
            problems.append(f"{path.relative_to(ROOT)} is not produced by this script: delete it or add it here")

    for note in notes:
        print("note:", note)
    for problem in problems:
        print("PROBLEM:", problem)
    if check_only and stale:
        print("STALE (run scripts/build_context.py):", ", ".join(stale))
    elif stale:
        print("wrote:", ", ".join(stale))
    else:
        print(f"{len(out)} generated files are up to date")
    return 1 if problems or (check_only and stale) else 0


if __name__ == "__main__":
    sys.exit(main())
