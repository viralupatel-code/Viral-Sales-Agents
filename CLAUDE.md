# Viral-Sales-Agents

Context for building Anakin's signal-based outbound agent: find companies that look like 192 known buyers of browser-automation and website-to-API tools, score them on 139 signals, and draft first messages for a person to review.

This file is the only thing loaded up front. Everything else is loaded when needed.

## Map

| Path | What it is | Edit? |
|---|---|---|
| `context/INDEX.md` | Start here. One line per knowledge file and data view: what it answers, when to load it, its size. | Generated |
| `context/*.md` | Agent-facing knowledge, one topic per file (offer, segments, scoring, plays, message rules, ...) | Yes |
| `data/` | Small views of the signal catalogue and seed list | Generated |
| `rules/playbook-rules.json` | Scoring weights, tiers, suppression, plays. Read by the scoring tool. | Yes |
| `scripts/score.py`, `scripts/lookup.py` | The agent's two custom tools | Yes |
| `scripts/catalog_folder.py` | Indexes a folder of working files by topic (paths and dates only). Used to build the private overlay. | Yes |
| `agent/` | System prompt v0, tool set, canonical examples, sub-agent brief, long-run guide | Yes |
| `memory/NOTES.md` | The agent's notes across runs | Appended by the agent |
| `evals/scoring-cases.json` | Test cases for the scoring tool | Yes |
| `research/web-automation-buyers/` | The original research: playbook, `signals.csv`, `companies.csv`. Source of truth. | Yes, then rebuild |

## Private overlay

This repository is **public**. Internal sales material (product positioning, qualification rules, team lanes, an index of Viral's working files) lives outside it, on Viral's Mac at `~/Claude/anakin-sales-context/`. When that folder is reachable, load its `INDEX.md` after `context/INDEX.md`; where the two disagree, the overlay is newer. Never copy overlay content into this repository.

## Rules

- Do not read `research/.../signal-playbook.md` or a master CSV whole (8,000-11,000 tokens each). Use `context/` files and `scripts/lookup.py`.
- Scores come from `scripts/score.py` only.
- Items marked [ASSUMED] and everything in `context/open-questions.md` are undecided. Say so when work depends on one.
- Nothing here sends a message, writes to the CRM or spends Apollo credits on a batch without a person's approval.
- Vendor-customer claims in the seed list come from vendors, not customers. Re-check the source before a message relies on one.

## Commands

```bash
python3 scripts/lookup.py signals H1 T3                 # a few catalogue rows
python3 scripts/lookup.py companies --vendor browserbase --confidence High
echo '{"signals":[{"id":"F7"},{"id":"H1","age_days":10}]}' | python3 scripts/score.py --pretty
python3 scripts/build_context.py                        # after editing research/, rules/ or context/
python3 scripts/build_context.py --check && python3 scripts/run_evals.py   # before committing
```
