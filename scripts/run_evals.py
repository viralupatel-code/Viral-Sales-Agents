#!/usr/bin/env python3
"""Run evals/scoring-cases.json through scripts/score.py. Exit 1 on any mismatch."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from score import load_catalogue, load_rules, score_account  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent


def main():
    cases = json.loads((ROOT / "evals" / "scoring-cases.json").read_text(encoding="utf-8"))
    catalogue, rules = load_catalogue(), load_rules()
    failed = 0
    for case in cases:
        result = score_account(case["input"], catalogue, rules)
        wrong = {k: (v, result.get(k)) for k, v in case["expect"].items() if result.get(k) != v}
        print(("FAIL" if wrong else "ok  "), case["name"])
        for key, (want, got) in wrong.items():
            print(f"       {key}: expected {want!r}, got {got!r}")
        failed += bool(wrong)
    print(f"{len(cases) - failed}/{len(cases)} passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
