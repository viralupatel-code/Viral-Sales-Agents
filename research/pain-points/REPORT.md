# Buyer complaints and pain points in competitive, pricing and digital-shelf intelligence

Public internet evidence only, collected up to 2026-12-08.

## 1. Bottom line

We collected 293 evidence rows and assigned 289 of them to 18 themes.
- 123 rows (43%) are first-hand buyer statements, 100 (35%) come from vendors and 66 (23%) from third parties.
- 213 of the 289 rows (74%) do not show the complainer's role.
- Only 24 rows (8%) are severity 3, meaning the buyer switched, churned, built in-house or lost money.
- G2, Capterra, Gartner Peer Insights, TrustRadius and Reddit refused automated access. Evidence on enterprise vendors therefore comes mostly from search snippets, and small Shopify merchants and scraping-API customers are over-represented.

Read every finding below with that tilt in mind.

**1. Wrong data: bad product matches, and reported prices that do not match the live site.** Themes 6, 7 and 9 hold 54 rows and 6 of the 24 severity-3 rows. Examples:
- A Shopify merchant dropped Pricefy because its Google-based matching was wrong, then matched about 2,000 SKUs by hand against 5 or more competitors [1].
- GTIN matching repriced one item from $2 to $43,000 [2].
- Another merchant left Pricefy for Prisync after 18 months of wrong prices and deactivated competitor URLs [3].
- At enterprise level, one Profitero reviewer could not resolve data-quality issues in two years of trying [4].
- G2 auto-summaries (seen only as snippets) rank data inaccuracy as a top con for Stackline (12 to 19 reviews) and CommerceIQ (7 of 28) [5][6].
- Amazon staffs a Competitor Monitoring Team with analysts for data validation and scientists for product-similarity models [7][8]. That is what correct matching costs when a buyer builds it.

Who feels it: retailer pricing users and brand e-commerce analysts. Confidence: high that the problem exists. Medium on how large it is for enterprise buyers.

**2. Cost rises with coverage, and pricing is opaque.** Theme 2 is the largest theme (28 rows), and it held up under red-team review.
- A Stackline reviewer could afford only two competitive categories in Atlas [9].
- A Profitero reviewer calls it "very expensive compared with other suppliers" [10], and adding retailers and UPCs is costly [11].
- NIQ Data Impact: "Cost - way too high for the products that they offer" [12].

Theme 8 (surprise bills and overnight price rises, 10 rows) is real but sits mostly in scraping APIs and ad tools [13][14]. Inside price intelligence it rests on one Prisync complaint about billing by variant rather than by product [15]. Only 2 of the 28 theme 2 rows carry a budget-holder title, and one is from 2022. Confidence: medium.

**3. Data that cannot be acted on or tied to revenue.** Theme 18 has 21 rows and the most budget-holder tags (5), but only 1 first-hand row.
- CGT 2026: only 23% of CPG manufacturers are satisfied with how actionable their digital-shelf data is, and 26% with how much they get [16].
- 28% of CPGs and 24% of retailers cannot deliver or prove ROI from analytics [16].
- Deloitte: 55% of 200 North American CFOs cite "lack of accessible or accurate data" as a top barrier to adjusting prices [17].

This is the language budget holders use, but none of them said it in public about a named vendor. Confidence: low to medium. It needs interviews.

**4. Low trust in the data, so people check by hand.** Theme 16 has 12 rows.
- Manufacturers' average confidence in digital-shelf metric accuracy is 60% (83 manufacturers; seen in a LinkedIn snippet) [18].
- 41% of respondents are not confident in the data they receive [19].
- 51% of leadership teams manually review almost all automated outputs (NIQ, so vendor-sourced) [20].

This is pain 1 seen from management. The cost lands as analyst hours spent checking.

**5. Quick commerce: platforms withhold granular data, and pincode and dark-store visibility is missing.** Themes 15 and 17 hold 26 rows with 5 budget-holder tags, but only 4 rows are first-hand, and 10 of the 15 theme 17 rows are vendor pitches.
- One D2C brand tracked stock by city and pin code with manual checks. It now uses commerce analytics tools and still reaches only 85-90% on-shelf availability against a 90% target [21].
- A brand executive: "The data exposure to the end customers is limited" [22].

Confidence: the problem is real, but whether brands will pay a third party to fix it is untested.

**What is not on this list.** Support failures (theme 1, 18 rows) and bugs (theme 5, 11 rows) come up often. They are concentrated in small-business tools, proxy providers and ad automation, and the red team rated both overstated.

## 2. Role x pain matrix

Counts are as clustered. Role tags are sparse: only 76 of 289 rows (26%) carry a role.

| # | Theme | User/analyst | Influencer | Budget holder | Procurement | Unknown | Total | First-hand share | Sev3 | Red-team verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Unresponsive support, abrupt cut-offs | 1 | 1 | 0 | 0 | 16 | 18 | 83% | 3 | overstated |
| 2 | Too expensive; coverage gated behind add-ons | 0 | 1 | 2 | 1 | 24 | 28 | 54% | 3 | holds |
| 3 | Complex tools, heavy setup | 4 | 0 | 0 | 0 | 14 | 18 | 61% | 0 | holds |
| 4 | Fixed data models and reports | 3 | 0 | 1 | 0 | 13 | 17 | 59% | 2 | overstated |
| 5 | Bugs, downtime, misfiring automation | 0 | 0 | 0 | 0 | 11 | 11 | 91% | 0 | overstated |
| 6 | Wrong product matches | 2 | 0 | 0 | 2 | 23 | 27 | 33% | 4 | mostly vendor-sourced |
| 7 | Data wrong vs live site, or silently missing | 2 | 0 | 1 | 2 | 12 | 17 | 53% | 2 | holds |
| 8 | Surprise bills, price hikes, contract traps | 0 | 0 | 1 | 1 | 8 | 10 | 80% | 1 | overstated |
| 9 | Modelled estimates do not reconcile | 1 | 1 | 0 | 0 | 8 | 10 | 70% | 0 | holds |
| 10 | In-house scraping maintenance burden | 4 | 1 | 2 | 0 | 12 | 19 | 32% | 2 | mostly vendor-sourced |
| 11 | Data locked in dashboards, siloed | 1 | 2 | 1 | 2 | 10 | 16 | 31% | 0 | not reviewed |
| 12 | Retailer, market and history coverage gaps | 1 | 2 | 0 | 0 | 9 | 12 | 33% | 1 | not reviewed |
| 13 | Data too late | 0 | 2 | 0 | 1 | 10 | 13 | 31% | 1 | not reviewed |
| 14 | Anti-bot blocking, app-only platforms | 4 | 0 | 0 | 0 | 10 | 14 | 21% | 3 | not reviewed |
| 15 | Quick-commerce/delivery platforms withhold data | 0 | 1 | 2 | 0 | 8 | 11 | 18% | 1 | not reviewed |
| 16 | Low trust forces manual checking | 3 | 0 | 2 | 1 | 6 | 12 | 17% | 1 | not reviewed |
| 17 | No pincode/dark-store visibility | 2 | 2 | 3 | 0 | 8 | 15 | 13% | 0 | not reviewed |
| 18 | Too much data, no action or ROI | 1 | 4 | 5 | 0 | 11 | 21 | 5% | 0 | not reviewed |
| | **Total** | **29** | **17** | **20** | **10** | **213** | **289** | **43%** | **24** | |

The red team failed 15 rows:
- Theme 4 loses 3 (S6-02, S4-16, S4-18).
- Theme 6 loses 4 (S3-04, S3-05, S4-04, S4-09).
- Theme 7 loses 1 (S6-46).
- Theme 10 loses 3 (S4-01, S4-17, S6-47), which leaves three independent Hacker News commenters.
- Theme 2 loses S4-10 and S2-39, and the rfp.wiki rows S1-11 and S1-23 are also failed wherever they were assigned.

## 3. Top pains per role

### Users and analysts (29 tagged rows)

1. **Complex tools that take many steps to get a basic answer** (theme 3; 4 tags; 0 severity 3).
   - Trigger: building a report or an executive summary. Cost: analyst time. Workaround: the vendor's account team.
   - "Even relatively simple tasks such as building a basic report, requires multiple steps that aren't obvious to a new user." (NIQ, 2026-10) [25]
   - Profitero+ is complex to navigate when producing executive-ready insight [26].
   - Counter-evidence: Prisync scores 4.9 from 244 reviews, and reviewers call it intuitive [27].
2. **Keeping in-house scrapers alive** (theme 10; 4 tags).
   - Trigger: competitors change their pages.
   - "we regularly scrape our competitors for their prices and offers, but it's insane to maintain all of that" (2025-05) [28]
   - "The hard part is maintaining all of the scrapers" (2024-08) [29]
   - Workaround: LLM-driven extraction, or moving to a managed vendor.
3. **Matching and validation work** (themes 6 and 16).
   - Matching the same product across 100+ retailer sites was "one of my biggest hurdles" [29].
   - Amazon's competitor-monitoring analyst role centres on "Debugging report issues and unblocking workflows." [7]
4. **Collection blocked by anti-bot defences** (theme 14; 4 tags). The evidence is vendor surveys: 68% of respondents name blocking (CAPTCHAs, IP blocks) as their top scraping challenge [30].
5. **Rigid filters and short history.** Segments are hard to build in Jungle Scout Cobalt, and only 24 months of history is available where the reviewer wants 36 [31].

Thin spot: apart from NIQ and Profitero, no analyst row names an enterprise price-intelligence platform.

### Influencers (17 tagged rows, 3 first-hand)

1. **Too much data and too little action** (4 tags). Big CPG brands get dashboards instead of recommendations [32]. One practitioner cuts hundreds of metrics down to five business questions [33].
2. **Stitching tools together.** A brand runs competitive intelligence across Profitero, Stackline and "various other reporting tools" (inferred from a job posting) [34].
3. **Cost leading to a switch.** "The main reason we left the product was that it was very expensive." (Bright Data, 2024-07, severity 3) [35]
4. **Coverage gaps.** NIQ Data Impact: "will lack retailer metrics" [12].
5. **Quick-commerce freshness and dark-store visibility.** Vendor-sourced only, for example "cannot rely on weekly reports" [36].

### Budget holders (20 tagged rows)

1. **Cannot act on the data or prove ROI** (5 tags). See the CGT figures in section 1 [16]. Bain: "most consumer products CEOs we spoke with aren't satisfied with their RGM results" [37].
2. **Data that is hard to get at or inaccurate.** The Deloitte 55% CFO figure [17] is the strongest budget-holder signal in the set.
3. **Low trust that forces manual review:** 51% of leadership teams [20].
4. **No local stock visibility in quick commerce** (5 tags across themes 15 and 17). "A brand can have stocks full in the warehouse and still miss the sale" [38]. See also the D2C brand's 85-90% availability [21].
5. **Cost growing past budget.** "Scope can grow faster than budget." (Salsify, from an independent adviser) [39]

Stated plainly: we found no public first-hand complaint from a VP or Head of e-commerce, pricing or RGM about a named vendor's price, renewal or ROI. The two budget-holder review rows are a 2022 CEO review and a nonprofit chief economist using the free version of a dataset (S2-12).

### Procurement (10 tagged rows)

All of this comes from RFP templates written by vendors, plus one UK public tender. It shows what buyers write into contracts, not complaints they made.
1. Match corrections overwritten by the vendor's next run: "Do corrections persist, or can they be overwritten by your next matching run?" The template's answer is a 500-SKU match test before signing [40].
2. Reported price differs from what shoppers pay. Answer: a 100-price spot check at pilot acceptance [40].
3. Refresh frequency degrading for more than 48 hours, and time to restore collection after a site change [40].
4. A written cap on annual price rises, and data export on exit [40]. Another checklist suggests a minimum match accuracy of about 90%, with credits if a false match is not corrected within 48 hours [41].
5. A public buyer of price data requires formal quality indicators [42].

Thin spot: we found no tender that buys commercial competitor-price or digital-shelf intelligence.

## 4. Pains by segment and delivery model

| Segment | Rows | Main pains | First-hand evidence |
|---|---|---|---|
| Brand/CPG | 96 | Price and add-ons (14), action and ROI (16), rigidity (8), integration (8), modelled estimates (7) | Enterprise reviews (snippets); Jungle Scout and Stackline estimates that do not match the seller's own Amazon or retailer-reported sales [43][44]; Numerator panel too thin when filtered to one retailer [45] |
| Retailer | 50 | Wrong matches (13), support (5), integration (5) | Mostly Shopify merchants (Pricefy, Prisync) [1][2][3]; grocery prices differ by zip code [46] |
| E-commerce/marketplace | 36 | Matching (7), bugs (4), support (4) | Ad tools [24], Jungle Scout; Amazon builds its own monitoring [7][8] |
| Quick commerce | 26 | Pincode/dark-store visibility (9), platform data withheld (8) | 2 brand quotes [22]; mostly trade press and vendor pitches |
| Food delivery | 6 | Collecting from apps, data masking | None about an intelligence vendor; restaurants' data-masking complaint to the Competition Commission of India [55] |
| Ride-hailing | 1 | None | Only row (an Uber job posting) failed the red team |
| Cross-segment/unknown | 74 | Scraping maintenance, blocking, surprise bills | Scraping-API customers [13][23] |

Platforms (ride-hailing, food delivery and quick-commerce operators) are effectively absent as buyers. The only platform voice is Amazon, and only through job postings.

| Delivery model | Rows | Main pains |
|---|---|---|
| Packaged software | 144 | Price and tiers, complexity, bugs, wrong matches for small merchants, surprise bills |
| In-house | 56 | Maintenance, matching, blocking (mostly vendor-asserted) |
| Unspecified | 53 | Surveys on action, ROI, trust and silos |
| Full service | 25 | Dataset gaps and the $250 minimum per dataset [57]; delays on complex projects at Grepsr and PromptCloud; Data Impact and DataWeave evidence is snippet-level |
| Hybrid | 11 | NIQ hard to use [25]; Numerator panel thin; modules priced separately (mostly 2022) |

## 5. Workarounds and what buyers already spend

| Workaround | Evidence | What it costs |
|---|---|---|
| Manual matching | ~2,000 SKUs against 5+ competitors [1]; manual checks [2] | Staff hours; the merchant called it not cost-effective |
| Switching vendor | Pricefy to Prisync [3]; left Bright Data on price [35] | Migration time |
| Buying only part of the coverage | Two Atlas categories [9] | Blind spots in uncovered categories |
| Hiring help to make a tool work | Freelancers hired after paying USD 49 for Pricefy [2] | Extra spend on top of the licence |
| In-house teams | Amazon competitor-monitoring analysts and scientists [7][8]; quick-commerce analysts using Excel and SQL [53] | Headcount |
| Agencies | 76% of commerce teams rely on agency support (CommerceIQ survey, vendor-sourced) [48] | Agency fees |
| Audits and spot checks | Weekly manual scraping audits after 11 days without data (vendor article) [49]; 100-price spot checks [40] | Analyst time |
| Raw feeds into the buyer's warehouse | Snowflake, Databricks, BigQuery (vendor-sourced) [47] | Data engineering |
| Scraping infrastructure | 62% report higher scraping infrastructure spend (vendor survey) [50]; an analyst spent ~6 hours a week on 7 sites for 60-70% coverage (vendor case study) [49] | Proxy and rendering bills |
| Paid platform analytics | Zepto Atom, with pricing undisclosed [51] | Subscription |
| Consulting studies | Mystery shopping plus scraping for a quick-commerce view [52] | Project fees |
| Contract clauses | Uplift caps, match SLAs, exit export [40][41][39] | Negotiation effort |

Published price points:
- Teikametrics went from about $149 to over $500 a month [14].
- Bright Data charges a $250 minimum per dataset and quoted $500 for a custom scraper [57].
- A Zyte bill came to about 40 times what the customer expected [13].

## 6. What buyers do not complain about, and how hard we looked

We checked all 293 rows for each of these.

| Possible pain | What we found |
|---|---|
| Lack of self-serve | 1 buyer row (Profitero, severity 1) |
| Slow onboarding for price or digital-shelf intelligence | 3 buyer rows (Salsify, Skai, Bright Data); none about Profitero, DataWeave, Intelligence Node, NIQ or Wiser |
| Lock-in or losing history on exit | 1 row, a vendor RFP template |
| Legal risk of scraping | 2 rows, both vendor surveys; 0 buyer rows |
| Ride-hailing fare and surge tracking | 1 row, failed; the platforms sweep found no operator posts |
| Food-delivery menu and price tracking | Vendor case studies only |
| Complaints about quick-commerce tools (GobbleCube, 42Signals) | 1 mild review asking for more interactive graphs, and 1 jab from a competitor |
| Intraday latency in quick commerce and grocery | 0 buyer rows |
| Account-manager turnover | 2 buyer rows |
| Data privacy | 1 survey row |
| AI matching errors | No complaint about a vendor's AI output |

## 7. What the red team changed

- **Four themes held up:** 2 (price), 3 (complexity), 7 (data wrong or missing) and 9 (estimates).
- **Four were rated overstated:** 1, 4, 5 and 8.
  - Theme 1 (support): three Bright Data reviews describe one country-exclusion event. Bright Data has 1,050 Trustpilot reviews, 85% of them 5-star [23]. Profitero's Capterra customer-service score is 4.8 [10]. Support pain is a small-business and proxy-market issue.
  - Theme 4 (rigid data models): leans on vendor copy, job postings and 2022 reviews.
  - Theme 5 (bugs): mostly Perpetua, which has 64 reviews averaging 2.7 [24]. It sits next to this market, not inside it.
  - Theme 8 (surprise bills): the best row is from 2022 [13], and the theme is thin inside price intelligence.
- **Two themes are mostly vendor-sourced:** 6 (matching) and 10 (in-house burden). A Google Groups thread showed signs of seeding, and one poster in the Shopify thread is a self-declared AI agent [1].
- **Counter-evidence added:**
  - Jungle Scout has 3,940 reviews, only 4% of them 1-star [43].
  - Stackline's most-cited G2 con is data inaccuracy, but its most-cited pro is data accuracy (14 reviews) [6].
  - Three of ten PeerSpot Bright Data reviewers call its pricing reasonable [35].
- **Pains the red team found missing from the themes:**
  - CFO data inaccessibility, which is the strongest budget-holder signal [17].
  - Retailers unable to integrate data from multiple sources (39%) [16].
  - Data delays at enterprise vendors (about 10 G2 reviews on Stackline) [5].
  - Know-your-customer checks blocking sign-up at Bright Data [23].
  - Charges continuing after cancellation at Teikametrics, Perpetua and Zyte [14][24][13].

## 8. Implications

**Pains a vendor could win on, by strength of evidence:**
1. **Matching you can audit.** Corrections must persist, match accuracy should be reported against an SLA, and buyers should be able to run a 500-SKU test before signing. This is backed by small-business churn [1][3], Amazon's in-house spend [7][8] and procurement clauses [40]. The pitch is "every match verified, corrections never overwritten."
2. **Proof that the data matches the live site, and alerts when collection fails.** Show coverage and freshness health per retailer and flag silent gaps. Supported by theme 7, the Stackline and CommerceIQ cons [5], the Deloitte figure [17] and the trust surveys [18][20].
3. **Transparent, modular pricing.** Publish a coverage matrix, price each retailer or category separately, and cap uplifts in writing. This addresses theme 2 and the procurement concerns.
4. **Raw data delivered into the buyer's warehouse.** This addresses the 39% integration gap [16] and dashboard lock-in [47].
5. **Pincode and dark-store availability for quick commerce.** The pain is real [21][38], but evidence that brands will pay for it is vendor-sourced. Test it before building.
6. **Lead the pitch with decisions and ROI.** This matches how budget holders talk [16][37], but it is backed only by surveys.

**Do not lead on:** support quality, platform stability or legal safety. Buyers of enterprise intelligence tools do not complain about these in public.

**Questions for buyer interviews:**
1. In the last quarter, how many hours went on checking or fixing product matches, and who did that work?
2. Have you made a pricing decision on wrong or stale competitor data? What did it cost?
3. How would you find out if collection for a retailer stopped today? How long would it take?
4. Which retailers, categories or markets did you leave out because adding them cost too much? What would you pay to add them?
5. Do you join competitive data with internal data? Where, and with how much manual work?
6. What would you need to see to stop checking vendor data by hand?
7. Quick commerce: how do you track availability by pincode or dark store today, and what is a percentage point of availability worth to you?
8. Who approves renewal, and what evidence of ROI do they ask for?
9. Have you considered building in-house, or have you done it? What made you stop or stay?
10. Which contract clauses (match SLA, refresh commitments, uplift caps, exit export) have you asked for, and were they granted?

## 9. Evidence quality and gaps

- **Sources that refused access:** G2, Capterra, Software Advice, GetApp, TrustRadius, Gartner Peer Insights, Reddit, Quora, Stack Exchange, LinkedIn, Medium and some careers pages. Enterprise vendor rows are therefore snippets without reviewer title, company size or date.
- **Over-represented:** Trustpilot and the Shopify app store, which means small merchants and scraping-API customers.
- **Shares:** 35% of rows are vendor-sourced. Themes 14 to 18 are 5% to 21% first-hand.
- **Dates:** rows run from 2021-07 to 2026-12. Many enterprise rows are undated. The Numerator rows are one 2022 batch, and several price and support rows are from 2022.
- **Not found:**
  - Any first-hand enterprise budget-holder complaint.
  - Any ride-hailing or food-delivery buyer voice.
  - Any tender that buys commercial price intelligence.
  - The Gartner or Forrester analyst view.
  - The original report behind the DCG 60% figure (seen only in a LinkedIn snippet).

## 10. Sources

1. https://community.shopify.com/t/competitor-price-spy-similar-to-pricefy/385312 (2025-01-07; follow-ups 2026-10)
2. https://apps.shopify.com/pricefy-io/reviews?ratings[]=1&ratings[]=2&ratings[]=3 (2024-01-29 to 2026-03)
3. https://apps.shopify.com/reviews/2169871 (2026-04)
4. https://www.gartner.com/reviews/product/profitero (undated)
5. https://www.g2.com/compare/commerceiq-vs-pacvue-vs-stackline (snippet, accessed 2026-12)
6. https://g2.com/products/stackline/reviews_and_filters?page=3 (snippet, accessed 2026-12)
7. https://www.amazon.jobs/en/jobs/10612369/business-analyst-i-cmt (2026-11)
8. https://www.amazon.jobs/en/jobs/10530901/applied-scientist-cmt (2026-09)
9. https://www.g2.com/products/stackline/reviews (undated)
10. https://www.capterra.com/p/198301/Profitero/reviews/ (undated; snippet)
11. https://www.softwareadvice.com/marketing/profitero-profile/reviews/ (undated)
12. https://www.gartner.com/reviews/product/nielseniq-data-impact (undated)
13. https://www.trustpilot.com/review/zyte.com?stars=1 (2022-08 to 2026-08)
14. https://www.trustpilot.com/review/teikametrics.com (2025-11 to 2026-08)
15. https://apps.shopify.com/prisync-ai-dynamic-pricing/reviews?ratings[]=1&ratings[]=2&ratings[]=3 (2025-07, 2025-08)
16. https://consumergoods.com/file/CGT169cc2fb8c9551166221908/CGT_RetailandConsumerGoods_AnalyticsStudy_2026.pdf (2026)
17. https://www.deloitte.com/content/dam/assets-zone3/us/en/docs/programs/2025/us-cfo-insights-agility-for-pricing-strategy.pdf (3Q 2025)
18. https://ie.linkedin.com/in/hugh-kearney (2024; snippet)
19. https://www.salsify.com/customer-blog/how-manufacturers-can-maximize-digital-commerce-growth (2025-06)
20. https://develop.nielseniq.com/wp-content/uploads/sites/4/2026/06/NIQ-DSI-Research-on-AI.pdf (2026-06)
21. https://pulse.d2cinsider.com/?p=36936 (2026-11)
22. https://apparelresources.com/business-news/retail/fashion-brands-betting-big-q-commerce-ads/ (2026-04)
23. https://www.trustpilot.com/review/brightdata.com (2026-11 to 2026-12; 1,050 reviews)
24. https://www.trustpilot.com/review/perpetua.io (2024-08 to 2026-11)
25. https://www.trustpilot.com/review/nielseniq.com?stars=1 (2026-10)
26. https://g2.com/products/profitero/reviews?page=2 (undated; one reviewer Aug 2025)
27. https://apps.shopify.com/prisync-ai-dynamic-pricing/reviews (2026-08; 4.9 from 244 reviews)
28. https://news.ycombinator.com/item?id=44086884 (2025-05-25)
29. https://news.ycombinator.com/item?id=41179186 (2024-08)
30. https://blog.apify.com/state-of-web-scraping/ (2025)
31. https://www.capterra.com/p/239448/Jungle-Scout-Cobalt/ (undated)
32. https://metricscart.com/insights/podcast/digital-shelf-insider-ep31/ (2025-09)
33. https://metricscart.com/insights/podcast/cpg-holiday-retail-media-optimization-strategy/ (2026-10)
34. https://job-boards.greenhouse.io/riversidenaturalfoodsltd/jobs/4826564008 (undated)
35. https://www.peerspot.com/products/bright-data-reviews (2024-07)
36. https://www.42signals.com/blog/visibility-on-quick-commerce-platforms/ (2026-06)
37. https://www.bain.com/industry-expertise/consumer-products/revenue-growth-management/ (undated)
38. https://inc42.com/features/inside-dark-store-festive-stock-up-strategy/ (2026-08)
39. https://pimselection.com/vendors/salsify/ (2026-10)
40. https://www.shopvision.ai/pricing-intelligence-rfp-template (2026)
41. https://priceva.com/blog/how-to-choose-price-intelligence-software (undated)
42. https://www.find-tender.service.gov.uk/Notice/017556-2026 (2026)
43. https://www.trustpilot.com/review/junglescout.com (2025-10, 2026-07)
44. https://www.alium.io/research/what-is-digital-shelf-analytics (2026-11)
45. https://www.g2.com/products/numerator-insights/reviews (undated)
46. https://news.ycombinator.com/item?id=41179270 (2024-08-07)
47. https://www.nimbleway.com/blog/the-digital-shelf-data-trap-why-leading-cpg-brands-are-rebuilding-their-intelligence-infrastructure (2026-02)
48. https://www.commerceiq.ai/blog/wrong-digital-shelf-questions-cpg-brands-fail (2026-06)
49. https://prowebscraper.com/articles/scraper-breakage (2026-03)
50. https://blog.apify.com/web-scraping-report-2026/ (2026)
51. https://www.thirdeyesight.in/zepto-atom-new-data-analytics-tool/ (2025-05)
52. https://redseer.com/casestudies/redseer-competitive-read-india-quick-commerce-e-grocery/ (2026-06)
53. https://app.qureos.com/jobs/pricing-strategy-analyst-quick-commerce-dsp-strategy-and-performance-team-1761386989680 (2025)
54. Not cited (number kept so the list stays in order)
55. https://inc42.com/buzz/nrai-approaches-cci-alleging-anti-competitive-practices-by-swiggy-zomato (2021-07; proceedings ongoing 2026)
56. Not cited (number kept so the list stays in order)
57. https://www.trustpilot.com/review/brightdata.com?stars=1&page=2 (2025-10 to 2025-12)
