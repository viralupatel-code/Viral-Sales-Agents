# Is a productized competitive-intelligence product worth building?

Researched 8 Dec 2026 by the orchestrator in [`.claude/workflows/market-validation.js`](../../.claude/workflows/market-validation.js). It ran seven research workstreams in parallel, then a red team that re-checked the 14 claims the decision rests on, then a decision memo.

## The question

Digital natives buy competitive intelligence in three ways:
- **Full service:** a vendor collects, matches and delivers custom data (DataWeave).
- **Hybrid:** data products plus panels and analysts (NielsenIQ, Circana).
- **Packaged product:** a platform the buyer logs in to (CommerceIQ, Stackline, Profitero).

These buyers are ride-hailing, e-commerce, food delivery and quick commerce companies, brands, CPG companies and retailers. The hypothesis tested was that none of the three models fits these buyers well, so a mostly self-serve, AI-native product would win. The sponsor did not state a product idea, so this hypothesis was assumed.

## What is in this folder

| File | Workstream | Main finding |
|---|---|---|
| [`workstreams/01-market-size.md`](workstreams/01-market-size.md) | Market size and growth | About $0.4B a year (range $0.3-0.7B), growing 10-15%. Research-firm figures of $0.75-3.8B use wider definitions. India quick commerce is the only clearly new budget line. |
| [`workstreams/02-vendors-by-delivery-model.md`](workstreams/02-vendors-by-delivery-model.md) | Vendors by delivery model | The three buckets are blurring. Profitero, Intelligence Node and Flywheel now belong to ad holding companies; Wiser went through Chapter 11 in 2026; almost every vendor markets AI agents. |
| [`workstreams/03-buyer-pain.md`](workstreams/03-buyer-pain.md) | Buyer pain | The top complaint in every model is data quality: wrong matches, wrong numbers, late data. No public evidence of demand for self-serve was found. |
| [`workstreams/04-segment-platforms.md`](workstreams/04-segment-platforms.md) | Platforms | About 40-50 buying groups, shrinking through mergers. The largest build their own data stacks; others buy feeds or managed service. Quick commerce is the most attractive sub-segment. |
| [`workstreams/05-segment-brands-retailers.md`](workstreams/05-segment-brands-retailers.md) | Brands, CPG and retailers | Enterprise CPG budgets are already committed to incumbent suites. The opening is mid-size brands selling across many channels, quick commerce first. |
| [`workstreams/06-disruption-and-timing.md`](workstreams/06-disruption-and-timing.md) | Disruption and timing | The timing suits verified data that software and AI agents can call. It does not suit a self-serve dashboard sold on price. Bright Data sells managed price tracking from $2,000 a month. |

**Not in this repository:** the decision memo, the red-team report and workstream 07, which analyses the sponsor's own CRM, calls and Slack. They use internal data and this repository is public, so they are shared privately. The folder's `.gitignore` keeps them out of commits.

## How to re-run it

Run the workflow with `args`. The memo comes back in `verdict.memo_markdown`, and the caller saves it as `REPORT.md`.

```json
{
  "today": "YYYY-MM-DD",
  "outDir": "/absolute/path/for/the/reports",
  "brief": "optional: the status quo to research",
  "hypothesis": "optional: the product idea to test"
}
```

With no `brief` or `hypothesis`, it researches the competitive-intelligence question above. Each run takes about 30 minutes and spawns 9 agents.

## Caveats

- Vendor revenues are third-party estimates. Two workstreams' CommerceIQ estimates differ tenfold.
- Market size and buyer counts are this study's own estimates; the arithmetic is in workstream 01.
- G2 and Gartner pages blocked automated access, so review evidence comes from search extracts and G2's AI-generated tags.
