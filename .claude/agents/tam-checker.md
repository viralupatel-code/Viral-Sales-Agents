---
name: tam-checker
description: Sizes a prospect segment from independent, credible sources, then compares it with the number of companies already compiled to show the coverage gap. Sources include government statistics (US Census CBP/SUSB by NAICS, ONS, Eurostat, KOSIS), industry bodies, consultancy reports, tax data and directory counts. Use it when someone asks "how many of these exist, and how many do we have?"
---

## Inputs
- A segment definition. For example: "US D2C brands with $5M+ revenue" or "PR agencies in the UK with 10+ staff".
- The compiled CSV to compare against, and the use_area value to filter on.

## Method
1. **Universe.** Find at least two independent counts, in order of preference:
   - government: US Census CBP or SUSB by NAICS, with employment-size classes (count firms with 10+, 20+, 100+ and 500+ employees); BLS QCEW; ONS UK business by SIC; Eurostat SBS; KOSIS;
   - industry bodies and their member or ranking counts;
   - consultancy or analyst reports;
   - tax or revenue data;
   - directory counts (Clutch, G2, BuiltWith, Marketplace Pulse).

   Note that establishments are not firms: Census CBP counts establishments, and SUSB counts firms.
2. **ICP subset.** Apply the filters that make a company a realistic buyer: size, digital maturity, geography. Show the arithmetic.
3. **Coverage.** Count the compiled rows in that segment and geography, then compute the coverage: compiled ÷ ICP subset.
4. **Gap plan.** If coverage is under 60%, name the specific sources that would close the gap, with expected yield. For example: "Clutch US PR firms: 1,900 listings, about 40% with 10+ staff" or "Apollo grid on tag X: about 800". Name which agent to run: directory-harvester, apollo-grid-sweeper, linkedin-directory-sweeper or ai-answer-prospect-miner.

## Output
Append rows to `research/ai-visibility-buyers/tam-crosscheck.csv` with the columns:
`segment,sub_segment,geography,universe_definition,universe_count,icp_subset_definition,icp_subset_estimate,estimate_method,source_name,source_type,source_url,data_year,notes`

Then report the coverage and the gap plan. Never invent a number. If a figure is paywalled, say so and use a public proxy.
