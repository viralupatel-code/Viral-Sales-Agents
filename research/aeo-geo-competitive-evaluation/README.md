# AEO/GEO competitive evaluation

Prepared 1 Dec 2026 from Granola meetings, Slack, Drive and public web sources. This folder answers four questions for Anakin's AEO/GEO data business:

1. Which providers do our target customers use today?
2. What value do those competitors offer, and where do we win?
3. Which GTM levers follow?
4. What does 25% of US hits and 20% of Europe hits take, and does LLM gating help us?

## Start here

| File | What it is |
|---|---|
| [`findings-and-gtm-levers.md`](findings-and-gtm-levers.md) | First-pass results: share maths, provider map, price and criteria comparison, gating verdict, 11 ranked levers, decisions needed |
| [`evaluation-framework.md`](evaluation-framework.md) | The method: Share Ledger, provider-detection ladder and 14-day sprint, competitor scorecard and benchmark protocol, lever scoring, gating indicators, data pulls |
| [`competitors.csv`](competitors.csv) | 10 competitors and substitutes with price, strengths, weaknesses, relationship to Anakin, threat, counter and evidence |
| [`target-accounts.csv`](target-accounts.csv) | 40 target accounts with region, volume signal, known provider, evidence level (A-E), pain and next play. Importable into HubSpot |
| [`share_model.py`](share_model.py) | The share-of-volume model. Change the inputs at the top and run `python3 share_model.py` |

## The answer in six lines

- **Reachable, but through anchors.** The goal is about 2.0M hits a day today (base case, about 10M addressable), rising to about 6M by Dec 2027 as the market grows about 3x a year. That is about 3 Peec- or Bluefish-class accounts, or about 940 SMB accounts.
- **The baseline is unsettled.** 2-3M hits a day was quoted; billing implies 0.9-1.6M. Share today is 10% or 24% depending on which is right.
- **$150K MRR by March is about 28% of the March base market** at a $1.30 blended price, so the plan and the goal agree.
- **Everyone runs several vendors.** Enter as the second provider, then become primary. Only 6 of 40 accounts have a named provider today.
- **We win on gated engines, ads data, completeness and capacity, not on price,** which is converging at $1-1.5 per 1K.
- **Gating helps but is not a free moat.** Google AI Mode already loses money for us, and the Perplexity wall hits us too.

## Caveats

- Every provider claim has an evidence level. 29 of 40 accounts are level E (unknown). Do not quote a competitor relationship to a customer without level A or B evidence.
- Every volume, region split, outsourced fraction and growth rate in the model is **[ASSUMED]** and flagged in `share_model.py`. Pull the data in framework section 6 before quoting a share.
- Transcripts name "Peak" and "RideSonic"; I matched them to Peec and Writesonic. Confirm.
- Web pricing comes from vendor pages and comparison sites, and web search here is US-only. Competitor scores stay Hypothesis until the benchmark runs.
- Competitor test purchases should be made on a company card, and named benchmark results kept to demos for Bright Data and Decodo, which also supply Anakin.

## Related

[`../web-automation-buyers/`](../web-automation-buyers/) holds the earlier buyer research and the 139-signal outbound catalogue. Signals V13, T2, T3, H15, X3, E9, M1 and M3 apply directly to provider detection here.
