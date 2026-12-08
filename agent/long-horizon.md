# Long runs: compaction, notes, sub-agents

One account fits in one context window and needs none of this. The weekly refresh (re-scoring about 1,000 Fit companies) does not. Use the lightest technique that keeps the run coherent.

| Technique | Use it for | How, in this repository |
|---|---|---|
| **Sub-agents** | Research across many companies. This is the main one: each company is independent. | One research sub-agent per company, brief in `agent/subagents/account-researcher.md`. It may read tens of thousands of tokens of pages; it returns an evidence summary of at most about 1,500 tokens. The lead agent scores and writes from summaries only. |
| **Notes** | Anything that must survive a context reset or the end of a session. | `memory/NOTES.md`. The agent reads it at the start and appends after each decision, dead end or blocked account. |
| **Tool-result clearing** | Scraped pages and search results that have already been turned into evidence rows. | Clear old tool results once the evidence table holds the fact and its source URL. This is the cheapest step; try it before compaction. |
| **Compaction** | A long single conversation that is nearing the window, such as working a list interactively with a person. | Summarise and continue. Tune the summary for recall first, then trim. |

## What a compaction summary must keep

- Every account brief already finished (header line, decision, and the open items).
- Evidence rows not yet scored: signal ID, fact, source URL, date seen.
- Suppression findings.
- Decisions a person made during the run, with the date.
- Apollo credits used so far, and what is still awaiting approval.

## What it can drop

- Raw page text, search result lists and Apollo records once the evidence row exists.
- Files loaded from `context/`. They can be loaded again.
- Steps that led nowhere, after a one-line entry in the notes.

## On the Claude Developer Platform

Tool-result clearing (context editing), compaction and the memory tool are platform features, some in beta. Check the current documentation for parameters and model support before building on them; none is configured in this repository.
