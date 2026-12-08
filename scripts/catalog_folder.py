#!/usr/bin/env python3
"""Catalogue a folder of working files so an agent can find them just in time.

Writes one CSV per topic (path, type, size, date) and an INDEX.md that says what
each topic holds and when to open it. It stores file paths and metadata only,
never file contents, so the agent loads a file only when a task needs it.

    catalog_folder.py SOURCE_DIR OUTPUT_DIR [--config topics.json]

Without --config, every top-level folder of SOURCE_DIR is a topic. A config file
can name topics, map folders to them, and list folders and filename patterns to
leave out entirely (personal, legal, finance, HR, credentials). Left-out areas
appear in INDEX.md as a count only, with no file names.

The output describes private files. Keep it out of public repositories.
"""
import csv
import datetime as dt
import fnmatch
import json
import sys
from collections import defaultdict
from pathlib import Path

TEXT_TYPES = {"md", "txt", "csv", "json", "html", "eml", "jsx", "gs", "css", "svg"}
DOC_TYPES = {"docx", "doc", "pdf", "pptx", "xlsx", "xlsm", "rtf", "pages", "key", "numbers"}


def load_config(path):
    if not path:
        return {"topics": {}, "exclude_dirs": [], "exclude_names": []}
    return json.loads(Path(path).read_text(encoding="utf-8"))


def topic_for(rel, config):
    parts = rel.parts
    best, best_len = None, -1
    for topic, spec in config.get("topics", {}).items():
        for prefix in spec.get("folders", []):
            pp = Path(prefix).parts
            if parts[:len(pp)] == pp and len(pp) > best_len:
                best, best_len = topic, len(pp)
    if best:
        return best
    return parts[0] if len(parts) > 1 else "_loose-files"


def excluded(rel, config):
    for d in config.get("exclude_dirs", []):
        dp = Path(d).parts
        if rel.parts[:len(dp)] == dp:
            return d
    name = rel.name.lower()
    for pat in config.get("exclude_names", []):
        if fnmatch.fnmatch(name, pat.lower()):
            return "name:" + pat
    return None


def main(argv):
    args = [a for a in argv[1:] if not a.startswith("--")]
    cfg_path = argv[argv.index("--config") + 1] if "--config" in argv else None
    if cfg_path in args:
        args.remove(cfg_path)
    if len(args) != 2:
        print(__doc__)
        return 2
    src, out = Path(args[0]).expanduser(), Path(args[1]).expanduser()
    config = load_config(cfg_path)

    # Hidden folders are skipped unless a topic names them explicitly.
    named = {Path(f).parts[0] for spec in config.get("topics", {}).values() for f in spec.get("folders", [])}
    rows, skipped = defaultdict(list), defaultdict(int)
    for path in sorted(src.rglob("*")):
        if not path.is_file():
            continue
        rel = path.relative_to(src)
        hidden = [p for p in rel.parts if p.startswith(".")]
        if rel.name.startswith((".", "~$")) or any(p not in named for p in hidden):
            continue
        reason = excluded(rel, config)
        if reason:
            skipped[reason] += 1
            continue
        st = path.stat()
        ext = path.suffix.lower().lstrip(".")
        rows[topic_for(rel, config)].append({
            "path": str(rel),
            "type": ext or "none",
            "kb": max(1, round(st.st_size / 1024)),
            "modified": dt.date.fromtimestamp(st.st_mtime).isoformat(),
            "readable": "text" if ext in TEXT_TYPES else ("convert" if ext in DOC_TYPES else "binary"),
        })

    man = out / "manifest"
    man.mkdir(parents=True, exist_ok=True)
    for old in man.glob("*.csv"):
        old.unlink()
    lines = [
        "# Source file index",
        "",
        f"Generated {dt.date.today().isoformat()} by `catalog_folder.py` from `{src}`. Do not edit by hand.",
        "Paths in the manifests are relative to that folder. Open a file only when a task needs it.",
        "`readable`: text = read directly; convert = needs a converter (textutil, pdftotext, a spreadsheet reader); binary = images, video, archives.",
        "",
        "| Topic | Holds | Open when | Files | Newest | Manifest |",
        "|---|---|---|---|---|---|",
    ]
    for topic in sorted(rows, key=lambda t: (-len(rows[t]), t)):
        items = sorted(rows[topic], key=lambda r: r["modified"], reverse=True)
        slug = "".join(c if c.isalnum() else "-" for c in topic.lower()).strip("-")
        with open(man / f"{slug}.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=["path", "type", "kb", "modified", "readable"], lineterminator="\n")
            w.writeheader()
            w.writerows(items)
        spec = config.get("topics", {}).get(topic, {})
        lines.append(f"| {topic} | {spec.get('holds', '')} | {spec.get('open_when', '')} | {len(items)} | "
                     f"{items[0]['modified']} | `manifest/{slug}.csv` |")
    lines += ["", "## Left out on purpose", "",
              "Not catalogued; file names are not recorded. Ask the owner before opening anything here.", "",
              "| Area | Files |", "|---|---|"]
    for reason in sorted(skipped):
        lines.append(f"| {reason} | {skipped[reason]} |")
    lines.append("")
    (out / "INDEX.md").write_text("\n".join(lines), encoding="utf-8")
    total = sum(len(v) for v in rows.values())
    print(f"catalogued {total} files in {len(rows)} topics; left out {sum(skipped.values())}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
