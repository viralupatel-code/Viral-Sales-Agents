# Workstream 03: Buyer pain and voice of customer

**Bottom line**
1. In public reviews, the most common complaint about vendors in all three delivery models is data quality: wrong matches, inaccurate numbers and late data. Complaints about the delivery model itself are rarer and weaker.
2. The only pain that clearly comes from the model is rigid coverage in packaged SaaS: weak outside Amazon, no regional retailers, and slow to add new sites. Full service already fixes this pain, and buyers of full service mostly praise the people.
3. I found no buyer evidence of demand for *self-serve* competitive intelligence. The evidence points the other way: SaaS vendors are adding managed services. The better bet is accountable, auditable data delivered through a product, not a do-it-yourself tool.

Evidence quality: thin. Review sites hold tens to a few hundred reviews per vendor. Most pros and cons counts are G2's AI-generated tags. Reddit was not reachable by my search tool. I found no first-person switching stories from named buyers.

## What buyers complain about, by delivery model

**Full service (DataWeave).** G2 gives it about 4.4/5 from roughly 80 reviews. Its tagged cons are few: software bugs (4) and expensive (3). Reviewers name product matching as the weak point; one says the tool cannot fully match their assortment to competitors' products. Reviewers praise support, delivery speed and the team's flexibility with requests [1][2]. I found no reviews that complain about slowness, onboarding time or dependence on vendor staff, which are the pains the hypothesis assumes. The sample is small and self-selected.

**Hybrid (NielsenIQ, Circana).** Evidence is very thin. Gartner Peer Insights has 2 reviews of NIQ Data Impact (average 4.0). One says the cost is far too high for what the product offers. It also says the product is strong on out-of-stock and digital shelf data but lacks retailer metrics and has trouble with direct API access to large US retailers [3]. Both companies spent 2025 adding e-commerce, quick-commerce and marketplace coverage to their panels [4][5]. That suggests coverage of live, non-panel channels was a known gap, but it is not buyer testimony.

**Packaged SaaS (Stackline, CommerceIQ, Profitero).** This is where most of the complaints sit, and they are mostly about data:
- Stackline (G2 4.4, about 245 reviews): data inaccuracy (19) and data delays (10) are its top tagged cons. Reviewers report getting different numbers for the same period, being unable to combine retailers into a total-channel view, and having to keep sending the vendor new products to compare [6][7].
- CommerceIQ (G2 4.2, 28 reviews): data inaccuracy (7), slow performance (4) and bugs that reduce trust (3) [8].
- Profitero+ (G2 4.3, 27 reviews): mixed on accuracy. One reviewer says its sales estimates are within 10% of their actual sales. Another says the data is not timely or granular enough for fast trading decisions, especially outside Amazon [9]. That comment is the clearest buyer evidence for the "marketplace-centric" part of the hypothesis.
- One Gartner reviewer criticised a different SaaS tool for focusing heavily on Walmart and Amazon [10]. A competing vendor's October 2026 post says enterprise buyers face multi-month deployments, quarters-long waits for regional-retailer scrapers, and scrapers that break without anyone noticing [11]. That post is vendor marketing.

## Classification of pains

| Pain | Model(s) where seen | Who feels it | Strength of evidence | Workaround seen |
|---|---|---|---|---|
| Accuracy / product matching | All three | Category, e-commerce and pricing managers | Strongest; appears for every vendor | Second source; manual checks |
| Freshness / data delays | SaaS mostly | Trading and retail-media teams | Moderate (Stackline 10 tags; Profitero comment) | None documented |
| Coverage (non-Amazon, regional, app, pincode) | SaaS, hybrid | Brand e-commerce leads; quick-commerce brands | Moderate, partly vendor-sourced | Point scraping vendors; in-house |
| Price | Full service, hybrid | Budget owners | Weak (3 DataWeave tags, 1 NIQ review) | Cheaper point tools |
| Rigidity / customisation | SaaS | Analysts | Weak to moderate | Exports, API, BI |
| Dependence on vendor people | SaaS (submitting products), not full service | Analysts | Weak | — |
| Lack of self-serve | None found | — | No evidence found | — |
| Integration into pricing/BI | SaaS | Analysts | Weak (Stackline export limits) | API |
| Trust and auditability | All | Digital-shelf leads | Moderate: DCG benchmark | Not documented |

The strongest trust signal comes from DCG's 2024 benchmark of 83 manufacturers. Average confidence in the accuracy of digital shelf metric reporting was 60%. I could only find this figure in DCG's own LinkedIn post, not in the report [12].

I could not establish how often each pain occurs or what it costs buyers. No source puts a number on these.

## Is the pain about the delivery model or about data quality?

Mostly data quality. Accuracy and matching complaints appear in every bucket, including packaged SaaS, which is supposed to be the "fast and usable" option. Users of the full-service example praise the people rather than resent them. The one pain clearly tied to a model is SaaS rigidity and weak coverage outside Amazon-style marketplaces. Full service already solves that, at the cost of turnaround time. Whether that turnaround is a real buyer complaint is supported only by vendor marketing [11]. So the hypothesis that "none of the three models fits" holds only weakly. "No vendor's data is trusted enough" holds better.

## Evidence that buyers want someone accountable (against self-serve)

- Profitero, the sponsor's example of a packaged product, relaunched as **Profitero+** on 20 May 2025. It added Mars United's managed services covering media, content, operations and strategy, explicitly so that customers can act on the insights [13]. Profitero is owned by Publicis (acquired 2022, about $210M) [14]. It now sits closer to hybrid than to pure SaaS, which also affects the sponsor's vendor classification.
- Salsify sells digital shelf "managed services" as an annual subscription [15].
- Do-it-yourself scraping is getting harder. In a December 2025 survey of the Apify and Web Scraping Club communities, more than 62% reported higher infrastructure costs year on year, and 23.3% reported increases above 30% [16]. Cheap no-code AI scrapers exist, but even vendor sources call upkeep a standing maintenance job [17]. This raises the value of a provider who is accountable for keeping data collection running.

## Willingness to pay and in-house builds

- **In-house teams exist at digital natives.** Uber has hired Senior and Staff Scientists for Competitive Intelligence within a Global Intelligence team that combines external and internal data. The US base salary range is $190k–$211k [18][19]. Meesho built its own image- and text-based product matching for a price-recommendation tool [20]. *Estimate:* three such scientists cost about $600k in base pay a year (3 × $200k). That is about 14 times Stackline's median contract ($600k / $42.5k). The comparison suggests these buyers spend heavily but buy capability as raw data and APIs feeding their own models, not dashboards. This is my inference.
- **Price points.** On Vendr, Stackline's median buyer pays $42,500 a year (range $35,000–$156,768), based on purchases from January 2024 to March 2026 [21]. A low-end competitor advertises $300 per module per month [11]. A vendor estimates mid-scale in-house scraping at $259k–$476k a year [17].
- **Switching.** I found no documented switching event with a named buyer and stated reasons. Vendor-written "alternatives" posts are not evidence. Quick commerce in India is served by many low-cost scraping vendors that offer pincode-level data [22]. That shows demand exists but suggests prices are falling at the low end.

## Key numbers

| Metric | Value | Basis | Source | Date |
|---|---|---|---|---|
| Stackline G2 rating / reviews | 4.4 / ~245 | third-party | [6] | accessed Dec 2026 |
| Stackline "data inaccuracy" / "data delays" tags | 19 / 10 | third-party (AI-tagged) | [7] | accessed Dec 2026 |
| CommerceIQ G2 inaccuracy / slow / bugs tags | 7 / 4 / 3 | third-party (AI-tagged) | [8] | accessed Dec 2026 |
| DataWeave G2 rating; bugs / expensive tags | 4.4 (~80); 4 / 3 | third-party (AI-tagged) | [1][2] | accessed Dec 2026 |
| Profitero+ G2 rating / reviews | 4.3 / 27 | third-party | [9] | accessed Dec 2026 |
| NIQ Data Impact Gartner reviews | 2 (avg 4.0) | third-party | [3] | accessed Dec 2026 |
| Avg manufacturer confidence in DS metric accuracy | 60% (n=83) | third-party, secondary | [12] | 2024 data |
| Scrapers reporting higher infra cost YoY | >62% | third-party (community survey) | [16] | Dec 2025 |
| Stackline median ACV (range) | $42,500 ($35k–$156.8k) | third-party (transactions) | [21] | Jan 2024–Mar 2026 |
| Uber CI scientist base (US) | $190k–$211k | employer-stated | [18] | posting date unknown |
| 3-person in-house CI team vs Stackline median | ~$600k, ~14x | estimate | [18][21] | — |
| In-house mid-scale scraping cost | $259k–$476k/yr | vendor-claimed | [17] | 2026 |

## What I could not establish

- How often each pain occurs and what it costs buyers in money. No survey or review quantifies this.
- Any named buyer's switching story or RFP, especially from ride-hailing, food delivery or quick commerce. Reddit was blocked for my tool. G2 and Gartner pages returned 403, so I relied on search-surfaced extracts and AI-generated tags.
- What delivery format digital natives want (API, data feed or dashboard). This needs about 10 buyer interviews with pricing and CI leads.
- Full-service contract prices, and whether the sponsor's own customers complain about turnaround time. This needs win/loss and churn data from the sponsor.
- CommerceIQ's current ownership. One search summary claimed a Lowe's link, which I could not verify, so I did not use it.

## Sources

1. G2, DataWeave reviews — https://www.g2.com/products/dataweave/reviews (accessed 2026-12-08)
2. G2, DataWeave comparisons — https://www.g2.com/compare/dataweave-vs-stackline ; https://www.g2.com/compare/dataweave-vs-intelligencenode (accessed 2026-12-08)
3. Gartner Peer Insights, NIQ Data Impact — https://www.gartner.com/reviews/product/nielseniq-data-impact (accessed 2026-12-08)
4. Circana, channel splits release — https://www.circana.com/post/circana-enhances-complete-market-solution-with-new-channel-splits-for-superior-omnichannel-insights (2025-07-08)
5. NIQ, Full View adds club retailer — https://nielseniq.com/global/en/news-center/2025/niqs-full-view-measurement-now-includes-largest-u-s-club-retailer/ (2025-05-19)
6. G2, Stackline reviews — https://www.g2.com/products/stackline/reviews (accessed 2026-12-08)
7. G2, Profitero+ vs Stackline comparison — https://www.g2.com/compare/profitero-vs-stackline (accessed 2026-12-08)
8. G2, CommerceIQ/Pacvue/Stackline comparison — https://www.g2.com/compare/commerceiq-vs-pacvue-vs-stackline (accessed 2026-12-08)
9. G2, Profitero+ reviews — https://www.g2.com/products/profitero/reviews_and_filters (accessed 2026-12-08)
10. Gartner Peer Insights, Profitero alternatives — https://www.gartner.com/reviews/product/profitero/alternatives (accessed 2026-12-08)
11. MetricsCart, "Top 3 Profitero alternatives" (competitor marketing) — https://metricscart.com/digital-shelf-notes/profitero-alternatives-cpg-conglomerates/ (2026-10-26)
12. DCG benchmark figure as posted on LinkedIn — https://ie.linkedin.com/in/hugh-kearney (2024 data; secondary)
13. Profitero, "Introducing Profitero+" — https://www.profitero.com/blog/introducing-profitero-plus (2025-05-20)
14. Marketing Dive, Publicis acquires Profitero — https://www.marketingdive.com/news/publicis-acquires-profitero-analytics-commerce/623306/ (2022)
15. Salsify Managed Services — https://www.salsify.com/resources/programs/managed-services/ (accessed 2026-12-08)
16. Apify, State of web scraping report 2026 — https://blog.apify.com/web-scraping-report-2026/ ; https://get.apify.com/hubfs/apify-state-of-web-scraping-report-2026.pdf (survey Dec 2025)
17. Import.io, "Scaling web data extraction from DIY to managed" (cites Ficstar) — https://www.import.io/post/scaling-web-data-extraction-diy-to-managed (2026)
18. Uber, Senior Scientist, Competitive Intelligence — https://www.uber.com/careers/list/157246/ ; https://www.themuse.com/jobs/uber/senior-scientist-competitive-intelligence (posting date not shown)
19. Uber, Staff Scientist, Competitive Intelligence — https://jobs.anitab.org/companies/uber/jobs/66346507-staff-scientist-competitive-intelligence (closed; date not shown)
20. Meesho tech blog, price recommendation tool — https://meesho.io/blog/tech-pricing-recommendation-tool-bharat-sellers (2022)
21. Vendr, Stackline pricing — https://www.vendr.com/marketplace/stackline (data Jan 2024–Mar 2026)
22. Example quick-commerce scraping vendor pages — https://www.actowizsolutions.com/pincode-level-quick-commerce-intelligence.php ; https://www.42signals.com/blog/visibility-on-quick-commerce-platforms/ (2025–2026, vendor marketing)
