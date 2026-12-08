# Buyer complaints and pain points: competitive, pricing and digital-shelf intelligence

Researched 8 Dec 2026 from public internet sources only. The orchestrator in [`.claude/workflows/pain-point-research.js`](../../.claude/workflows/pain-point-research.js) ran six source sweeps, clustered the complaints into themes, red-teamed the top ten themes, and wrote the report.

**Start with [`REPORT.md`](REPORT.md).**

## Headline

The best-evidenced pain is **wrong data**: bad product matches, and prices that differ from the live site. Next is **cost that rises with every retailer or category added**, with opaque pricing. Budget holders describe the problem as **data they cannot act on or tie to revenue**, but only surveys show this; no budget holder said it in public about a named vendor. Enterprise budget holders, procurement teams and platforms (ride-hailing, food delivery, quick commerce) are almost silent in public sources, so their pains need buyer interviews.

| Role | Top pains (strongest evidence first) |
|---|---|
| Users and analysts | Complex tools that take many steps to get a basic report; keeping in-house scrapers working; matching and validating products |
| Influencers | Too much data and too few recommendations; stitching several tools together; cost high enough to switch vendor |
| Budget holders | Cannot act on the data or prove ROI; data that is hard to get at or inaccurate (55% of 200 CFOs, Deloitte); low trust that forces manual review |
| Procurement | Contract clauses guarding against overwritten match corrections, prices that differ from what shoppers pay, degrading refresh rates, and uncapped renewals (from RFP templates, not complaints) |

Few buyers complain about a lack of self-serve (1 row), slow onboarding at price-intelligence vendors (0 rows), or legal risk (0 buyer rows).

## Files

| File | What it holds |
|---|---|
| [`REPORT.md`](REPORT.md) | The report: bottom line, role × pain matrix, top pains per role, segments and delivery models, workarounds, what buyers do not complain about, red-team changes, implications, interview questions, sources |
| [`pain-points.csv`](pain-points.csv) | All 293 evidence rows: theme, role, segment, vendor, delivery model, category, pain, severity, workaround, quote, URL, source type, date, independence |
| [`themes.json`](themes.json) | The 18 themes with row ids and counts by role, segment and delivery model |
| [`redteam.md`](redteam.md) | The red team's verdicts on the top 10 themes and the 15 rows it rejected |
| [`sweeps/`](sweeps/) | One report per source sweep: digital-shelf reviews, price-intelligence reviews, communities, hiring and in-house builds, platforms and quick commerce, surveys and tenders |

## How far to trust it

- G2, Capterra, Gartner Peer Insights, TrustRadius, Reddit and LinkedIn refused automated access, and the agents did not work around that. Enterprise-vendor evidence is therefore mostly search snippets with no reviewer title or date.
- Trustpilot and the Shopify app store were open, so small merchants and scraping-API customers are over-represented.
- 74% of rows have no identifiable role, 35% are vendor-sourced, and only 24 rows are severity 3 (a switch, churn or in-house build).
- The web-search budget and the fallback search tool's credits ran out during the sweeps, so some sweeps relied on fewer searches than planned.
- The red team rated four themes as holding (price, complexity, wrong or missing data, estimates that don't reconcile), four as overstated, and two as mostly vendor-sourced. It did not review themes 11–18.
