# Sourcing playbook: finding and working AI Visibility API buyers

Companion to [`README.md`](README.md) and [`companies.csv`](companies.csv). It covers how to find more companies like the ones in the list, which agents do the repetitive work, and how to run the email, LinkedIn and X sequence.

Items marked **[ASSUMED]** are my working assumptions. Please correct them before this goes to the team.

## 1. The agents

The agents live in [`.claude/agents/`](../../.claude/agents/). In Claude Code, opened at this repo, ask for one by name, for example: "Use the directory-harvester agent on https://clutch.co/pr-firms for use_area PR".

| Agent | What it does | Cost | When to run it |
|---|---|---|---|
| `segment-sourcer` | Compiles a whole segment from rankings, market maps, logo walls, member lists and Apollo's free lookup | Free (web and Anakin scrape) | To start or extend a use area |
| `directory-harvester` | Walks one directory, ranking or logo wall page by page, and resumes after interruptions | Free | Clutch, G2, PRovoke, award shortlists, partner directories, conference sponsor lists |
| `apollo-grid-sweeper` | Sweeps keyword × country × employee band through Apollo's **free** lookup, resumably | Free | Scaling agencies or any keyword-defined segment |
| `linkedin-directory-sweeper` | Finds companies from **public** LinkedIn pages (X-ray search, "similar pages"), fills missing LinkedIn URLs, and writes Sales Navigator recipes for a human | Free | The "go through the LinkedIn directory" job |
| `company-enricher` | Fills linkedin_url, x_handle, HQ, size and domain from homepage footers and free lookups. The paid Apollo path runs only on approval | Free by default | Before a list goes into a sequence |
| `list-deduper` | Checks a list against the AEO Universe sheet (TAM, Dec tabs, Excluded), earlier research and HubSpot, and sets `outreach_status` | Free | Before any list goes to sales |
| `icp-contact-finder` | Finds 2-3 persona contacts per account (Apollo people search, LinkedIn and X profiles). Revealing emails costs credits, so it asks first | Search is free; emails cost 1 credit each | After dedupe, for tier 1 and tier 2 |
| `ai-answer-prospect-miner` | Runs category prompts through Anakin's own AI Visibility API, and harvests the brands named, the domains cited and the ChatGPT advertisers | Anakin credits (about $1 per 1,000 answers) | The most Anakin-native source, and it doubles as the first-touch hook |
| `tam-checker` | Sizes a segment from government and industry data, and computes coverage and the gap plan | Free | When asking "how many exist, and how many do we have?" |
| `outreach-followup-drafter` | Drafts LinkedIn notes and messages and finds X posts to engage with, after the email. **Drafts only; never sends** | Free | Day 2-7 of the sequence |

**Ground rules built into every agent:**
- No email, LinkedIn or X action is ever sent automatically.
- Paid Apollo calls need an explicit yes in the conversation, with the credit count stated first.
- LinkedIn is used only through public pages. Logged-in scraping breaks LinkedIn's terms and puts the team's accounts at risk, so logged-in work is done by a human in Sales Navigator, from recipes the agent writes.
- India-HQ companies are flagged (the AE rule) and Russia-HQ companies are flagged for a sanctions check. Neither is silently dropped.

## 2. How the list was built (repeat it for a refresh)

1. **One agent per use area** compiled companies from public sources into the same 16-column schema. The specs and the shared brief are reproduced in section 5.
2. **Earlier research merged in:** the AI-visibility landscape (498 vendors, 30 Nov) and the adjacent-account focus list (85, 1 Dec).
3. **Merge and dedupe:** [`scripts/build_master.py`](scripts/build_master.py) dedupes by normalised domain (by name where there is no domain). It keeps the row with the best tier and confidence, records the other use areas, and fills blanks from duplicates.
4. **Checked against the SDR lists (locally):** the AEO Universe sheet's TAM tab, the December tabs and the Excluded tabs. The sheet extracts and the checked output are internal and are not committed. Rerun `list-deduper` to refresh them.
5. **Cross-check:** for each segment, the compiled count is compared with an independent universe count (see `tam-crosscheck.csv`).

```bash
# committed version (no internal data)
python3 research/ai-visibility-buyers/scripts/build_master.py --segments research/ai-visibility-buyers/segments --prior <folder with the earlier lists> --out research/ai-visibility-buyers --public
# local version checked against the SDR lists (do not commit)
python3 research/ai-visibility-buyers/scripts/build_master.py --segments research/ai-visibility-buyers/segments --prior <folder with the earlier lists> --sdr <folder with the sheet extracts> --out <local folder>
```

## 3. The outreach sequence (email → LinkedIn → X)

| Day | Channel | What | Who prepares it |
|---|---|---|---|
| 0 | Email 1 | A use-area hook (table below) plus one concrete AI-answer finding about their category, where possible | SDR or AE; `ai-answer-prospect-miner` supplies the finding |
| 2-3 | LinkedIn connection note (under 300 characters) | Refers to the email without repeating it | `outreach-followup-drafter` |
| 3-7 | X | Like or reply to one or two recent posts from the contact or company, adding something useful | `outreach-followup-drafter` lists the posts and drafts replies; a human posts |
| 5-7 | Email 2 | A new angle: a second finding, or a relevant engine (Naver, Wenxin, ChatGPT ads) | SDR or AE |
| After accept | LinkedIn message (under 600 characters, one question) | Offer the raw answer and citations for their own prompt | `outreach-followup-drafter` |
| 12-14 | Email 3 | Break-up, with the free 300 credits (about 150 answers) as the call to action | SDR or AE |

**Hook by use area:**

| Use area | Lead with |
|---|---|
| Core AEO/GEO platforms | 11 engines on one key; about 99.8% success; no charge for failures; 1M answers a day. Positioned as their second provider first, then primary (see the competitive evaluation) |
| Ad intelligence (ChatGPT ads) | ChatGPT's sponsored results as structured data: a channel no ad-intel dataset covers yet |
| AI shopping and product visibility | Which products ChatGPT, Gemini and AI Mode recommend in their category, by country, with the products block |
| Regional and multilingual | Naver AI Briefing and AI Mode, Wenxin and Yandex Alice, which most Western tools lack |
| PR and citation, publishers | Citation share: which outlets the engines quote for their clients' topics, or for theirs |
| Competitive intelligence and research | AI share of voice by country as a new tracked metric |
| AI benchmarking and evaluation | "The answer people see, not the model API", with searches and citations |
| Embedded / white-label platforms | One API to ship an AI-visibility module without maintaining 11 scrapers |
| Agencies | Client reporting across 11 engines, from $100 a month, with no contract |
| Enterprise and consumer brands | Their own share of AI answers against named competitors, then route them to a GEO platform partner or to the API if they have a data team |

**Volume vs. reply rate.** Earlier SDR campaigns replied far less on broad lists than on core AEO/GEO (see [`../aeo-geo-adjacent-accounts`](../aeo-geo-adjacent-accounts/README.md) on its branch). This list maximises coverage, as asked. **Sequence tier 1 first**, and send tier 3 only in automated, low-touch campaigns.

## 4. Sources by segment (what worked, what to run next)

The gap sizes and expected yields per segment are in the [README](README.md#how-to-close-the-gap). This section lists the concrete sources.

| Use area | Sources that worked (Dec 2026) | Run next |
|---|---|---|
| GEO/AEO and SEO agencies | Apollo free lookup tags "generative engine optimization", "AI search optimization", "AEO", "answer engine optimization", "seo agency". The "GEO agency" tag returns nothing in the US, and the UK "AEO" tag is noisy: it matches customs "Authorised Economic Operator" | NAICS 541613 sweep by band; Clutch SEO (10+); Semrush Agency Partners `agencies.semrush.com/list/ai-optimization/united-states/` (capped at 250 per country, so also run it per state); UK, US, Global and European Search Awards shortlists |
| Ad intelligence (ChatGPT ads) | G2 Digital Advertising Intelligence (98 vendors); Apollo tags "ad intelligence", "ppc software", "ppc automation"; the holding-company brand lists | NAICS 541810 and 541830 sweep; 4A's members; Google Premier Partner and Microsoft Elite directories; **ChatGPT advertisers via `ai-answer-prospect-miner` with `ads: true`** |
| AI shopping: commerce | Apollo tags "price monitoring", "digital shelf", "product feed management", "ecommerce search"; the NRF Top 100 | G2 PIM (202) and retail-media categories; Digital Commerce 360 Top 1000 lists; Shopify Plus partners; Amazon Ads partner directory |
| AI shopping: brands | CGT Top 100 Consumer Goods 2026; **Brandlight AI Visibility Indexes** (beauty about 100, consumer electronics 67, CPG 93: brands ranked by AI engines); Brandlight and Evertune customer stories; Apollo category tags | NAICS 311, 312 and 3256 × 100+ staff; Circana Growth Leaders (700 with $100M+); the CGF member PDF (96 pages at cms.influencemap.net); Inc. 5000 consumer; Marketplace Pulse; new tags: cosmetics, haircare, fragrance, footwear, activewear, cookware, coffee, spirits, outdoor |
| Enterprise brands | **Customer logo walls and case studies of AI-visibility and enterprise SEO vendors:** BrightEdge 49, Conductor 46, Profound 35, AthenaHQ 35, Botify 35, AirOps 26, Peec 12, Goodie 9 | The rest of Profound's 1,000+ and Peec's 4,000+ customers (case-study pages, G2 reviews, press); Semrush Enterprise; Yext; seoClarity; then Apollo × 1,001+ staff by industry |
| Publishers, affiliates, review sites | **The Tow Center AI Deals and Disputes Tracker** (tow.cjr.org/ai-deals-lawsuits, browser mode; 260 deals and lawsuits); Comscore Top 50; Press Gazette Top 50 US news websites; Media & the Machine's "Top 50 AI startups for publishers"; Apollo tag "product reviews" | Expand the Tow tracker's "See N more" entries (about 100 names) and refresh monthly; ProRata/Gist partners; TollBit customers; Press Gazette UK and world Top 50; affiliate award shortlists (Awin, impact.com, PerformanceIN, iGB); NAICS 516210 and 5131 sweep |
| PR, comms and reputation | AMEC full and associate member lists; known PR-tech vendors; PRovoke rankings | PRovoke Global Top 300 in full; PRWeek and O'Dwyer's rankings; PRCA members; NAICS 541820 sweep; G2 Media Monitoring (173) |
| Competitive intelligence and research | Insights Association Top 50 and Top 25 (2024 report); G2 CI grid; GWI and Pollfish lists of brand-tracking tools; Apollo "competitive intelligence" and "brand tracking" tags. The "market research" tag is noisy | NAICS 541910 and 541611 sweep; ESOMAR directory (1,600); Quirk's SourceBook; GreenBook; the MRS buyers' guide; Neudata, Eagle Alpha and Datarade; SCIP sponsors |
| AI benchmarking and evaluation | Apollo tag sets (LLM eval and observability, RLHF and data labeling, disinformation and fact-checking, AI governance, RL environments); Developers Digest's observability directory; LMArena Search Arena; the Tow Center's AI search study; GEO papers on arXiv | IFCN signatories (about 170); EFCSN; EDMO hubs; EAIDB (about 250 responsible-AI startups); AI Engineer World's Fair and MLOps World sponsors; YC tags |
| Embedded / white-label platforms | Named vendors by category; the earlier landscape's incumbents (SEO suites, martech, local) | G2 categories in browser mode: SEO Tools 875, Social Media Management 633, Local Listing 104, Website Builder 674, Agency Reporting, SERP APIs |
| Regional | **The KODAA member list** (145 Korean digital agencies); the Nimdzi 100 (2026) and its Just Shy and Watchlist lists; the localization-tech landscape | JAAA members (142); the full Nimdzi dataset (350); Apollo with location "South Korea" or "Japan"; Chinese GEO providers via Qichacha (human) and the 2026 ranking articles |
| Core AEO/GEO platforms | Four market maps: ZIO, Temso, AmICited, Growth of Influence (see `research/ai-visibility-market` on its branch) | A monthly refresh of the same maps; G2's AEO category; YC batches; `ai-answer-prospect-miner` on "best AI visibility tool" |

**Sources that need care**
- **LinkedIn:** public pages only, through `linkedin-directory-sweeper`. Logged-in work is done in Sales Navigator by a human.
- **Census API:** api.census.gov now needs a key. The route that works is data.census.gov's table endpoint, read through the Anakin scraper: `data.census.gov/api/access/data/table?id=ECNSIZE2022.EC2200SIZEEMPFIRM` returns every NAICS code by firm-size class in one call.
- **Paywalled sources:** Gartner's AI evaluation market guide, CB Insights maps, the Circana and NIQ brand counts, and Digital Commerce 360's full database. Use public proxies.
