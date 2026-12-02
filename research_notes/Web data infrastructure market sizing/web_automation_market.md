# Browser automation, AI web agents and "website-to-API" tooling: market size, revenue base, usage, demand and structure (research date 2 Dec 2026)

> **Provenance and limits (read first).**
> - Every figure below was extracted from WebSearch result summaries. WebFetch was blocked for every host tried (sec.gov-hosted UiPath 8-K, ir.uipath.com, businesswire, techcrunch, sacra.com, blog.onkernel.com, taskade, joinmassive, wikipedia, api.npmjs.org all failed DNS/allowlist), `gh api` was refused (repos not enabled for this session) and a direct curl to the npm and PyPI stats APIs returned nothing. So **no page was read in full**; analyst press pages and vendor posts were not opened.
> - The WebSearch budget for the turn ran out after about 30 searches. The demand-side surveys (McKinsey, KPMG, Deloitte, PwC, IDC, Forrester, Bain, BCG, Menlo, a16z), the "no API" / open-banking quantification, and npm/PyPI/GitHub usage metrics were **not searched**. They are listed as Gaps with exact search targets.
> - Link convention: `[Source](URL)` is the result the summary drew from. `[Source*](URL)` means the summary did not tie the number to one URL and I cite the nearest listing in the result set (verify before quoting).
> - Tags: **[A]** analyst/market-research estimate, **[P]** primary company statement or filing, **[T]** third-party estimate (Sacra, Latka, CB Insights, etc.), **[V]** vendor marketing claim. "Pub" = publication year, "Base" = base year.
> - Dated (pre-2024) data is flagged **DATED**.
> - Derived numbers (my arithmetic) are marked **(calc)**.

---

## 1. Market sizes (2024, 2025, 2026, 2030+, CAGR) across analyst houses, and overlaps

### Takeaway
Analyst "market sizes" for the same neighbour differ 4-6x (RPA 2025: $4.7B to $28.3B; iPaaS 2025: $7B to $17.6B; automation testing 2025: $20.6B to $37.8B) because of scope, so no single house can anchor a serviceable market. The only vendor-revenue-anchored numbers (Gartner RPA software $3.6-3.8B in 2024; UiPath $1.61B FY26 revenue) are far smaller than the headline houses. The segments closest to "web actions + structured web data" (web scraping, web-automation tools) are small, about $1.0-1.4B in 2025, and no analyst house sizes "unified API" or "browser infrastructure" separately.

### Cited Findings

**A. RPA / intelligent automation (spread across 6 houses)**
- Gartner [A, but vendor-revenue based]: RPA software market grew 14.5% to **$3.6B in 2024**; Gartner says gen-AI, computer-use and agentic automation slowed RPA growth in 2024; top vendors UiPath, Microsoft, Automation Anywhere (pub 2025; base 2024) — [Gartner market-share abstract*](https://www.gartner.com/en/documents/6842834)
- Gartner Magic Quadrant commentary: market generated **$3.8B, +18% YoY** (pub 2025; base 2024; conflicts with the $3.6B / +14.5% above, likely different scope or revision) — [ChannelLife on 2025 Gartner MQ](https://channellife.com.au/story/uipath-leads-2025-gartner-magic-quadrant-as-rpa-market-grows)
- Gartner earlier abstract: RPA software $3.2B in 2023 vs $2.6B in 2022 (pub 2024; DATED base 2022-23) — [Gartner abstract*](https://www.gartner.com/en/documents/5614191). A Gartner 2025 market-share abstract exists but the retrieved text gave no revenue — [Gartner abstract*](https://www.gartner.com/en/documents/7878577)
- Grand View Research [A], Jan 2025 edition: **$3.79B in 2024 to $30.85B by 2030, CAGR 43.9% (2025-30)** — [GII listing of GVR report*](https://www.gii.co.jp/report/grvi1654474-robotic-process-automation-market-size-share.html). Note the $30.85B 2030 endpoint is identical to the 2023 edition's (CAGR 39.9% 2023-30), which suggests a recycled endpoint — [PR Newswire, GVR 2023 edition](https://prnewswire.com/news-releases/robotic-process-automation-market-worth-30-850-0-million-by-2030-grand-view-research-inc-301764251.html)
- Grand View Research [A], later edition: **$4.7B (2025), $6.0B (2026), $35.8B (2033), CAGR 29.0% 2026-33** — [Grand View RPA page](https://grandviewresearch.com/industry-analysis/robotic-process-automation-rpa-market)
- Fortune Business Insights [A]: **$22.58B (2025), $27.22B (2026), $110.06B (2034)** — [FBI RPA](https://www.fortunebusinessinsights.com/pt/robotic-process-automation-rpa-market-102042). Implied 2026-34 CAGR about 19.1% (calc)
- Precedence Research [A] (pub Dec 2025): **$28.31B (2025), $35.27B (2026), $247.34B (2035)**; implied 2026-35 CAGR about 24.2% (calc) — [Precedence PR via AOL](https://lite.aol.com/news/story/0022/20251216/9602968.htm)
- Polaris Market Research [A]: **$26.10B (2025)**, CAGR 38.3% 2026-34 — [Polaris](https://polarismarketresearch.com/industry-analysis/robotic-process-automation-market)
- The Business Research Company via Research and Markets [A]: **$9.91B (2025) to $12.35B (2026), CAGR 24.7%** — [Research and Markets*](https://www.researchandmarkets.com/reports/5951818/robotic-process-automation-rpa-market-report)
- Technavio [A]: **+$54.27B incremental 2025-30, CAGR 41.3%** (increment, not a level) — [Technavio](https://labs.technavio.com/report/robotic-process-automation-market-industry-analysis)

**B. AI agents (horizontal) and computer-use / browser agents**
- MarketsandMarkets [A]: AI agents **$5.26B (2024), $7.84B (2025), $52.62B (2030), CAGR 46.3%** (pub 2025; base 2025). An older edition showed $5.1B (2024) to $47.1B (2030), CAGR 44.8% — [M&M press release](https://www.marketsandmarkets.com/PressReleases/ai-agents.asp); [M&M report page*](https://www.marketsandmarkets.com/Market-Reports/ai-agents-market-15761548.html)
- BCC Research [A]: AI agents **$8B (2025) to $48.3B (2030), CAGR 43.3%** — [BCC](https://www.bccresearch.com/pressroom/ait/ai-agents-market-to-grow-433-annually)
- Grand View Research [A], second-hand only (a LinkedIn post, treat cautiously): **$50.31B by 2030, CAGR 45.8% 2025-30** — [LinkedIn post*](https://ee.linkedin.com/in/pavel-kalabin)
- Omdia [A], headline only (body not read): Asia-Pacific AI agent market to grow **14-fold to US$112B by 2030** — [SCMP](https://scmp.com/tech/tech-trends/article/3371814/asia-pacific-ai-agent-market-surge-14-fold-us112-billion-2030-omdia-says)
- Knowledge Sourcing Intelligence [A], computer-use AI: **$1.05B (2026) to $8.20B (2031), CAGR 50.8%** — [KSI](https://www.knowledge-sourcing.com/report/computer-use-ai-market)
- Market Intelo [A, low-quality aggregator], computer-using agents: about **$0.5B (2025) to $54.8B (2034), CAGR about 60%** — [Market Intelo](https://marketintelo.com/report/computer-using-agents-market)
- Meticulous Research has a 2026-2032 outlook titled "Computer-Use Agents and Software Automation Without APIs"; figures not retrieved — [Meticulous](https://www.meticulousresearch.com/meticulous-next/computer-use-agents-outlook-2026-2032)
- Dataintelo [A, low-quality aggregator], "AI enterprise browser assistant": **$3.8B (2025) to $18.2B (2034), CAGR 18.5%** — [Dataintelo](https://dataintelo.com/report/ai-enterprise-browser-assistant-market)
- Gartner [A, forecast], pub 26 Aug 2025: **40% of enterprise apps will feature task-specific AI agents by end of 2026, up from <5% in 2025**; one-third of agentic implementations will combine agents with different skills by 2027; multi-agent ecosystems by 2029 — [Gartner press release](https://www.gartner.com/en/newsroom/press-releases/2025-08-26-gartner-predicts-40-percent-of-enterprise-apps-will-feature-task-specific-ai-agents-by-2026-up-from-less-than-5-percent-in-2025)

**C. Browser automation / web automation tools / web scraping (closest to the product)**
- No analyst house publishes a "headless browser infrastructure" or "browser-agent infrastructure" market; searches returned only the categories below — [search result set incl. Orbis/Market Research Intellect/360iResearch listings](https://orbisresearch.com/reports/index/global-web-automation-tool-market-growth-status-and-outlook-2024-2030)
- Web automation tool market [A, LP Information/Orbis-type report]: **$1.125B (2024), CAGR 12.5%** — [Orbis Research listing*](https://orbisresearch.com/reports/index/global-web-automation-tool-market-growth-status-and-outlook-2024-2030)
- Market Research Intellect [A]: web automation tool market **$1.41B (2025) to $5.72B (2035)** (the 15% CAGR cited is for 2027-35 only) — [Market Research Intellect](https://www.marketresearchintellect.com/product/web-automation-tool-market/)
- Mordor Intelligence [A], web scraping: **$1.34B (2025), $1.56B (2026), $3.49B (2031), CAGR 17.39%** (pub 2026 edition); cloud deployment was 67.45% of 2025 revenue — [GII listing of Mordor report*](https://www.giiresearch.com/report/moi2100261-web-scraping-market-share-analysis-industry-trends.html); [Mordor page](https://mordorintelligence.com/industry-reports/web-scraping-market)
- Mordor older edition (as cited by PromptCloud, pub 2025): **$1.03B (2024) to about $2B (2030), about 14% CAGR** — [PromptCloud](https://www.promptcloud.com/blog/state-of-web-scraping-2025-report)
- The Business Research Company [A], web scraping: **$0.99B (2025), $1.17B (2026), $2.28B (2030), CAGR 18.2-18.5%** — [TBRC](https://www.thebusinessresearchcompany.com/report/web-scraping-market-report)
- Global Industry Analysts [A], web scraping *software* only: **$909.9M (2024) to $1.9B (2030), CAGR 13.4%** — [GII](https://www.gii.co.jp/report/go1793962-web-scraping-software.html)
- General-purpose browser software (not relevant; consumer browsers) is $28.66B (2025) to $47.54B (2032) per 360iResearch, noted only to avoid mis-pulling it — [360iResearch*](https://www.360iresearch.com/library/intelligence/browser-software)

**D. iPaaS (workflow and integration platforms) and unified / embedded API**
- Spread of 2025 baselines **[A]**: Trend X Insights $7.25B (2025) to $46.02B (2034) — [Trend X](https://trendxinsights.com/syndicated-market-research-reports/ipaas-market/); Marketintelo $7.4B to $18.2B (2034), 13.2% CAGR — [Marketintelo](https://marketintelo.com/report/ipaas-market); Spherical Insights $7.75B (2025) to $45.26B (2035), 19.3% — [Spherical](https://www.sphericalinsights.com/blogs/top-15-companies-in-global-integration-platform-as-a-service-ipaas-market-statistics-report-till-2035)
- The Business Research Company: **$13.88B (2025) to $54.78B (2030), CAGR 30.8%** — [TBRC](https://www.thebusinessresearchcompany.com/report/integrated-platform-as-a-service-ipaas-global-market-report)
- Fortune Business Insights: **$15.63B (2025) to $108.76B (2034), CAGR 24.2%** — [FBI iPaaS](https://www.fortunebusinessinsights.com/integration-platform-as-a-service-ipaas-markt-109835)
- DIResearch: $16.5B (2025) to $72.7B (2032), 23.59% — [DIR listing](https://www.marketresearch.com/Deep-Insights-Research-Co-DIR-v4285/Global-Integration-Platform-Service-iPaaS-41706495)
- Market Research Future: $16.73B (2025) to $211.36B (2035) (outlier) — [MRFR](https://www.marketresearchfuture.com/reports/integration-platform-as-a-service-market/market-trends)
- Research and Markets: **$8.7B (2024) to $39.2B (2030), CAGR 28.6%** — [R&M](https://www.researchandmarkets.com/reports/5030178/integration-platform-as-a-service-ipaas)
- Global Info Research: $10.33B (2024) to $46.93B (2031), 24.4% — [GIR listing](https://marketresearch.com/GlobalInfoResearch-v4117/Global-Integration-Platform-Service-iPaaS-39349721)
- Technavio: **+$28.87B 2025-30, CAGR 31.5%** — [Technavio iPaaS](https://www.technavio.com/report/ipaas-market-analysis)
- Embedded iPaaS appears only as a segment of iPaaS in analyst reports; no standalone number for embedded iPaaS or "unified API" was returned (LP Information and GlobalInfoResearch sell "Embedded Integration Platforms" reports, figures paywalled) — [GlobalInfoResearch listing](https://www.marketresearch.com/GlobalInfoResearch-v4117/Global-Embedded-Integration-Platforms-Company-41421120); [Cyclr blog on embedded iPaaS](https://cyclr.com/blog/ipaas-market-growth-as-embedded-ipaas-continues-to-rise)

**E. Web / UI testing automation (Playwright, Selenium, Puppeteer are mainly used here)**
- Fortune Business Insights: automation testing **$20.60B (2025), $24.25B (2026), $84.22B (2034), CAGR 16.84%** — [FBI](https://www.fortunebusinessinsights.com/automation-testing-market-107180)
- Mordor Intelligence: **$40.44B (2026) to $78.94B (2031), CAGR 14.32%** (the 2026 base looks high relative to the others; check) — [Mordor](https://www.mordorintelligence.com/industry-reports/automation-testing-market)
- GM Insights: **$35.4B (2025)**, CAGR 14% 2026-35 — [GMI](https://www.gminsights.com/industry-analysis/automation-testing-market)
- IMARC: **$37.8B (2025) to $138.6B (2034), CAGR 15.05%** — [IMARC](https://www.imarcgroup.com/automation-testing-market-statistics)
- Global Industry Analysts via Research and Markets (pub Dec 2024): $136.4B by 2030, CAGR 18.8% 2023-30 (outlier, broader scope) — [Business Wire](https://www.businesswire.com/news/home/20241205245762/en)
- MarketsandMarkets, narrower "AI test automation": **$8.81B (2025) to $35.96B (2032), CAGR 22.3%** — [M&M](https://www.marketsandmarkets.com/PressReleases/ai-test-automation.asp)
- Mordor, wider "software testing": $93.9B by 2030 (headline only) — [Webull/Mordor PR](https://www.webull.com/news/13963680995853312)

### Inferences
- **What each market is anchored to.** Gartner ($3.6-3.8B, 2024) and Grand View's lower editions ($3.8-4.7B) track vendor software revenue; UiPath's own $1.61B FY26 revenue is about 40% of Gartner's 2024 total (periods differ, so indicative only). Fortune/Precedence/Polaris ($22-28B, 2025) are about 5-6x larger, so they likely include services/BPO or broader "intelligent automation". For sizing, use the Gartner/UiPath-anchored $3.6-4.7B as the RPA software pool.
- **2025 spreads (max/min):** RPA about 6.0x ($4.7B vs $28.3B); iPaaS about 2.3x ($7.25B vs $16.73B, excluding any Mordor $17.6B); automation testing about 1.8x ($20.6B vs $37.8B); web scraping about 1.4x ($0.99B vs $1.34B); AI agents about 1.02x ($7.84B vs $8B, M&M vs BCC, suspiciously tight, likely a shared methodology).
- **Growth rate disagreement:** 2025-30 CAGRs run 14-17% (testing), 17-18% (web scraping), 12.5% (web automation tools), 24-35% (iPaaS), 41-44% (RPA, GVR/Technavio) vs 19-24% (RPA, Fortune/Precedence; same market, different house), 43-46% (AI agents). A 2030 TAM built from any of the high-CAGR houses mostly reflects the house's growth assumption, not observable demand. UiPath, the largest observable RPA vendor, is growing ARR 11-12% (see section 2), well below the 29-44% RPA CAGRs.
- **Closest analyst pools to "web actions + structured web data API" (2025):** web scraping about $1.0-1.34B, web-automation tools about $1.1-1.4B. These are probably overlapping definitions (both include browser-driven data collection), so do not add them; a combined defensible pool is about $1.0-2.5B at 12-18% CAGR to 2030 (about $2.0-4.5B), with the upper end only if the two are treated as non-overlapping. This is my reading, not a published figure.
- **Overlaps that must not be double counted:** (1) RPA vendors' "AI/agentic" revenue (UiPath AI-product ARR about $200M) is also inside "AI agents". (2) Zapier, Make and n8n are iPaaS/workflow vendors and also position as AI-agent platforms. (3) Playwright, Puppeteer and Selenium are the base libraries for testing automation, browser-infra vendors (Browserless, Browserbase) and scraping; the same session can be counted in all three markets. (4) Web scraping and web-automation-tool definitions overlap (Apify sells both). (5) Unified API / embedded iPaaS (Merge, Apideck, Nango) sits inside iPaaS and is for sites that *have* APIs, so it is adjacent, not additive, to "no-API" tooling. (6) Plaid-style aggregators overlap with "site-to-API" only where credentials-based scraping is used.
- Per-house convergence only exists for AI agents (about $48-53B by 2030) and is a horizontal "all agents" number; browser/computer-use is a sliver. Computer-use-specific estimates differ 10x ($1.05B 2026 per KSI vs $0.5B 2025 and $54.8B 2034 per Market Intelo), so no usable consensus.

### Gaps
- No Gartner/IDC/Forrester iPaaS revenue figure retrieved (Gartner publishes iPaaS market share; only a Gartner abstract URL, https://www.gartner.com/en/documents/6747734, came back without numbers).
- Mordor Intelligence's iPaaS figure (a search summary said $17.55B 2025 to $79.38B 2030, CAGR 35.23%) arrived without a URL, so it is not cited; verify at mordorintelligence.com.
- No MarketsandMarkets or Mordor RPA figure retrieved; no MarketsandMarkets or Grand View iPaaS figure; no Grand View web-scraping or automation-testing figure.
- No US / Europe / India regional splits retrieved (only the Omdia APAC headline). Mordor's web-scraping page says Asia-Pacific is the fastest-growing region at 18.66% CAGR through 2031, but US/EU/India shares were not extracted.
- No analyst figure for the share of RPA that is web-UI (vs desktop/SAP/mainframe) automation, which is the piece relevant to a web-actions API.
- No Bright Data, Zyte, Oxylabs or other large scraping-vendor revenue was searched, so the analyst "web scraping" pool cannot be reconciled against vendor revenue.

---

## 2. The real revenue base of the young category (funding, valuation, ARR, customers)

### Takeaway
The venture-funded pure-play browser-infra / web-agent vendors have disclosed about $185M of equity funding in total (about $224M if Airtop's database-reported $38.8M is included), against revenue evidence that is tiny: Browserbase is estimated at $5-10M ARR (mid-2025, third-party), Browserless at about $1.3M, and only Apify (a scraping/actor marketplace, not a browser-infra pure play) has a company-reported $27M ARR. The large revenue pools are in the incumbents (UiPath $1.85-1.94B ARR, Plaid $0.5B+ ARR, n8n $70-100M ARR est.), not in the young category.

### Cited Findings

**Browser infrastructure and web-agent pure plays**
- **Browserbase:** $40M Series B, June 2025, led by Notable Capital with Kleiner Perkins and CRV, at a reported **$300M valuation** (SiliconAngle says "reportedly"; roughly 4x its prior mark) [P via press / reported] — [SiliconAngle, 17 Jun 2025](https://siliconangle.com/2025/06/17/browserbase-reels-40m-browser-automation-tools); CB Insights dates the round to 22 Apr 2025 — [CB Insights](https://www.cbinsights.com/company/browserbase)
- Browserbase total raised: $67.5M [T] — [Sacra](https://sacra.com/research/browserbase); $68.0M across 3 rounds [T] — [Startupintros](https://startupintros.com/company/browserbase). Earlier rounds: title-level evidence of a $27.5M raise in a year ($6.5M seed plus a Kleiner Perkins-led Series A) — [AIM Research](https://aimresearch.co/?p=12991); [Kleiner Perkins post](https://www.kleinerperkins.com/perspectives/browserbase-AI-seriesa)
- Browserbase usage: **>20,000 developers and >50M browser sessions in 2025 by mid-June, already about double all of 2024** [V, reported at Series B] — [AIM Media House](https://aimmediahouse.com/ai-startups/browserbase-raises-40-million-series-b-as-demand-for-ai-web-automation-accelerates). Homepage claim of **35M+ sessions a month and 10,000+ customers** (also in the repo buyer README) [V] — [Taskade history](https://www.taskade.com/blog/history-of-browserbase.md); [repo README](/home/user/Viral-Sales-Agents/research/web-automation-buyers/README.md)
- Browserbase revenue: **no company-reported figure**. A third-party teardown (dated May 2026) estimates **$5-10M ARR in mid-2025**, built from pricing assumptions [T] — [OpenAIToolsHub](https://www.openaitoolshub.org/ai-product-research/browserbase). One search summary also stated ">1,000 paying customers" with no traceable source (unverified; conflicts with the 10,000+ claim)
- **Browser Use:** $17M seed, March 2025, led by Felicis with A Capital, Nexus Ventures, Y Combinator, Paul Graham, Liquid2, SV Angel, Pioneer Fund; YC W25; **>50,000 GitHub stars** at announcement [P/reported] — [TechCrunch, 23 Mar 2025](https://techcrunch.com/2025/03/23/browser-use-the-tool-making-it-easier-for-ai-agents-to-navigate-websites-raises-17m); [Verdict](https://www.verdict.co.uk/browser-use-raises-17m/); [Felicis](https://felicis.com/blog/browser-use-the-tool-making-it-easier-for-ai-agents-to-navigate-websites-raises-17m). Dealroom lists a "Series A, 7 investors" with no amount or date (unconfirmed) — [Dealroom](https://dealroom.co/companies/browser-use/). **No ARR or revenue found.** Per the repo README, its large logo wall is low-confidence (open-source users, not paid)
- **Kernel:** **$22M seed + Series A, October 2025, led by Accel** (YC, Cintrifuse, Vercel Ventures, Refinery, SV Angel); founded 2025, YC S25; named customers Cash App and Rye; YC lists 6 employees [P/reported] — [SiliconAngle, 9 Oct 2025](https://siliconangle.com/?p=715529); [Accel](https://accel.com/news/our-investment-in-kernel-the-best-browser-infrastructure-for-agents); [Kernel blog](https://blog.onkernel.com/series-a-announcement); [YC](https://ycombinator.com/companies/kernel). Repo README: claims 11,000+ teams [V]. No revenue found
- **TinyFish:** **$47M Series A, August 2025, led by ICONIQ** (USV, Mango Capital, MongoDB Ventures, Alpine Software Group, Sandberg Bernthal); Palo Alto; CEO Sudheesh Nair; founded 2024; claims Fortune 500 production use [P] — [SiliconAngle, 20 Aug 2025](https://siliconangle.com/2025/08/20/tinyfish-raises-47m-expand-deployment-enterprise-web-agents/); [Business Wire](https://www.businesswire.com/news/home/20250820555825/en). No revenue found
- **Anchor Browser:** **$6M seed, October 2025**, led by Blumberg Capital and Gradient Ventures (Google) [P/reported] — [SiliconAngle, 22 Oct 2025](https://siliconangle.com/2025/10/22/anchor-secures-6m-build-next-generation-agentic-browser-automation/); [Globes](https://en.globes.co.il/en/article-1001524333)
- **Skyvern:** **$2.7M seed** per its own blog (date not confirmed; one aggregator lists 18 Dec 2025); CB Insights shows $730K over 2 earlier rounds; YC S23; open source [P] — [Skyvern blog](https://www.skyvern.com/blog/skyvern-we-raised-2-7m-to-fix-browser-automation-open-source/); [CB Insights](https://www.cbinsights.com/company/ikonomos/financials); [Everydev](https://www.everydev.ai/developers/ikonomos-inc). No Series A found
- **Airtop** (formerly Switchboard; Sequoia-backed): databases report about **$38.8-39M total** but round-by-round data conflicts (Signalbase "Raises $25.0M Series", VCBacked "Series Unknown, Jun 2025") and no primary announcement was found [T, low confidence] — [VCBacked](https://www.vcbacked.co/company/airtop); [Signalbase](https://www.trysignalbase.com/news/funding/airtop-raises-250m-series); [Sequoia](https://sequoiacap.com/companies/airtop)
- **Browserless:** single seed in Jan 2022 (Polychrome; amount undisclosed); bootstrapped to about **$1.3M ARR**; 2023 Indie Hackers post cited 15,000 active users and 9,000 GitHub stars [P self-reported / T; partly DATED 2022-23] — [CB Insights](https://www.cbinsights.com/company/browserless/financials); [Everydev](https://www.everydev.ai/developers/browserless). The repo README says Browserless claims 10,000+ paying customers [V] (see inference: conflicts with $1.3M ARR)
- **Composite** (adjacent cross-browser agent): $5.6M seed led by NFDG, Sept 2025 — [TechCrunch](https://techcrunch.com/2025/09/30/composite-gets-backing-from-nfdg-for-its-cross-browser-agent-tool/)
- **Steel.dev, Hyperbrowser, Notte, Parse.bot:** no funding, ARR or customer-count evidence found in this pass (README: Parse.bot has 4,295 public APIs in its marketplace and no named customers; Notte has a ~100-logo wall) — [repo README](/home/user/Viral-Sales-Agents/research/web-automation-buyers/README.md)

**Website-to-API ("Plaid for the rest of the web") vendors**
- **Deck:** **$12M Series A, April 2025, led by Infinity Ventures**; total about $16.5M since Jan 2024; Montreal; founders ex-Flinks; says it covers **100,000+ providers in 40+ countries** [P/V] — [Deck blog](https://deck.co/blog/deck-raises-12m-series-a-to-open-the-webs-data); [PYMNTS](https://www.pymnts.com/?p=2686217); [TechCrunch, 16 Apr 2025](https://techcrunch.com/2025/04/16/deck-raises-12m-to-plaid-ify-any-website-using-ai/); [The AI Insider](https://theaiinsider.tech/?p=33759)
- **Anon:** **$6.5M seed, April 2024** (USV, Abstract Ventures, Impatient Ventures, ex/ante, Blocktower) [P] — [Business Wire](https://www.businesswire.com/news/home/20240424160030/en/Anon-Debuts-Integration-Platform-for-the-Internet-with-6.5M-Funding)
- **Integuru:** YC W24, 5-person team, open-source agent (AGPL-3.0) with **4,700+ GitHub stars**; no funding amount found — [YC](https://ycombinator.com/companies/integuru); [Yespress](https://yespress.io/integuru-yc-w24)

**Scraping/actor platform**
- **Apify:** company press release (Nov 2025) says **$27M ARR, 25,000+ customers, 46,000 active developers** [P, via press release; URL mapping approximate] — [NatLawReview PR*](https://natlawreview.com/press-releases/apify-bets-1m-independent-developers-building-ais-missing-tools). Third-party: Latka about $13.3M (Oct 2024) [T] — [Latka](https://getlatka.com/companies/apify.com); undated $8M ARR mention [T, likely older] — [Chopping Block](https://www.choppingblock.ai/newsletters/weekly-ai-recap-from-a-consulting-project-to-a-web-scraping-platform-with-8m-in-arr). Funding is small: $3.2M over 7 rounds (CB Insights), latest a $2.97M Series B in Apr 2024; other aggregators $3.5-4.4M — [CB Insights](https://www.cbinsights.com/company/apify/financials). Czech press headline says it is profitable with 200,000+ users and was raising "70 million" (almost certainly CZK, consistent with the $2.97M round; my translation of the Czech title) — [CC.cz](https://cc.cz/tezi-data-z-webu-a-je-v-zisku-datove-apify-ma-pres-200-tisic-uzivatelu-ted-nabira-70-milionu/)

**Workflow / iPaaS and unified-API vendors**
- **n8n:** **$180M Series C, Oct 2025, led by Accel** (Meritech, Redpoint, Evantic, Visionaries Club; Nvidia-backed), **$2.5B valuation**, total raised $240M [P] — [n8n blog](https://blog.n8n.io/series-c/); [Sifted](https://sifted.eu/articles/n8n-hits-2-5bn-valuation); [Bloomberg](https://www.bloomberg.com/news/articles/2025-10-09/ai-agent-startup-n8n-nets-2-5-billion-valuation-with-backing-from-nvidia). Revenue: $40M at Series C per Multiples [T] — [Multiples](https://multiples.vc/private-comps/n8n); Sacra estimates **$70M ARR at end-2025 and $100M in April 2026** [T] and reports a May 2026 SAP investment (>EUR 60M) at **$5.2B** (single-source, round size disputed; treat as unconfirmed) — [Sacra](https://sacra.com/c/n8n/)
- **Zapier:** private, no 2025 disclosure. Sacra estimate **$310M ARR end-2023** (+35% from $230M in 2022) [T, DATED base 2023]; Latka about $250.7M 2023 revenue (conflict) — [Sacra](https://sacra.com/c/zapier/); [Parseur citing Latka](https://parseur.com/it/blog-articles/zapier-statistics). 125,000 paying customers in 2020 [DATED] — [Sacra](https://sacra.com/research/zapier). A 2026 claim of $420M ARR comes from one statistics blog and is not used
- **Make (Celonis):** Integromat was a $10M business with 11,000+ customers at acquisition [DATED, ~2020] — [TechCrunch](https://techcrunch.com/?p=2060643); Sacra estimates about $40M revenue by Oct 2023 [T] — [Sacra chat*](https://sacra.com/chat/h/26481cfa-9419-49a3-8293-89f36980cbf2/); a Bitscale profile shows $52.6M undated [T, weak]; Celonis valued at $13B per Make's about page — [Make](https://www.make.com/en/about). Acquisition year conflicts across sources (2020 vs 2022 rebrand)
- **Merge (unified API):** $55M Series B, Oct 2022 (Accel, NEA, Addition), $75M total; 3,000+ customers then, 7,000+ per a later First Round profile; valuation undisclosed (Sacra estimate $317M for 2023) [P/T; DATED 2022-23] — [Merge blog](https://merge.dev/blog/announcing-merges-55-million-series-b); [First Round](https://review.firstround.com/merges-path-to-product-market-fit.md); [Sacra](https://sacra.com/c/merge/)
- **Apideck:** $7.5M Series A (CB Insights dates it 20 Nov 2024); Launch plan $599/month covers 1 unified API category — [Startups Magazine](https://startupsmagazine.co.uk/article-apideck-secures-75m-expand-unified-api-platform-and-accelerate-ai-integration); [Apideck vs Nango](https://www.apideck.com/alternatives/nango)
- **Nango:** CB Insights shows $500K total (YC, Kima, HorizonVC); one summary mentioned a $7.5M Gradient-led seed in April 2026 that is identical to Apideck's figure, so likely a mix-up and unverified — [CB Insights](https://www.cbinsights.com/company/nango)

**Incumbents**
- **UiPath (NYSE: PATH) [P, filing]:** FY2026 (year to 31 Jan 2026) **revenue $1.611B (+13%), ARR $1.853B (+11%), net new ARR $186M**; Q4 revenue $481M (+14%), Q4 net new ARR $70M; **2,565 customers >$100K ARR and 357 >$1M ARR**; Cloud ARR >$1.2B (+20%); AI-product ARR (agentic + IDP + Maestro) nearly $200M; total customers 10,750 (from a transcript summary, not confirmed in the release) — [8-K Ex. 99.1 (SEC)](https://www.sec.gov/Archives/edgar/data/1734722/000173472226000007/path-2026131xex991.htm); [Q4 FY26 call transcript](https://www.fool.com/earnings/call-transcripts/2026/03/12/uipath-path-q4-2026-earnings-call-transcript/)
- UiPath FY2027: Q1 (Apr 2026) **ARR $1.901B (+12%), net new $49M, revenue $418M (+17%)** — [Business Wire](https://www.businesswire.com/news/home/20260528430194/en/UiPath-Reports-First-Quarter-Fiscal-2027-Financial-Results); Q2 (Jul 2026, reported 3 Sep 2026) **ARR $1.938B (+12%), revenue $410M (+13%)**; FY27 guidance raised to **ARR $2.065-2.070B and revenue $1.789-1.794B** (from $2.051-2.056B and $1.754-1.759B at the March guide) — [Seeking Alpha PR copy](https://seekingalpha.com/pr/20640625). Q3 FY27 (Oct 2026) results are not due until about March 2027
- **Automation Anywhere [P/T]:** private; last priced round $6.5-6.8B (Series B, Nov 2019, DATED); secondary estimate about **$2.2B in July 2026** (-68%, TrueUp/Caplight); total funding $1.05B (CB Insights) to $1.7B; last financing a $200M debt facility in Oct 2022; company says double-digit ARR/revenue growth and non-GAAP profitability, >$1M-ARR customers +25% YoY; about 2,575 employees (Revelio). No absolute revenue disclosed; $427-800M listings are inconsistent — [TrueUp](https://www.trueup.io/co/automation-anywhere); [CB Insights](https://www.cbinsights.com/company/automation-anywhere/financials); [Automation Anywhere press room](https://www.automationanywhere.com/company/press-room/automation-anywhere-reports-largest-outcome-based-transaction-companys-history)
- **Plaid (screen-scraping-to-API lineage):** April 2025 **$575M raise at $6.1B**; Feb 2026 tender at **$8B** (+31%); 2021 peak $13.4B. 2025 ARR: Sacra **$546M (+40% from $390M in 2024)** [T]; Plaid shareholder letter "well over $500M, about 40% YoY" [P]; Multiples $430M and CB Insights $300M (2024 revenue) disagree — [TechCrunch, Apr 2025](https://techcrunch.com/2025/04/03/fintech-plaid-raises-575m-at-6-1b-valuation-says-it-will-not-go-public-in-2025); [Crunchbase News](https://news.crunchbase.com/fintech/plaid-completes-tender-offer-8b-valuation); [Sacra](https://sacra.com/c/plaid); [Multiples](https://multiples.vc/private-comps/plaid)

**Named-buyer evidence in the repo (vendor-sourced)**
- Repo buyer list has **192 companies**: Segment 1 (cloud browsers for web actions) 148 = 48 high / 25 medium / 75 low confidence; Segment 2 (website-to-API) 44 = 18 high / 26 medium / 0 low. Totals: 66 high (case study or named testimonial), 51 medium (logo only), 75 low (third-party listing or logo wall) — [repo README](/home/user/Viral-Sales-Agents/research/web-automation-buyers/README.md)

### Inferences
- **Funding vs revenue gap.** Disclosed funding for 8 pure plays (Browserbase 67.5, Browser Use 17, Kernel 22, TinyFish 47, Anchor 6, Skyvern 2.7, Deck 16.5, Anon 6.5) is about **$185M**; about $224M including Airtop (calc). Revenue evidence for the same group is about $6-11M (Browserbase est. $5-10M + Browserless $1.3M). Add Apify's $27M and the visible pool is about **$33-38M ARR**. Browser Use, Kernel, TinyFish, Anchor, Airtop, Notte, Steel, Hyperbrowser, Deck, Anon revenue is undisclosed, so the category total cannot be bounded from above with evidence, but nothing retrieved supports more than tens of millions to roughly $100M of 2025 pure-play ARR. Even $30-100M is only 0.4-1.3% of M&M's $7.84B 2025 "AI agents" figure (calc), which shows how little of the analyst number is this category.
- **Valuation multiples are very high on thin revenue:** Browserbase $300M on $5-10M est. ARR is 30-60x (calc, mid-2025); n8n $2.5B on $40-70M is 36-62x (calc); n8n's reported $5.2B on about $100M is about 52x. Plaid at $8B on about $546M is about 15x. Treat young-category valuations as signalling investor expectation, not revenue.
- **Vendor "customer" claims are not paying-customer counts.** Browserbase 10,000+, Browserless 10,000+ "paying" and Kernel 11,000+ teams sum to 31,000+ claimed, yet Browserless's $1.3M ARR would imply about $130/year per "paying customer" if its claim were true (calc), and only 117 named companies (66 high + 51 medium) surface across 9 cloud-browser and 5 website-to-API vendors. Treat the claims as registered developer accounts. Browserbase's implied revenue per claimed session is about 1.8 cents ($7.5M / 12 / 35M, calc), which fits a long tail of cheap, short sessions.
- **UiPath shows the mature end of the market:** ARR growth 11-12%, net new ARR $49M (Q1) and $37M (Q2, calc from ARR change) in FY27; guidance implies about $127-132M net new ARR in H2 (calc). Average ARR per customer is about $172K if 10,750 is right (calc); AI-product ARR (about $200M, about 11% of ARR, calc) is the best primary-source proxy for "agentic" revenue inside the RPA incumbent.
- **The only scaled revenue in the web-data tier is Apify at $27M ARR** with about $1,080 average ARR per customer (calc: $27M / 25,000), which is the best observed self-serve SMB/developer price point for scraping/actor platforms.
- Plaid's $500M+ ARR demonstrates that a "make fragmented sources queryable via one API" business can reach scale in a regulated vertical, but Plaid is predominantly bank-API/OAuth based today, so it is a precedent for the *model*, not proof that screen-scraping demand is that large.

### Gaps
- No Browser Use, Kernel, TinyFish, Anchor, Airtop, Notte, Steel, Hyperbrowser, Deck, Anon, Integuru or Parse.bot revenue/ARR/customer counts found; no Browserbase revenue from the company (only a third-party estimate).
- No 2026 funding rounds found for Browserbase, Browser Use (no Series A confirmed), Kernel or TinyFish in this pass; a 2026 sweep (TechCrunch, The Information, Sifted, Crunchbase News) was not completed after the search budget ran out.
- Zapier 2025/2026 ARR, Make 2025 ARR, Apify's original press-release page, Merge's 2025-26 numbers, Nango/Apideck ARR and customers are not found. Merge and Zapier data are DATED (2022-2023).
- Automation Anywhere's revenue and any 2025-26 layoff/restructuring detail not confirmed.
- Primary documents (UiPath 10-K, Plaid shareholder letter, Apify PR) were not opened; figures come from search extracts.

---

## 3. Usage metrics (npm / PyPI / GitHub stars, MCP adoption, sessions and hours)

### Takeaway
Only fragments were obtained: Browserbase reports 50M+ sessions (H1 2025) and claims 35M+/month; Browser Use had 50,000+ GitHub stars by March 2025. Playwright/Puppeteer/Selenium npm and PyPI download counts, GitHub stars for Playwright, Stagehand, Playwright MCP and Browser Use as of late 2026 were **not retrieved** because the stats APIs were blocked and the search budget ran out.

### Cited Findings
- Browserbase: >50M browser sessions by mid-June 2025 across >20,000 developers (about 2x all of 2024) [V] — [AIM Media House](https://aimmediahouse.com/ai-startups/browserbase-raises-40-million-series-b-as-demand-for-ai-web-automation-accelerates)
- Browserbase: homepage claims 35M+ sessions a month, 10,000+ customers [V, undated page as read by Taskade in 2026] — [Taskade](https://www.taskade.com/blog/history-of-browserbase.md)
- Browser Use: >50,000 GitHub stars (March 2025) [V/reported] — [Verdict](https://www.verdict.co.uk/browser-use-raises-17m/)
- Kernel: The Prompting Company runs 50,000+ browsers a month on it (from the repo README, vendor case study) — [repo README](/home/user/Viral-Sales-Agents/research/web-automation-buyers/README.md)
- Browserless: 15,000 active users, 9,000 GitHub stars (2023, DATED) — [Everydev](https://www.everydev.ai/developers/browserless)
- Integuru: 4,700+ GitHub stars — [Yespress](https://yespress.io/integuru-yc-w24)
- Parse.bot: 4,295 public APIs in marketplace (vendor, per repo README) — [repo README](/home/user/Viral-Sales-Agents/research/web-automation-buyers/README.md)

### Inferences
- Browserbase's claimed run-rate (about 420M sessions a year at 35M/month, calc) vs about 50M in H1 2025 indicates either rapid growth or a metric change; no reconciliation possible without the primary page.
- Stars (Browser Use 50,000+) vs the revenue evidence above shows open-source mindshare is far ahead of monetisation.

### Gaps
- npm weekly/monthly downloads and PyPI downloads for playwright, puppeteer, selenium, @playwright/mcp, stagehand, browser-use (search targets: npmjs.com/package pages, npmtrends, pypistats.org, pepy.tech, "playwright weekly downloads 2026").
- GitHub stars/forks as of Dec 2026 for microsoft/playwright, puppeteer/puppeteer, SeleniumHQ/selenium, browser-use/browser-use, browserbase/stagehand, microsoft/playwright-mcp, Skyvern-AI/skyvern, steel-dev/steel-browser (`gh api` was refused; `add_repo` with push access was not requested because it mints credentials for a minor metric).
- Playwright MCP, Stagehand, Browser Use adoption stats from vendors (e.g. Stagehand weekly downloads, Playwright MCP installs) not searched.
- Browser-hours reported by vendors (only Browserbase sessions found).

---

## 4. Demand side: surveys on companies running or planning agents that act on websites

### Takeaway
Only Gartner's forecasts were retrieved: 40% of enterprise apps with task-specific agents by end-2026 (from <5% in 2025) and a counter-forecast that >40% of agentic AI projects will be cancelled by end-2027. Spend-per-customer data for web agents is not available from anything retrieved. The McKinsey, KPMG, Deloitte, PwC, IDC, Forrester, Bain, BCG, Menlo and a16z surveys were not searched (budget exhausted).

### Cited Findings
- Gartner (pub 26 Aug 2025, forecast): **40% of enterprise apps will feature task-specific AI agents by 2026, up from <5% in 2025**; a CIO strategy window of 3-6 months — [Gartner press release](https://www.gartner.com/en/newsroom/press-releases/2025-08-26-gartner-predicts-40-percent-of-enterprise-apps-will-feature-task-specific-ai-agents-by-2026-up-from-less-than-5-percent-in-2025)
- Gartner Japan statement reported by ITmedia (pub 2025): **>40% of agentic AI projects will be cancelled by end-2027** — [ITmedia](https://atmarkit.itmedia.co.jp/ait/articles/2508/29/news028.html)
- Gartner's 2025 RPA commentary: gen-AI, computer-use and agentic automation slowed RPA software growth in 2024 (market +14.5%) — [Gartner abstract*](https://www.gartner.com/en/documents/6842834)
- UiPath (primary): AI-product ARR nearly $200M and 357 customers above $1M ARR at 31 Jan 2026 are the hard enterprise-demand datapoints retrieved — [8-K Ex. 99.1](https://www.sec.gov/Archives/edgar/data/1734722/000173472226000007/path-2026131xex991.htm)
- TinyFish (Aug 2025) claims Fortune 500 production use; Kernel and Browserbase publish developer-led adoption (see section 2) — [Business Wire](https://www.businesswire.com/news/home/20250820555825/en)

### Inferences
- The only quantitative enterprise-demand signals retrieved point in two directions: Gartner expects agents in 40% of enterprise apps by end-2026, yet also expects >40% of agentic projects to be cancelled by end-2027, and UiPath's ARR growth of 11-12% shows agentic demand is not yet visibly lifting the incumbent's growth.
- Web-acting agents are a subset of "AI agents"; no figure splits browser/computer-use from total agents beyond the thin KSI/Market Intelo computer-use sizes in section 1.

### Gaps (search targets for the next pass)
- McKinsey "State of AI 2025" (Nov 2025): share of organisations experimenting with vs scaling agents. Model recollection only, unverified and not to be cited: roughly 62% experimenting, 23% scaling agents somewhere.
- Menlo Ventures "State of Generative AI in the Enterprise" (Dec 2025): enterprise gen-AI spend and agent share. Model recollection only, unverified: about $37B in 2025.
- KPMG AI Quarterly Pulse (2025-26) agent deployment %, Deloitte State of AI in the Enterprise 2026, PwC AI Agent Survey 2025, IDC agentic AI spend forecast, Forrester (RPA/agentic predictions), Bain Technology Report 2025, BCG agent reports, a16z enterprise CIO survey and AI market maps, Sequoia/Index maps.
- Spend per customer for web-agent or browser-infra products (pricing pages and cost-per-session) not retrieved.

---

## 5. The "no API" problem: web apps and workflows that rely on screen scraping / RPA, and the open-banking transition

### Takeaway
No quantification of "how many portals lack APIs" or "how many workflows rely on scraping" was retrieved. What exists is indirect: the "Plaid for the rest of the internet" vendors (Deck claims 100,000+ providers in 40+ countries; Parse.bot lists 4,295 public site-APIs) and Plaid's own scale ($500M+ ARR, $8B valuation). The open-banking/screen-scraping transition (CFPB 1033, Akoya, MX, Finicity, UK/EU PSD2) was not searched.

### Cited Findings
- Deck (Series A, Apr 2025) positions as "Plaid for the rest of the internet" and says it covers **100,000+ providers in 40+ countries** [V] — [PYMNTS](https://www.pymnts.com/?p=2686217); [TechCrunch](https://techcrunch.com/2025/04/16/deck-raises-12m-to-plaid-ify-any-website-using-ai/)
- Anon (Apr 2024) sells user-permissioned integrations for sites without APIs; $6.5M seed — [Business Wire](https://www.businesswire.com/news/home/20240424160030/en/Anon-Debuts-Integration-Platform-for-the-Internet-with-6.5M-Funding)
- Plaid: **$6.1B (Apr 2025) and $8B (Feb 2026) valuation, ARR well over $500M (~$546M Sacra estimate for 2025)** — [Crunchbase News](https://news.crunchbase.com/fintech/plaid-completes-tender-offer-8b-valuation); [Sacra](https://sacra.com/c/plaid)
- Repo buyer list notes Segment-1 buyers whose own products turn third-party sites into APIs: Atomic (payroll), Okra (banks), Rollee (payroll and gig platforms), Kompas, Deepki; Integuru's 16 logos are mostly vertical-AI and healthcare; The Zebra gets insurance quotes from carrier sites via TinyFish; Evive pulls retail sales data from portals via Deck — [repo README](/home/user/Viral-Sales-Agents/research/web-automation-buyers/README.md)
- Meticulous Research frames "computer-use agents and software automation without APIs" as a 2026-2032 market (numbers not retrieved) — [Meticulous](https://www.meticulousresearch.com/meticulous-next/computer-use-agents-outlook-2026-2032)

### Inferences
- The verticals named by the demand-side vendors (payroll, banks, insurance quoting, retail/CPG portals, healthcare, logistics) match the brief's "no API" list, but the evidence is vendor logos, not a count of portals or workflows.
- Because RPA incumbents sell about $3.6-3.8B (Gartner, 2024) largely to automate UI-driven workflows, that figure (not any analyst count of portals) is the best revenue proxy for how much is already spent working around missing APIs; the web-UI share of it is unknown.

### Gaps
- Counts of web apps, B2B portals or workflows without APIs (search targets: Postman "State of the API" 2025, SmartBear, Gartner/Forrester "API-less" or "legacy integration" figures, RapidAPI/Kong reports).
- Open-banking/screen-scraping: CFPB Section 1033 rule status and compliance dates, Plaid/Finicity/MX/Akoya connection counts and OAuth vs credential-based shares, Akoya and MX scale, UK Open Banking and EU PSD2/PSD3 API shares, FDX adoption.
- Healthcare payer portals (CAQH, prior-authorisation volumes), payroll (Atomic, Pinwheel), insurance quoting, logistics portals, government portals: no figures retrieved.
- India (Account Aggregator framework) and Europe splits not searched.

---

## 6. SMB vs enterprise split of spend and the shape of buyers

### Takeaway
No analyst split of spend by company size was retrieved. The structural evidence shows two tiers: a long tail of self-serve developers and SMBs (about $100 to about $1,000 per account per year: Browserless about $87 per user, Apify about $1,080 per customer, both calc) and an enterprise tier (UiPath about $172K average ARR; 2,565 customers above $100K and 357 above $1M). TinyFish, Deck and Automation Anywhere sell to the enterprise tier; Browserbase, Browser Use, Kernel, Browserless, Apify, Zapier and n8n are developer/SMB-led with enterprise upsell.

### Cited Findings
- UiPath (FY26): 2,565 customers >$100K ARR and 357 >$1M ARR; 10,750 total (call summary; unconfirmed in the release); ARR $1.853B — [8-K Ex. 99.1](https://www.sec.gov/Archives/edgar/data/1734722/000173472226000007/path-2026131xex991.htm); [Q4 transcript](https://www.fool.com/earnings/call-transcripts/2026/03/12/uipath-path-q4-2026-earnings-call-transcript/)
- Automation Anywhere: customers above $1M ARR grew 25% YoY (company statement, FY2027 period) — [Automation Anywhere press room](https://www.automationanywhere.com/company/press-room/automation-anywhere-reports-largest-outcome-based-transaction-companys-history)
- Apify: $27M ARR over 25,000+ customers and 46,000 active developers (Nov 2025) — [NatLawReview PR*](https://natlawreview.com/press-releases/apify-bets-1m-independent-developers-building-ais-missing-tools)
- Browserless: about $1.3M ARR vs 15,000 active users (2023-24, DATED) — [Everydev](https://www.everydev.ai/developers/browserless)
- Zapier: 125,000 paying customers (2020, DATED) vs est. $310M ARR (end-2023) — [Sacra](https://sacra.com/research/zapier); [Sacra](https://sacra.com/c/zapier/)
- Merge: 3,000+ customers (2022) rising to 7,000+ (First Round profile), B2B SaaS buyers such as Ramp, Drata, TripActions (DATED 2022-23) — [TechCrunch](https://techcrunch.com/2022/10/24/merge-raises-55m-series-b-for-its-unified-api/amp); [First Round](https://review.firstround.com/merges-path-to-product-market-fit.md)
- Apideck's entry plan is $599/month (about $7,200/year) for one unified-API category, a mid-market price point — [Apideck vs Nango](https://www.apideck.com/alternatives/nango)
- TinyFish targets enterprises (DoorDash, Grubhub, The Zebra, ClassPass in the repo list); Kernel's early customers Cash App and Rye; Browser Use's visible wall (Google, Apple, Amazon, DHL) is low-confidence open-source usage — [Business Wire](https://www.businesswire.com/news/home/20250820555825/en); [repo README](/home/user/Viral-Sales-Agents/research/web-automation-buyers/README.md)

### Inferences
- UiPath's customers above $100K are about 24% of the count and those above $1M about 3.3% (calc from 10,750; unverified total). The $1M+ cohort alone is at least $357M, about 19% of ARR (calc, floor), so spend concentrates in a few hundred customers.
- Revenue per account spans three orders of magnitude (about $90 for Browserless users to about $172K for UiPath customers), so a "web actions + data API" serviceable market built from account counts must be tiered: self-serve developer tail (large count, about $100-1,000/yr), mid-market (about $5-100K), enterprise ($100K+). Only the repo list of 117 named high/medium-confidence buyers gives a count for the paying mid/enterprise tier.
- The regional shape visible in the retrieved vendor locations: Europe (Apify is Czech per the Czech-language coverage; n8n is a German GmbH per Osborne Clarke's deal notice), US (Kernel in San Francisco, TinyFish in Palo Alto), Canada (Deck, Montreal). No India or regional spend split was found.

### Gaps
- Analyst splits of RPA, iPaaS or web-scraping revenue by enterprise size (large vs SMB share) and by region (US, Europe, India): not retrieved (search targets: Grand View/Mordor "by enterprise size" segment shares, Gartner SMB iPaaS).
- Spend per customer for browser-infra vendors beyond Apify and Browserless; pricing pages (Browserbase, Browserless, Kernel, Anchor) not collected.
- Share of UiPath ARR from customers by size tier, and total customer count confirmation.
