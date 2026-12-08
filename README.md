# Viral-Sales-Agents

Research and context for Anakin's signal-based outbound agent, arranged the way Anthropic's [Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) recommends: a small amount of context up front, everything else in small, well-labelled files and tools that the agent pulls in when it needs them.

## What is here, by the article's parts

| The article says | Where it is here |
|---|---|
| **System prompt** at the right altitude, in labelled sections, starting minimal | `agent/system-prompt.md`: about 680 tokens, four sections, with a change log for what testing adds |
| **Tools**: a minimal set with no overlap, returning few tokens | `agent/tools.md`: nine tools and a question-to-tool table. Two are built: `scripts/score.py` (does the half-life arithmetic so the model does not) and `scripts/lookup.py` (returns only the rows and columns asked for) |
| **Examples**: a few canonical ones, not a list of edge cases | `agent/examples/`: three account briefs, one per decision (outreach, no outreach, blocked) |
| **Just-in-time retrieval** with light identifiers, and metadata that tells the agent what a file is for | `context/INDEX.md` lists every file with what it answers, when to load it and its size. Each `context/*.md` carries the same in its front matter. `data/` splits the two master CSVs into small views named for their contents |
| **Hybrid strategy**: a little loaded up front, the rest explored | `CLAUDE.md` (about 600 tokens) is loaded up front; it points at the index |
| **Structured notes** that survive a context reset | `memory/NOTES.md` |
| **Sub-agents** that explore widely and return a short summary | `agent/subagents/account-researcher.md`, with a fixed return format of about 1,500 tokens |
| **Compaction** | `agent/long-horizon.md`: what a summary must keep and what it can drop |

## Sizes

Token counts are estimates (characters / 4).

| | Before | Now |
|---|---|---|
| To know the scoring rules | Read the playbook: about 8,200 tokens | `context/scoring.md`: about 680, or call the scoring tool |
| To get one signal's hook and persona | Read `signals.csv`: about 10,700 | `scripts/lookup.py signals H1`: under 150 |
| To check one seed company | Read `companies.csv`: about 7,900 | `scripts/lookup.py companies --name ...`: under 150 |
| Loaded before any work starts | Nothing defined | `CLAUDE.md` plus `context/INDEX.md`: about 1,700 |

## How the pieces stay in step

`research/web-automation-buyers/` is the source of truth. `scripts/build_context.py` regenerates `data/` and `context/INDEX.md` from it and checks that the playbook's appendix, its Trigger list and its play table agree with `signals.csv` and `rules/playbook-rules.json`. `scripts/run_evals.py` runs the scoring tool against the playbook's worked examples.

```bash
python3 scripts/build_context.py
```

```bash
python3 scripts/build_context.py --check && python3 scripts/run_evals.py
```

## What is not done

- **Material from Viral's Mac is deliberately not in here**, because this repository is public. It is in a private overlay on the Mac (`~/Claude/anakin-sales-context/`), built with `scripts/catalog_folder.py`: an index of about 2,700 working files by topic, plus short context files on the offer, qualification, team lanes and voice. HubSpot, Granola and email were not used.
- **The system prompt and examples have not been run against a model.** The article's method is to test a minimal prompt and add to it from observed failures; that loop has not started.
- **Tools 5-9 in `agent/tools.md` are specified, not wired.** Their parameters were not read or tested.
- **The draft message in example 1 is placeholder wording.** Replace it with a real message that got a reply.
- **Eight gaps in the playbook's rules** were found while writing the scoring tool. They are listed in `context/open-questions.md` with what the tool does in the meantime.
