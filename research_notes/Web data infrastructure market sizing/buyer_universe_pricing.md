# Buyer universe, pricing and market headwinds for web data and AI data products (bottom-up sizing inputs)

> Method note for the report writer (read first).
> - Date of research: 2 Dec 2026. Tools: WebSearch only produced usable output. WebFetch failed for every vendor host tried (firecrawl.dev, docs.firecrawl.dev, scrapingbee.com, scraperapi.com, zenrows.com, apify.com, browserbase.com: "host outside allowed network domains"), so NO vendor page or PDF was opened. The shared WebSearch budget ran out after about 25 queries, so roughly eight planned queries (Vendr/contract values, price-intelligence vendor customer counts, Profound/Peec funding, Semrush AI toolkit price, NYT v. OpenAI, robots.txt blocking rates, agentic-commerce protocols, data-licensing deals) were NOT run.
> - Every figure below comes from search-result summaries (which quote the cited URL) and not from a page I read in full. Where one summary mixed several URLs, I cite the set and flag that the number-to-URL mapping is not exact. Vendor list prices were seen only via third-party aggregators dated May to Oct 2026; sources conflicted on several, and I flag this.
> - Tags: [PRIMARY] = company/court/agency source; [VENDOR-CLAIM] = vendor self-reported; [AGG] = third-party blog/aggregator/review site; [ANALYST] = research-firm estimate; [CALC] = my own arithmetic from cited inputs. "Pub" = publication year, "Base" = year the data refers to.
> - Nothing older than 2024 is used unless tagged DATED.

---

## 1. Buyer universe: counts of potential buyers by segment

### Takeaway
Raw "stores" and "developers" counts run into the tens of millions, but the paying universe for scraping and web-data products is tens of thousands: the three largest independent vendors alone report roughly 45,000 to 70,000 paying accounts (not de-duplicated), and revenue per account is highly skewed. I found hard counts for online stores, Amazon sellers, SEO agencies, developers and alt-data spend, but NOT for e-commerce firms above $10M/$50M/$100M, CPG brands, quick-commerce/food-delivery platforms, AI startups needing web data, or India/EU splits (see Gaps).

### Cited Findings

**E-commerce and retail**
- Worldwide online-store estimates for 2026 range from ~25M to ~30M: 25.1M (US 13.4M) — [AGG; Capital One Shopping; Pub 2026; Base 2026](https://capitaloneshopping.com/research/number-of-online-stores); 25M to 28M — [AGG; Elogic Commerce; Pub 2026](https://elogic.co/?p=475492); ~28M attributed to BuiltWith, with the US roughly half — [AGG; SellersCommerce; Pub 2026](https://www.sellerscommerce.com/blog/ecommerce-statistics/); ~30.7M based on April 2025 data — [AGG; Redstag Fulfillment; Pub 2025](https://redstagfulfillment.com/how-many-ecommerce-stores-exist/). Definitions differ (live stores vs detected sites, subdomains); I did not find a primary BuiltWith/eCommerce Pulse figure.
- Shopify no longer publishes an exact merchant count (says "millions"). BuiltWith ~6.9M live Shopify stores (Feb 2026); Store Leads ~1.23M live US Shopify stores (Oct 2026); one analysis puts realistic live, publicly accessible stores at 2.5M to 3.5M — [AGG roll-up of BuiltWith/Store Leads data; Pub 2026](https://explodingtopics.com/blog/number-of-shopify-stores) (also see [Search Engine Land guide](https://searchengineland.com/guide/shopify-stats)). Number-to-URL mapping is approximate.
- Amazon.com active sellers (defined as accounts with at least one feedback in the past year): 584,000 (Jan 2025) falling to 500,000 (Mar 2026); only 165,000 sellers listed a first product in 2025, a decade low — [ANALYST/primary-tracker; Marketplace Pulse; Pub 2026; Base Jan 2025 to Mar 2026](https://marketplacepulse.com/articles/amazon-seller-registrations-hit-decade-low-in-2025); revenue concentrating among top sellers — [Modern Retail, Apr 2026](https://www.modernretail.co/operations/marketplace-briefing-amazons-seller-count-falls-as-revenue-concentrates-among-top-sellers/). Secondary sites cite ~1.65M active sellers worldwide at end-2025 (different scope) — [AGG; AMZPrep; Pub 2026](https://amzprep.com/how-many-active-amazon-sellers/). Amazon disputes Marketplace Pulse's methodology as understating sellers.
- Digital Commerce 360 ranks North American online retailers by e-commerce revenue: Top 1000, plus "Next 1000" (rank 1,001 to 2,000). In the 2022 edition the Next 1000 spanned roughly $1M to ~$39M of 2021 web sales (DATED); in one edition 1,857 of the Top 2000 were US-headquartered — [PRIMARY/ANALYST; Digital Commerce 360; Pub 2022 to 2024; Base 2021](https://www.digitalcommerce360.com/top1000) and [Top 1000 Report](https://www.digitalcommerce360.com/product/top-1000-report/).

**AI-native companies and AI labs**
- No reliable count. One blog says "either ~33,000 or ~70,000 AI-focused startups worldwide" with no primary source (treat as weak) — [AGG; Thunderbit; Pub 2026](https://thunderbit.com/ar/blog/ai-startup-stats).
- Funding context (primary data via Crunchbase News): AI venture funding $212B in 2025, +85% from $114B in 2024; Q1 2026 about $300B across ~6,000 startups (all sectors); H1 2026 startups raised a record $510B; 195 companies joined the Crunchbase Unicorn Board in H1 2026 — [PRIMARY; Crunchbase News as relayed by SiliconANGLE; Pub 2026](https://siliconangle.com/?p=774530) and [Crunchbase News AI section](https://news.crunchbase.com/sections/ai/page/4/?pages=6). Thunderbit attributes $242B of Q1 2026 to AI, and its 2025 total (~$202-203B) differs from Crunchbase's $212B.

**Hedge funds / alternative-data buyers**
- Hedge funds and other money managers spent $2.8B on alternative data in 2025 (+17% YoY); bull case above $23B by 2030 — [ANALYST; Neudata via Hedgeweek; Pub 2025/26; Base 2025](https://www.hedgeweek.com/hedge-fund-alt-data-spending-set-to-surge-says-new-research/). This is dollars, not a firm count.
- 90% of surveyed hedge fund, PE and VC managers use alt data; more than two-thirds have alt-data budgets above $1M — [PRIMARY survey; Lowenstein Sandler; Pub 2025; Base 2025](https://www.lowenstein.com/news-insights/firm-news/lowenstein-releases-2025-alternative-data-report-highlighting-rapid-ai-integration-rising-budgets-and-evolving-governance-demands) (also [report PDF](https://www.lowenstein.com/media/jujd45bp/alt-data-report-2025_final.pdf)). Sample size not captured.
- 84% of 100 surveyed portfolio managers/analysts (US, UK, HK, SG) spend $500K to $2.5M a year on alt datasets; 94% expect to raise spend — [PRIMARY survey; Exabel/BattleFin; Pub 2026](https://www.itedgenews.africa/alternative-data-spending-set-to-surge-as-94-of-fund-managers-boost-budgets-exabel-research-reveals). Crisil Coalition Greenwich surveyed 56 buy-side firms (small mixed sample) — [Greenwich; Pub 2025](https://www.greenwich.com/node/158097).

**Marketing and SEO**
- US "SEO & Internet Marketing Consultants" businesses: 362,753 in 2025 (+19.1% from 304,592 in 2024); average ~2.0 employees; 714,838 employees; US market $119.4B (2025) — [ANALYST modeled; IBISWorld; Pub 2025/26; Base 2025](https://www.ibisworld.com/industry-statistics/number-of-businesses/seo-internet-marketing-consultants-united-states/). US digital advertising agencies: 87,197 (2025, +16.3%) and 100,202 (2026 estimate) — [ANALYST; IBISWorld](https://www.ibisworld.com/united-states/number-of-businesses/digital-advertising-agencies/5889/). Some IBISWorld pages showed placeholder values; the sums are modeled, not census counts. Worldwide counts not found.
- Semrush (primary company results, FY2025): about 108,000 paying customers at year-end 2025, down ~8% from ~117,000; ARR $471.4M (+15%); ARR per paying customer $4,369 (+24%); customers paying >$50K a year grew >74%. Adobe announced an acquisition in Nov 2025, expected to close H1 2026 (close not verified) — [PRIMARY; Semrush/BusinessWire; Pub Mar 2026; Base FY2025](https://www.businesswire.com/news/home/20260302904076/en/Semrush-Announces-Fourth-Quarter-and-Full-Year-2025-Financial-Results).

**Developers**
- SlashData: 48.4M developers worldwide as of Q3 2025 — [ANALYST; SlashData; Pub 2025/26; Base Q3 2025](https://www.slashdata.co/developer-population). Early-2025 estimate 47.2M, of which 36.5M professional — [AGG relaying SlashData; Quashbugs](https://quashbugs.com/blog/software-development-statistics). JetBrains revised to ~19.6M professional developers (2024) and Evans Data estimated 27M (2024); different definitions — [JetBrains Research; Pub 2025; Base 2024](https://blog.jetbrains.com/research/2025/01/global-developer-population-2024/).
- Stack Overflow 2025 survey: 49,009 responses, 177 countries, fielded May 29 to Jun 23, 2025; skews to engaged users — [PRIMARY; Stack Overflow; Pub 2025](https://survey.stackoverflow.co/2025/methodology/). No scraping/automation share published in what I saw.

**Demand-side proof points (paying accounts at the vendors themselves)**
- Bright Data: >$300M ARR in 2025, growing >50% YoY, >20,000 customers — [VENDOR-CLAIM/press; Calcalist; Pub 2025/26; Base 2025](https://www.calcalistech.com/ctechnews/article/sjeyg2ezwe) and [Bright Data about page](https://brightdata.com/about).
- Oxylabs: $350M ARR, $130M raise from Warburg Pincus at a $3.6B valuation (date not shown in snippet); customer claim "350,000 technology teams" (likely a usage/account count, ambiguous), while a Bright Data marketing page cites ~2,000 Oxylabs customers (promotional, dated, discount it) — [VENDOR-CLAIM/press; TechFundingNews](https://techfundingnews.com/oxylabs-130m-warburg-pincus-3-6b-valuation/), [Entrepreneur](https://www.entrepreneur.com/business-news/tech/oxylabs-takes-130-million-to-accelerate-data-infrastructure-ambitions-in-the-ai-agent-era).
- Apify: $27M ARR, >25,000 customers, 46,000 active developers (Nov 2025 press release); earlier interview said $25M ARR, >15,000 customers, 40,000 developers — [VENDOR-CLAIM; Apify via NatLawReview; Pub Nov 2025](https://natlawreview.com/press-releases/apify-bets-1m-independent-developers-building-ais-missing-tools), [Cerebral Valley](https://cerebralvalley.beehiiv.com/p/apify-is-building-the-infrastructure-for-ai-s-data-problem).
- Zyte: revenue $25M (Oct 2023, CEO-sourced; DATED); other estimates conflict ($15M to $25M Similarweb; 2021 $20M CB Insights); no official customer count found — [AGG; Latka](https://getlatka.com/companies/zyte).
- ScraperAPI page title says it "has acquired Traject Data" (consolidation signal; date and terms not seen) — [vendor page](https://www.scraperapi.com/?p=10637).

### Inferences
- [CALC] Paying-account pool at Bright Data + Oxylabs-small-estimate + Apify is on the order of 20,000 + 25,000 (+ Oxylabs, unknown) = 45,000+ accounts before de-duplication; against 25M+ stores and ~48M developers, the realistic buyer universe for scraping tools is under 1% of nominal "stores/developers" counts. Use accounts-with-recurring-data-need as the base, not store counts.
- [CALC] Blended revenue per account: Bright Data $300M / 20,000 = ~$15,000; Apify $27M / 25,000 = ~$1,080 (or $25M / 15,000 = ~$1,670); Semrush $4,369 reported. Oxylabs is not computable (denominator ranges 2,000 to 350,000 gives $175K to $1,000).
- [CALC] Vendor-reported ARR (Bright Data $300M + Oxylabs $350M + Apify $27M + Zyte ~$25M DATED) is ~$0.7B, i.e. 50% to 70% of the $1.0B to $1.34B "web scraping market" analyst figures (Question 3 below), which suggests those analyst numbers are either low or define scope narrowly; proxy revenue is probably embedded in vendor ARR.
- SEO agencies are a very large but tiny-ticket segment (average 2 employees); the number that matters is the subset that buys scraped/AI-visibility data rather than all agencies.
- Alt-data is a high-ACV niche: surveys imply $0.5M to $2.5M per buyer on all alt data, of which web-scraped feeds are only a share.

### Gaps
- E-commerce firms above $10M / $50M / $100M revenue (global, US, EU/UK, India): no figure found; Digital Commerce 360 only gives rank-based tiers. Not searched for EU/UK (Eurostat) or India (NASSCOM, government) counts.
- Quick-commerce, food-delivery, ride-hailing platforms and marketplaces counts: not searched/found.
- CPG/brand counts above revenue thresholds and vendor customer claims (Profitero, Pricefx, Competera, Prisync, Wiser, DataWeave, Intelligence Node, Skuuudle): query not run (budget exhausted).
- Fintech, insurance, lending, travel/OTA, real estate, recruiting, market-research/consulting counts: not searched.
- Number of hedge funds using alt data as a firm count (Neudata/Eagle Alpha): not found, only dollars and survey percentages.
- Stanford AI Index / Crunchbase / PitchBook count of AI companies and AI-agent companies, AI labs that need web data: not found.
- Ahrefs, HubSpot, BrightEdge customer counts; CMO counts; brands with $1M+/$10M+ digital marketing spend: not found.
- Share of developers doing scraping/automation: not found.
- Regional splits for EU/UK/India: essentially absent in this note (Amazon/Shopify US-heavy figures only).

---

## 2. Current public pricing for web-data and AI-data tools (normalized)

### Takeaway
Entry plans cluster at $19 to $99 a month; unit economics fall from roughly $3 to $4 per 1,000 pages at hobby tiers to $0.60 to $1.50 per 1,000 for simple pages at scale, and to $0.06 to $0.65 per 1,000 for the easiest HTTP-only pages on Zyte's committed tiers. Hard (browser-rendered, anti-bot) pages cost $1 to $16 per 1,000 on Zyte. Browser infrastructure for agents is priced per browser-hour ($0.02 to $0.24 marginal) and AI-visibility trackers cost roughly $1.2 to $2.0 per prompt per month. All prices below were read through third-party aggregators or search snippets; I could not open any vendor pricing page.

### Cited Findings

**Scraping APIs and unblockers**
- Firecrawl [VENDOR page via AGG; Pub 2026]: Free 1,000 credits; Hobby $19/mo ($16 annual) for 5,000 credits; Standard $99/mo ($83 annual) for 100,000; Growth $399/mo ($333 annual) for 500,000; Scale $749/mo ($599 annual) for 1,000,000; Enterprise custom. Scrape/crawl = 1 credit/page; search = 2 credits per 10 results; unused credits generally do not roll over — [Firecrawl pricing](https://www.firecrawl.dev/pricing), [Flexprice](https://flexprice.io/pricing-index/firecrawl), [ScrapeGraphAI](https://scrapegraphai.com/blog/firecrawl-pricing), [Proxidize](https://proxidize.com/blog/firecrawl-pricing/). Sources disagree on some tier prices and the free allotment (an older teardown cited 500 free credits).
- [CALC] Firecrawl cost per 1,000 pages (monthly billing): Hobby $3.80; Standard $0.99; Growth $0.80; Scale $0.75; annual billing $3.20 / $0.83 / $0.67 / $0.60. Search at Standard is ~$1.98 per 1,000 searches of 10 results.
- Bright Data [AGG snapshot read 14 Oct 2026; Pub 2026]: SERP API and Web Unlocker pay-as-you-go $1.50 per 1,000 requests; Scale plan $499/mo with 380,000 requests then $1.30 per 1,000; 5,000 free SERP records a month — [Dupple](https://dupple.com/pricing/bright-data). Other sources show older or lower request prices ($1 per 1,000 for several APIs; ~$3 per 1,000 for Web Unlocker) — [Activepieces](https://www.activepieces.com/blog/bright-data-pricing-proxies-apis-and-datasets-2026), [Proxidize](https://proxidize.com/blog/bright-data-pricing/), [Bright Data pricing](https://brightdata.com/pricing). Residential proxies: sources conflict ($4/GB promo off $8 list; ~$8.40 pay-as-you-go falling to ~$3.00 committed; $2.50 promo; $5 to $15 range) — [Casrai](https://www.casrai.org/guides/bright-data-pricing), [Use-Apify](https://use-apify.com/blog/bright-data-pricing-guide-2026). Best-supported request price: $1.50 per 1,000.
- [CALC] Bright Data Scale effective rate: $499 / 380 = ~$1.31 per 1,000 requests; annualized $5,988.
- Oxylabs [AGG + vendor page; Pub 2026]: Web Scraper API Amazon $0.50, Google $1.00, other targets $1.15 per 1,000 results (no JS); JS-rendered $1.25 to $1.35; plans from $49/mo — [Oxylabs Amazon API page](https://oxylabs.io/products/scraper-api/ecommerce/amazon-api), [Oxylabs pricing](https://oxylabs.io/pricing). Residential: $8/GB pay-as-you-go (1 GB minimum top-up); subscriptions Starter $30 for 5 GB ($6/GB), Basic $100 for 20 GB ($5), Advanced $500 for 125 GB ($4), Corporate $2,500 for 1 TB ($2.50) — [Proxidize](https://proxidize.com/blog/oxylabs-pricing/), [Oxylabs blog](https://oxylabs.io/blog/new-proxy-pricing-plans). Official Web Scraper API page only partially captured.
- Zyte API [VENDOR docs via search; Pub 2026]: five difficulty tiers each for HTTP and browser requests. Pay-as-you-go HTTP ~$0.13 to $1.27 per 1,000; browser-rendered ~$1.01 to $16.08 per 1,000. Monthly commitments $100/$200/$500 (a $350 tier appears on a landing page; unconfirmed). At $500/mo: HTTP $0.06 to $0.61, browser $0.48 to $7.68 per 1,000. At $100/mo, HTTP tiers: $0.10 / $0.17 / $0.33 / $0.53 / $0.95. Enterprise custom — [Zyte API pricing docs](https://docs.zyte.com/zyte-api/pricing.html), [Zyte pricing](https://zyte.com/pricing).
- Decodo [AGG + vendor pages; Pub 2026]: Web Scraping API "from" $0.08 to $0.09 per 1,000 requests on vendor marketing pages; top self-serve Standard reported $0.14; elsewhere $0.50 per 1,000 standard and $1.00 with JavaScript; residential pay-as-you-go $4/GB, smallest plan $11.25 for 3 GB (~$3.75/GB), $2/GB only at the 1 TB, $2,000/mo tier — [Decodo products](https://decodo.com/products), [Decodo pricing](https://decodo.com/scraping/social-media/pricing), [Proxidize](https://proxidize.com/blog/decodo-pricing/), [HostAdvice](https://hostadvice.com/proxy-servers/decodo-review/), [Scrape.do](https://scrape.do/blog/decodo-alternatives/). A tester says default proxy_pool is premium, so unset requests bill at the higher rate.
- Apify [VENDOR page via AGG; Pub 2026]: Free $0 with $5 monthly usage; Starter $29 ($26 annual); Scale $199; Business $999 (plus pay-as-you-go); Enterprise custom; compute unit (1 GB RAM-hour) $0.20 on Free/Starter, $0.16 Scale, $0.13 Business (one guide gives $0.25 Starter/$0.20 Scale); annual billing saves 10%; unused prepaid usage expires monthly. A $39 Starter figure appeared in one guide only. No current proxy price seen (an older source: residential $13/GB, DATED) — [Apify pricing.md](https://apify.com/pricing.md), [Apify docs](https://docs.apify.com/account/subscriptions), [ScrapeGraphAI](https://scrapegraphai.com/blog/apify-pricing), [Automation Atlas](https://automationatlas.io/answers/apify-pricing-explained-2026/).
- ScrapingBee / ScraperAPI / ZenRows [AGG; Pub 2026]: entry ~$49/mo (ScrapingBee, 250,000 credits; ScraperAPI, 100,000 credits) and $69/mo (ZenRows). One tester (circa Apr 2026) put cost per 1,000 completed mid-tier pages at ~$3.90 (ScrapingBee), ~$4.48 (ZenRows), ~$8.49 (ScraperAPI); another table shows ~$1.49 / ~$1.40 / ~$2.90 with an unlabeled unit. ScraperAPI's own comparison claims 600,000 e-commerce requests for $299/mo (vendor claim). Credits are not comparable across vendors because JS rendering and premium proxies multiply credit use — [Thunderbit](https://thunderbit.com/blog/scrapingbee-review-hidden-costs), [Dev.to comparison](https://dev.to/agenthustler/web-scraping-api-pricing-compared-what-does-1-million-pages-actually-cost-in-2026-54h3), [ScraperAPI comparison](https://www.scraperapi.com/comparisons/zenrows-vs-scrapingbee/), [Toolradar](https://toolradar.com/guides/web-scraping-api-pricing-compared). I could not confirm which URL carries which number.

**Browser infrastructure for agents (per browser-hour)**
- Browserbase [VENDOR page via AGG; Pub 2026]: Free ($0, 1 hr, 3 concurrent); Developer $20/mo (100 hours, 25 concurrent, 1 GB proxy, 1,000 fetch calls, overage $0.12/hr); Startup $99/mo (500 hours, 100 concurrent, 5 GB proxy, 10,000 fetch calls, overage $0.10/hr); Scale custom (250+ concurrent) — [Browserbase plans docs](https://docs.browserbase.com/account/billing/plans), [Orb](https://www.withorb.com/pricing-atlas/browserbase), [TinyFish](https://www.tinyfish.ai/blog/browserbase-pricing). Allowances came from third-party pages updated Jun to Oct 2026.
- [CALC] Browserbase included-hour cost: Developer $20 / 100 = $0.20/hr; Startup $99 / 500 = $0.198/hr; marginal overage $0.10 to $0.12/hr.
- Browser Use Cloud [VENDOR page, last verified 3 Sep 2026]: browser session $0.02/hr; managed residential proxy $5/GB; agent step from $0.006 plus $0.01 task initialization; billing docs conflict ($0.06/hr pay-as-you-go, $0.03/hr business tier); free tier exists; enterprise negotiated — [Browser Use pricing](https://browser-use.com/pricing), [Browser Use billing docs](https://docs.browser-use.com/cloud/guides/billing), [pricing overview](https://docs.cloud.browser-use.com/pricing).
- Browserless [VENDOR page via AGG; Pub 2026]: unit-based (1 unit = up to 30 seconds of browser time); free tier 1,000 units and 2 concurrent browsers; third-party lists Prototyping $35/mo, Starter $200/mo, Scale $500/mo (another says $25 entry on annual billing); overage $0.0020 / $0.0017 / $0.0015 per unit; annual billing 30% off; self-hosted/private cloud under Enterprise — [Browserless pricing](https://browserless.io/pricing.md), [Activepieces](https://www.activepieces.com/blog/browserless-pricing-plans-and-overage-costs-2026.md), [Browserless unit-pricing blog](https://www.browserless.io/blog/unit-based-pricing).
- [CALC] Browserless at 120 units per hour: $0.24/hr at $0.0020 per unit, $0.18/hr at $0.0015.

**AI search / retrieval APIs**
- Exa [VENDOR docs via AGG; Pub 2026]: ~$7 per 1,000 searches (10 results); an Oct 2026 page lists $4 (lite), $7 (auto), $12 (deep-lite/deep) per 1,000; new accounts get $20 free credits (~2,800 searches) and $10 monthly free credit (another source says 20,000 requests/mo, conflicting) — [Exa pricing docs](https://exa.ai/docs/reference/pricing), [Exa changelog](https://exa.ai/docs/changelog/pricing-update.md), [cloro.dev](https://cloro.dev/comparisons/exa-alternatives/).
- Tavily [AGG; Pub 2026]: $0.008 per credit pay-as-you-go; paid plans from $30/mo for 4,000 credits; basic search 1 credit, advanced 2; free 1,000 credits/mo — [Costbench](https://costbench.com/compare/exa-vs-tavily/), [ColdIQ](https://coldiq.com/blog/tavily-pricing).
- [CALC] Tavily $8 per 1,000 basic searches ($16 advanced); the $30 plan implies $7.50 per 1,000 credits.

**AI visibility / GEO trackers**
- Otterly.AI: Lite $29/mo (15 prompts; ChatGPT, Google AI Overviews, Perplexity, Copilot); $189/mo (100 prompts); $489/mo (400 prompts) — [AGG; GTM8020; Pub 2026](https://www.gtm8020.com/blog/ai-visibility-tool-pricing), [PCTechMag](https://pctechmag.com/?p=100779). Another source says 100 extra prompts for $99/mo.
- Peec AI: entry $95/mo ($80 annual) for 50 prompts across 3 engines chosen from 7; reported higher tiers $245 (150 prompts) and $495 (350 prompts); one source lists EUR 89/mo minimum — [AGG; Rework](https://resources.rework.com/tools/aeo-ai-visibility/profound-vs-peec-ai), [Sacra](https://sacra.com/chat/h/12dd97c8-1a2f-462c-b0ec-d762338ada9d/), [G2 comparison](https://www.g2.com/compare/peec-ai-vs-profound-vs-otterlyai).
- Profound: earlier entry $99/mo for 50 prompts; one source reports that in mid-Sept 2026 it removed self-serve Starter ($99) and Growth ($399) plans for brands, leaving a free trial and custom Enterprise — [AGG; eClincher](https://www.eclincher.com/articles/profound-alternatives-8-ai-visibility-tools-after-profounds-pricing-change), [Dupple review](https://dupple.com/learn/profound-review).
- Ahrefs Brand Radar: TechRadar lists "Brand Radar AI starting at $199/month" as an optional add-on; Ahrefs pricing pages (cached) show usage tiers of $50/mo (+2,500 checks), $100/mo (+7,000), $250/mo (+25,000); also sold standalone. The two descriptions conflict and TechRadar may be outdated — [TechRadar review, Pub 2026](https://www.techradar.com/reviews/ahrefs), [Ahrefs pricing](https://ahrefs.com/pricing?).
- [CALC] Cost per tracked prompt-month: Otterly $1.93 (29/15), $1.89 (189/100), $1.22 (489/400); Peec $1.90 (95/50), $1.63 (245/150), $1.41 (495/350); former Profound Starter $1.98 (99/50).
- Semrush AI add-on pricing: NOT found (see Gaps).

### Inferences
- Pricing is converging on a per-successful-request model at $0.50 to $1.50 per 1,000 for generic pages; the premium is for difficult targets ($5 to $16 per 1,000 on Zyte browser tiers) and for proxies ($2.50 to $8 per GB). Per-1,000 compares poorly across vendors because credit multipliers hide the true cost.
- AI-agent browser time is the fastest-deflating unit: $0.02 to $0.24 per hour across Browser Use, Browserless and Browserbase marginal rates, versus $0.20 effective on Browserbase subscription tiers.
- AI-visibility tooling is priced per tracked prompt at ~$1.2 to $2 per prompt-month; Profound's retreat from self-serve to enterprise (Sept 2026, one source) suggests the SMB tier is crowded and the economic value is in enterprise/agency contracts.

### Gaps
- Not opened: any vendor's own pricing page or enterprise tier (WebFetch blocked for firecrawl.dev, scrapingbee.com, scraperapi.com, zenrows.com, apify.com, browserbase.com).
- ScrapingBee, ScraperAPI, ZenRows: no confirmed official tier-by-tier price/credit/multiplier tables; per-1,000 figures are third-party and conflicting.
- Apify per-page costs and current proxy price; Apify Actor-level (pay-per-result) pricing not captured.
- Bright Data and Oxylabs enterprise/dataset pricing (per-record datasets) not captured.
- Semrush AI Visibility Toolkit / AI add-on price, Peec/Otterly/Profound official pages: not captured.
- Profound's mid-Sept 2026 plan removal rests on one third-party source.

---

## 3. Typical annual contract values (ACV) and spend per customer; market-size anchors

### Takeaway
No observed contract-value data (Vendr medians, vendor ACV disclosures) was captured. What exists: blended revenue per account (Bright Data ~$15K, Apify ~$1.1K to $1.7K, Semrush $4.4K), list-price ladders that imply SMB at ~$0.2K to $2.4K, mid-market at ~$5K to $12K, and alt-data buyers spending $0.5M to $2.5M a year in total (all alt data, not scraping). Analyst "web scraping market" estimates are $1.0B to $1.34B for 2025, but vendor-reported ARR already sums to ~$0.7B.

### Cited Findings
- Blended ARR and customers (see Question 1): Bright Data >$300M ARR / >20,000 customers; Apify $27M / >25,000; Semrush $471.4M / ~108,000 (ARR per paying customer $4,369; >$50K customers +74%) — sources in Question 1.
- Analyst market sizes: web scraping $1.34B (2025) to $1.56B (2026) to $3.49B (2031) — [ANALYST; Mordor Intelligence via Research and Markets; Pub 2026](https://www.researchandmarkets.com/reports/6260755/web-scraping-market-share-analysis-industry); $0.99B (2025) to $1.17B (2026) — [ANALYST; The Business Research Company; Pub 2026](https://www.thebusinessresearchcompany.com/report/web-scraping-market-report); "AI-driven web scraping" $8.24B (2025) to $10.2B (2026) — [ANALYST; TBRC; Pub 2026](https://www.thebusinessresearchcompany.com/report/artificial-intelligence-ai-driven-web-scraping-market-report) (scope is far wider and I regard it as an outlier); web scraping services $513M (2025) — [ANALYST; Market Research Ltd via MarketResearch.com](https://www.marketresearch.com/LP-Information-Inc-v4134/Global-Web-Scraping-Services-Growth-44922647/); alt-data $4.9B in 2023 (DATED, via Apify) — [Apify report](https://blog.apify.com/state-of-web-scraping/). A secondary aggregator concludes software market ~$1.0B to $1.3B growing 13% to 18% a year — [AGG; Konabayev](https://konabayev.com/blog/web-scraping-statistics-2026/).
- Alt-data spend per buyer: 84% of surveyed funds spend $500K to $2.5M a year on alt datasets (Exabel/BattleFin 2026); more than two-thirds have budgets above $1M (Lowenstein 2025) — sources in Question 1.
- Apify platform usage: API calls grew from 3.6B to 6.8B in under two years — [VENDOR-CLAIM; Apify blog; Pub 2025](https://blog.apify.com/api-growth/).

### Inferences
- [CALC] List-price ladders imply annual ACV (not observed contracts): SMB/hobbyist ~$228 (Firecrawl Hobby $19x12) to ~$1,188 (Firecrawl Standard $99x12, Bright Data PAYG small), up to ~$2,400 ($199/mo AI-visibility add-ons or Apify Scale); mid-market ~$4,800 to ~$12,000 (Firecrawl Growth $399/mo = $4,788; Bright Data Scale $499/mo = $5,988; Zyte $500/mo minimum = $6,000; Firecrawl Scale $749/mo = $8,988; Apify Business $999/mo = $11,988); enterprise above that, custom, typically driven by data-feed or multi-million-request commitments but UNVERIFIED here.
- [CALC] Bright Data's blended ~$15K per customer versus a $6K mid-tier list ACV implies a heavy tail of enterprise accounts above $100K; the long tail of self-serve accounts pulls the mean down. Apify's ~$1.1K to $1.7K blended figure sits at SMB/developer level.
- AI-visibility ACV: self-serve ~$350 to $6,000 per year (Otterly $29 to $489/mo, Peec $95 to $495/mo); Semrush's customer base averages $4.4K a year ARR with a rising $50K+ cohort; true enterprise AI-visibility ACV not found.
- [CALC] A bottom-up sizing check: 45,000+ accounts x ~$1K to $15K blended = $0.045B to $0.7B, bracketing the vendor-reported ARR sum and the analyst $1B to $1.3B range.

### Gaps
- Vendr/Spendflo-style median contract values for Bright Data, Zyte, Oxylabs, Apify: Vendr page appears in results (https://www.vendr.com/marketplace/bright-data) but I did not capture its numbers; the query was blocked by the search budget.
- Bright Data/Oxylabs enterprise averages, Apify spend per customer by tier, vendor ARPU claims beyond the blended figures above.
- ACVs by segment (SMB/mid/enterprise) for AI visibility products and for data-feed products: no observed data.

---

## 4. Build vs buy and in-house cost of scraping

### Takeaway
Most scraping teams still build: in the Apify / Web Scraping Club survey (Dec 2025, expert-skewed sample), 46.7% rely only on internal code and 41.7% combine internal and external tools, while proxy usage and spend are rising for most respondents. I found no per-engineer, headcount or maintenance-share numbers.

### Cited Findings
- 46.7% of professionals rely exclusively on internal code; 41.7% combine internal and external tools; 65.8% report increased proxy usage; 58.3% say proxy spend rose year over year; 45.8% use AI in scraping, 54.2% do not. Survey ran Dec 2025 among Apify and Web Scraping Club communities; self-reported, skewed to experts — [PRIMARY survey; Apify and The Web Scraping Club; Pub 2026; Base Dec 2025](https://blog.apify.com/web-scraping-report-2026/) (PDF: [Apify report](https://get.apify.com/hubfs/apify-state-of-web-scraping-report-2026.pdf); proxy post: [Apify proxies](https://blog.apify.com/web-scraping-proxies/)).
- Zyte's 2026 Web Scraping Industry Report ("The age of fast-forward web data") is an industry report, not a survey; Zyte's CEO says it argues in-house scraping infrastructure is becoming "economically irrational" (VENDOR claim). Zyte blog: BI teams spend up to 60% of time on data wrangling; one major bot-mitigation vendor shipped >25 version changes in 10 months; Fashion is the hardest vertical, with 57% of sites needing Moderate-or-harder infrastructure — [VENDOR; Zyte; Pub 2026](https://www.zyte.com/blog/future-of-web-scraping-2026-industry-report/), [Zyte report page](https://www.zyte.com/whitepaper-ebook/2026-web-scraping-industry-report/), [Zyte SOWA interview](https://zyte.com/blog/sowa-interview-theresia-tanzil/).
- Zyte "State of Web Access 2026" (an audit, not a survey): 24,898 websites, 230 countries, 216,327 site audits, 110 industries; anti-bot adoption only 18.5% of sites; requests came from data-centre IPs — [VENDOR; Zyte; Pub 2026](https://www.zyte.com/sowa/2026/methodology).
- Oxylabs and Bright Data build-vs-buy survey statistics: not captured.

### Inferences
- [CALC] If the two categories are exhaustive, ~11.6% (100 - 46.7 - 41.7) use external tools only; ~88% use some in-house code. This is an expert-skewed sample, so true buy share across all companies is probably higher than this; do not use 88% as a population estimate.
- Rising proxy spend (58% of respondents) and anti-bot churn support a "maintenance tax" argument, but no hard hours/FTE data was found, so a build-cost model needs an external salary assumption.

### Gaps
- Engineer headcount per scraping team, maintenance share of engineering time, proxy spend per company, and in-house cost per 1,000 pages: not found (Zyte's PDF text was mostly cover/table of contents; I never opened the Apify PDF).
- Oxylabs and Bright Data surveys: not captured.

---

## 5. Headwinds: anti-bot, AI-crawler blocking and bot traffic

### Takeaway
Bots are now the majority of web traffic (53% in 2025 per Imperva/Thales), most AI-crawler traffic is for training, and Cloudflare has made AI-crawler blocking a default for new domains with a pay-per-crawl/pay-per-use layer. This raises per-page cost for scrapers and reshapes AI-data demand toward licensed/paid access. Zyte's audit, however, found anti-bot on only 18.5% of 24,898 sites.

### Cited Findings
- Automated traffic was >53% of all web traffic in 2025 (51% in 2024); bad bots 40% (37% prior year); benign automation 13%; more than 10% of AI fetcher sessions and nearly 9% of AI crawler sessions trigger bad-bot rules; AI-driven bot attacks up 12.5x YoY; APIs absorbed 27% of bot attack traffic — [PRIMARY; Imperva/Thales Bad Bot Report 2026; Pub Apr/May 2026; Base 2025](https://www.imperva.com/blog/bad-bot-report-2026-bots-agentic-age/), [Help Net Security](https://www.helpnetsecurity.com/2026/04/30/thales-ai-driven-bot-traffic-rise-report/). AI-specific percentages are from secondary coverage.
- Cloudflare: new domains block AI crawlers by default (announced Jul 2025); one source says Training and Agent crawlers are blocked by default on ad-carrying pages for newly onboarded domains from 15 Sep 2026; Pay per Crawl remained in closed beta as of Aug 2026; sources conflict on whether it was replaced by a citation-linked "Pay Per Use" model on 1 Jul 2026 — [Cloudflare blog crawl-to-click](https://blog.cloudflare.com/crawlers-click-ai-bots-training/), [Press Gazette](https://pressgazette.co.uk/platforms/cloudflare-says-bot-blocking-is-fueling-publisher-ai-deals/), [IT Brief](https://itbrief.com.au/story/cloudflare-tightens-ai-crawler-controls-for-publishers), [PPC Land](https://ppc.land/crawl-to-referral-ratio/), [TechCrunch Jul 2025](https://techcrunch.com/2025/07/01/cloudflare-launches-a-marketplace-that-lets-websites-charge-ai-bots-for-scraping/).
- Cloudflare: 52% of crawler requests were for AI training as of Jun 2026, up from 22% in spring 2025 — [PRIMARY; Cloudflare; Pub 2026](https://blog.cloudflare.com/agentic-internet-bot-report/) (number-to-URL mapping approximate).
- Crawl-to-referral ratios: Google ~9.4 to 14 crawls per referral; OpenAI ~1,600 to 1,700; Anthropic ~70,900 to 73,000; a Jul 2026 dashboard range of ~118 to ~50,000 (figures differ by source and date) — [PRIMARY; Cloudflare Radar](https://blog.cloudflare.com/ai-search-crawl-refer-ratio-on-radar), [PPC Land](https://ppc.land/crawl-to-referral-ratio/).
- Amazon amended its Business Solutions Agreement effective 4 Mar 2026 requiring AI agents to identify themselves when accessing its services — [AGG; eMarketer](https://www.emarketer.com/content/perplexity-comet-amazon-ai-shopping-agents-ruling).

### Inferences
- The market splits: low-defence sites (81.5% without anti-bot per Zyte's audit) remain cheap to scrape; high-value targets (retail, travel, social) concentrate anti-bot spend, which supports premium unblocker pricing ($1 to $16 per 1,000) and managed-service demand.
- Cloudflare default-blocking primarily shrinks free/cheap training-data collection and pushes AI labs to licensed or paid routes; it is less relevant to price-intelligence scraping of retailers.

### Gaps
- robots.txt adoption rates (share of top sites blocking GPTBot/ClaudeBot): query not run.
- Akamai, HUMAN, DataDome market-share/customer figures; CAPTCHA arms-race metrics: not searched.
- Primary Cloudflare data on the share of websites that block AI bots (a summary said none found): not located.

---

## 6. Headwinds: litigation and regulation

### Takeaway
Courts so far have mostly not stopped scraping of public pages (Meta and X v. Bright Data, Google v. SerpApi's DMCA claims dismissed), but they leave live risk for agent access behind logins and for copyright/DMCA/contract claims; the Amazon v. Perplexity injunction was won then vacated on appeal. The largest financial signal is the $1.5B Anthropic settlement over pirated training data, which pushes AI buyers toward clean, licensed sources.

### Cited Findings
- Meta v. Bright Data (N.D. Cal., Judge Edward Chen): Jan 2024 summary judgment for Bright Data that logged-off scraping of public data and its sale did not breach Meta's terms; Meta dropped remaining claims and waived appeal (Feb 2024); district-level ruling, not binding precedent — [TechCrunch Jan 2024](https://techcrunch.com/2024/01/24/court-rules-in-favor-of-a-web-scraper-bright-data-which-meta-had-used-and-then-sued), [TechCrunch Feb 2024](https://techcrunch.com/2024/02/26/meta-drops-lawsuit-against-web-scraping-firm-bright-data-that-sold-millions-of-instagram-records/), [Fenwick/FBM](https://www.fbm.com/raven-quesenberry/publications/major-decision-affects-law-of-scraping-and-online-data-collection-meta-platforms-v-bright-data/).
- X Corp. v. Bright Data (N.D. Cal., Judge Alsup): dismissed May 2024 (warned of "information monopolies"); later allowed amended server-impairment theory but not the misappropriation-of-tweets claim; current status unconfirmed — [CNBC May 2024](https://www.cnbc.com/2024/05/10/elon-musks-x-loses-lawsuit-against-bright-data-over-data-scraping.html), [MediaPost](https://www.mediapost.com/publications/article/401510/judge-allows-x-corp-to-revive-scraping-battle-wit.html).
- Google v. SerpApi (N.D. Cal., No. 4:25-cv-10826-YGR, Judge Yvonne Gonzalez Rogers): Jul 2026 dismissal of DMCA 1201 claims for results without copyrighted content (no leave to amend), with 21 days to amend the surviving theory; a later report says a Nov 2026 order granted SerpApi's motion to dismiss in full; commentators stress it is not a ruling that scraping is lawful; dates and sequence conflict across sources, so check the docket — [Search Engine Journal](https://searchenginejournal.com/court-dismisses-googles-dmca-claims-against-serpapi/583033), [The Next Web](https://thenextweb.com/news/google-serpapi-dmca-scraping-lawsuit-dismissed), [PPC Land](https://ppc.land/google-faces-21-day-deadline-to-save-its-dmca-case-against-serpapi/), [CourtListener docket](https://storage.courtlistener.com/recap/gov.uscourts.cand.461513/gov.uscourts.cand.461513.37.0.pdf).
- Reddit v. SerpApi, Oxylabs, AWMProxy and Perplexity (S.D.N.Y., No. 25-cv-08736, filed 22 Oct 2025): claims include unfair competition, unjust enrichment and copyright/DMCA; seeks injunction and damages; SerpApi and Oxylabs denied wrongdoing; 2026 status NOT found — [Bloomberg Law](https://news.bloomberglaw.com/business-and-practice/reddit-sues-perplexity-others-over-alleged-data-scraping), [PBS NewsHour](https://www.pbs.org/newshour/nation/reddit-sues-ai-company-over-alleged-industrial-scale-scraping-of-its-users-comments), [Engadget](https://www.engadget.com/social-media/reddit-sues-perplexity-and-three-other-companies-for-allegedly-using-its-content-without-paying-205136436.html?src=rss).
- Amazon v. Perplexity (Comet agent; CFAA claim, N.D. Cal., Judge Maxine Chesney): preliminary injunction Mar 2026 barring Comet from password-protected Amazon accounts and requiring deletion of collected Amazon customer data; the Ninth Circuit later vacated it, reasoning that the Comet user, not Perplexity, accesses Amazon and that the equities favored Perplexity; case not closed; appellate date not captured — [Bloomberg Mar 2026](https://www.bloomberg.com/news/articles/2026-03-10/amazon-wins-court-order-blocking-perplexity-s-ai-shopping-bots), [GeekWire](https://www.geekwire.com/2026/03/10/judge-blocks-perplexitys-ai-bot-from-shopping-on-amazon-in-early-test-of-agentic-commerce/), [Engadget (vacated)](https://www.engadget.com/2230471/), [PYMNTS](https://www.pymnts.com/amazon/2026/amazon-injunction-could-change-the-future-of-agentic-commerce/).
- Bartz v. Anthropic (N.D. Cal.): Jun 2025 ruling (Judge Alsup) that training on lawfully acquired books is fair use but a permanent library of pirated copies is not; $1.5B class settlement given final approval on 20 Jul 2026 (Judge Araceli Martinez-Olguin): $101M attorneys' fees, $2.6M expenses; >91% of authors/publishers claimed — [Bloomberg Law](https://news.bloomberglaw.com/ip-law/anthropic-authors-1-5-billion-deal-receives-final-approval), [Globe and Mail](https://theglobeandmail.com/investing/markets/indices/DIVQ/pressreleases/3385094/judge-approves-a-1-5b-anthropic-settlement-over-pirated-books-used-to-train-the-claude-chatbot).
- EU AI Act GPAI Code of Practice (draft-stage descriptions from 2025; final text unchecked): signatories must make crawlers identify and honor machine-readable TDM opt-outs (robots.txt named), must not circumvent paywalls or other effective technical protections, must make reasonable efforts to exclude piracy domains, and must make reasonable efforts to learn whether third-party datasets respected robots.txt; voluntary but a recognized compliance route — [IAPP](https://iapp.org/news/a/the-eu-ai-act-and-copyrights-compliance), [Taylor Wessing Mar 2025](https://www.taylorwessing.com/en/insights-and-events/insights/2025/03/gpai-code-of-practice), [Bloomberg Law](https://news.bloomberglaw.com/states-of-play/eu-ai-act-guidelines-draft-hones-copyright-specifications).

### Inferences
- Net legal posture: public-data scraping by infrastructure vendors has survived the headline tests (Meta, X, Google DMCA); the risk has migrated to (a) agent access behind logins (Amazon/CFAA, where the appeal went to the agent), (b) DMCA anti-circumvention and contract/copyright theories (Reddit), and (c) training-data provenance (Anthropic $1.5B). That reshapes demand toward vendors who offer compliance (consent-based proxy networks, licensed data) rather than eliminating it.
- The EU AI Act code adds compliance cost for AI labs that crawl; the burden falls on crawler operators, not on price-intelligence buyers scraping retail prices.

### Gaps
- NYT v. OpenAI status and any 2026 fair-use rulings other than Bartz: query not run.
- India DPDP Act and Rules treatment of publicly available personal data/scraping: no relevant result; not covered.
- GDPR/ePrivacy enforcement on scraping (e.g., DPAs), LinkedIn cases (ProAPIs/Proxycurl etc.), hiQ legacy: not searched.
- Final EU GPAI code text and AI Act timelines (Aug 2025 / Aug 2026 obligations) not verified against primary EU sources.
- Reddit case and X v. Bright Data 2026 status unknown.

---

## 7. Counter-trends that shrink demand, and trends that raise it

### Takeaway
Evidence captured is mostly on the demand-raising side (AI funding, API call growth, rising proxy spend, bot traffic share); counter-trend evidence (official APIs/MCP servers, data-licensing marketplaces, llms.txt, agentic-commerce protocols) was NOT researched before the search budget ran out, except Cloudflare's pay-per-crawl/pay-per-use and Amazon's agent-identification rule.

### Cited Findings
- Demand-raising: AI venture funding $212B in 2025 (+85% YoY), H1 2026 record $510B for all startups — [Crunchbase via SiliconANGLE](https://siliconangle.com/?p=774530); 58.3% of surveyed scrapers raised proxy spend and 65.8% raised proxy usage — [Apify survey](https://blog.apify.com/web-scraping-report-2026/); Apify platform API calls 3.6B to 6.8B in under two years (URL-to-claim mapping approximate) — [Apify blog](https://blog.apify.com/api-growth/); a third-party summary (not traced to a primary source; unverified) says Zyte API request volume grew 130% YoY in 2025; the likely primary is Zyte's own year review — [Zyte 2025 review](https://www.zyte.com/blog/zyte-2025-review-year-of-locks-and-unlocks/), not opened; Bright Data growing >50% YoY on >$300M ARR — [Calcalist](https://www.calcalistech.com/ctechnews/article/sjeyg2ezwe).
- Demand-shrinking/reshaping: Cloudflare default AI-crawler blocking and pay-per-crawl/pay-per-use (Section 5); Amazon's rule that AI agents must identify themselves (Mar 2026) — [eMarketer](https://www.emarketer.com/content/perplexity-comet-amazon-ai-shopping-agents-ruling); Press Gazette headline: Cloudflare says bot blocking is fueling publisher AI deals (headline only, article body not seen) — [Press Gazette](https://pressgazette.co.uk/platforms/cloudflare-says-bot-blocking-is-fueling-publisher-ai-deals/).

### Inferences
- Demand growth is concentrated in AI-agent and AI-app use cases (browser-hour and search-API products), while mature price-intelligence/SEO use cases are stable-to-flat (Semrush paying customers fell ~8% in 2025 even as ARR per customer rose 24%).

### Gaps
- Official APIs / MCP servers from target sites, llms.txt adoption, agentic-commerce protocols (ACP, Google UCP/AP2) adoption, data-licensing marketplaces and deal values (Reddit-Google, News Corp-OpenAI, Microsoft publisher marketplace): searches not run; no figures captured.
- Quantified share of scraping demand at risk from licensing or official APIs: not available.
