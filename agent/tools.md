# Tools

The agent should see the nine tools below and nothing else. The Anakin, Apollo, HubSpot, Instantly, Gmail and Slack connectors expose several hundred tools between them, and most overlap or let the agent send things. Give the agent an allowlist.

## The set

| # | Tool | Use it when | Returns | Notes |
|---|---|---|---|---|
| 1 | `score_account` (`scripts/score.py`) | You have a list of signal IDs with ages for one company | Score, tier, decision, plays, warnings as one JSON object | Built and tested here. The only source of scores. |
| 2 | `lookup` (`scripts/lookup.py`) | You need a few signals or seed companies | Matching rows, only the columns asked for, 20-row default | Built and tested here. |
| 3 | File read | Loading a file named in `context/INDEX.md` | The file | Read-only on `context/`, `data/`, `agent/examples/` |
| 4 | Notes (`memory/NOTES.md`) | Start of a run (read) and after each decision or dead end (append) | The notes file | The only file the agent writes |
| 5 | Anakin `scrape` | You know the URL: careers page, docs, changelog, pricing, logo wall | Page content or JSON extracted to a schema you give | Ask for the fields you need (`generateJson`), not the whole page |
| 6 | Anakin `search` | You do not know the URL: community posts, reviews, news | Search results | Public sources only |
| 7 | Apollo `apollo_mixed_companies_search` | Firmographics for Fit (F2-F4, F11, F12), funding, headcount | Company records | 1 credit per search. One company is fine; a batch needs a person's approval. |
| 8 | Apollo `apollo_mixed_people_api_search` | Finding the buyer persona, or a leadership change (L1-L3) | People records | Title filters match titles only, not job descriptions |
| 9 | HubSpot `search_crm_objects` | Suppression check (N1, N2, N3, N10) and known contacts (L9) | CRM records | Read-only |

## Which tool for which question

| Question | Tool |
|---|---|
| What is signal H9, and what hook goes with it? | `lookup signals H9` |
| Is this company in the seed list, and on which vendor? | `lookup companies --name ...` |
| Is the company hiring for browser automation? | `scrape` the careers or ATS page |
| Has anyone there complained about scrapers breaking? | `search` |
| Founded when, how many engineers, raised recently? | Apollo company search |
| Who is the CTO, and since when? | Apollo people search |
| Are they a customer, or in an open deal? | HubSpot search |
| What tier are they? | `score_account` |

If two tools could answer a question, this table decides. If the table is silent, add a row before adding a tool.

## Left out on purpose

| Tool or group | Why |
|---|---|
| Anything that sends or writes: Gmail, Slack, Instantly campaigns, Apollo sequences, HubSpot writes | A person reviews every draft and makes every CRM change. |
| Anakin `monitor_*`, HubSpot `search_intent_signals`, product-analytics feeds | They belong to the weekly detection job, which produces the list of accounts. This agent works one account at a time. |
| Anakin `agentic_search`, `browser_task`, `crawl` | They overlap with `scrape` and `search`. The catalogue suggests `agentic_search` for F1 and F5; add it only if testing shows `search` plus `scrape` cannot do those. |
| GitHub search | Needed for the G-series, T10 and X2, which the rollout schedules for days 30-60. Add it then. |

## Before wiring these up

- Tools 5-9 are named from the playbook and from the connectors in Viral's workspace. Their parameters were not read or tested for this file. Check each tool's schema, and write the agent-facing description from what it actually returns.
- `score_account` and `lookup` are command-line scripts. Wrap them as tools with typed inputs, or let the agent call them through a shell.
- Make results small at the source. `scrape` with a schema, Apollo with field limits, HubSpot with only the properties needed for suppression.
