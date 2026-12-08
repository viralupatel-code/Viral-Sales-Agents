---
answers: Which source and tool detects which signals, and the weekly refresh order.
load_when: Planning research on an account or a detection run.
source: research/web-automation-buyers/signal-playbook.md section 6
---
# Where each signal is detected

| Source | Signals | Tool |
|---|---|---|
| Apollo company and people search | F2-F4, F11, F12, H2, H3, H5-H7, H10, H11, H14, H17, C1, C6, C7, L1-L3, L8, T1, T5-T7, T9, E1, E2 | `apollo_mixed_companies_search`, `apollo_mixed_people_api_search`. Job-title filters match titles only, not descriptions. Each company search costs 1 credit: confirm the total before a batch. |
| Careers pages and ATS (Greenhouse, Lever, Ashby) | H1, H4, H8, H9, H15, H16 | Anakin `scrape` with `generateJson` on the company's careers page; keyword match in descriptions |
| Page and blog watchers | M1-M3, X7, X10, P3, P5, P8, P10, V-series | Anakin `monitor_create` / `monitor_changes` on competitor blogs, status and pricing pages, target changelogs and customer-logo pages |
| GitHub | G1-G5, G8, T1, T9-T11, X2 | GitHub code and issue search on package manifests, Dockerfiles and issues, joined to company by organisation |
| HubSpot | E3-E8, E11, L9, N1-N3, N9, N10 | `search_intent_signals` (aggregate by company), contact job-change data, deal stages for suppression |
| Public communities and review sites | X1, X3, X4, X5, X8, G6, C3 | Anakin `search`; G2, Reddit, Hacker News, Product Hunt |
| Filings and news | C11, M6, C5, C6, M3, M8 | SEC EDGAR full-text search, news search |
| Anakin product analytics | E3, E4, E5, E10 | Event feed to HubSpot properties |

The exact query for one signal is in its "How to run it" column: `scripts/lookup.py signals <ID> --fields "ID,Where to detect,How to run it"`.

## Weekly refresh [ASSUMED cadence]

1. Run page monitors and pull changes.
2. Run Apollo searches for H2, C1, L1, L2 (credit-gated).
3. Run GitHub searches for G1-G3, T10.
4. Pull HubSpot intent and product events.
5. Re-score every Fit company; write Score, Tier and Top Signals to HubSpot.
6. Post Hot accounts to a Slack channel; create AE tasks.

## Limits

- Do not scrape logged-in LinkedIn pages. Job changes (L1, L2, L9) come from Apollo and approved alerts.
- Follow each site's terms and robots rules when scraping job boards and communities.
