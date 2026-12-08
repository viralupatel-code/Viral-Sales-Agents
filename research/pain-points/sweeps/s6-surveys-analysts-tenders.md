# Sweep 6: Surveys, analyst reports and tenders

## Surveys, analyst reports and tenders: formal evidence of pain (sweep date 2026-12-08)

### Bottom line
1. The most common quantified pain is value and actionability. Buyers of pricing and digital-shelf data say it does not turn into decisions: 46% of e-commerce leaders say their data is not actionable (CommerceIQ, vendor survey, 2026), only 23% of CPG makers are satisfied with how actionable retailers' digital-shelf data is (CGT 2026), and Bain says most CPG CEOs are unhappy with their RGM results.
2. Trust and accuracy come next, and they reach budget holders. 55% of US CFOs at companies with $1B+ revenue name "lack of accessible or accurate data" as a top barrier to repricing quickly (Deloitte, Q3 2025, n=200). Manufacturers' average confidence in digital-shelf metric accuracy is about 60% (DCG 2024, 83 manufacturers, seen only as a search snippet).
3. In-house scraping is getting more expensive because of anti-bot measures (58% say proxy spending rose year on year; Apify, Dec 2025). Public tenders and RFP templates guard against false matches, failed refreshes, unverifiable prices and lock-in at exit. I found no public tender specifically for commercial competitor-price intelligence.

### Findings by source
**Budget-holder surveys (independent, or sponsored by firms that do not sell pricing data)**
- **Deloitte CFO Signals Q3 2025** (200 North American CFOs, $1B+ revenue). The main barriers to faster repricing are lack of accessible or accurate data (55%), no cohesive strategy (54%) and inadequate pricing tools (50%). Deloitte adds that poor data makes it hard to detect "competitor activity". This is the strongest budget-holder evidence in this sweep.
- **CGT / EnsembleIQ 2026 Retail & CG Analytics Study** (fielded Jan-Feb 2026; sample size not stated; sponsored by Fuld, Microsoft, SDG and Modern Data, none of which sell pricing data):
  - CPG makers rate digital-shelf data lowest for quantity (26% satisfied) and for actionability (23%).
  - Only 31% are satisfied with the amount of pricing data they get from retailers, while 47% of retailers believe manufacturers are satisfied.
  - Retailers' top barriers are a limited analytics toolset (45%) and data integration (39%). CPG makers' top barriers are budget (46%) and strategy (44%).
  - 28% (CPG) and 24% (retail) cannot prove ROI.
  - Retailers say they are prioritising pricing analytics because of margin pressure.
- **Bain (RGM page, undated):** "most consumer products CEOs we spoke with aren't satisfied with their RGM results"; only 5% get future-proofed RGM right.
- **L.E.K. (Aug 2026), using a Kantar survey of 150 FMCG executives and POI 2026 data on 145+ CPG companies.** About 80% of RGM teams sit outside a central function. Data "still sit[s] across different tools, teams and owners". L.E.K. recommends "integrated decision platforms, not siloed point tools".
- **Simon-Kucher State of Pricing 2025** (2,200+ leaders): AI in pricing shows "increasing adoption but still low impact"; 54% of non-users lack the expertise.

**Digital-shelf benchmarks**
- **DCG:**
  - About 60% average confidence in metric accuracy across 83 manufacturers (2024; LinkedIn snippet only).
  - 41% "aren't confident in the accuracy of the data they receive" (cited on Salsify's blog, Jun 2025).
- **NIQ & DSI (Jun 2026; NIQ is a vendor in this market):**
  - 66% are blocked by data silos.
  - Only 4% are "AI-ready".
  - 51% of leadership teams review almost every AI output by hand.
- **CommerceIQ 2026 AI Retail Survey (vendor):**
  - 46% say their data is not actionable.
  - 40% say there is too much data to process.
  - 76% still rely on agencies.
- **Syndigo / Retail Dive (May 2025; 200 retail executives; vendor):** 98% have serious data-readiness problems, even though 94% say they are good at getting insight from their data.
- **WBR F&B digital-shelf survey (2025):** 62% name privacy/security and 51% name keeping up with technology. The "Poor data quality" bar on the chart shows a 0% placeholder, so that figure is unusable.

**Web-data and in-house builders (vendor-sponsored)**
- **Apify / Web Scraping Club survey (Dec 2025):**
  - 58.3% saw proxy spending rise.
  - More than 62% saw infrastructure spending rise, mainly because of anti-bot measures.
  - 54% don't use AI in scraping, partly because they don't trust its results.
- **Apify developer survey (Dec 2024, small sample, roughly 23 by my estimate):**
  - 68% name blocking as their top challenge.
  - 21.7% are unsure about legality.
- **Zyte (Dec 2024):** says buyers hesitate over legal and reputational risk, and advises budgeting for total cost of ownership (TCO). This is vendor opinion only, with no survey behind it.

**Tenders and RFPs (procurement)**
- **ShopVision pricing-intelligence RFP template (2026, vendor-made).** It asks vendors to show:
  - whether match corrections persist after the next matching run;
  - whether the reported price is the price the shopper actually pays, with audit and spot-check rights;
  - the remedy when refresh frequency degrades for more than 48 hours;
  - how long it takes to recover after a site layout changes;
  - a cap on annual price increases and every add-on SKU;
  - what data the buyer keeps when the contract ends.
- **Priceva checklist (snippet):** a match-accuracy floor of at least 90% and a 48-hour fix for false matches, with credits.
- **Public sector:**
  - Statistics Canada "Web Scraping Services" RFP (closed 2025-07-22; awarded at CAD 67,250; scored 70% technical, 30% price).
  - UK ONS local price collection engagement (2026), requiring quality indicators and quality controls.
  - Danish competition authority (Dec 2024): its scraped-data supplier delivered "lower data quality", so it took the work in-house. Its own Python mapping script stopped working in 2023. This is an adjacent analogue (procurement data, not prices) of the move from buying to building.

**Consultant and vendor commentary:** C3Centricity (a former Nestlé executive, Aug 2026) says dashboards are used to justify decisions already made. MetricsCart (vendor, Dec 2026) says content scorecards miss price because they rely on "one crawl location, one refresh cycle".

### Top complaints (rows in this sweep)
| Category | Rows | Strongest evidence |
|---|---|---|
| value/actionability | 10 | CGT 23% satisfied with actionability; CommerceIQ 46%; Bain CEOs |
| trust/auditability | 7 | DCG 60% / 41%; NIQ-DSI 51% low trust; CGT 28% |
| integration/export/API | 5 | CGT retailers 39%; NIQ-DSI 66% silos; L.E.K. |
| accuracy/matching | 5 | Deloitte CFOs 55%; RFP match clauses; Danish case |
| legal/access/blocking | 4 | Apify 68% blocking; Apify >62% spend driven by anti-bot |
| price/cost | 4 | Apify proxy spend 58%; CGT budget 46%; RFP price caps |
| coverage | 3 | CGT pricing-data gap; MetricsCart single crawl location |
| other / rigidity / freshness / vendor dependence / scale / onboarding | 11 | Deloitte tools 50%; RFP refresh SLAs; agency reliance 76% |

### What buyers praise or what works
- CPG makers are most satisfied with POS and online sales data, so the dissatisfaction is specific to digital-shelf and pricing data.
- 72.7% of scraping teams that use AI report productivity gains (Apify).
- DCG reports that brands which trust and use their data grow about 9% faster. This is correlational.
- Retailers report better analytics strategy and more AI/ML adoption (37%, up from 25%).
- No survey I found named a specific vendor (Profitero, DataWeave, NielsenIQ and others) negatively. Survey-level pain is described by category, not by vendor.

### Sources that refused access
Find a Tender (403), CanadaBuys (403), Gartner Market Guide for Digital Shelf Analytics (403), BusinessWire Zilliant release (403), LinkedIn (999), Professional Pricing Society post (404). The Oxylabs/Censuswide white paper is behind a form; I did not submit it.

### Source list
1. Deloitte CFO Insights, pricing agility (CFO Signals Q3 2025): https://www.deloitte.com/content/dam/assets-zone3/us/en/docs/programs/2025/us-cfo-insights-agility-for-pricing-strategy.pdf (2025)
2. CGT 2026 Retail & CG Analytics Study: https://consumergoods.com/file/CGT169cc2fb8c9551166221908/CGT_RetailandConsumerGoods_AnalyticsStudy_2026.pdf (2026)
3. DCG benchmark via LinkedIn, snippet only: https://ie.linkedin.com/in/hugh-kearney (2024)
4. Salsify blog on DCG: https://www.salsify.com/customer-blog/how-manufacturers-can-maximize-digital-commerce-growth (2025-06)
5. CommerceIQ: https://www.commerceiq.ai/blog/wrong-digital-shelf-questions-cpg-brands-fail (2026-06)
6. NIQ & DSI Research on AI: https://develop.nielseniq.com/wp-content/uploads/sites/4/2026/06/NIQ-DSI-Research-on-AI.pdf (2026-06)
7. Apify 2026 report: https://blog.apify.com/web-scraping-report-2026/ (2026)
8. Apify 2025 report: https://blog.apify.com/state-of-web-scraping/ (2025)
9. Zyte 2025 industry report: https://www.zyte.com/learn/2025-industry-report-players/ (2024-12)
10. 7Learnings: https://7learnings.com/blog/pricing-challenges-2026/ (2026-01)
11. Simon-Kucher: https://www.simon-kucher.com/en/insights/global-pricing-study (2025)
12. Zilliant: https://zilliant.com/reports/2025-pricing-technology-trends-bridging-the-gap-between-strategy-and-execution (2025)
13. Bain RGM: https://www.bain.com/industry-expertise/consumer-products/revenue-growth-management/ (undated)
14. L.E.K.: https://www.lek.com/sites/default/files/2026-08/rgm-influencers-not-analytics-sol.pdf (2026-08)
15. Syndigo: https://syndigo.com/blog/retailers-data-confidence-vs-reality/ (2025-05)
16. CustomerThink / C3Centricity: https://customerthink.com/why-more-dashboards-arent-producing-better-cpg-decisions/ (2026-08)
17. MetricsCart: https://metricscart.com/?p=44424 (2026-12)
18. ShopVision RFP template: https://www.shopvision.ai/pricing-intelligence-rfp-template (2026)
19. Priceva checklist, snippet only: https://priceva.com/blog/how-to-choose-price-intelligence-software (undated)
20. UK ONS notice, snippet only: https://www.find-tender.service.gov.uk/Notice/017556-2026 (2026)
21. Statistics Canada RFP, snippet only: https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/cb-406-66310092 (2025)
22. Danish Competition and Consumer Authority: https://op.europa.eu/documents/d/ted-together/danish-competition-and-consumer-authority-ted-re-users-presentation (2024-12)
23. WBR DIGIFB 2025: https://wbresearch.foleon.com/report/digifb-playbook-2025/chapter-2 (2025)
24. Profitero "Goldilocks", snippet only: https://www.profitero.com/blog/goldilocks-had-it-right-why-brands-need-to-take-a-just-right-approach-to-digital-shelf-data (undated)

## Sources tried

- WebSearch: digital shelf survey 2025 data accuracy - found CommerceIQ 2026 survey, Syndigo, WBR, CGT 2026 study, DCG snippet
- WebSearch: state of web scraping 2025 report (Zyte/Apify/Bright Data) - found Apify 2025/2026, Zyte 2025, Oxylabs/Censuswide
- WebSearch: tender price monitoring / competitor price 2025 - no commercial price-intelligence tender found; UK notices on unrelated items
- WebSearch: Digital Shelf Institute research 2025 ROI - found Profitero Stats Unwrapped, NIQ-DSI AI research, no DSI ROI survey
- WebSearch: Professional Pricing Society survey 2025 - PPS post found but URL returned 404; found Deloitte CFO Signals, Zilliant, Simon-Kucher
- WebSearch: Simon-Kucher/McKinsey/BCG RGM analytics 2025 - found Bain, L.E.K., KPMG; no McKinsey content
- WebSearch: web-scraped price data tenders statistics office/competition authority - found Statistics Canada RFP, ONS notices, Danish authority presentation
- WebSearch: DCG 83 manufacturers benchmark - LinkedIn snippet and Salsify summaries only
- WebSearch: Gartner/Forrester digital shelf analytics market guide - Gartner abstract only (403 on fetch)
- WebSearch: RFP competitive price monitoring requirements - found ShopVision RFP template and Priceva checklist (vendor)
- WebSearch: government grocery price monitoring tender - only vendor marketing pages
- WebSearch: Bright Data survey 2025/2026 - only 2022-2024 Bright Data surveys found
- WebSearch: consultant why digital shelf dashboards fail - found CustomerThink/C3Centricity, Profitero Goldilocks
- WebSearch: India e-commerce/quick commerce price monitoring tender - none; found news that government used quick-commerce prices to track GST pass-through (Oct 2025)
- WebFetch find-tender.service.gov.uk notices - HTTP 403, not bypassed
- WebFetch canadabuys.canada.ca Statistics Canada RFP - HTTP 403, not bypassed
- WebFetch gartner.com document 6525002 - HTTP 403
- WebFetch businesswire Zilliant release - HTTP 403
- WebFetch LinkedIn hugh-kearney - HTTP 999 (bot block), used search snippet only
- WebFetch pricingsociety.com post - HTTP 404
- WebFetch ted.europa.eu notice 602809-2026 PDF - empty content
- Oxylabs/Censuswide white paper - gated behind lead form, not submitted
- PDFs (Deloitte, L.E.K., NIQ-DSI, CGT, Danish authority) fetched and text extracted locally with pdftotext

## Gaps

- No public tender or RFP found that specifically procures commercial competitor-price or digital-shelf intelligence (TED, Find a Tender, SAM.gov, GeM not reachable or no hits); tender evidence relies on a vendor RFP template plus adjacent public-sector price/scraping tenders
- No survey evidence specific to ride-hailing, food delivery or quick commerce buyers of pricing intelligence
- Gartner Market Guide for Digital Shelf Analytics (May 2025) and Forrester content not accessible; no analyst assessment of vendor weaknesses obtained
- DCG 60% confidence figure seen only in a LinkedIn search snippet; original DCG report not read
- No 2025-2026 Bright Data survey found; Oxylabs/Censuswide challenge statistics gated
- Professional Pricing Society survey (86% lost profit claim) could not be read (404)
- No McKinsey, BCG, Kearney or Forrester public piece on why pricing/digital-shelf analytics fail was found within the search budget
- Surveys almost never name specific vendors (Profitero, DataWeave, NielsenIQ, etc.), so vendor-level attribution of pain is absent in this sweep
- CGT 2026 and CommerceIQ 2026 surveys do not disclose sample sizes; WBR F&B survey data-quality figure is a broken 0% placeholder
