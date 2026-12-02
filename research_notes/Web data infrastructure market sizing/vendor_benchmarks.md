# Vendor Benchmarks: Web Data / AI Data Infrastructure (as of 2 Dec 2026)

**Read this first (method and limits).**
- All figures below come from WebSearch result summaries. WebFetch and curl to every host were blocked (403 / ENOTFOUND under the session network policy), so I could not open any page, filing or press release. "Source" links are the pages the search tool attributed each claim to; I could not verify them by reading the page. Treat "reported" tags as "reported according to the search summary of that source".
- The shared web-search budget ran out after roughly 40 searches. Not covered: TELUS Digital, Invisible Technologies, Turing, Labelbox, the whole GEO/AEO category (Profound, Peec AI, AthenaHQ, Scrunch, Otterly, Evertune, Bluefish, Goodie, Semrush/Adobe, Similarweb, BrightEdge, Conductor), Steel.dev, Browserless, Hyperbrowser, Integuru, Parse.bot, Crawlbase. Pricing entry points were not collected for any vendor. Everything missing is listed under Gaps; nothing was invented to fill it.
- Tags: **R** = reported (company, filing or company-quoted press), **E** = estimate (third party). Confidence: **H** / **M** / **L**. "n/r" = not retrieved. Dates older than 2024 are marked **(dated)**. "ARR" for private firms is a self-declared run-rate, not GAAP revenue.
- No query contained any internal company detail.

---

## 1. Vendor-by-vendor benchmark table (funding, valuation, revenue/ARR, growth, headcount, customers)

### Takeaway
Only a handful of vendors disclose revenue: Bright Data (~$300M+ ARR) and Oxylabs ($350M ARR) in web data; UiPath, Appen and (via the press) Scale AI in public or semi-public form. Nearly every venture-backed AI-native vendor (Exa, Parallel, Firecrawl, Browserbase, Tavily, Browser Use, Kernel, TinyFish) has no company-reported revenue, so third-party estimates (Sacra, Latka) carry most of the bottom-up weight and are low to medium confidence.

### Cited Findings

#### Category 1: Web scraping, proxies, web data APIs, AI search APIs

| Vendor | Founded / HQ | Funding and last round | Revenue / ARR (value, as-of, tag, conf.) | Growth | Employees | Customers / entry price |
|---|---|---|---|---|---|---|
| **Bright Data** | n/r / Israel-linked ([Calcalist](https://www.calcalistech.com/ctechnews/article/sjeyg2ezwe)) | No outside round found in results. Only acquisition found: Market Beyond, Sep 2022 (dated), "tens of millions" ([TechRound](https://techround.co.uk/news/bright-data-to-launch-bright-insights-with-the-acquisition-of-top-ecommerce-digital-analytics-provider-market-beyond/)) | >$300M ARR, article date n/r (pre mid-2026); CEO projects $400M by mid-2026. **R** (company), conf **M** ([Calcalist](https://www.calcalistech.com/ctechnews/article/sjeyg2ezwe); [company blog](https://brightdata.com/blog/general/data-for-ai-is-fueling-massive-growth-at-bright-data)). Company also says "highly profitable"; no independent check | >50% YoY, **R**, conf M ([Calcalist](https://www.calcalistech.com/ctechnews/article/sjeyg2ezwe)) | 450+ (company, **R**, date n/r, [Bright Data](https://brightdata.com/about)); ~636 (Revelio Labs, Mar 2026, **E**, [Revelio](https://www.reveliolabs.com/companies/bright-data/employees/)); ~347 (LeadIQ, May 2026, **E**, [LeadIQ](https://www.leadiq.com/c/bright-data/5a1d9d3a23000053008d148b)) | Customers / pricing n/r |
| **Oxylabs** (Tesonet ecosystem) | 2015 / Lithuanian origin; Warburg release says HQ New York, 15+ offices ([TNW](https://thenextweb.com/news/oxylabs-130m-warburg-pincus-web-data-ai-agents); [Warburg Pincus](https://warburgpincus.com/2026/07/09/oxylabs-announces-130-million-investment-from-warburg-pincus/)) | Bootstrapped until **$130M from Warburg Pincus (Capital Solutions Founders Fund), 9 Jul 2026, at ~$3.6B valuation**; first outside investment ([Warburg Pincus](https://warburgpincus.com/2026/07/09/oxylabs-announces-130-million-investment-from-warburg-pincus/); [Entrepreneur](https://www.entrepreneur.com/business-news/tech/oxylabs-takes-130-million-to-accelerate-data-infrastructure-ambitions-in-the-ai-agent-era)) | **$350M ARR, Jul 2026, R (company), conf M**. Conflicting: Similarweb $25-50M ([Similarweb](https://similarweb.com/company/oxylabs.io), E, L, clearly stale/low); Dealroom range $100-500M ([Dealroom](https://dealroom.co/companies/oxylabs/), E); an AI summary site cites EUR 77.3M (2025) attributed to Lithuanian registry history via the FT, unverified, possibly one legal entity ([briefglance](https://briefglance.com/articles/the-unseen-harvesters-how-a-european-data-pipeline-is-fueling-the-autonomous-ai-boom), L) | n/r | n/r | 350,000+ customers and "dozens of Fortune Global 500" (R, Jul 2026, [Warburg Pincus](https://warburgpincus.com/2026/07/09/oxylabs-announces-130-million-investment-from-warburg-pincus/)); pricing n/r |
| **Zyte** | n/r / n/r | $3M debt financing Dec 2021 (dated) per trackers ([Latka](https://getlatka.com/companies/zyte)); StartupHub says $5M total ([StartupHub](https://www.startuphub.ai/startups/scrapinghub-now-zyte)) | $25M Oct 2023 (dated, **E**, L, [Latka](https://getlatka.com/companies/zyte)); $20M 2021 (dated, [CB Insights](https://www.cbinsights.com/company/scrapinghub)); $13.8M modeled (62% model confidence, [StartupHub](https://www.startuphub.ai/startups/scrapinghub-now-zyte)). No Companies House accounts retrieved; a new "Zyte Limited" (no. 16414127) was incorporated 28 Apr 2025 ([corpsignals](https://corpsignals.uk/companies/uk/zyte-ltd-16414127.html)) | n/r | ~218 (LinkedIn via Latka, Dec 2024, E, [Latka](https://getlatka.com/companies/zyte)); 217 ([PitchBook](https://pitchbook.com/profiles/company/89484-76)) | n/r |
| **Apify** | n/r / Czech Republic | ~$3M, Apr 2024, led by J&T Ventures with Reflex Capital; CB Insights total ~$3.2M over 7 rounds ([Vestbee](https://vestbee.com/blog/articles/czech-apify-secures-around-3-m); [CB Insights](https://www.cbinsights.com/company/apify/financials)). No 2025-26 round found | $7.5M revenue 2023 with ~$1M profit (**R**, CEO, dated, [Lupa.cz](https://www.lupa.cz/aktuality/scrapuji-vsichni-na-svete-cesky-obchod-s-roboty-pro-stahovani-dat-loni-vyvojarum-vyplatil-24-milionu/) reports EUR 6.7M for 2023); ~$13.3M for 2024 (**E**, L, [Latka](https://getlatka.com/companies/apify)) | 2023 to 2024 implied ~+77% on Latka estimate (E, L; my arithmetic) | n/r | Paid >$563K to community developers in Sep 2025 alone; $1M developer challenge to 31 Jan 2026 ([NatLawReview PR](https://natlawreview.com/press-releases/apify-bets-1m-independent-developers-building-ais-missing-tools)) |
| **Decodo** (ex-Smartproxy, Tesonet group) | 2018 per Decodo / Lithuania; rebranded Apr 2025 ([Retail Dive PR](https://www.retaildive.com/press-release/20250414-smartproxy-rebrands-to-decodo-a-new-era-of-web-data-solutions-1)) | n/r | $10-50M and, on the same profile, $1-10M (**E**, very low confidence, [LeadIQ](https://leadiq.com/c/decodo/601473bf411f372b406eb81f)) | n/r | ~133 (LeadIQ, Oct 2025, E); 130+ (Tesonet, Nov 2025, [Tesonet](https://tesonet.com/news/decodos-next-chapter-evolution-not-revolution/)); 100+ (company, [Decodo](https://decodo.com/about)) | n/r |
| **ScrapingBee** (acquired, see M&A) | n/r / France | Bootstrapped/TinySeed; sold to Oxylabs group Jun 2025 | >$5M annual revenue by late 2025 (**E**, M, [Proxyway](https://proxyway.com/reviews/scrapingbee-review)); company hit $1M ARR ~2.5 yrs after launch (dated, [ScrapingBee](https://scrapingbee.com/journey-to-one-million-arr)); "mostly bootstrapped to $5M ARR" ([First MRR](https://first-mrr.com/study/scrapingbee)) | n/r | "double digits" people (Proxyway) | n/r |
| **ScraperAPI** | n/r | Earlier acquired by SaaS.group (undated PR, likely pre-2023, dated; [PRNewswire](https://prnewswire.com/news-releases/fe-international-advises-scraperapi-in-acquisition-by-saasgroup-301111971.html)) | n/r | n/r | n/r | Reported to have acquired Traject Data, Oct 2026 ([IT Brief](https://itbrief.co.uk/story/scraperapi-buys-traject-data-to-expand-ai-web-data)); search tool flagged this as needing verification |
| **ZenRows** | 2021 / n/r | n/r | n/r | n/r | 23 ([Built In](https://www.builtinchicago.org/company/zenrows), date n/r, E) | n/r |
| **Firecrawl** | n/r / n/r | **Series B $75M, 22 Sep 2026**, led by Smash Ventures (also called Smash Capital), with YC, Altos, Nexus, Freestyle, Offline; valuation undisclosed; Dealroom shows $250-500M estimated range ([SiliconANGLE](https://siliconangle.com/2026/09/22/web-scraping-startup-firecrawl-closes-75m-investment/); [Firecrawl](https://www.firecrawl.dev/blog/introducing-alexandria-series-b); [Dealroom](https://dealroom.co/companies/firecrawl/)). One outlet says an SEC filing implies ~$82M gross ([RuntimeWire](https://runtimewire.com/article/scoop-firecrawl-raises-82m-after-its-14-5m-series-a-warm-up)). **Series A $14.5M, 19 Aug 2025**, led by Nexus; total $16.2M (company, [Firecrawl](https://www.firecrawl.dev/blog/firecrawl-v2-series-a-announcement); [TechCrunch](https://techcrunch.com/2025/08/19/ai-crawler-firecrawl-raises-14-5m-is-still-looking-to-hire-agents-as-employees)); PitchBook shows $17.6M, Jul 2025 ([PitchBook](https://pitchbook.com/profiles/company/497458-54)) | No company ARR. One outlet reads an SEC filing as implying ARR >$20M (**E**, L, single source, [RuntimeWire](https://runtimewire.com/article/scoop-firecrawl-raises-82m-after-its-14-5m-series-a-warm-up)). Profitable at Series A per CEO (as relayed by same outlet) | A Brazilian report says valuation rose >10x since prior round (E, L, [Startups.com.br](https://startups.com.br/negocios/rodada-de-investimento/firecrawl-levanta-r-400m-para-construir-a-biblioteca-da-ia-agentica/)) | n/r | 350,000+ developers and 48,000+ GitHub stars at Aug 2025 (R, [NatLawReview PR](https://natlawreview.com/press-releases/firecrawl-announces-145-million-series-funding-put-web-data-tap-ai-agents)) |
| **Diffbot** | n/r | ~$13M total, latest $10M Feb 2016 (dated, [Latka](https://getlatka.com/companies/diffbot)); PitchBook $15M ([PitchBook](https://pitchbook.com/profiles/company/54564-94)) | $3.1M Oct 2024 (E, L, [Latka](https://getlatka.com/companies/diffbot)); <$5M ([ZoomInfo](https://zoominfo.com/financial/diffbot/345932199)); $8M ([Prospeo](https://prospeo.io/c/diffbot-revenue)) | n/r | 35 (LinkedIn via Latka, Oct 2024); 31 ([yespress](https://yespress.io/diffbot)) | n/r |
| **Crawlbase** | n/r | n/r | n/r | n/r | n/r | n/r |
| **Octoparse** (Octopus Data) | 2016 / n/r; CEO Jerry Huang | $16.2M Series A led by CITIC Capital, Jan 2018 (dated); StartupHub total $15M ([Latka](https://getlatka.com/companies/octoparse); [StartupHub](https://www.startuphub.ai/startups/octoparse)) | $3M Oct 2021 (dated, Indie Hackers via Latka); ~$5.7M Nov 2024 (E, L, [ZoomInfo via Latka](https://getlatka.com/companies/octoparse)) | n/r | 22 (LinkedIn, Oct 2024, E); other sources 20-50 ([RocketReach](https://rocketreach.co/octoparse-octopus-data-inc-profile_b454976bfc9d7032)) | n/r |
| **Exa** | ~2021 ("five-year-old", [Bloomberg Law](https://news.bloomberglaw.com/private-equity/andreessen-backed-ai-search-startup-exa-valued-at-2-2-billion)) / n/r | **Series C $250M, 20 May 2026**, led by a16z, **$2.2B** ([SiliconANGLE](https://siliconangle.com/2026/05/20/exa-labs-raises-250m-2-2b-valuation-ai-search-tools); [Bloomberg Law](https://news.bloomberglaw.com/private-equity/andreessen-backed-ai-search-startup-exa-valued-at-2-2-billion)). **Series B $85M, Sep 2025**, led by Benchmark with Lightspeed, YC, NVentures, **$700M** ([Exa](https://exa.ai/blog/announcing-series-b); [SiliconANGLE](https://siliconangle.com/2025/09/03/nvidia-backs-85m-round-ai-search-startup-exa/)). CB Insights dates Series B 28 Feb 2025 (conflict, [CB Insights](https://www.cbinsights.com/company/metaphor-1/financials)). One aggregator's "$2.5B at $22B" is a units error | **$100M annualized, Sep 2026 (E, Sacra, L-M)**, up from $14M end-2025 ([Sacra](https://sacra.com/c/exa/)); $10M annualized at Series B, "11x YoY" (E, [Sacra](https://sacra.com/research/exa-at-10m-growing-11x-yoy)) | ~7x in 9 months (end-2025 to Sep 2026) on Sacra estimates | n/r | n/r |
| **Tavily** (acquired by Nebius) | n/r / Israel ([Globes](https://en.globes.co.il/en/article-1001534602)) | ~$25M total raised per Sacra ([Sacra](https://sacra.com/research/tavily); round detail not retrieved). Acquired Feb 2026, see M&A | ~$10M ARR pre-deal (E, L-M, [Sacra](https://sacra.com/research/tavily)). Same page implies ~$2.8M 2025 revenue from its 98x multiple (my arithmetic) | n/r | n/r | Fortune 500 and "top AI companies" (R, [Nebius](https://nebius.com/newsroom/nebius-announces-agreement-to-acquire-tavily-to-add-agentic-search-to-its-ai-cloud-platform)) |
| **Jina AI** (acquired by Elastic) | n/r | Acquisition completed 9 Oct 2025, price undisclosed | n/r | n/r | n/r | CEO Han Xiao became Elastic VP of AI ([Elastic IR](https://ir.elastic.co/News--Events/news/news-details/2025/Elastic-Completes-Acquisition-of-Jina-AI-a-Leader-in-Frontier-Models-for-Multimodal-and-Multilingual-Search/default.aspx)) |
| **Parallel Web Systems** | n/r / n/r (founder Parag Agrawal) | **Series B $100M, 28-29 Apr 2026**, led by Sequoia, **$2B** ([TechCrunch](https://techcrunch.com/2026/04/29/parallel-web-systems-hits-2b-valuation-five-months-after-its-last-big-raise/); [Parallel](https://parallel.ai/blog/series-b.md)). **Series A $100M, Nov 2025, $740M** ([Sacra](https://sacra.com/c/parallel/)). Total $230M per company blog; $260M per [multiples.vc](https://multiples.vc/private-comps/parallel) (conflict) | No company revenue. $1.3M for 2025 (Latka, unconfirmed) and ~$3.3M ([Prospeo](https://prospeo.io/c/parallel-web-systems-revenue)): both E, very low confidence, almost certainly understated | Valuation $740M to $2B in ~5 months ([Parallel](https://parallel.ai/blog/series-b.md)) | n/r | Clay, Harvey, Notion, Opendoor named ([Sacra](https://sacra.com/research/parallel)) |
| **Spider.cloud** | 2023 / n/r | No funding found ([LinkedIn](https://linkedin.com/company/spider-cloud)) | n/r | n/r | 2-10 (LinkedIn) | n/r |

#### Category 2: Browser automation, web agents, workflow automation

| Vendor | Founded / HQ | Funding and last round | Revenue / ARR | Growth | Employees | Customers / price |
|---|---|---|---|---|---|---|
| **Browserbase** | ~2023 ([Taskade](https://www.taskade.com/blog/history-of-browserbase.md)) / n/r | **Series B $40M, 17 Jun 2025**, Notable Capital lead, CRV and Kleiner Perkins, **~$300M** ("reported", [SiliconANGLE](https://siliconangle.com/2025/06/17/browserbase-reels-40m-browser-automation-tools)); Series A $21M Nov 2024 (CRV, Kleiner) ([Dealroom](https://app.dealroom.co/news/feed/browserbase-raises-21m-for-web-automation)); total $67.5M ([Sacra](https://sacra.com/c/browserbase)) / $67.91M ([Forge](https://forgeglobal.com/browserbase_ipo/)). CB Insights dates Series B Apr 2025 (conflict). An agentmarketcap.ai post claims a "$27M" raise in Apr 2026 ([link](https://agentmarketcap.ai/blog/2026/04/06/browserbase-27m-series-a-headless-browser-cloud-web-browsing-agents)); I could not reconcile it and treat it as unreliable | $3.6M annual revenue Jun 2025 per founder at a webinar (**R**, as relayed by [Latka](https://getlatka.com/companies/browserbase.com/vs/browserless), L-M); $4.4M Jul 2025 (E, Latka); Dealroom range $1-10M ([Dealroom](https://dealroom.co/companies/browserbase-/)); a sponsored May 2026 teardown claims "$5M+" within a $5-15M plausible range (E, L, [OpenAIToolsHub](https://www.openaitoolshub.org/ai-product-research/browserbase)) | Valuation ~4x between Sep 2024 round and Jun 2025 | n/r | Company/investor-sourced: 35M+ sessions per month and 10,000 customers (R, Sep 2026 guide, L-M, same OpenAIToolsHub page) |
| **Browser Use** | n/r | **Seed $17M, Mar 2025**, led by Felicis (Astasia Myers) with Paul Graham, A Capital, Nexus ([TechCrunch](https://techcrunch.com/2025/03/23/browser-use-the-tool-making-it-easier-for-ai-agents-to-navigate-websites-raises-17m)). No 2026 round or valuation found. A roundup ([Massive](https://www.joinmassive.com/blog/browser-infrastructure-companies-funding)) lists $6M seed co-led by General Catalyst/EQT and attributes the $17M seed to Kernel, which contradicts TechCrunch; treat the Massive attribution as an error | n/r | n/r | n/r | n/r |
| **Kernel** | n/r | **$22M seed + Series A, 9 Oct 2025**, led by Accel with YC, Cintrifuse, Vercel Ventures, Refinery, SV Angel ([Kernel](https://blog.onkernel.com/series-a-announcement); [Accel](https://accel.com/news/our-investment-in-kernel-the-best-browser-infrastructure-for-agents)); vcbacked lists Series A alone as $16M ([vcbacked](https://www.vcbacked.co/company/kernel-san-francisco)) | n/r | n/r | n/r | Cash App, Framer, 3,000+ teams (R, [Kernel](https://blog.onkernel.com/series-a-announcement)) |
| **TinyFish** | 2024 / Palo Alto | **Series A $47M, 20 Aug 2025**, led by ICONIQ, with USVP, Mango, MongoDB Ventures, ASG, Sandberg Bernthal ([Business Wire](https://www.businesswire.com/news/home/20250820555825/en)) | n/r | n/r | n/r | Google (Japan hotel inventory), DoorDash exec quote (company PR, not independently verified) |
| **Anchor Browser** | n/r / Israel | **Seed $6M, 22 Oct 2025**, led by Blumberg Capital with Gradient; OpenAI's Colin Evans participated ([Globes](https://en.globes.co.il/en/article-1001524333); [AccessNewswire](https://www.accessnewswire.com/newsroom/en/computers-technology-and-internet/anchor-browser-raises-6m-seed-round-to-power-the-next-generation-1089129)) | n/r | n/r | n/r | n/r |
| **Skyvern** | n/r | $2.7M seed (company blog, date n/r, [Skyvern](https://www.skyvern.com/blog/skyvern-we-raised-2-7m-to-fix-browser-automation-open-source/)); CB Insights shows $730K total ([Crunchbase](https://www.crunchbase.com/organization/skyvern)) (conflict) | n/r | n/r | n/r | n/r |
| **Airtop** (ex-Switchboard) | n/r | ~$39M total per a 2025 roundup ([Massive](https://www.joinmassive.com/blog/browser-infrastructure-companies-funding); [Komo](https://komo.ai/directory/airtop-funding)); a $25.0M Series A is reported by a funding-news site, date n/r ([SignalBase](https://www.trysignalbase.com/news/funding/airtop-raises-250m-series)). Caplight's page text was unrelated to Airtop (discard) | n/r | n/r | n/r | n/r |
| **Notte** | n/r / Zurich | $2.5M pre-seed, Jul 2025, YC S25 ([Vestbee](https://vestbee.com/insights/articles/notte-secures-2-5-m)); NeuronFeed adds a $500K Jan 2025 seed ([NeuronFeed](https://neuronfeed.com/startups/notte)) | n/r | n/r | n/r | n/r |
| **Deck** | n/r | **Series A $12M, Apr 2025**, led by Infinity Ventures ([Deck](https://deck.co/blog/deck-raises-12m-series-a-to-open-the-webs-data)); CB Insights shows $23M Series A dated 12 Sep 2025 (unresolved, [CB Insights](https://www.cbinsights.com/company/deck/financials)) | n/r | n/r | n/r | n/r |
| **Steel.dev, Browserless, Hyperbrowser, Integuru, Parse.bot** | n/r | No funding or revenue data retrieved (searches returned nothing usable) | n/r | n/r | n/r | n/r |
| **UiPath** (public: PATH) | n/r | n/a | **Q2 FY27 (qtr to 31 Jul 2026): revenue $410M (+13% YoY), ARR $1.938B (+12%), NRR 109%, net new ARR $37M. FY27 guide: revenue $1.789-1.794B, ARR $2.065-2.070B. R, H** ([Seeking Alpha PR](https://seekingalpha.com/pr/20640625); [Quartr](https://quartr.com/events/uipath-path-q2-2027_332pAUxO)). Shares fell ~24% after the 3 Sep release ([Zacks](https://www.zacks.com/stock/news/2986531/uipath-slides-24-after-q2-earnings-is-path-stock-a-buy)) | +12-13% | n/r | n/r |
| **Zapier** | n/r | ~$1.4M raised in total; $5B valuation in 2021 (dated, Sequoia-led) ([Sacra](https://sacra.com/c/zapier/); [PitchBook](https://pitchbook.com/profiles/company/55509-31)) | ~$310M ARR end-2023 (dated, E, M, [Sacra](https://sacra.com/research/zapier)); ~$400M projected 2025 (E, L, [SQ Magazine](https://sqmagazine.co.uk/zapier-statistics)); a $420M 2026 claim comes from a single stats blog ([Enterprise DNA](https://enterprisedna.co/resources/ai-map/company/zapier)), not used | ~35% in 2023 (dated, E); ~29% implied 2025 (E, L) | 800+ (company, [PitchBook](https://pitchbook.com/profiles/company/55509-31)) | n/r |
| **Make** (Celonis) | n/r | Part of Celonis (valued $13B per Make's own page, [Make](https://www.make.com/en/about)); Celonis bought Integromat in 2020 (dated, [TechCrunch](https://techcrunch.com/?p=2425053)) | Not disclosed; an unsourced "$50-100M ARR" on a RevOps wiki is not reliable ([Pulse](https://pulserevops.netlify.app/knowledge/q1385)) | n/r | n/r | n/r |
| **n8n** | n/r / Berlin ([AOL](https://www.aol.com/finance/berlin-ai-startup-quietly-went-174609687.html)) | **SAP strategic investment, ~Jun 2026, >EUR 60M (multiples.vc says $70M), $5.2B** ([Dealroom](https://dealroom.co/news/132833-n8ns-valuation-doubles-to-5-2b-with-sap-strategic-investment/); [multiples.vc](https://multiples.vc/private-comps/n8n)). **Series C $180M, 9 Oct 2025, $2.5B**, Accel lead with NVentures ([Bloomberg](https://www.bloomberg.com/news/articles/2025-10-09/ai-agent-startup-n8n-nets-2-5-billion-valuation-with-backing-from-nvidia); [CB Insights](https://www.cbinsights.com/company/n8nio/financials)). **Series B $60M, 24 Mar 2025** ([TechCrunch](https://techcrunch.com/2025/03/24/fair-code-pioneer-n8n-raises-60m-for-ai-powered-workflow-automation)) at ~$350M ([Bloomberg](https://www.bloomberg.com/news/articles/2025-08-07/accel-leading-round-for-ai-startup-n8n-at-2-3-billion-valuation)) | ~$40M ARR at Aug 2025 term sheet (company-disclosed per press, not confirmed by n8n, M, [Revenue Memo](https://www.revenuememo.com/p/n8n-funding)); Sacra estimates $70M end-2025 and $100M Apr 2026 (E, L-M, [Sacra](https://sacra.com/c/n8n/)) | $40M (Aug 2025) to $100M (Apr 2026) = 2.5x in ~8 months on mixed R/E basis | n/r | SAP embeds n8n in Joule Studio (multi-year commercial deal, [TNW](https://thenextweb.com/news/n8n-sap-joule-studio-workflow-automation)) |

#### Category 3: AI training and evaluation data

| Vendor | Funding and last round | Revenue / ARR | Growth / notes |
|---|---|---|---|
| **Scale AI** | **Meta paid $14.3B for 49% non-voting stake, Jun 2025, ~$29B valuation** ([StockTwits](https://stocktwits.com/news-articles/markets/equity/scale-ai-confirms-meta-minority-investment-valuing-startup-at-29-b/chlLt7jRRG0)). Secondary-market marks have fallen (one marketplace $7.3B; StockAnalysis -44.8% 1-yr as of 8 Nov 2026, [StockAnalysis](https://stockanalysis.com/private/scale-ai/)); talk of a $20B raise in Jul 2026 is unconfirmed | Told Forbes "just shy of $1B" for 2025 vs $870M in 2024; expects >$1B in 2026 (**R** via press, M-H, [Forbes AU](https://www.forbes.com.au/news/innovation/inside-scale-ais-business-after-metas-bombshell-14-billion-deal/); [KuCoin flash](https://www.kucoin.com/news/flash/scale-ai-revenue-expected-to-exceed-1-billion-in-2026-as-enterprise-ai-applications-grow)) | ~+14% 2024 to 2025. Customer losses (OpenAI, Google halted work), ~14% / ~200 staff laid off Jul 2025 ([Outlook Business](https://www.outlookbusiness.com/deeptech/artificial-intelligence/scale-ai-lays-off-14-of-staff-amid-revamp-following-metas-143bn-investment)). Meta reportedly commits >=$450M a year for 5 years (as summarized by search tool; primary source n/r). New CEO Francis deSouza from 10 Aug 2026 |
| **Surge AI** | Founder-financed. Talks for ~$1B at >=$25B ([Bloomberg, 30 Jul 2025](https://www.bloomberg.com/news/articles/2025-07-30/scale-rival-surge-ai-in-talks-for-funding-at-25-billion-value)); earlier $15B target ([Reuters via AOL](https://www.aol.com/news/exclusive-scale-ais-bigger-rival-152327362.html)). No closed round confirmed ([Dealroom](https://dealroom.co/companies/surge-ai/)); CB Insights "$25M Series B May 2025" conflicts, discard | >$1B revenue 2024 (Reuters-reported, E-R unclear, M); ~$1.2B 2024 ([Sacra](https://sacra.com/research/surge-ai)); ~$1.4B 2025 ([Silicon Valley Investclub](https://siliconvalleyinvestclub.com/companies/surgehq/), E, L) | Larger than Scale on revenue; profitable per press |
| **Mercor** | **Series C $350M, 27 Oct 2025, $10B**, led by Felicis with Benchmark, General Catalyst, Robinhood Ventures ([TechCrunch](https://techcrunch.com/2025/10/27/mercor-quintuples-valuation-to-10b-with-350m-series-c/); [Mercor](https://mercor.com/blog/series-c/)). Prior Series B $100M at $2B (date n/r). Unconfirmed: talks for $500M at $20B (Nov 2026) and a "C-1" at $14.19B (Jul 2026) | $450M ARR at Series C (one source, E-M); ~$2B gross annualized by Jul 2026 (E, L; "gross" overstates net revenue because of the take rate) ([ValueAdd VC, 4 Nov 2026](https://valueaddvc.com/blog/mercor-expert-data-marketplace-for-ai-labs-company-deep-dive)) | ~4.4x run-rate in ~9 months if both figures are right (E, L). Depends on a few large AI labs ([The Information](https://feature.theinformation.com/newsletters/ai-agenda/the-math-behind-a-10-billion-valuation-for-cursor)) |
| **Appen** (ASX: APX) | Public | **FY25 revenue US$230.8M (+4.5%); Appen Global $127.9M (-21%); Appen China $102.9M (+75%). FY26 guide US$270-300M. R, H, 25 Feb 2026** ([ASX filing](https://announcements.asx.com.au/asxpdf/20260225/pdf/06wq7ntr51bhgl.pdf); [Motley Fool AU](https://www.fool.com.au/2026/02/25/appen-share-price-leaping-14-today-on-surging-full-year-earnings/)). A different measure (revenue plus other income) is $233.4M ([FinancialReports](https://financialreports.eu/filings/appen-limited/earnings-release/2026/37454520/)) | FY26 guide implies +17% to +30% |
| **TELUS Digital, Invisible Technologies, Turing, Labelbox** | n/r (search budget exhausted) | n/r | See Gaps |

#### Category 4: GEO / AEO / AI visibility
No vendor in this category was researched before the search budget ran out. See Gaps.

### Inferences
- Revenue is extremely concentrated: in category 1 two firms (Bright Data and Oxylabs) account for roughly three quarters of the known ARR; in category 3 Scale and Surge together are about 70-80% of the known total.
- The two bootstrapped scrapers/proxy leaders are 3 to 4 orders of magnitude larger in ARR than most of the venture-backed "AI-native" vendors on which press attention concentrates (Browserbase ~$4-5M, Tavily ~$10M, Firecrawl ~$20M unconfirmed).
- Oxylabs' $350M "ARR" vs the EUR 77M registry-style figure is a 3-4x gap; ARR (run-rate, possibly gross of resold proxies, group-level) and statutory revenue (single entity) are not comparable. Any bottom-up sum should be labelled as run-rate.

### Gaps
- No page was opened (fetch blocked); every figure is as summarized by the search tool. Primary documents to open when access allows: Warburg Pincus release (Oxylabs), Nebius 6-K ([SEC](https://www.sec.gov/Archives/edgar/data/1513845/000110465926012492/tm265786d1_ex99-1.htm)), Appen ASX filing, UiPath 10-Q, Bright Data/Calcalist interview date.
- Not covered at all: TELUS Digital, Invisible, Turing, Labelbox, every category 4 vendor, Steel.dev, Browserless, Hyperbrowser, Integuru, Parse.bot, Crawlbase. Revenue for ScraperAPI, ZenRows, Jina AI, Kernel, Browser Use, TinyFish, Anchor, Skyvern, Airtop, Notte, Deck not found.
- Entry-level pricing was not collected for any vendor. Notable-customer data is thin outside Parallel, Kernel, TinyFish, Firecrawl and Oxylabs.
- Founded year and HQ were not retrieved for roughly half the vendors.
- Companies House / Lithuanian registry filings for Oxylabs, Zyte and Peec AI were not retrieved (the one Companies House hit was an unrelated aggregator).
- Bright Data: funding/ownership history and founding year not retrieved.
- **Unverified model recall (no source retrieved this session; do NOT cite; confirm before use), listed as leads only:**
  - Adobe agreed in Nov 2025 to buy Semrush for roughly $1.9B in cash at about $12 per share; Semrush's 2024 revenue was roughly $377M. (Confidence in recall: moderate-high.)
  - TELUS agreed in 2025 to buy out the minority of TELUS Digital; price per share not recalled reliably. (Moderate.)
  - Turing raised a Series E of about $111M at about $2.2B in early 2025; Invisible raised about $100M at about $2B in 2025. (Moderate.)
  - Profound raised a $35M Series B (Sequoia) in 2025 and was reported to have raised again in 2026 at a much higher valuation; Peec AI raised a EUR 21M Series A in late 2025. (Low-moderate.)
  - I recall only small seed/Series A rounds for AthenaHQ, Scrunch, Otterly, Evertune, Bluefish, Goodie; amounts not reliable enough to list.

---

## 2. M&A transactions in these categories since 2023 (price and multiple where available)

### Takeaway
Only five in-scope deals could be sourced, and only one has a disclosed price: Nebius-Tavily at $275M initial (potentially higher), about 27x ARR on Sacra's ~$10M ARR estimate. The Adobe-Semrush deal, the largest in the broader category, was not retrieved before search budget ran out.

### Cited Findings
| Date | Acquirer to target | Price | Revenue multiple | Source |
|---|---|---|---|---|
| 10 Feb 2026 (announced) | Nebius to **Tavily** (agentic search API) | **$275M initial** (Bloomberg); Calcalist: could rise, reportedly up to $400M on milestones (as summarized) | ~27.5x ARR on ~$10M ARR (E, L-M); Sacra states ~98x on 2025 revenue (implied ~$2.8M, my arithmetic); up to ~40x ARR if full $400M paid | [Nebius](https://nebius.com/newsroom/nebius-announces-agreement-to-acquire-tavily-to-add-agentic-search-to-its-ai-cloud-platform); [Globes](https://en.globes.co.il/en/article-1001534602); [Sacra](https://sacra.com/research/tavily); [Calcalist](https://www.calcalistech.com/ctechnews/article/r168bhodbe); [Nebius 6-K](https://www.sec.gov/Archives/edgar/data/1513845/000110465926012492/tm265786d1_ex99-1.htm) |
| 9 Oct 2025 (completed) | Elastic to **Jina AI** (embeddings, rerankers, reader) | Undisclosed | n/a | [Elastic IR](https://ir.elastic.co/News--Events/news/news-details/2025/Elastic-Completes-Acquisition-of-Jina-AI-a-Leader-in-Frontier-Models-for-Multimodal-and-Multilingual-Search/default.aspx); [Mergr](https://mergr.com/transaction/elastic-acquires-jina-ai) |
| 19 Jun 2025 (announced); formal join Jan 2026 | Oxylabs group to **ScrapingBee** | "Eight-figure", all cash (i.e. $10M-$99.9M) | Roughly 2x-20x on >$5M ARR (my arithmetic from a wide band; E, L) | [tech.eu](https://tech.eu/2025/06/20/oxylabs-group-strengthens-position-with-eight-figure-acquisition-of-scrapingbee/); [TinySeed](https://tinyseed.com/latest/scrapingbee-s2020-acquired-oxylabs-group); [ScrapingBee](https://www.scrapingbee.com/blog/scrapingbee-acquisition/) |
| May 2025 | SOAX to **Rampage Proxies** (earlier SOAX bought ProxyWow, date n/r) | Undisclosed | n/a | [SOAX](https://soax.com/blog/rampage-proxies-acquisition) |
| Oct 2026 | ScraperAPI to **Traject Data** | Undisclosed | n/a | [IT Brief](https://itbrief.co.uk/story/scraperapi-buys-traject-data-to-expand-ai-web-data) (search tool flagged for verification) |
| Jun 2025 (not a full acquisition) | Meta takes 49% non-voting stake in **Scale AI** | $14.3B for 49% at ~$29B | ~29x 2025 revenue (~$1B) / ~33x 2024 ($870M) (my arithmetic) | [StockTwits](https://stocktwits.com/news-articles/markets/equity/scale-ai-confirms-meta-minority-investment-valuing-startup-at-29-b/chlLt7jRRG0); [Forbes AU](https://www.forbes.com.au/news/innovation/inside-scale-ais-business-after-metas-bombshell-14-billion-deal/) |
| Dated (before 2024), for context | Bright Data to Market Beyond (Sep 2022, "tens of millions"); Celonis to Integromat/Make (2020); SaaS.group to ScraperAPI (undated) | Mostly undisclosed | n/a | [TechRound](https://techround.co.uk/news/bright-data-to-launch-bright-insights-with-the-acquisition-of-top-ecommerce-digital-analytics-provider-market-beyond/); [TechCrunch](https://techcrunch.com/?p=2425053) |

### Inferences
- The two acquisitions of AI-era search/retrieval infrastructure (Tavily, Jina) were bought by infrastructure/search incumbents (Nebius, Elastic), which suggests the buyer universe is "AI cloud and search platform" rather than classic scrapers.
- The scraper-to-scraper deals (ScrapingBee, Rampage, Traject) are small and consolidate within the proxy group ecosystem; their implied multiples (low single to low double-digit x ARR) are far below the venture-round multiples in section 4.

### Gaps
- Adobe-Semrush (price, multiple, close date), TELUS-TELUS Digital buy-in, any GEO-category deals (e.g., acquisitions of AI-visibility startups by marketing suites), Conductor and BrightEdge ownership changes, and any acquisition of browser-agent startups were not searched. See recall note in section 1 Gaps.
- No Bright Data or Oxylabs acquisitions in 2025-26 were found beyond ScrapingBee, but the search was one query each.

---

## 3. What do known revenues sum to per category, and what percentage of top-down is explained?

### Takeaway
Bottom-up known revenue is about $0.65B (reported only) to ~$1.0B for category 1, a few million to ~$15M for pure-play browser infrastructure (plus ~$2.3-2.6B for workflow/RPA incumbents that are barely "web data"), and ~$1.2B (reported only) to ~$4.6B for AI data. Category 4 is unsourced. The percentage of top-down explained cannot be computed here because the top-down figures are with another researcher: divide the sums below by those.

### Cited Findings
Sums use the latest figure per vendor in section 1 and are run-rate/ARR mixes across 2023-2026 vintages. Vendors with no data are excluded, so these are floors.

| Category | Reported-only | Base (reported + central estimates) | High | Composition |
|---|---|---|---|---|
| 1. Scraping / proxies / web data APIs / AI search | **$650M** (Bright Data >$300M + Oxylabs $350M) | **~$0.86B** | **~$0.99B** | Base: Bright Data 300, Oxylabs 350, Exa 100, Zyte 25, Decodo ~25 (mid of conflicting $10-50M), Firecrawl ~20 (unconfirmed), Apify 13, Tavily 10, Octoparse 5.7, Diffbot 5, Parallel 3. High swaps Bright Data to the company's $400M mid-2026 projection and Decodo to $50M. ScrapingBee (>$5M) excluded to avoid double counting inside Oxylabs' group figure. All inputs: section 1 |
| 2a. Pure-play browser automation / agent infra | ~$0 reported (Browserbase founder figure $3.6M, Jun 2025) | ~$4-5M | ~$15M | Only Browserbase has any revenue data; Browser Use, Kernel, TinyFish, Anchor, Skyvern, Airtop, Notte, Deck n/r |
| 2b. Workflow / RPA incumbents (context, mostly not web data) | $1.94B (UiPath ARR, Jul 2026) | ~$2.5B | ~$2.56B | UiPath 1,938 + Zapier ~400 (2025, E, L) + n8n ~100 (Apr 2026, E) + Make ~75 (unreliable). Low case replaces Zapier with the dated $310M and n8n with $40M |
| 3. AI training / evaluation data | **~$1.23B** (Scale ~$0.99B 2025 + Appen $230.8M FY25) | **~$3.1B** (adds Surge ~$1.4B and Mercor $450M) | **~$4.6B** (Mercor at ~$2B gross run-rate) | Mercor's $2B is gross billings (take rate unknown), so the high case overstates revenue. TELUS Digital, Invisible, Turing, Labelbox missing |
| 4. GEO / AEO / AI visibility | n/r | n/r | n/r | Nothing retrieved |

- Sources for every row input are cited in section 1.
- Percent explained = (category sum) / (category top-down). Formula only; no top-down numbers were available to me.

### Inferences
- If a top-down analyst number for "web scraping" is of the order of a few $B, the verifiable bottom-up (~$0.65-1.0B) explains a minority, but this can also reflect different definitions (analysts often include proxies, data brokers, and services; some bottom-up leaders sell proxies as well as scraping APIs).
- Category 3 (human-expert data) is by far the largest bottom-up bucket (~3x category 1) and is mostly services revenue from 4-5 AI labs, so including it in "web data infrastructure" would change the answer by multiples.
- Pure-play browser/agent infra is tiny in verified revenue relative to its funding (section 6), which makes the top-down figures hard to reconcile from vendor data.

### Gaps
- Top-down analyst figures are not in my scope; percentages need the other researcher's numbers.
- Missing large web-data players not on the brief's list (e.g., SOAX, IPRoyal, NetNut/Alarum, Nimble, Webz.io, ScrapeOps) were not searched, so category 1 is understated.
- Revenue dates are mixed (2023-2026) and several are third-party estimates; no vendor data from Companies House.

---

## 4. Revenue multiples paid (private rounds and M&A) and implied investor view of market size

### Takeaway
Private rounds for AI-native web infrastructure price at roughly 20x to 80x+ run-rate revenue (Exa 22x-157x depending on the denominator, n8n 52x-130x, Browserbase ~70-80x, Tavily deal ~27x), versus ~10x ARR for the profitable incumbent Oxylabs and ~20-30x for the large data-labeling firms. Investors are underwriting rapid growth of AI-agent web access, not today's revenue.

### Cited Findings
| Transaction | Valuation / price | Revenue basis | Multiple | Tag / conf. |
|---|---|---|---|---|
| Oxylabs, Warburg Pincus, Jul 2026 | ~$3.6B ([TNW](https://thenextweb.com/news/oxylabs-130m-warburg-pincus-web-data-ai-agents)) | $350M ARR (company) | **~10.3x** | R/R, conf M; minority $130M = ~3.6% of value |
| Exa Series C, May 2026 | $2.2B | $14M (end-2025) to $100M (Sep 2026) annualized (Sacra); ARR at close n/r | 157x (end-2025) to 22x (Sep 2026) | E, L |
| Exa Series B, Sep 2025 | $700M | ~$10M annualized ([Sacra](https://sacra.com/research/exa-at-10m-growing-11x-yoy)) | ~70x | E, L-M |
| Parallel Series B, Apr 2026 | $2B | $1.3M-$3.3M estimates (very low confidence) | not meaningful (>600x on those inputs) | E, very L |
| Browserbase Series B, Jun 2025 | ~$300M | $3.6M (founder) to $4.4M annualized | ~68x-83x | R/E, L-M |
| n8n SAP round, ~Jun 2026 | $5.2B | $100M (Sacra, Apr 2026) or ~$40M (Aug 2025 disclosed) | ~52x or ~130x | E, L |
| n8n Series C, Oct 2025 | $2.5B | ~$40M (Aug 2025) | ~62.5x | M |
| Nebius-Tavily, Feb 2026 | $275M (up to $400M) | ~$10M ARR (Sacra) | ~27.5x (up to ~40x); Sacra: ~98x on 2025 revenue | E, L-M |
| Meta-Scale, Jun 2025 | ~$29B | ~$0.87B (2024) / ~$1B (2025) | ~29-33x | M-H on price; revenue as told to Forbes |
| Mercor Series C, Oct 2025 | $10B | $450M ARR (one source) | ~22x | E, M-L |
| Surge talks, Jul 2025 (not closed) | >=$25B | ~$1.2B (2024, Sacra) | ~21x | E, L; unconfirmed |
| ScrapingBee / Oxylabs, 2025 | "eight-figure" | >$5M ARR | ~2x-20x | E, L |
| Firecrawl Series B, Sep 2026 | undisclosed (Dealroom est. $250-500M) | >$20M implied (single source) | ~12x-25x if both hold | E, very L |
| Public: UiPath, Appen | market caps n/r | UiPath $1.938B ARR, Appen $230.8M | n/r | gap |

Sources for each row are in sections 1 and 2.

### Inferences
- Aggregate valuations of the AI-native web-infrastructure cohort (Exa $2.2B + Parallel $2.0B + Browserbase ~$0.3B + Tavily $0.275B + Firecrawl ~$0.25-0.5B est.) are ~$5.0-5.3B against combined known/estimated ARR of ~$0.12-0.13B (Exa 100, Firecrawl ~20, Tavily ~10, Browserbase ~5, Parallel ~3): ~40x. If the market eventually pays the ~10x ARR that Warburg paid for Oxylabs, these companies need ~$0.5B of combined ARR to justify today's valuations, roughly the size of the combined scraper incumbents' ARR ($650M) today. That is my arithmetic and a heuristic, not a forecast.
- Implied investor view: AI-agent web access/search is a category that can add several hundred $M to low $B of ARR within a few years; the valuations do not by themselves imply a $10B+ revenue market. Multiples on AI data labeling (~20-30x revenue, on much larger revenue bases) imply even larger expected spend there.
- The M&A multiples paid by strategic buyers for small scrapers (low double digits at most) are an order of magnitude below venture round multiples, suggesting private marks run ahead of exits.

### Gaps
- No Adobe-Semrush multiple (deal not retrieved). No market caps for UiPath/Appen/Similarweb/Semrush.
- Revenue denominators for the high-multiple rounds are third-party estimates; the multiples are therefore fragile.
- Growth-adjusted multiples cannot be computed for most vendors (no growth data).

---

## 5. Fastest-growing vendors and where demand is moving

### Takeaway
The steepest reported or estimated growth sits in AI-agent-facing web access (Exa ~7x in nine months on Sacra estimates, n8n 2.5x in ~8 months) and expert-data marketplaces (Mercor, though figures are conflicting and gross). Mature scrapers grow fast but from a large base (Bright Data >50%); legacy/RPA and classic data labeling are growing 12-14% or shrinking in the Western segment (Appen Global -21%) while Appen China grows +75% on LLM projects.

### Cited Findings
- Exa: $14M annualized end-2025 to $100M Sep 2026 (E) — [Sacra](https://sacra.com/c/exa/); also "11x YoY" at $10M in Sep 2025 (E) — [Sacra](https://sacra.com/research/exa-at-10m-growing-11x-yoy).
- n8n: ~$40M (Aug 2025) to $100M (Apr 2026, Sacra E); Sacra also shows $70M at end-2025 — [Sacra](https://sacra.com/c/n8n/); valuation $2.5B (Oct 2025) to $5.2B (Jun 2026) — [Dealroom](https://dealroom.co/news/132833-n8ns-valuation-doubles-to-5-2b-with-sap-strategic-investment/).
- Mercor: $450M ARR (Oct 2025) to ~$2B gross annualized (Jul 2026), E, L, gross — [ValueAdd VC](https://valueaddvc.com/blog/mercor-expert-data-marketplace-for-ai-labs-company-deep-dive); valuation $2B to $10B (Series B to Series C) — [TechCrunch](https://techcrunch.com/2025/10/27/mercor-quintuples-valuation-to-10b-with-350m-series-c/).
- Bright Data: >50% YoY, on >$300M ARR (R) — [Calcalist](https://www.calcalistech.com/ctechnews/article/sjeyg2ezwe).
- Parallel: valuation $740M (Nov 2025) to $2B (Apr 2026) — [Parallel](https://parallel.ai/blog/series-b.md).
- Browserbase: valuation ~4x between Sep 2024 and Jun 2025; 35M+ sessions/month claim (company/investors) — [SiliconANGLE](https://siliconangle.com/2025/06/17/browserbase-reels-40m-browser-automation-tools); [OpenAIToolsHub](https://www.openaitoolshub.org/ai-product-research/browserbase).
- Firecrawl: >10x valuation step-up claimed between rounds; developer base 350,000+ (Aug 2025) — [Startups.com.br](https://startups.com.br/negocios/rodada-de-investimento/firecrawl-levanta-r-400m-para-construir-a-biblioteca-da-ia-agentica/); [NatLawReview](https://natlawreview.com/press-releases/firecrawl-announces-145-million-series-funding-put-web-data-tap-ai-agents).
- Appen: FY25 Appen China +75% ($102.9M), Appen Global -21% ($127.9M); FY26 guide $270-300M — [ASX filing](https://announcements.asx.com.au/asxpdf/20260225/pdf/06wq7ntr51bhgl.pdf).
- Scale AI: $870M (2024) to just under $1B (2025), ~+14%, after customer losses — [Forbes AU](https://www.forbes.com.au/news/innovation/inside-scale-ais-business-after-metas-bombshell-14-billion-deal/).
- UiPath: ARR +12%, revenue +13%, NRR 109%, net new ARR $37M in the July 2026 quarter — [Seeking Alpha PR](https://seekingalpha.com/pr/20640625).
- Zapier: ~+35% in 2023 (dated, E) — [Sacra](https://sacra.com/research/zapier).
- Headcount: only point-in-time snapshots were found, and they disagree (Bright Data: 347 LeadIQ May 2026 vs 636 Revelio Mar 2026 vs "450+" company; Zyte ~218 Dec 2024; Diffbot ~35 Oct 2024; Octoparse 22 Oct 2024; Decodo ~133 Oct 2025) — see section 1 sources.

### Inferences
- Demand is moving from "scrape pages for datasets" toward "give agents live web access" (search/retrieval APIs such as Exa and Parallel, browser sessions, and workflow engines such as n8n), and toward expert-labelled data for post-training (Mercor, Surge) rather than commodity labeling.
- Growth in the AI-native cohort is estimated, not reported, and is measured from tiny bases; the one large reported growth number (Bright Data >50% at $300M+) is therefore the most economically significant.
- The data-labeling split (Appen China +75% vs Appen Global -21%) shows demand concentrated with a small number of frontier labs, which is a concentration risk for the category 3 totals.

### Gaps
- No time-series headcount growth (LinkedIn/Revelio) was collected for any vendor; point-in-time counts are inconsistent across sources.
- Growth rates for most private vendors (Oxylabs, Zyte, Firecrawl, Tavily, Kernel, TinyFish, etc.) not found.
- GEO/AEO growth (a category widely described as fast-growing) not researched.

---

## 6. Venture-backed funding in 2025-2026: count of rounds and dollars per category

### Takeaway
From sourced rounds only: category 1 had 7 rounds / ~$755M (6 VC rounds / ~$625M plus Oxylabs' $130M Warburg minority), category 2 had 10 rounds / ~$457M (7 browser/agent-infra rounds ~$147M plus 3 n8n rounds ~$310M), category 3 had 1 priced venture round (Mercor $350M) plus Meta's $14.3B strategic stake in Scale. Category 4 is unmeasured. These are floors because several vendors were not searched.

### Cited Findings
**Category 1 (window 1 Jan 2025 to 2 Dec 2026); 4 companies:**
- Firecrawl Series A $14.5M, 19 Aug 2025 — [Firecrawl](https://www.firecrawl.dev/blog/firecrawl-v2-series-a-announcement)
- Exa Series B $85M, Sep 2025 — [Exa](https://exa.ai/blog/announcing-series-b)
- Parallel Series A $100M, Nov 2025 — [Sacra](https://sacra.com/c/parallel/)
- Parallel Series B $100M, 28-29 Apr 2026 — [TechCrunch](https://techcrunch.com/2026/04/29/parallel-web-systems-hits-2b-valuation-five-months-after-its-last-big-raise/)
- Exa Series C $250M, 20 May 2026 — [SiliconANGLE](https://siliconangle.com/2026/05/20/exa-labs-raises-250m-2-2b-valuation-ai-search-tools)
- Oxylabs $130M Warburg Pincus (PE minority), 9 Jul 2026 — [Warburg Pincus](https://warburgpincus.com/2026/07/09/oxylabs-announces-130-million-investment-from-warburg-pincus/)
- Firecrawl Series B $75M, 22 Sep 2026 — [SiliconANGLE](https://siliconangle.com/2026/09/22/web-scraping-startup-firecrawl-closes-75m-investment/) (one outlet suggests ~$82M gross in an SEC filing, [RuntimeWire](https://runtimewire.com/article/scoop-firecrawl-raises-82m-after-its-14-5m-series-a-warm-up))
- Total: 14.5 + 85 + 100 + 100 + 250 + 130 + 75 = **$754.5M** (7 rounds); **$624.5M** excluding Oxylabs. Apify's ~$3M round is Apr 2024 (outside the window).

**Category 2; 8 companies:**
- Browser Use seed $17M, Mar 2025 — [TechCrunch](https://techcrunch.com/2025/03/23/browser-use-the-tool-making-it-easier-for-ai-agents-to-navigate-websites-raises-17m)
- Deck Series A $12M, Apr 2025 (CB Insights shows $23M, Sep 2025; unresolved) — [Deck](https://deck.co/blog/deck-raises-12m-series-a-to-open-the-webs-data)
- Browserbase Series B $40M, 17 Jun 2025 — [SiliconANGLE](https://siliconangle.com/2025/06/17/browserbase-reels-40m-browser-automation-tools)
- Notte pre-seed $2.5M, Jul 2025 — [Vestbee](https://vestbee.com/insights/articles/notte-secures-2-5-m)
- TinyFish Series A $47M, 20 Aug 2025 — [Business Wire](https://www.businesswire.com/news/home/20250820555825/en)
- Kernel seed + Series A $22M, 9 Oct 2025 (cumulative; Series A alone possibly $16M) — [Kernel](https://blog.onkernel.com/series-a-announcement)
- Anchor Browser seed $6M, 22 Oct 2025 — [Globes](https://en.globes.co.il/en/article-1001524333)
- n8n Series B $60M, 24 Mar 2025 — [TechCrunch](https://techcrunch.com/2025/03/24/fair-code-pioneer-n8n-raises-60m-for-ai-powered-workflow-automation)
- n8n Series C $180M, 9 Oct 2025 — [CB Insights](https://www.cbinsights.com/company/n8nio/financials)
- n8n SAP strategic ~$70M (>EUR 60M), ~Jun 2026 — [multiples.vc](https://multiples.vc/private-comps/n8n)
- Browser/agent infra subtotal (7 rounds): 17 + 12 + 40 + 2.5 + 47 + 22 + 6 = **$146.5M**; with n8n (3 rounds, $310M): **10 rounds, ~$456.5M**.
- Undated rounds not counted: Skyvern $2.7M and Airtop (~$25M Series A, ~$39M total).
- Out of category: Island (enterprise browser) $400M at $6.4B, Sep 2026 — [SiliconANGLE](https://siliconangle.com/?p=848208) per search summary; Composite backed by NFDG, Sep 2025 — [TechCrunch](https://techcrunch.com/2025/09/30/composite-gets-backing-from-nfdg-for-its-cross-browser-agent-tool/).

**Category 3:**
- Mercor Series C $350M, 27 Oct 2025 — [TechCrunch](https://techcrunch.com/2025/10/27/mercor-quintuples-valuation-to-10b-with-350m-series-c/)
- Meta stake in Scale AI $14.3B (strategic, non-voting), Jun 2025 — [StockTwits](https://stocktwits.com/news-articles/markets/equity/scale-ai-confirms-meta-minority-investment-valuing-startup-at-29-b/chlLt7jRRG0)
- Surge AI: no closed round found. Appen: public. No other rounds retrieved.

**Category 4:** none retrieved.

**Cross-category verified total, excluding Meta-Scale:** ~$755M + ~$457M + $350M = ~$1.56B across 18 rounds and ~13 companies.

### Inferences
- Capital concentration is extreme: Exa, Parallel, n8n and Firecrawl account for about $935M of the ~$1.08B raised by venture-backed names in categories 1 and 2 (roughly 85%, excluding Oxylabs), while most browser-infra startups raised $2-47M.
- Capital raised in 2025-26 by the venture-backed names in categories 1 and 2 (~$1.08B, excluding Oxylabs) is about 4-5x their combined estimated ARR (~$0.24B: Exa 100, n8n 100, Firecrawl ~20, Tavily ~10, Browserbase ~5, Parallel ~3; mostly E, L). That is my arithmetic; see section 4 for the valuation-to-ARR view.
- The pace of 2026 rounds (Parallel, Exa, Oxylabs, Firecrawl, n8n) points to rising, not falling, investor appetite in H2 2026.

### Gaps
- Round counts for categories 3 and 4 are unreliable (TELUS Digital, Invisible, Turing, Labelbox, and all GEO startups unsearched).
- Tavily's own 2025 round (total ~$25M per Sacra) and Decodo/Zyte/Crawlbase/ScraperAPI/ZenRows funding not retrieved. Steel, Browserless, Hyperbrowser, Parse.bot, Integuru funding not found.
- Round dates for Parallel Series A (Nov 2025), n8n SAP (~Jun 2026) are approximate. Several amounts are conflicted across trackers (Firecrawl Series A $14.5M vs $17.6M; Deck $12M vs $23M; Kernel $16M vs $22M; Browserbase Series B date Apr vs Jun 2025).
- "Venture-backed company count" includes late-stage PE/strategic money (Oxylabs, Meta-Scale, SAP-n8n); the writer may wish to exclude these.
