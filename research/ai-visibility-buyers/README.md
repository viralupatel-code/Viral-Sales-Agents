# AI Visibility API: prospect list across all use areas

Built 2 Dec 2026 for the email → LinkedIn → X outreach motion. It covers the use areas for [anakin.io/use-cases/llm-visibility](https://anakin.io/use-cases/llm-visibility) beyond the core AEO/GEO vendors, and folds in the earlier AEO/GEO research, so that sales works from one list.

Items marked **[ASSUMED]** are my working assumptions. Please correct them before this goes to the team.

## Files

| File | What it is |
|---|---|
| [`companies.csv`](companies.csv) | **5,197 companies**, one row each, deduped by domain. Columns: use area, sub-segment, other use areas, tier (1-3), confidence, HQ country, size band, what they do, why they fit, buyer persona, evidence, source URL, notes, list source, flags and outreach status. Importable into HubSpot or Apollo |
| [`outreach-ready.csv`](outreach-ready.csv) | The rows with a domain and no hold flag. **Run `list-deduper` on them before mailing** (see "Before anyone emails") |
| [`tam-crosscheck.csv`](tam-crosscheck.csv) | 60 independent counts across 11 segments, each with its source, year and arithmetic: US Census, ONS, industry bodies, consultancies, directories |
| [`sourcing-playbook.md`](sourcing-playbook.md) | How to close the coverage gaps, which agent does which repetitive job, sources by segment, and the email → LinkedIn → X sequence |
| [`segments/`](segments/) | The raw output of the sourcing agents, one CSV per use area |
| [`scripts/build_master.py`](scripts/build_master.py) | Merge, dedupe and status logic. Rerun it after any refresh |
| [`../../.claude/agents/`](../../.claude/agents/) | 10 reusable agents for the repetitive work (directory harvesting, free Apollo sweeps, the public LinkedIn sweep, enrichment, dedupe, contact finding, AI-answer mining, TAM checks, follow-up drafting) |

## The list in one table

| Use area | Companies | US | UK | Other | Tier 1 | Tier 2 | Tier 3 |
|---|---|---|---|---|---|---|---|
| GEO/AEO and SEO agencies | 1,005 | 654 | 186 | 165 | 718 | 287 | 0 |
| AI shopping: brands | 629 | 440 | 59 | 130 | 18 | 196 | 415 |
| Citation: publishers, affiliates, review sites | 538 | 329 | 57 | 152 | 109 | 204 | 225 |
| AI answer benchmarking and evaluation | 430 | 256 | 37 | 137 | 53 | 137 | 240 |
| Reputation, PR and citation: agencies and PR tech | 399 | 162 | 92 | 145 | 88 | 309 | 2 |
| AI shopping: commerce platforms and retailers | 367 | 197 | 21 | 149 | 101 | 148 | 118 |
| Embedded / white-label platforms | 362 | 135 | 26 | 201 | 118 | 128 | 116 |
| Competitive intelligence and market research | 342 | 188 | 58 | 96 | 31 | 110 | 201 |
| Core AEO/GEO platforms (earlier research) | 315 | 34 | 10 | 271 | 311 | 0 | 4 |
| Regional and multilingual (Naver, Wenxin, Yandex, LSPs) | 288 | 43 | 17 | 228 | 19 | 63 | 206 |
| Brand monitoring: enterprise brands | 253 | 180 | 10 | 63 | 133 | 120 | 0 |
| Ad intelligence (ChatGPT ads) | 225 | 128 | 21 | 76 | 90 | 81 | 54 |
| Adjacent web-data buyers (earlier focus list) | 44 | 27 | 1 | 16 | 19 | 15 | 10 |
| **Total** | **5,197** | **2,773** | **595** | **1,829** | **1,808** | **1,798** | **1,591** |

- **What the tiers mean:**
  - **Tier 1** builds a product, data feed or client service on AI-answer or search data, or already pays for AI-visibility tracking. For example, 133 enterprise brands are named customers of Profound, BrightEdge, Conductor, Botify, AthenaHQ, AirOps, Peec or Goodie.
  - **Tier 2** has a clear recurring need.
  - **Tier 3** is plausible. It is included because the brief was "in doubt, include".
- **Confidence:** 790 High (public evidence of an AI- or search-data need), 2,272 Medium (clear segment fit), 2,135 Low (a keyword or directory match only).
- **Overlap:** 271 companies fit more than one use area, listed in `other_use_areas`. The row keeps the use area with the best tier.

## Before anyone emails

The committed list has **not** been checked against the team's internal lists. That check uses internal client and owner data, which stays out of git. Before you sequence any batch:

1. **Run the `list-deduper` agent on the batch.** It checks the batch against the SDR master sheet (TAM and December tabs), the Excluded tabs (clients and others) and HubSpot, and sets `outreach_status`: net new, SDR-owned, excluded, or client (do not cold email). The same check can run locally with `build_master.py --sdr <local extract>`.
2. **Respect the holds already in the list:**
   - `Hold: AE rule (India HQ)`: 57 rows.
   - `Hold: sanctions check` (Russia HQ): 3 rows.
   - `Needs domain`: 22 rows.
3. **Fill the LinkedIn and X fields.** They are empty, because no paid enrichment was run. The `company-enricher` agent's free path reads each company's social links from its site footer. Do it before the LinkedIn and X steps, starting with tier 1.

## Cross-check: how many such companies exist, and how many we have

All the counts below are independent of the list. US figures are firms (not establishments) from the 2022 Economic Census, table EC2200SIZEEMPFIRM, by NAICS and employee-size class. The "ICP" is a size cut: 10+ staff for agencies and publishers, 100+ for brands and retailers, 1,000+ for enterprises. Full detail is in [`tam-crosscheck.csv`](tam-crosscheck.csv).

| Segment | Independent universe | ICP subset (our realistic buyers) | Key source | Compiled | Coverage |
|---|---|---|---|---|---|
| Ad and media agencies (ChatGPT ads) | 14,036 US firms; 16,915 UK ad agencies | 2,443 US with 10+ staff; 1,645 UK with 10+ | Census 541810 + 541830; ONS SIC 73110 | about 110 agencies (global) | **~4%** |
| Ad-intelligence vendors | 98 on G2 | 98 | G2 Digital Advertising Intelligence | about 100 (vendors, spy tools, PPC, verification) | **~100%** |
| Retailers and marketplaces | 644,146 US retail firms | 1,857 ranked US online retailers (7,789 with 100+ staff); 152 large marketplaces | Census 44-45; Digital Commerce 360; NRF Top 100 | 90 | **~5%** |
| Commerce software (PIM, feeds, digital shelf, retail media) | 202 PIM products on G2 | about 200-300 | G2 | about 275 | **~90-100%** |
| Consumer brands (CPG and D2C) | 38,683 US CPG manufacturers; about 43,800 US Shopify Plus stores | 2,242 CPG firms with 100+ staff; 700 with $100M+ US sales | Census 311 + 312 + 3256; Circana; BuiltWith | 440 US | **~20%** of the Census ICP |
| PR and comms firms | 8,125 US PR firms; about 6,160 UK | 1,001 US with 10+ staff; about 600 UK; 300 globally ranked | Census 541820; PRovoke Top 300; IBISWorld × ONS ratio | 162 US, 92 UK | **~16%** |
| PR and media-monitoring software | 173 on G2 | 173 | G2 Media Monitoring | about 77 | **~45%** |
| Publishers and online content | 15,897 US firms; about 1M affiliate sign-ups on Awin | 2,061 US (905 online-content firms with 10+ staff, 1,156 publishers with 20+) | Census 516210 + 5131xx; Awin | 329 US | **~16%** |
| Market research, CI and consulting | 3,649 US market-research firms; 1,600 on ESOMAR; 101,761 US management consultancies | 1,773 US (797 research firms with 10+ staff, 976 consultancies with 100+); 230 CI products | Census 541910 + 541611; ESOMAR; G2 | 188 US | **~11%** |
| AI eval, AI search, AI data, trust and safety | about 474 public listings | about 474 (the maps undercount: agents estimate 1,200-1,800 organisations) | G2 LLMOps and Data Labeling; NeuronFeed; Avasant | 430 | **~90%** of mapped |
| Embeddable martech platforms | 15,384 martech tools | about 2,290 G2 listings in SEO, social, local and website-builder categories (they overlap) | Chief Martec 2025; G2 | 362 | **~16%** |
| SEO, GEO and AEO agencies | 50,507 US marketing consultancies; 81,077 SEO firms on Clutch | 4,121 US with 10+ staff; about 6,600 globally with 10+; 293+ self-declared GEO agencies (Semrush, US + UK) | Census 541613; Clutch; Semrush Agency Partners | 654 US (718 show GEO/AEO evidence) | **~16%** of the US ICP; **above** the GEO-declared floor |
| Regional | about 27,000 language service providers (LSPs) globally; about 5,600 Korean ad businesses (2011 count); 142 JAAA members | about 350 larger LSPs (Nimdzi); Korea and China not sized | CSA Research; Nimdzi 2026; KOCCA; JAAA | 94 LSPs; 140 Korean agencies and martech | **~27%** of LSPs |
| Enterprise brands | 21,041 US firms with 500+ staff | 10,641 US firms with 1,000+ staff; about 1,000 already pay Profound, and Peec has 4,000+ customers including agencies | Census SUSB 2022; vendor claims | 180 US | **~2%** of 1,000+ firms |
| Core AEO/GEO platforms | about 400 software products | about 400 | 4 market maps (ZIO 316 verified live, Temso, AmICited, Growth of Influence) | 315 | **~80%** |

**The short answer.** The US ICP across these segments is roughly **35,000 firms** [ASSUMED: the sum of the segment ICPs above, with overlaps]. We have **2,773 US companies (about 8%)**.

- **Software vendor segments are close to saturated:** ad intelligence, commerce software, AI eval and core AEO/GEO.
- **The shortfall is volume segments.** Agencies (ad, PR, SEO) are at 4-16%, publishers 16%, research 11%, retailers 5% and enterprises 2%.
- **That matches the earlier finding.** The best-fit names are largely found already. Further growth means mining the volume segments, which reply less (see the reply-rate note in the playbook).

## How to close the gap

The pieces line up: Apollo's free lookup accepts **NAICS codes and employee bands**, which are the same cuts the Census denominators use. So the `apollo-grid-sweeper` agent can sweep exactly the population the Census counts, band by band, and the Census number shows when a segment is exhausted.

| Gap | Size of gap (US ICP minus compiled) | Method | Agent | Expected yield [ASSUMED] |
|---|---|---|---|---|
| SEO and marketing agencies | about 3,500 | Apollo NAICS 541613 × US × bands 11-50, 51-200, 201-500, 501+; Clutch SEO (filter 10+); Semrush "AI optimization" partner list (293); Search Awards shortlists | `apollo-grid-sweeper`, `directory-harvester` | 2,000-3,000 |
| Ad and media agencies | about 2,300 | Apollo NAICS 541810 and 541830 × US and UK × bands; 4A's members (600-700); Google Premier Partners; Microsoft Elite partners | `apollo-grid-sweeper`, `directory-harvester` | 1,500-2,000 |
| PR firms | about 840 US, about 500 UK | Apollo NAICS 541820 × bands; PRovoke Top 300; PRWeek and O'Dwyer's rankings; PRCA members | `apollo-grid-sweeper`, `directory-harvester` | 800-1,000 |
| Publishers | about 1,700 | Apollo NAICS 516210 and 5131 × bands; export the Tow Center AI-deals tracker (refresh monthly); Press Gazette UK and world Top 50; Comscore Top 100; affiliate award shortlists | `apollo-grid-sweeper`, `directory-harvester` | 1,000-1,500 |
| Research and consulting | about 1,600 | Apollo NAICS 541910 (10+) and 541611 (100+); ESOMAR directory (1,600); Quirk's; GreenBook; G2 CI category in browser mode | `apollo-grid-sweeper`, `directory-harvester` | 800-1,200 |
| Retailers and marketplaces | about 1,900 | Digital Commerce 360 public Top 1000 lists; Apollo NAICS 44-45 and 4541 × 100+ staff; NRF Top 100 | `directory-harvester`, `apollo-grid-sweeper` | 1,000-1,500 |
| Consumer brands | about 1,800 | Apollo NAICS 311, 312 and 3256 × 100+ staff; Circana Growth Leaders; the CGF member PDF; Brandlight indexes for other categories; Inc. 5000 consumer; Marketplace Pulse top Amazon brands | `apollo-grid-sweeper`, `directory-harvester` | 1,200-1,800 |
| Enterprise brands | about 10,000 | First, harvest more AI-visibility vendor logo walls (the tier-1 signal: about 1,000 Profound and 4,000+ Peec customers). Then Apollo × 1,001+ staff × US by industry | `directory-harvester`, `ai-answer-prospect-miner`, `apollo-grid-sweeper` | 1,000 tier 1-2; several thousand tier 3 |
| Embeddable platforms | about 1,900 listings | G2 SEO Tools (875), Local Listing (104), Social Media Management (633) and Website Builder (674), in browser mode | `directory-harvester` | 800-1,200 after dedupe |
| Regional | Korea and China not sized | JAAA member list (142); full Nimdzi dataset (350); China via a Qichacha registry search (human); KOSIS | `directory-harvester` | 300-500 |
| Advertisers buying ChatGPT ads | Not sized: a new channel | Run category prompts through Anakin's own API with `ads: true`, and harvest the advertisers | `ai-answer-prospect-miner` | Unknown. The highest-intent source |

At these yields, the list reaches roughly **15,000-20,000 companies** and about 40-50% of the US ICP. Run tier filters before mailing.

## Caveats

- **Apollo keyword rows are noisy:** 2,135 rows are Low confidence. The agents dropped obvious mismatches, but a spot-check of each batch before sequencing is still worth it.
- **Rows flagged Competitor/reseller (80):** Anakin competitors, such as digital-shelf vendors, NIQ and Circana, and SERP and scraping APIs. They are kept because they can buy data, but treat them as partner or competitor conversations.
- **Rows flagged Acquired (59)**, for example Langfuse (now ClickHouse), Promptfoo (OpenAI), Tavily (Nebius), Galileo (Cisco) and Scrunch (Sitecore). Buying usually moves to the parent company.
- **Rows marked "verify" or "inferred" in notes:** the domain, HQ or owner was inferred. Every row still needs a final check before an email goes out.
- **Census figures are 2022:** the latest Economic Census. The UK figures are ONS 2022 or IBISWorld scaled by an ONS ratio. No credible counts exist for ORM firms, review platforms, Russian-speaking agencies or Chinese GEO agencies.
- **Reply rates:** earlier SDR campaigns replied far less on broad lists than on core AEO/GEO (see the adjacent-accounts README on its branch). This list maximises coverage, as asked. Sequence tier 1 first, and keep tier 3 to low-touch automated campaigns.
- **Not verified with the companies:** customer and logo claims come from vendors, not the customers themselves. Confirm a claim before quoting it in outreach.
