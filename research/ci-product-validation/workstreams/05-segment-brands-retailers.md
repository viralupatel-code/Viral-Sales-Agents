# Workstream 05: Segment deep-dive, consumer brands, CPG and retailers

Research date: 2026-12-08. All web sources were checked on this date.

## Bottom line
1. In enterprise brand/CPG, buyers already have digital-shelf tools, and those tools are being folded into agency holding-company and commerce-media suites (Publicis/Profitero+, Omnicom/Flywheel plus Intelligence Node, CommerceIQ, Pacvue). A new standalone dashboard product would fight for budget that has already been spent.
2. The best opening is mid-market and challenger brands selling across many channels, especially on quick commerce and in emerging markets. A funded AI-native player (GobbleCube) has already shown this demand, and it sells actions, not dashboards. That points to a different pain from "access to data": the buyers' problem is that the data does not turn into action.
3. Retailers need accurate matched competitor feeds for their pricing engines. Wiser's 2026 bankruptcy leaves customers looking for a new supplier. But this need fits a managed data feed better than a self-serve product, and the low-price mid-market retailer tier is already commoditized.

## What brands and CPG companies buy, and from whom
- **Packaged digital-shelf SaaS is mature and mostly sold to enterprises.** Profitero claims coverage of 1,400+ retailers in 70+ countries and 9k+ brands. Stackline claims 7,000+ brands. Neither publishes prices, and both sell through demos and quotes. Reviewers describe both as too expensive for smaller brands [1]. Gartner published a Market Guide for Digital Shelf Analytics on 27 May 2025 [2], so analysts treat this as an established category.
- **The sponsor's buckets have blurred.**
  - Profitero was "full product" in the sponsor's scheme, but it belongs to Publicis (bought May 2022 for about $200-210M [3]). In May 2025 it relaunched as **Profitero+**, which adds Mars United managed services: JBP negotiation, campaign management, catalog operations, and price and inventory intelligence [4]. It now looks more like the hybrid bucket, attached to an agency.
  - DataWeave was "full service" in the sponsor's scheme, but it now markets itself as an AI-powered platform. It offers LLM attribute extraction, a GPT query layer, and a claimed 99%+ matching accuracy with human-in-the-loop checks. It sells only through demos [5]. It sits between buckets 1 and 3.
  - NielsenIQ has been public since its July 2025 IPO, which raised $1.1B on about $4.0B LTM revenue. It has expanded its Digital Shelf eCommerce product to 70 markets [6].
  - Stackline is still independent. TA Associates invested $130M in 2021 and I found no sale [7].
  - CommerceIQ is still independent. It has raised about $196M, according to a third-party estimate, with no round since 2022. In March 2026 it launched AI agents for sales, shelf, content and media [8].
- **Commerce-media suites are absorbing the budget.**
  - Omnicom bought Flywheel for $835M (closed January 2024) [9]. It closed its acquisition of IPG on 26 Nov 2025 [10]. That deal brought in Intelligence Node, which IPG bought in December 2024 for a reported ~$100M. Intelligence Node covers price, availability and promo data in 34 markets [11].
  - Pacvue's 2026 "Commerce" suite and Prism put availability, pricing, Buy Box and competitor insight alongside retail media. Pacvue claims $12B in managed ad spend [12].
  - Profitero sells its shelf signals into Pacvue and Skai bidding [13].
  - The evidence I found is the direction of vendor and M&A strategy, not buyer survey data on budget shifts.
- **Who owns the budget.** Ownership is split. Pricing sits with finance or revenue growth management (RGM), promotions with trade marketing, assortment with category, and execution with sales. RGM reports into different functions at different firms [14]. I found no source that names the usual digital-shelf budget owner. Vendor positioning points to e-commerce and retail-media leaders.
- **The stated pain is actionability, not access.** A survey commissioned by CommerceIQ (240 e-commerce leaders at $300M+ brands, 2026) found that 46% say their data is not actionable, 40% say there is too much of it, and 56% cite trust and quality issues [15]. This was vendor-commissioned and published to sell its agents. Still, it cuts against a product pitched on "more coverage, faster."

## What retailers buy
- **Competitor price feeds go into pricing engines** such as Revionics (Aptos) and Competera. Matching exact and equivalent items is the hard part. Wiser said that only it, Intelligence Node and Competera did automated equivalent matching. That is a vendor claim [16].
- **Wiser Solutions failed.** It was a SaaS roll-up of more than 10 retail-analytics acquisitions. It filed for Chapter 11 on 26 Apr 2026 with about $563M of debt [17]. Its assets went to its lender, an affiliate of Crestline, through a credit bid that closed in July 2026 [18]. The bankruptcy coverage blames acquisitions that outran integration, not lack of demand. It is still a warning about the economics of packaged retail price intelligence, and its customers face uncertainty about service.
- **Store-level and in-store prices** are still collected partly by manual checks. Scraping misses in-store-only and loyalty prices [19]. This favours managed or hybrid collection, not pure self-serve.
- **Mid-market retailers** can buy cheap SaaS: Prisync costs $99-$399 a month for 100-5,000 SKUs [20], and Omnia's SMB tier starts at about €399 a month [21]. Price points are low and the field is crowded.
- **Mega-retailers.** I found no current evidence on how many build in-house versus buy. See gaps.

## Mid-market, challenger and DTC brands
- **Amazon-centric seller tools cover the low end.** SmartScout costs about $25-29 a month, and Helium 10 and Jungle Scout are in the same range [22]. These tools do not cover apps, quick commerce or non-marketplace retailers.
- **Newer "competitor intelligence for brands" tools are priced in the low hundreds per month.** Particl starts at about $250 a month, from a single third-party listing (low confidence) [23]. MetricsCart is $300 per module per month, a vendor claim. MetricsCart also lists switching reasons from Profitero: slow custom scrapers, rigid contracts, thin coverage outside the big marketplaces, and silent scraper failures. This is competitor marketing [24].
- **Strongest confirming evidence for the hypothesis.**
  - GobbleCube raised a $15M Series A on 15 Apr 2026. It claims 400+ brands, including 45 large CPG companies and D2C brands, across 30+ marketplaces in India, MENA and LATAM. It claims 10x revenue growth over the year [25].
  - Its product is an AI layer that diagnoses problems and recommends or executes actions across stock, search, pricing and ads. It is not a data-coverage tool.
  - Quick-commerce availability varies widely by platform: Bernstein found in-stock rates of 82-94% across Blinkit, Zepto and Instamart [26]. That is the kind of geo-level signal enterprise suites cover poorly.
- **Willingness to pay** sits between seller tools (under $100 a month) and enterprise quotes. I found no hard evidence on it.

## Where the existing products fall short
The gaps the hypothesis names are real, but they are not unclaimed:
- Quick commerce and app-only channels: GobbleCube, 42Signals and Dcluttr already cover these in India [25][27].
- Non-Amazon and regional retailers: incumbents claim broad coverage (Profitero 1,400+ retailers), but competitors say custom additions are slow [24].
- Cross-retailer matching: this is the hard technical problem, and DataWeave and Intelligence Node sell it [5][11].
- Store and zone level: this is only partly solvable by scraping [19].

## Ranking for a new product
| Rank | Segment | Attractiveness | Why |
|---|---|---|---|
| 1 | Brand mid-market and challenger, multi-channel, quick commerce or emerging market first | Medium-high | Underserved between $25/mo seller tools and enterprise quotes. Demand is proven by GobbleCube's 400+ brands. Fits a self-serve product. Risks: low ACV, price sensitivity, and a funded competitor already in India. |
| 2 | Retailer enterprise | Medium (for a managed feed, not self-serve) | High-value matching problem. Wiser's collapse leaves customers to win. But the buyer wants accuracy and SLAs fed into pricing engines, which fits the sponsor's current service model, not a new product. |
| 3 | Brand/CPG enterprise | Low-medium | High ACV, but saturated. Budget is going to holdco and commerce-media suites, and incumbents are shipping AI agents. A newcomer only wins as a gap-filler (quick commerce, emerging markets, custom competitors). |
| 4 | Retailer mid-market | Low | Commoditized at $99-$430 a month (Prisync, Omnia). Little room to differentiate on monitoring alone. |

The better bet may not be the product under test. The evidence (the CommerceIQ survey, GobbleCube's positioning, CommerceIQ and Pacvue agents) suggests the winning product is an **action layer for brands' marketplace and quick-commerce operations**, not a self-serve version of full-service CI. That means alerts and recommended fixes on availability, price, share of search and ads.

## Key numbers
| Metric | Value | Basis | Source | Date |
|---|---|---|---|---|
| Publicis price for Profitero | ~$200-210M | third-party | [3] | May 2022 |
| Profitero coverage / brands | 1,400+ retailers, 70+ countries, 9k+ brands | vendor-claimed | [1] | Aug 2026 |
| Stackline brands | 7,000+ | vendor-claimed | [1] | Aug 2026 |
| Omnicom-Flywheel deal | $835M | third-party | [9] | closed Jan 2024 |
| Omnicom-IPG close | 26 Nov 2025 | third-party | [10] | Nov 2025 |
| IPG price for Intelligence Node | ~$100M (reported, undisclosed) | third-party | [11] | Dec 2024 |
| NIQ IPO raise / LTM revenue | $1.1B / ~$4.0B | third-party | [6] | Jul 2025 |
| CommerceIQ total funding | ~$196M | third-party aggregator (low confidence) | [8] | Aug 2026 |
| Wiser debt at Chapter 11 | ~$563M | third-party | [17] | Apr 2026 |
| E-commerce leaders saying data not actionable | 46% (n=240, $300M+ brands) | vendor-commissioned survey | [15] | 2026 |
| GobbleCube Series A / brands | $15M / 400+ (45 large CPG) | third-party (round), vendor-claimed (brands) | [25] | Apr 2026 |
| Prisync plans | $99-$399/mo | third-party listing | [20] | 2026 |
| Omnia SMB entry | ~€399/mo | third-party listing | [21] | 2026 |
| SmartScout entry | ~$25-29/mo | third-party / vendor | [22] | Sep 2026 |
| Only public enterprise digital-shelf (DSA) list price found (XPLN on Pimcore) | €29,988/yr | vendor listing | [28] | 2026 |
| DataWeave revenue | $15-25M | third-party estimate (low confidence) | [29] | Feb 2026 |
| Implied DataWeave ACV | ~$40k-$125k | own estimate: $15-25M ÷ 200-400 customers ("hundreds", per [24]); very low confidence | [24][29] | — |
| Digital-shelf analytics market 2026 | $1.8B-$4.72B (do not reconcile) | research mills, low confidence | [30] | 2025-26 |

## What I could not establish
- Actual contract sizes for Profitero, Stackline, CommerceIQ, DataWeave or Intelligence Node. Vendr's pages blocked access. G2 and vendor sites say "contact us". Buyer-reported ACVs from Vendr or procurement benchmarks would answer this.
- Which function owns the digital-shelf budget at CPG firms, and whether budgets are actually moving into commerce-media suites. I only have M&A and vendor-strategy evidence. Buyer interviews or an analyst survey would answer it.
- What share of the enterprise CPG tier already has a digital-shelf vendor (saturation rate).
- Whether mega-retailers build competitor pricing in-house or buy it, and what share of retailers price at zone or store level.
- What mid-market and DTC brands will pay. A pricing test or interviews with 15-20 challenger brands would answer it.
- Who now runs Wiser's business after the credit-bid sale, and whether its customers are churning.
- I looked for disconfirming evidence of brand-side demand for self-serve CI (failed or shuttered startups) and found none except Wiser, which is a retailer-side roll-up.

## Sources
1. AMZFinder, "Stackline vs Profitero (2026)", Aug 2026. https://www.amzfinder.com/blog/stackline-vs-profitero/
2. Gartner, Market Guide for Digital Shelf Analytics, 27 May 2025. https://www.gartner.com/en/documents/6525002 ; eClerx release https://www.cityam.com/?p=2410219
3. Campaign Asia, Publicis acquires Profitero, May 2022. https://campaignasia.com/article/publicis-groupe-acquires-e-commerce-analytics-platform-profitero-for-210-million/477616
4. Mars United / Profitero, Profitero+ launch, 20 May 2025. https://www.marsunited.com/mars-united-profitero-unveil-a-fully-connected-digital-commerce-solution/ ; https://www.profitero.com/blog/introducing-profitero-plus
5. DataWeave homepage, accessed Dec 2026. https://dataweave.com
6. Renaissance Capital, NIQ IPO pricing, Jul 2025. https://www.renaissancecapital.com/IPO-Center/News/112326/consumer-intelligence-provider-niq-global-intelligence-prices-ipo-at-21 ; NIQ Q2 2025 results https://nielseniq.com/global/en/news-center/2025/niq-announces-second-quarter-2025-results
7. TA Associates portfolio, Stackline. https://www.ta.com/portfolio/investments/stackline/ ; Stackline-Redslim partnership, Mar 2025 https://www.businesswire.com/news/home/20250319045474/en
8. CommerceIQ AI agents release, Mar 2026. https://www.commerceiq.ai/press-releases/retail-ai-agents-for-brands-to-outperform-the-competition ; LeadIQ profile, Aug 2026 https://leadiq.com/c/commerceiq/5d13f3b71e0000a80040055c
9. AdExchanger, Omnicom-Flywheel, 2023. https://www.adexchanger.com/commerce/omnicom-plants-its-flag-in-commerce-media-with-an-835-million-deal-for-flywheel-digital/
10. Omnicom, completes acquisition of Interpublic, 26 Nov 2025. https://www.omnicomgroup.com/newsroom/omnicom-completes-acquisition-of-interpublic
11. Marketing Dive, IPG acquires Intelligence Node, Dec 2024. https://www.marketingdive.com/news/ipg-acquires-commerce-marketing-company-intelligence-node/734856/ ; Adweek https://www.adweek.com/commerce/ipg-intelligence-node-acquisition/
12. Pacvue, Prism launch, Jun 2026. https://pacvue.com/newsroom/pacvue-launches-pacvue-prism-powering-the-industrys-first-agentic-commerce-grid/ ; platform https://pacvue.com/platform/
13. Profitero, Shelf Intelligent Media. https://www.profitero.com/product/shelf-intelligent-media
14. L.E.K., "RGM Needs More Influence", Aug 2026. https://www.lek.com/insights/consumer-products/rgm-needs-more-influence-not-just-better-analytics ; ParallelDots RGM guide https://www.paralleldots.com/resources/blog/revenue-growth-management-in-cpg-how-to-build-an-rgm-strategy
15. CommerceIQ, 2026 e-commerce data actionability report. https://www.commerceiq.ai/reports/2026-ecommerce-data-actionability-ai-agents
16. Wiser, price-tracking comparison 2025 (vendor). https://www.wiser.com/blog/wiser-solutions-vs-competitors-the-most-complete-online-price-tracking-comparison-for-2025
17. Law360, Wiser Solutions Chapter 11, Apr 2026. https://www.law360.com/articles/2470307 ; Bloomberg Law https://news.bloomberglaw.com/bankruptcy-law/wiser-solutions-files-for-chapter-11-bankruptcy-in-texas
18. ABF Journal, SSG on Wiser 363 sale, 20 Jul 2026. https://www.abfjournal.com/?p=170343
19. Univ. of Kentucky Rural Blog on grocery price checks, 2025. https://ci.uky.edu/irj/rural-blog/grocery-store-chains-still-use-old-school-spying-out-price-competitors-practice-has ; Skyvern, Apr 2026 https://www.skyvern.com/blog/automate-grocery-price-comparison/
20. Capterra, Prisync pricing, 2026. https://www.capterra.com/p/153451/Prisync/pricing/
21. G2, Omnia Retail pricing, 2026. https://www.g2.com/products/omnia-retail/pricing ; https://toolradar.com/tools/omnia-retail/pricing
22. SmartScout comparison, 2026. https://smartscout.com/smartscout-vs-helium-10-vs-jungle-scout ; RevenueGeeks https://revenuegeeks.com/smartscout-pricing/
23. TechReviewer, Particl listing. https://techreviewer.co/products/particl
24. MetricsCart, Profitero alternatives (competitor content), 26 Oct 2026. https://metricscart.com/digital-shelf-notes/profitero-alternatives-cpg-conglomerates/ ; MetricsCart on DataWeave https://metricscart.com/?p=44376
25. Inc42, GobbleCube $15M Series A, 15 Apr 2026. https://inc42.com/buzz/gobblecube-nets-15-mn-to-help-brands-scale-on-digital-marketplaces/
26. Trak.in, Bernstein quick-commerce availability study. https://trak.in/stories/at-94-4-blinkit-beats-zepto-instamart-in-product-availability/ ; Business Today, Oct 2026 https://www.businesstoday.in/india/story/blinkit-leads-indias-quick-commerce-race-in-product-availability-beats-flipkart-minutes-bernstein-560865-2026-10-11
27. The Week, Dcluttr pre-seed, Sep 2025. https://www.theweek.in/wire-updates/business/2025/09/01/dcm82-campus-fund.html ; 42Signals https://www.42signals.com/blog/visibility-on-quick-commerce-platforms/
28. Pimcore store, XPLN Digital Shelf Analytics Suite. https://store.pimcore.com/shop/digital-shelf-analytics-suite-159
29. Similarweb company profile, DataWeave, Feb 2026. https://www.similarweb.com/company/dataweave.com
30. Dataintelo, https://dataintelo.com/report/digital-shelf-analytics-market ; Coherent Market Insights https://www.coherentmarketinsights.com/industry-reports/digital-shelf-market (paid-report landing pages, low confidence)
