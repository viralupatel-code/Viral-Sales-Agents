# AEO/GEO: first-pass findings and GTM levers

Drafted 1 Dec 2026 from Granola meeting notes, Slack (#ai-visibility-40k-mrr and others), Drive (SDR Plan, AEO GEO Plan for 150MRR, GEO Conference doc, Product Revenue sheet) and public web sources. The method is in [`evaluation-framework.md`](evaluation-framework.md). Data: [`competitors.csv`](competitors.csv) (10 rows), [`target-accounts.csv`](target-accounts.csv) (40 rows).

Items marked **[ASSUMED]** are my working assumptions. Nothing here has been verified with a customer or a benchmark yet.

## 1. Bottom line

1. **The 25% US / 20% Europe goal is reachable, but only through anchor accounts, not SMBs.** In the base case the addressable market is about 10M hits a day. The goal is about 2.0M hits a day today against about 1.3M now **[ASSUMED]**. The market is growing about 3x a year, so holding the goal means about 6M a day by Dec 2027. That is roughly three Peec- or Bluefish-class accounts, or about 940 SMB accounts at 5K hits a day each.
2. **The hit-rate baseline does not tie out.** The call figure is 2-3M hits a day. Billing implies about 0.9-1.6M. At the base denominator that is 10% share on the billing view and 24% on the call view. Settle it from product analytics before quoting any share.
3. **The $150K MRR plan for March is consistent with the 25% goal.** At a $1.30 blended price it needs 3.85M hits a day, 28% of the March base market. At $1.00 it is 37%; at $2.00 it is 18%. Price mix matters as much as volume.
4. **Nobody single-sources.** Writesonic, FTA Global and Bluefish all run several providers. Only 6 of the 40 accounts mapped have a named provider. The entry point is "second provider", then primary. Provider detection is the first thing to build.
5. **Ungated prices are converging on $1-1.5 per 1K** (Bright Data about $1.50, DataForSEO $1.20, Decodo $1-1.25, Anakin $1). We win on gated engines, ads data, completeness and capacity, not on headline price.
6. **LLM gating is a real tailwind but not a free moat.** BotRank and GeoFlux moved Google AI Mode traffic to us on 25 Nov, and Semrush dropped Copilot on 9 Nov. But Google AI Mode already loses money for us, and the Perplexity wall hits us too.
7. **Capacity is the first hard constraint.** Holding the goal needs about 5,500 peak RPM by March (3x peak-to-average **[ASSUMED]**). Our published ceiling is 1,500.
8. **Concentration and channel risk.** Peec was about 45% of November paid AEO/GEO revenue ($22,000 of $49,071). Our own AI Visibility tracker would compete with it.

## 2. Market volume and the share maths

### 2.1 How the denominator is built (hits a day, world, Dec 2026)

Known anchors:

| Anchor | Hits a day | Source |
|---|---|---|
| Peec | About 1.3M (1M ChatGPT, plus Gemini and AI Overview ramping to 300K) | Granola 30 Nov (transcript says "Peak"; matched to Peec) |
| Bluefish | 2.9-5.0M ("a few million prompts a day", 2,000-3,500 RPM sustained) | Slack, 28 Oct |
| BrightEdge | About 0.23M (1.6M a week across Perplexity and AI Overview) | Slack, 2 Nov |
| FTA Global | 0.14-0.29M (1-2M a week) | Call, 27 Nov |
| Anakin total | 0.9-1.6M implied by billing; 2-3M quoted | Revenue sheet; call 27 Nov |

Scaling check: Peec's about 1.3M a day against $15-20M ARR is roughly 65-87K hits a day per $1M of ARR. If Profound is $60-100M ARR (internal estimate, unverified), it would run about 4-9M a day.

Base case, tier 1 (the 15 largest platforms) at about 16M a day **[ASSUMED]**: Profound about 6M, Bluefish 3M, Peec 1.6M, Semrush 2M, BrightEdge 0.4M, about ten others 3M. Tiers 2 and 3 add about 4.5M. Of the total, 40% of tier 1 and 85-90% of tiers 2 and 3 is bought from outside providers **[ASSUMED]**; the rest is in-house.

### 2.2 Model output (`python3 share_model.py`)

Region split of addressable hits, by prompt locale **[ASSUMED]**: US 60%, EU 22% in the base case (EU 15% low, 30% high).

**A. Market today (hits a day, world)**

| Case | All AEO/GEO hits | Outsourced (addressable) | US | EU |
|---|---|---|---|---|
| Low | 12.00M | 5.72M | 3.44M | 859K |
| Base | 20.50M | 10.30M | 6.18M | 2.27M |
| High | 34.00M | 17.35M | 9.54M | 5.21M |

**B. What 25% US plus 20% EU means today**

| Case | US target | EU target | Total needed | Anakin now (base 1.3M) | Gap multiple |
|---|---|---|---|---|---|
| Low | 859K | 172K | 1.03M | 1.30M | 0.8x |
| Base | 1.54M | 453K | 2.00M | 1.30M | 1.5x |
| High | 2.39M | 1.04M | 3.43M | 1.30M | 2.6x |

**C. Share today, by which Anakin baseline is true (base market)**

| Anakin hits a day now | Share of world addressable |
|---|---|
| 1.00M | 10% |
| 1.30M | 13% |
| 2.50M | 24% |

**D. Holding the goal as the market grows (base market, base split)**

| Date | Growth case | Addressable | Needed (25% US + 20% EU) | Avg RPM | Peak RPM | x published ceiling |
|---|---|---|---|---|---|---|
| Mar 2027 | low (2x a year) | 12.25M | 2.38M | 1,650 | 4,951 | 3.3x |
| Dec 2027 | low (2x a year) | 20.60M | 4.00M | 2,775 | 8,326 | 5.6x |
| Mar 2027 | base (3x a year) | 13.56M | 2.63M | 1,826 | 5,479 | 3.7x |
| Dec 2027 | base (3x a year) | 30.90M | 5.99M | 4,163 | 12,489 | 8.3x |
| Mar 2027 | high (5x a year) | 15.40M | 2.99M | 2,075 | 6,225 | 4.2x |
| Dec 2027 | high (5x a year) | 51.50M | 9.99M | 6,938 | 20,815 | 13.9x |

**E. Consistency check: what $150K MRR implies**

| Blended $ per 1K | Hits a day for $150K MRR | Share of Mar-2027 addressable (base growth) |
|---|---|---|
| $1.00 | 5.00M | 37% |
| $1.30 | 3.85M | 28% |
| $2.00 | 2.50M | 18% |

**F. Account maths to close the Dec-2027 gap (base)**

Gap to close: 4.69M hits a day.
- SMB route at 5,000 hits a day per account: **939 accounts**.
- Anchor route at 1.5M a day per anchor (Peec or Bluefish class): **3.1 anchors**.

### 2.3 Why hit volume keeps rising

| Driver | Evidence |
|---|---|
| More prompts per customer | Sampati AI plans 6-month roadmaps from 50 to 5,000 prompts per client; Mahendra's tracker review (24 Nov) aims to add 10-15 non-brand prompts per client by default |
| More engines | Anakin already covers more than a dozen (ChatGPT, Google AI Mode and Overview, Gemini, Perplexity, Claude, Grok, Copilot, Meta, DeepSeek, GigaChat, Naver, Wenxin) |
| More countries | Gemini supports 56 codes; ChatGPT ads were served in every sampled job in 7 countries |
| New data types | ChatGPT ads show on about 15% (Writesonic) to 26% (SE Ranking) of answers; fan-out queries and brand entities (FTA Global) |
| Category growth | Peec ARR grew from about $5M to about $20M in ten months (Sacra estimate); category raised $300M+ since mid-2025 |

Two cautions. Anakin's own growth mixes market growth with share gains. And price per hit is falling, so **volume share will not equal revenue share**.

## 3. Who our targets use today

Of 40 mapped accounts: 8 at evidence level A, 2 at B, 1 at C, 29 at E (unknown). Only 7 are in Europe, and only Peec is a customer at scale.

| Provider | Accounts seen using it | Evidence |
|---|---|---|
| Bright Data | Writesonic (dropping it); Anakin itself (60-90% of company-wide proxy use; $1,240 in October for anakin.io) | Granola 20 Nov; Slack 29 Oct, 2 Nov |
| Cloro | Athena (inferred from a quality dispute); Writesonic (dropping it); one unnamed prospect paying about $1,400 a month | Granola 30 Nov, 20 Nov; Slack 10 Nov |
| DataForSEO | None named. Seen only as a search keyword in our ads | Slack 2 Nov |
| Decodo | None named as an AEO user; also an Anakin proxy supplier | Slack 26 Nov, 13 Nov |
| Browser infrastructure | The Prompting Company (Kernel, 50,000+ browsers a month); Semji (Browserless) | `web-automation-buyers/companies.csv` |
| In-house | Profound (suspected; status page shows engine degradation); Searchable (UK) | Slack 24 Nov; Granola 15 Oct |
| Several unnamed vendors | Bluefish, FTA Global, Peec's non-Anakin share | Slack 28 Oct; call 27 Nov |

**The pattern: everyone runs two or more vendors.** FTA Global said it does not want to risk its system on one vendor. Bluefish is "shopping for redundancy" because no single provider is reliable and it is burning IPs. The Writesonic call put it as: in this industry no one runs on one provider.

**What buyers say they value:** a fallback (FTA, Bluefish), Perplexity and Claude (FTA, RocketBlue), ChatGPT ads data (Peec, Kime, Mint.ai, Verseodin, Finseo), complete citations (customers compare us with Cloro and Bright Data on source count), capacity (Bluefish, BrightEdge), and fan-out queries (FTA).

## 4. Competitor value map

### 4.1 Price per 1,000 hits (list or observed)

| Product | Anakin | Bright Data | DataForSEO | Cloro (entry tier, derived) | Decodo |
|---|---|---|---|---|---|
| ChatGPT, logged out | $1.00 (cost about $0.18) | About $1.50 (entry from $1) | $1.20 standard, up to 45 min; $2.40 priority | $4.00 (5 credits) to $5.60 (7 credits) | About $1.25 |
| ChatGPT with ads | $3.00 | Not found | Not found | Not found | $1.00 (hearsay) |
| Google AI Mode and Overview | $1.00 (AI Mode cost about $1.50) | About $1.50 | Not found | $3.20 | Not found |
| Gemini | $1.00 | About $1.50 | $1.20 standard | $3.20 | Not found |
| Perplexity | $1.50 (logged in) | About $1.50 (docs say unavailable) | API passthrough only | $3.20 | Not found |
| Claude, Grok, Copilot | About $3-5 (managed; $4 on the plan) | Grok listed | Claude through API only | Copilot listed; credits not found | Not found |

Cloro is derived from its credit table and a third-party $30 for 37,500 credits plan (about $0.0008 a credit); enterprise rates are lower. DataForSEO's pages use inconsistent billing units. Oxylabs publishes no AI-source price I could find.

### 4.2 Where Anakin stands, criterion by criterion

| # | Criterion (weight) | Position | Evidence | Tag |
|---|---|---|---|---|
| 1 | Price, ungated (15) | Parity to ahead | $1 against $1.20-1.50 | Reported |
| 2 | Gated engines (20) | Ahead | Perplexity scraper listed as unavailable at Bright Data; Claude, Grok, Copilot not listed by DataForSEO or Oxylabs; BotRank and GeoFlux moved traffic to us | Reported |
| 3 | Completeness (15) | Ahead, unconfirmed | 42 vs 19 sources on one prompt against Cloro; one customer's last 200 jobs averaged about 28 citations an answer | Hypothesis (self-run) |
| 4 | Scale and burst (10) | Unclear; own numbers conflict | Published 1,500 RPM and 600 concurrent; told BrightEdge 2,000+ RPM; 700-800 concurrent at 1,600 RPM elsewhere | Reported |
| 5 | Reliability (10) | Ahead on claims, behind on transparency | 99.5% overall and 99.9% for logged-in Perplexity (our figures); no public uptime page while Cloro has one | Hypothesis |
| 6 | Geography (10) | Unknown against rivals | Gemini 56 countries; ads thin in fi, za, pl, no, se; mainland China weak | Reported |
| 7 | Compliance (10) | Behind on published assets | No proxy provenance, SLA or status page; custom DPA done for Peec | Reported |
| 8 | Support (5) | Ahead below about $5K accounts | 5-minute Slack response; does not scale | Reported |
| 9 | Integration (5) | Behind to parity | Webhooks undocumented; idempotency key not shipped; `domain` key returns brand names | Reported |

The benchmark in framework section 3.3 turns every Hypothesis into Verified.

## 5. Does LLM gating help us?

| Date | Event | Source |
|---|---|---|
| Jul 2026 | Court dismisses Google's DMCA claims against SerpApi (narrow) | Search Engine Journal |
| 18 Aug | Microsoft terms require sign-in for Copilot | ppc.land |
| 6 Oct | Perplexity logged-out wall is prompt-specific; we move to a logged-in action at $1.50 | Slack #product-team-old |
| 4 Nov | Copilot degraded on Profound's status page | Slack, 24 Nov |
| 9 Nov | Semrush stops tracking Copilot | ppc.land |
| 12 Nov | Copilot behind login; we lose clients who used it; Muse unreachable from India | Granola |
| 25 Nov | Google AI Mode blocking rises; BotRank and GeoFlux move traffic to us | Slack |
| 27 Nov | Google replaces result URLs with encrypted links; breaks FTA Global's tool | Granola |

**Verdict: partly yes.**

- **For:** gating moves the contest from price to reliability. Buyers have already moved traffic to us (BotRank, GeoFlux), and rivals are visibly degraded (Profound on three engines, Semrush on Copilot). Bright Data's own docs list its Perplexity scraper as unavailable.
- **Against:** cost per gated hit rises. Google AI Mode sells at $1 and costs about $1.50 (down from $3.22; cost grew from $1K in October to $3K in November). Blended margin is about 60% against an 80-85% SaaS target. The same walls hit us: Perplexity logged out, and Gemini and Google are "strengthening anti-scraping", which may force a browser fallback.
- **Legal:** the SerpApi ruling was narrow (copyright not pleaded). Logged-in collection still breaches engine terms, and EU buyers such as Peec ask for a DPA and proxy provenance.
- **Moat test:** it is a moat only while our cost to defeat each wall grows slower than rivals'. Track it weekly (framework section 5).
- **Pricing rule:** price gated engines at no less than twice cost. Stop selling AI Mode at $1.

## 6. GTM levers, ranked

| # | Lever | Why (evidence) | Accounts | First action | KPI | Suggested owner |
|---|---|---|---|---|---|---|
| 1 | **Anchor-account programme** | Volume is concentrated; one Bluefish-class account outweighs hundreds of SMBs | Bluefish, BrightEdge, Semrush, Profound (fallback), Athena, Writesonic, Peec expansion | Name an owner per anchor; scaled POC at 2,000+ RPM; weekly anchor review | Anchor hits a day; anchors live | Tosh Kothari, Nishith Konda |
| 2 | **Be the second provider** | Everyone multi-sources; Writesonic went $300, $600, $850 and may reach $5-7K | All level-A accounts | Offer a 7-day side-by-side in every first call; size free credits to real volume, not 300 credits | Fallback accounts; fallback-to-primary rate | Shubham Sharma, Akshay Ramesh |
| 3 | **Gated-engine wedge** | BotRank and GeoFlux migrations; Profound's degraded engines; Semrush Copilot; FTA's Perplexity pain | Profound, Semrush, FTA Global, Bluefish | Lead with AI Mode, Perplexity, Copilot, Claude, Grok; set a price floor of 2x cost | Gated share of hits; gated margin | Viraal Bambori |
| 4 | **ChatGPT ads data pack** | Five accounts asked; ads show on 15-26% of answers; $3 per 1K met no pushback | Peec, Kime, Mint.ai, Verseodin, Finseo, Writesonic | Test-buy Decodo's $1 offer; fix the pricing FAQ (it says one flat rate); package country coverage | Ads hits a day; price held at $2.50+ | Tosh Kothari, Tijil Juneja |
| 5 | **Europe entry** | Peec is Berlin-based and its DPA is drafted; EU is 7 of 40 mapped accounts | Otterly (AT), Promptwatch, Semji, SEOmonitor, Searchable, Uberall | Ask Peec for an approved case study; build an EU pack (DPA template, proxy provenance, data location); detect providers for the top 30 EU targets | EU hits a day; EU accounts at level A or B | Tosh Kothari, Mahendra Sreekumar |
| 6 | **Trust assets** | Cloro has a live uptime page; Bluefish's FAQ gaps; our published ceiling is below their steady state | All anchors | Status page and uptime monitor; SLA; one committed capacity number; webhook docs; blind benchmark for demos | Evaluation-to-pilot time; POC conversion | Viraal Bambori, Vishal Rao |
| 7 | **Volume-tier contracts** | The +25% base-price proposal (12 Nov) pulls against the share goal while rivals sit at $1-1.5 | Accounts above $1K a month | Keep the list-price rise for new SMBs; offer committed-volume tiers with reserved RPM to anchors | Committed vs on-demand hits; blended $ per 1K | Shubham Sharma |
| 8 | **Land and expand** | Expansions average about $400; Evergreen shows 20-30% uplift unclaimed; customers did not know the full catalogue | Existing customers | Quarterly catalogue review; proactive upsell campaign | Expansion MRR; hits per account | Nishith Konda, Akshay Ramesh |
| 9 | **Detection programme** | Only 6 of 40 accounts have a named provider | Top 40 | 14-day sprint (framework 2.6); competitor-keyword intent from ads; status-page monitors | Accounts at level A or B | Mahendra Sreekumar, SDRs |
| 10 | **Supply hedge** | Bright Data is 60-90% of proxy use and also a rival; Decodo deal covers about 15% | n/a | Second-source residential at scale; keep named benchmarks out of public view | Proxy concentration; cost per hit | Gurpreet Singh |
| 11 | **Channel governance** | Our tracker (built against Siftly) competes with Peec and its peers | Peec, Profound customers | Decide: data layer only, or also tracker; if both, restrict the tracker to agencies and brands | Customer churn after tracker launch | Mohit Prateek, Tosh Kothari |

## 7. What this changes in the current plan

- **The SDR Plan counts accounts; the goal is volume.** The sheet targets 250 tech accounts (25% of 1,000) at $1,000 each. The Goals tab shows an average of about $400 per account. 175 new accounts at $400 is $70K, not the $110K the March plan needs. Reaching it takes about 275 accounts at $400, or about 110 at $1,000.
- **SMB-led growth cannot hold a volume share.** The Dec-2027 gap is about 940 SMB accounts or about three anchors. Keep SDR coverage, but give anchors AE and Tosh time (the AE rule already sends $5K+ MRR deals to AEs, US only).
- **Price and share pull in opposite directions.** Use list-price rises on new SMBs and committed-volume tiers for anchors (lever 7).
- **Concentration:** Peec is about 45% of November paid revenue. Losing or squeezing it is the largest single risk to the plan.
- **Capacity first:** Peak RPM of about 5,500 by March needs a committed number and an infra plan before anchors are signed.

## 8. Conflicts and gaps in the source data

| # | Item | Detail |
|---|---|---|
| 1 | Hits a day | 2-3M quoted on a call; billing implies 0.9-1.6M |
| 2 | Capacity | 1,500 RPM published; 2,000+ RPM told to BrightEdge; 700-800 concurrent at 1,600 RPM in SF notes; 600 concurrent published |
| 3 | Decodo price | $1 per 1K (hearsay) vs "$0.16" (no unit) vs about $1.25 (web) |
| 4 | Cost unit | SF notes say ChatGPT costs "$0.5 cents" against $1.60-2 for browser-based rivals; Nov 12 notes say $0.18 cost per 1K |
| 5 | Bluefish funding | $50M (Slack) vs $22M Series A in Jan 2026 (web) |
| 6 | Transcript names | "Peak" read as Peec; "RideSonic" read as Writesonic. Confirm both |
| 7 | Profound | $60-100M ARR is an internal estimate; web reports show $96M Series C and valuations from $1B to $1.8B that disagree |
| 8 | Peec ARR | Sacra: about $20M (Oct 2026); Peec's own release: above $15M |
| 9 | Competitor failure rate | "20-30% batch failure" has no named source |
| 10 | Web sources | Pricing from comparison sites is affiliate-style content; web search here is US-only |

## 9. Decisions needed this week

1. **Share definition:** addressable (outsourced) hits by prompt locale, as recommended, or total hits?
2. **Anchor-first or SMB-first** resourcing, and who owns each anchor.
3. **Data layer only, or also the tracker?** This decides lever 11.
4. **Gated-engine price floors,** including AI Mode.
5. **Benchmark budget:** approval to buy test access to Bright Data, Cloro, DataForSEO and Decodo (cost not yet sized).
6. **One capacity number** to publish and commit to.

## Sources

Internal: Granola notes of 12, 19, 26 and 30 Nov (AEO/GEO team, Viral and Shubham, Visa and Docs + AEO GEO), 20 and 27 Nov (Mock up Calls) and 15 Oct (Catchup); Slack #ai-visibility-40k-mrr, #geo-conference-internal, #product-team-old, #tech-costs; Drive: SDR Plan, AEO GEO Plan for 150MRR, GEO Conference prep doc, FTA Global call notes, Product Revenue (Stripe) sheet.

Web: [Bright Data AI scrapers](https://docs.brightdata.com/products/scrapers/scrapers-library/ai-scrapers.md), [pricing guide](https://dev.to/natalie_chen/cheapest-chatgpt-scraper-apis-in-2026-pricing-guide-3o9e), [DataForSEO LLM Scraper](https://dataforseo.com/pricing/ai-optimization/llm-scraper), [DataForSEO LLM Responses](https://dataforseo.com/pricing/ai-optimization/llm-responses), [Oxylabs AI sources](https://developers.oxylabs.io/api-targets/llms-and-ai), [Cloro pricing](https://docs.cloro.dev/pricing), [Search Engine Journal on Google v. SerpApi](https://www.searchenginejournal.com/court-dismisses-googles-dmca-claims-against-serpapi/), [Semrush drops Copilot](https://ppc.land/semrush-drops-copilot-from-ai-visibility-tracking-on-november-9/), [Sacra on Peec](https://sacra.com/c/peec/), [Fortune on Profound](https://fortune.com/2026/02/24/exclusive-as-ai-threatens-search-profound-raises-96-million-to-help-brands-stay-visible/), [Writesonic AI Ads Index](https://writesonic.com/ai-ads-index), [SE Ranking ChatGPT ads tracker](https://seranking.com/chatgpt-ads-tracker.html), [Sifted on Promptwatch](https://sifted.eu/articles/promptwatch-raises-seed-round).
