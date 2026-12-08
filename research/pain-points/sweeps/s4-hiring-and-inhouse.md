# Sweep 4: Hiring signals and in-house builds

## Bottom line
1. Hiring and build signals show that the large digital natives run competitive price monitoring in-house as a standing function. Amazon has a Competitor Monitoring Team (CMT) with analysts and applied scientists, posted Sep–Nov 2026. Uber has CI scientists and a Senior Manager, Strategic CI (Delivery), with a snippet-reported salary of $203k–$225.5k. An unnamed Indian marketplace runs its own matching pipeline across more than 10 competitors at about 5M SKUs each. In these teams the pain points are product matching, data integrity and scale. Vendor price is not what they complain about.
2. The most common first-hand complaint from people who built their own tracking is maintenance rather than collection: scrapers break when sites are redesigned, matching across sizes, EANs and different naming needs manual checks, and prices vary by zip or store. One developer replaced "thousands" of Playwright scripts with LLM extraction because competitor pages change so often.
3. Almost all the evidence of switches (in-house to vendor, or vendor to vendor) is vendor-sourced: Grepsr, ProWebScraper, GroupBWT, Dealavo, Houtini. I found no first-hand public account of a buyer replacing Profitero, DataWeave, Wiser, NielsenIQ and the like with an in-house build. Evidence from budget holders (price, ROI, build vs buy) is close to absent.

## Findings by source
**Job postings (hiring signals, buyer first-hand but inferred pain)**
- **Amazon CMT (Bengaluru/Chennai, 2026):** The team feeds Retail and 3P businesses competitor price, availability, promotions, ship price and rebates "in an automated, near real time manner". The analyst role is about "Debugging report issues", data integrity and validation. The scientist role works on "product similarity" models. This is matching and trust work done in-house at the largest scale.
- **Uber (search snippets only; pages returned 404 or 403):** Senior Scientist, CI builds competitive models and metrics. The Uber Eats EMEA associate builds "tools, dashboards, and frameworks" to track competition. These are bespoke in-house tools, not a purchased product.
- **talabat (Delivery Hero) Manager Pricing, Quick Commerce:** The role monitors the competitor landscape in 8 markets, and the posting names no tool or data source. **Amazon EG Quick Commerce pricing analyst:** competitor rate cards by city, with advanced Excel/VBA as the main tool. This is a sign of manual compilation.
- **CPG digital shelf roles:** Kraft Heinz pays $88k–$110k and MadeGood (snippet) $135k–$150k. Both rely on several tools at once (Profitero, Stackline, Salsify, Syndigo) plus agencies. Neither posting complains about them.
- **Delivery Hero global pricing, Lyft dynamic pricing, Instacart and DoorDash boards:** I found nothing about competitor data, so these postings give no signal about CI pain.

**Engineering and case write-ups**
- **Indian online retailer (Zilliz vendor case):** Its FAISS-based matching across more than 20M SKUs needed about 400 GB of RAM, and some batch jobs took up to 12 days. The case also warns that a small match-error rate turns into pricing errors.
- **Meesho pricing-recommendation blog:** It matches by image and text within its own catalogue. The page returned 403, so I could only read a summary.

**Community (Hacker News, 2024–2025)**
- The people running Swedish grocery and contact-lens comparison services both cite matching, scraper maintenance, zip-code pricing and occasional blocking. One said AI matching was untrustworthy, so they verify by hand.
- An agency that built a beauty-brand monitor needed an admin tool to match across sizes and EANs.

**Vendor-sourced (logged, not buyer voice)**
- Grepsr, ProWebScraper, Dealavo, ScrapeHero, Slashdot (a Price2Spy promo), Import.io, Zyte and Massive all argue that in-house builds fail silently and cost far more than expected. ProWebScraper puts a figure on it: 850–1,300 maintenance hours a year for 50 sites, which is $64k–$156k at $75–$120/hr. It also names two customers who moved:
  - Landmark Group: an analyst spent 6 hours a week on scrapers and still got only 60–70% coverage.
  - Portwest: its previous scraping API had a 60% success rate.
- Massive admits a trade-off for SaaS buyers: "dependence on the vendor's coverage and matching quality".

## Top complaints (41 rows)
| Category | Rows | First-hand / job | Vendor-sourced | Sev-3 rows |
|---|---|---|---|---|
| accuracy/matching | 9 | 4 | 5 | 1 |
| other: scraper maintenance and silent breakage | 4 | 3 | 1 | 1 |
| legal/access/blocking | 4 | 1 | 3 | 2 |
| coverage (zip, store, multi-market, online-only) | 4 | 2 | 2 | 2 |
| trust/auditability | 4 | 2 | 2 | 1 |
| price/cost (incl. in-house team cost) | 4 | 1 | 3 | 1 |
| freshness/latency | 3 | 0 | 3 | 1 |
| rigidity/customisation (bespoke in-house tools) | 2 | 2 | 0 | 2 |
| integration/export/API | 2 | 1 | 1 | 0 |
| scale/performance | 1 | 0 | 1 | 0 |
| vendor dependence | 1 | 0 | 1 | 0 |
| onboarding/time to value | 1 | 0 | 1 | 0 |
| other (manual Excel CI; content accuracy) | 2 | 2 | 0 | 0 |

## What buyers praise or don't complain about
- The builders who have done it say scraping itself "was not that hard". Their pain is in matching and maintenance.
- The self-promotional DEV author, who sells scraper bundles, concedes that paid tools win on setup time, support/SLA, integrations and the absence of maintenance.
- The digital shelf postings at Kraft Heinz and MadeGood treat Profitero, Stackline and Salsify as standard tooling. They express no dissatisfaction.
- A fair finding: the job postings almost never complain about vendors. They state the need (multi-market monitoring, data integrity, matching) and staff a team for it.

## Sources that refused access
- Refused automated access (403): Medium (Quinbay/Blibli price intelligence, Ficstar), The Muse job mirrors, the Meesho tech blog, Instacart tech blog, Uber's careers API.
- WebFetch cannot fetch reddit.com.
- Uber, Deliveroo/Index Ventures, Colgate, Fridababy and tires-easy postings had expired (404).
- The Morning Context article was cut off, possibly by a paywall.
- The fallback search tool had no credits.

## Sources
1. https://news.ycombinator.com/item?id=44086884 (2025-05)
2. https://news.ycombinator.com/item?id=41179186 and 41179256 (2024-08)
3. https://news.ycombinator.com/item?id=41179270, 41179772 (2024-08)
4. https://news.ycombinator.com/item?id=41179151 (2024-08)
5. https://news.ycombinator.com/item?id=41215856 (2024-08)
6. https://www.amazon.jobs/en/jobs/10612369/business-analyst-i-cmt (2026-11)
7. https://www.amazon.jobs/en/jobs/10530901/applied-scientist-cmt (2026-09)
8. https://www.uber.com/careers/list/157246/ (snippet; expired)
9. https://www.themuse.com/jobs/uber/senior-manager-strategic-intelligence (snippet; 403)
10. https://www.themuse.com/jobs/uber/competition-strategy-insights-associate-emea (snippet; 403)
11. https://careers.deliveryhero.com/job/manager-pricing-in-dubai-uae-jid-4636 (expired, undated)
12. https://app.qureos.com/jobs/pricing-strategy-analyst-quick-commerce-dsp-strategy-and-performance-team-1761386989680 (2025)
13. https://builtin.com/job/senior-analyst-digital-shelf-instacart-and-amazon/4793000 (2025)
14. https://job-boards.greenhouse.io/riversidenaturalfoodsltd/jobs/4826564008 (snippet)
15. https://zilliz.com/customers/indian-online-retailer (undated)
16. https://dev.to/vhub_systems_ed5641f65d59/how-i-monitor-500-competitor-prices-daily-for-8month-vs-299month-for-price-intelligence-41ea (2026-04)
17. https://www.grepsr.com/?p=30404 (2026-02)
18. https://prowebscraper.com/articles/scraper-breakage (2026-03)
19. https://dealavo.com/en/homemade-competitor-price-analysis-tool/ (2026-08)
20. https://www.scrapehero.com/data-notes/5-reasons-competitor-price-tracking-fails-at-scale/ (undated)
21. https://slashdot.org/content/?p=236 (2025-08)
22. https://import.io/post/the-hidden-cost-of-web-scraping-why-data-teams-are-moving-to-market-intelligence-platforms (2026-04)
23. https://www.joinmassive.com/blog/competitor-price-monitoring (2026-06)
24. https://www.zyte.com/learn/web-scraping-for-pricing-intelligence/ (2026-02)
25. https://groupbwt.com/case/development-ai-product-matching-pipelines-for-retail-sector/ (2026-05)
26. https://www.merkle.com/en/work/case-studies/large-retailer-marketplace.html (undated)
27. https://houtini.com/solutions/competitor-price-monitoring/ (undated)
28. https://www.actowizsolutions.com/quick-commerce-price-dynamics-india-zepto-blinkit-swiggy.php (snippet, undated)

## Sources tried

- WebSearch x15 (budget fully used): engineering blogs on in-house price monitoring (mostly vendor content); q-commerce pricing analyst postings (Deliveroo Hop, Delivery Hero, Amazon EG, Fairdeal); scraping engineer postings (Competera, WebDataGuru, no buyer companies); Indian marketplace tech blogs (only Meesho); Uber/DoorDash/Lyft/Instacart CI roles (Uber only); Zepto/Blinkit/Instamart roles (no usable postings); build-vs-buy vendor replacement (vendor blogs only); Reddit r/webscraping (no Reddit results); domain-restricted search of engineering blogs (Medium vendor posts only); Greenhouse/Lever/Ashby scraping+pricing roles (Similarweb, AlphaSense, tires-easy, not in scope); digital shelf manager postings (Kraft Heinz, MadeGood, Diageo, Colgate); retailer in-house build talks (none found); q-commerce in-house tracking news (none); grocery price-intelligence analyst postings (none)
- WebFetch Delivery Hero/talabat Manager Pricing: worked (expired, undated)
- WebFetch Delivery Hero Senior Pricing Analyst Global Pricing: worked, but no competitor-data content
- WebFetch Qureos Amazon EG quick-commerce pricing analyst: worked
- WebFetch Index Ventures Deliveroo category pricing analyst (2 URLs): 404 (expired)
- WebFetch Uber careers 157246/159722 and jobs.uber.com: redirects then 404; Uber search API 403
- WebFetch The Muse Uber CI postings: 403 refused, not circumvented
- WebFetch Medium (Quinbay price intelligence, Ficstar): 403 refused
- WebFetch meesho.io tech blog: 403 refused
- WebFetch tech.instacart.com: 403 refused
- WebFetch engineering.zalando.com pricing tag: 404
- WebFetch reddit.com: tool cannot fetch reddit, not attempted otherwise
- WebFetch Zilliz Indian online retailer case: worked
- WebFetch Hacker News via public Algolia API: several queries worked (competitor price scraping, price monitoring, Bright Data, Nielsen, competitor pricing, 'scrape our competitors'); Prisync/Profitero/Competera/Price2Spy returned 0 hits
- WebFetch amazon.jobs public search JSON and two CMT postings: worked
- WebFetch Greenhouse public API (Lyft, Instacart, DoorDash): worked, no CI-relevant postings; Lever API Meesho truncated, Zepto 404
- WebFetch builtin.com Kraft Heinz digital shelf posting: worked; builtin search for Uber CI: no results
- WebFetch Riverside Natural Foods Greenhouse URL: returned job index, not the posting
- WebFetch Fridababy Workable, Colgate, Diageo postings: 404, unavailable or template page
- WebFetch iimjobs Zepto posting: page had no job content
- WebFetch tires-easy Greenhouse posting: 404
- WebFetch vendor pages (Grepsr, ProWebScraper, Dealavo, ScrapeHero x2, Slashdot/Price2Spy, Import.io, Massive, Zyte, Apify, GroupBWT, Merkle, Houtini, DEV vhub): worked, logged as vendor-sourced
- WebFetch The Morning Context q-commerce piece: truncated, possibly paywalled
- WebFetch Smartprix q-commerce comparison tool article: worked, no complaint content
- WebFetch Wiser blog URL: returned blog index only
- fallback search tool: failed with zero credits balance; the fallback scraper not used to avoid getting around blocked sites

## Gaps

- No first-hand public account found of a buyer replacing a named CI vendor (Profitero, DataWeave, Wiser, Intelligence Node, NielsenIQ, Circana, Stackline, CommerceIQ) with an in-house build, or moving back. Every switch story is vendor-sourced and anonymized.
- Budget-holder voice (VP/Head of pricing, e-commerce, RGM) on price, ROI or build vs buy is essentially absent. The only price complaint (Prisync $299/mo) comes from a self-promotional author who sells scraper bundles.
- Uber CI postings could only be seen as search snippets (pages expired or 403). I could not see verbatim text or posting dates. The salary figure ($203k-$225.5k) comes from a snippet.
- No ride-hailing, quick-commerce (Zepto/Blinkit/Instamart/Swiggy) or Indian food-delivery job postings or engineering blogs describing competitor-price systems were reachable. Meesho and Medium-hosted blogs returned 403.
- Pincode/dark-store-level coverage pain in Indian quick commerce is supported only by a vendor snippet (Actowiz), not by buyer evidence.
- Reddit, LinkedIn and G2/Capterra were not accessible in this sweep, so practitioner complaints there are not represented except as vendor-quoted secondhand reviews.
- Few job postings state in-house team cost. Only Kraft Heinz ($88k-$110k) and MadeGood ($135k-$150k, snippet) digital shelf roles and Uber's senior CI manager (snippet) gave salaries. No posting gave headcount.
- Most job postings list monitoring duties without describing pain, so the pain categories for job-posting rows are inferred and weak.
