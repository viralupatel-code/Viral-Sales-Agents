# Workstream 04: Segment deep-dive, platforms (ride-hailing, food delivery, quick commerce, e-commerce marketplaces)

**Bottom line**
1. The largest platforms build their own competitive-data stacks and feed the output into pricing and incentive engines. Uber has a dedicated Competitive Data Platform team. A self-serve dashboard product does not fit how they consume data.
2. Below the top tier (regional food delivery, quick commerce, second-tier ride-hailing), the work sits with pricing analysts and market-insights teams that have no dedicated data platform. That is where outside data gets bought, but what they buy is a geo-granular feed or managed service. I found no evidence that they want a SaaS log-in.
3. The buyer pool is small (roughly 40-50 independent platform groups outside general marketplaces, my estimate) and shrinking fast through consolidation. Treat platforms as a high-ACV feed/API segment led by quick commerce. Do not make it the first segment for a packaged product.

## Who they are and how many

My estimate of companies with more than about $100M revenue, counted as independent buying groups after parent ownership:
- Ride-hailing, 12-15: Uber, Lyft (now owns FreeNow), DiDi, Grab, GoTo, Bolt, Ola, Rapido, inDrive, Careem, Yandex Go, Cabify and a few others. Rapido only just qualifies, with FY25 operating revenue of INR 934 crore, about $110M at INR 85/$ [1].
- Food delivery, 15-20: DoorDash (with Wolt and Deliveroo), Uber Eats, Delivery Hero (Talabat, Glovo, Baemin, foodpanda, PedidosYa), Prosus (Just Eat Takeaway, iFood), Swiggy, Eternal, Meituan, Rappi, Grubhub, Coupang Eats, Getir and others.
- Quick commerce and grocery delivery, 10-15: Instacart, Gopuff, Zepto, Blinkit, Instamart, BigBasket, Flipkart Minutes, Amazon Now, Flink, Picnic, talabat mart, Samokat. Several of these sit inside the groups already counted.
- General e-commerce marketplaces, 60-90.

Total: 97-140 companies (12-15 + 15-20 + 10-15 + 60-90). Removing double-counted groups and China-domestic players, which are unlikely to buy from a Western or Indian vendor, leaves about 40-50 platform buyers outside general marketplaces. These are my estimates, not a sourced census.

Consolidation is shrinking this pool. Prosus completed its Just Eat Takeaway acquisition in October 2025 [2]. DoorDash completed its acquisition of Deliveroo in 2025 [3]. On 16 July 2026, Uber signed a deal to buy Delivery Hero at EUR 41.50 a share (about EUR 13B). Closing is expected in H2 2027, and Delivery Hero units in 14 markets that overlap with Uber Eats will be sold to SSW Partners [4]. Grab-GoTo talks were reported stalled in January and March 2026 [5]. Each merger removes a buyer and usually removes a competitor to monitor as well.

## What they track

The job postings and vendor pages I found show the following:
- **Ride-hailing:** fares, surge, ETAs, driver supply and incentives. Uber's competitive data platform feeds "internal pricing and incentive systems" [6]. Fares exist only inside the app, per route, at the moment of the quote. An academic audit needed 2,238 synchronized Uber/Lyft quotes for a single week in New York to measure an average gap of $3.50 (14%) [7].
- **Food delivery:** delivery fees, menu-item prices and markups, discounts, promotions, final cart value [8]. These vary by address within a few kilometres [8].
- **Quick commerce:** pincode-level price, assortment and in-stock status by dark store. Vendor-claimed refresh rates run from hourly to every 10-20 minutes for sensitive categories [9].
- **Marketplaces:** product-level price matching across the open web. The FTC alleges Amazon runs its own crawler network to find lower prices elsewhere [10].

## Build vs buy

**Evidence that the top tier builds (disconfirming the product idea for this tier):**
- Uber posted an Engineering Manager role for its Competitive Data Platform (Sunnyvale, base pay $232-258K, listed around March 2026, now closed). The role covers building systems that "extract strategic insights from unreliable and fragmented market data" and feeding them into pricing and incentive systems [6]. Uber also has a Global/Marketplace Competitive Intelligence team with scientist roles [11]. A senior staff engineer role on that team pairs competitor-data work with *preventing* scraping of Uber [12].
- Uber has done this for a long time. Its COIN competitive intelligence team ran the "Hell" program in 2014-2016, using fake rider accounts on Lyft [13].
- The FTC alleges that Amazon's crawler network monitors competitor prices. Amazon disputes the FTC's description of Project Nessie [10].
- Blibli's tech arm (Quinbay) has published an in-house price-intelligence pipeline covering crawling, matching and coverage thresholds [14]. I saw this only as a search snippet; the page returned 403.

**Why they build:** the data feeds automated pricing and incentive models. Competitor behaviour is strategically sensitive. They need app-level access that vendors also struggle with. And for the largest players, an in-house team costs less than the value of the decisions it informs. The cost of an in-house team is my own estimate: 8-15 FTEs at a loaded $300-400K in the US comes to $2.4-6M a year. That is far above what a $3M-ARR vendor could charge one account.

**Evidence that the mid-tier buys or works manually:**
- **Grab:** Market Insights roles in Jakarta (posted 29 June 2026) do competitive intelligence from "market data" and financials. A GrabFood/GrabMart BI role oversees competitor campaigns, pricing and offerings. None of these postings mentions a data platform or a vendor [15].
- **Delivery Hero and talabat:** pricing roles list monitoring the competitor landscape as one duty among many [16].
- **DoorDash:** a DashMart pricing specialist in Canada monitors competitor prices nationally and regionally [17].
- These are analyst-owned tasks without engineering behind them, which is the profile of a buyer who purchases data.
- DataWeave markets a food-delivery and quick-commerce intelligence suite to platforms, with an anonymous platform testimonial [8][18]. I found no named platform customer for any vendor.

## Budget owner and consumption

- **Budget owners:** pricing/revenue teams (Delivery Hero, talabat, DoorDash), strategy and market-insights teams (Grab), and data-platform engineering (Uber). This is a mix of operations, strategy and data science. Procurement does not appear in any of the evidence.
- **Consumption:** at the top tier, the data goes as a feed into models [6]. In the mid-tier, analysts are the consumers, so dashboards plus exports are plausible.
- **Spend:** I could not find any spend figure from a platform.

## Constraints peculiar to this segment

- **App-only, logged-in and geo-fenced data.** Vendors describe setting a pincode-level delivery address before each query, using rotating residential IPs, and managing sessions and TLS fingerprints to get through anti-bot systems [9][19]. Ride fares need route-level quotes from an account [7].
- **Platforms are also defenders.** Uber staffs anti-scraping engineering alongside competitive intelligence [12]. A vendor that serves one platform scrapes that platform's rivals, and those rivals are prospects too.
- **Legal exposure.** *Meta v. Bright Data* (January 2024) held that logged-off scraping of public data did not breach Meta's terms. The ruling does not cover logged-in scraping or anti-bot circumvention, and it is a district-court decision specific to Meta's terms [20]. Much platform data (app quotes, logged-in carts) falls outside it. Uber's "Hell" program drew a wiretap class action [13].
- **Platforms sell data too.** Zepto launched Zepto Atom in May 2025, a paid subscription that gives brands pincode-level market share and performance data [21]. Platforms are data *sellers* to brands. The richer budget for quick-commerce data may sit with the CPG brands selling on these platforms rather than with the platforms themselves.
- **Consumers rarely comparison-shop rides.** Only 16% of users who opened one ride-hailing app on a given day also opened the other [7]. Real-time fare parity matters less to ride-hailing than to quick commerce.

## Verdict and ranking

A packaged, self-serve product is not plausible as the lead offer for platforms. Top-tier platforms build and consume raw feeds. The mid-tier needs custom geo coverage of app-only data, which is a managed-service or feed sale. A product layer (self-serve configuration, an API, alerting) could lower the sponsor's delivery cost for this segment, but the platform buyer will not choose a vendor for the UI.

Ranked by attractiveness for the sponsor:
1. **Quick commerce.** Pincode-level price, assortment and availability data is the hardest to build and changes fastest. India has several well-funded rivals. The same dataset can also be sold to brands, which may be the bigger buyer pool.
2. **Food delivery (regional and mid-tier).** Fee, promotion and menu tracking is a real need with analyst-level owners. Consolidation (Uber/Delivery Hero, DoorDash/Deliveroo, Prosus/JET) is removing buyers.
3. **E-commerce marketplaces.** These are the most numerous buyers, but the top tier builds and the rest are already served by established price-intelligence vendors. Product matching is the commodity part.
4. **Ride-hailing.** Few buyers, and the leader builds in-house. Fares are app-only and account-bound, the legal and reputational risk is the highest of the four, and consumers rarely compare fares.

## Key numbers

| Metric | Value | Basis | Source | Date |
|---|---|---|---|---|
| Platform buying groups excluding general marketplaces (>$100M revenue) | ~40-50 | Estimate (arithmetic above) | Own estimate | Dec 2026 |
| All platform companies including marketplaces | ~97-140 | Estimate | Own estimate | Dec 2026 |
| Uber Competitive Data Platform EM base pay | $232-258K | Third-party (job board) | [6] | ~Mar 2026 |
| Uber vs Lyft average absolute fare gap | $3.50 (14%) | Third-party (NBER) | [7] | Feb 2026 |
| Share of one-app users who also opened the rival app that day | 16% | Third-party (NBER) | [7] | Feb 2026 |
| Uber offer for Delivery Hero | EUR 41.50/share, about EUR 13B ($14.8B) | Third-party (press) | [4] | 16 Jul 2026 |
| Delivery Hero markets to be sold to SSW Partners | 14 | Third-party (press) | [4] | 16 Jul 2026 |
| Prosus-JET deal completed | Oct 2025 | Third-party | [2] | Oct 2025 |
| Rapido FY25 operating revenue | INR 934 crore (~$110M) | Third-party (company filings via press); $ conversion is my estimate | [1] | 2025 |
| Quick-commerce scrape refresh | Every 10-20 min, sensitive categories | Vendor-claimed | [9] | 2025-26 |
| In-house CI team cost, top-tier platform | $2.4-6M a year | Estimate (8-15 FTE x $300-400K) | Own estimate | Dec 2026 |

## What I could not establish

- **What any platform actually spends on outside competitive data, and the vendor's name.** I found no named platform customer for DataWeave or any other vendor. Answering this would need sponsor win/loss data or interviews with pricing leads at Grab, talabat, Swiggy and Zepto.
- **Whether Swiggy, Zepto, Blinkit, Rappi, iFood, Glovo or Bolt build or buy.** I found no engineering blogs or job posts on this. The Zepto pricing posting would not load.
- **Whether any platform has a contractual ban on vendors scraping it on behalf of rivals,** and any India-specific case law on scraping.
- **Lyft:** pricing data-science posts mention "competitive prices" but give no evidence of a competitor-data team.
- **The Quinbay/Blibli article content and date** (the page returned 403).
- **inDrive's 2025 revenue.**
- **The company counts.** These are my own estimates, not a census.

## Sources

1. Indian Startup News, Rapido FY25 revenue INR 934 crore (2025): https://indianstartupnews.com/news/rapido-revenue-rises-44-to-rs-934-crore-in-fy25-cuts-losses-by-30-to-rs-258-crore-11017566
2. TipRanks, Prosus completes acquisition of JET (Oct 2025): https://www.tipranks.com/news/company-announcements/prosus-completes-acquisition-of-just-eat-takeaway-com ; Prosus EC clearance (11 Aug 2025): https://www.prosus.com/news-insights/2025/prosus-gets-green-light-from-european-commission-to-close-just-eat-takeaway-dot-com-deal
3. Food Digital, DoorDash finalises Deliveroo (2025): https://fooddigital.com/news/deliveroo-just-eat-acquisitions-ecommerce
4. Euronews, Delivery Hero backs Uber takeover (16 Jul 2026): https://www.euronews.com/2026/07/16/germanys-delivery-hero-backs-13-billion-takeover-by-uber
5. AK&M (23 Jan 2026): https://www.akm.ru/eng/news/the-takeover-of-grab-holdings-by-goto-has-been-suspended/ ; Stocktwits citing Bloomberg (Mar 2026): https://stocktwits.com/news-articles/markets/equity/southeast-asia-ride-hailing-giant-grab-cools-off-talks-with-go-to/chlEQZZRby4
6. Uber, Engineering Manager, Competitive Data Platform (job board copy, ~Mar 2026, closed): https://jobs.spacecapital.com/companies/uber/jobs/71681630-engineering-manager-competitive-data-platform
7. NBER Digest, "Do Rideshare Users Comparison Shop?" (Feb 2026; WP 34441): https://www.nber.org/digest/202602/do-rideshare-users-comparison-shop
8. DataWeave, Food Delivery Intelligence (vendor page, seen via search snippet; returned 404 on fetch, Dec 2026): https://dataweave.com/in/food-delivery-intelligence
9. Actowiz, dark-store price/stock intelligence (vendor-claimed, 2025-26): https://actowizsolutions.com/dark-store-price-stock-intelligence.php ; pincode-level intelligence: https://www.actowizsolutions.com/pincode-level-quick-commerce-intelligence.php
10. FTC v. Amazon complaint (2023, revised redactions): https://www.ftc.gov/system/files/ftc_gov/pdf/1910134amazonecommercecomplaintrevisedredactions.pdf ; GeekWire summary: https://www.geekwire.com/2023/ftc-targets-alleged-secret-amazon-pricing-algorithm-project-nessie-in-antitrust-complaint/
11. Uber, Scientist II, Competitive Intelligence (posted 16 Aug 2025): https://www.themuse.com/jobs/uber/scientist-ii-competitive-intelligence ; Senior Scientist, CI: https://www.uber.com/careers/list/157246/
12. Uber, Senior Staff Engineer, Marketplace Competitive Intelligence (2025-26, via search snippet): https://www.theladders.com/job/senior-staff-engineer-marketplace-competitive-intelligence-uber-san-francisco-ca_81694306
13. TechCrunch, Uber "Hell" program (12 Apr 2017): https://techcrunch.com/2017/04/12/hell-o-uber ; Fortune: https://fortune.com/2017/04/13/uber-lyft-hell
14. Quinbay (Blibli), Price Intelligence in e-commerce (date unknown; snippet only): https://medium.com/quinbay/price-intelligence-in-e-commerce-471ca55d73b8
15. Grab, Market Insights Analyst (29 Jun 2026): https://jobs.spacecapital.com/companies/grab-com/jobs/84489998-market-insights-analyst ; GrabMart BI role: https://jobs.smartrecruiters.com/Grab/744000105770037
16. Delivery Hero, Sr Manager Pricing: https://jobs.smartrecruiters.com/DeliveryHero/744000053048225-sr-manager-pricing ; talabat Sr Analyst Pricing: https://jobs.smartrecruiters.com/DeliveryHero/744000066622102-sr-analyst-pricing (2025-26)
17. DoorDash, Pricing Specialist (DashMart Canada, 2025): https://careersatdoordash.com/jobs/pricing-specialist/6447405
18. DataWeave, State of Quick Commerce in India 2025 (whitepaper): https://dataweave.com/downloads/dataweave-whitepaper-the-state-of-quick-commerce-in-india-2025.pdf
19. ScrapeHero, quick-commerce scraping (2025): https://www.scrapehero.com/web-scraping-for-quick-commerce/ ; Actowiz q-commerce scraping guide 2026: https://www.actowizsolutions.com/quick-commerce-data-scraping-guide-2026.php
20. TechCrunch, court rules for Bright Data vs Meta (24 Jan 2024): https://techcrunch.com/2024/01/24/court-rules-in-favor-of-a-web-scraper-bright-data-which-meta-had-used-and-then-sued ; Farella Braun analysis: https://www.fbm.com/technology/publications/major-decision-affects-law-of-scraping-and-online-data-collection-meta-platforms-v-bright-data/
21. Inc42, Zepto launches subscription analytics tool for brands (May 2025): https://inc42.com/buzz/zepto-launches-subscription-led-analytics-tool-for-consumer-brands/
