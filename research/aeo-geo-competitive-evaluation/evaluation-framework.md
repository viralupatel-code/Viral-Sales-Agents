# AEO/GEO competitive evaluation: framework

Drafted 1 Dec 2026. First-pass results are in [`findings-and-gtm-levers.md`](findings-and-gtm-levers.md). Data: [`competitors.csv`](competitors.csv), [`target-accounts.csv`](target-accounts.csv), [`share_model.py`](share_model.py).

Items marked **[ASSUMED]** are working assumptions, not measurements. Please correct them before this goes to the SDR team.

## 0. What this framework answers

| # | Question | Where answered |
|---|---|---|
| 1 | Which providers do our target customers use today? | Section 2 |
| 2 | What value does each competitor offer, and where do we win or lose? | Section 3 |
| 3 | Which GTM levers does that give us, and in what order? | Section 4 |
| 4 | Are we on course for 25% of US hits and 20% of Europe hits, and does the LLM-gating thesis hold? | Sections 1 and 5 |

**Definitions used throughout**

- **Hit:** one billed prompt-and-response collection from one engine in one country. This is what Anakin bills.
- **Addressable hits:** hits bought from an outside provider. Fully in-house collection (for example, suspected at Profound) is outside the denominator.
- **Region:** the country the simulated user sits in, not the customer's headquarters. Anakin jobs already carry a `country` parameter, and Gemini returns `detected_location`. Headquarters is kept as a second view, because EU buyers such as Peec run global prompts and EU procurement (DPA, data location) follows headquarters.
- **Share:** Anakin billed hits divided by addressable hits, same region, same week. Always report a range.
- **Goal:** 25% in the US, 20% in Europe (EU plus UK, Switzerland and Norway **[ASSUMED]**). No target for the rest of the world.

## 1. Measuring the share: the Share Ledger

One row per account, with the same columns every month.

| Column | Source | Grade |
|---|---|---|
| Account, HQ region, segment | `target-accounts.csv` | n/a |
| Total hits/day, by engine and by country | Ask the customer; else derive from their public plan limits; else scale from ARR | A reported, B derived from plan limits, C scaled from ARR |
| Anakin billed hits/day, same cuts | Product analytics (job `country`, engine, account) | Measured |
| Other providers' hits/day | Customer's stated vendor split | A, B or C |
| Outsourced fraction | Customer-stated; default to the tier assumption in `share_model.py` | A or C |

**Roll-up**

```
Region share = sum(Anakin billed hits in region) / sum(total hits in region x outsourced fraction)
```

- **Numerator:** exact, from our own jobs.
- **Denominator:** estimated. Volume follows a power law: a handful of platforms hold most hits. Cover the 15 largest platforms plus every Anakin customer, and let the long tail be a tier-level estimate.
- **Refresh:** monthly. Re-calibrate the tier assumptions each quarter.

**Why report a range:** the quoted hit rate (2-3M a day) and the billing-implied rate (about 0.9-1.6M a day) differ by up to 3x. At today's base-case denominator that is the difference between about 10% and about 24% share (see findings, section 2).

## 2. Which companies do our target customers use?

### 2.1 Evidence ladder

Every provider claim in `target-accounts.csv` carries one of these levels. Do not mix levels when counting.

| Level | Meaning | Typical source | Weight |
|---|---|---|---|
| A | Customer said it, or Anakin is a provider and sees their other vendors | Discovery call, pilot, contract, DPA | 90% |
| B | Vendor published it | Case study, logo wall, G2 or Capterra review, partner page | 70% |
| C | Inferred from behaviour | Outage correlation, output-schema fingerprint | 50% |
| D | Hiring or code | Job post naming a vendor (signal H15), docs, engineering blog, GitHub | 40% |
| E | Intent or unknown | Competitor-keyword searches, alternatives-page visits, no evidence | 15% |

### 2.2 Detection methods

| Method | What it reveals | Cost | Level | Tool |
|---|---|---|---|---|
| Discovery-call script (2.4) | Providers, spend, fallback order, pain | One call | A | Calls, Granola |
| Side-by-side pilot | Their other vendors and prices (buyers volunteer them when comparing) | Free credits | A | Anakin account |
| Vendor case studies and logo walls | Named customers | Low | B | Anakin `search`, page monitors on Bright Data, Cloro, DataForSEO, Oxylabs, Decodo |
| G2 and Capterra reviews | Customers who switched, and why | Low | B | Anakin `search` (signals X3, E9) |
| Outage correlation (2.3) | Whether a target scrapes in-house, logged in or logged out, and which vendor | Low | C | Status pages, Anakin RPM monitor |
| Output-schema fingerprint | Which vendor's fields appear in a tool's exports, docs or webhooks | Medium | C | Peec docs, public API docs, sample exports |
| Job posts and docs | A vendor named in a JD (H15), proxy or scraper stack (T2, T3) | Low | D | Greenhouse, Lever, Ashby via Anakin `scrape` |
| Competitor-keyword intent | Who is shopping: `cloro api`, `dataforseo llm api`, `serpapi alternatives`, `bright data chatgpt scraper`, `profound api` (already bid keywords) | Existing ad spend | E | Google Ads search terms, Apollo website visitors |
| Reddit, Hacker News and X pain posts | Vendor complaints (X1, X3, X8) | Low | E | SnitchFeed trial, Anakin `search` |

### 2.3 Outage-correlation method

Used on 24 Nov, when Tosh noticed that Profound's status page lists degraded engines.

1. Monitor each target's public status page weekly (Anakin `monitor_create`).
2. Log the date each engine degrades: Copilot from 4 Nov, plus Google AI Mode and Perplexity.
3. Compare with the dates our own logged-out and logged-in scrapers degraded (Anakin RPM monitor).
4. **Same dates as our logged-out scrapers:** the target probably collects logged-out, in-house or through a vendor with the same method. **Still degraded after our logged-in scraper recovered:** not using a logged-in method.
5. Treat the result as level C. Never quote it to the target as fact.

Example: on 25 Nov, Viraal read Profound's Copilot and Perplexity degradation as matching our logged-out timeline, and noted Profound still ran DeepSeek and Claude (logged-in engines), so its method could not be settled from the status page alone.

### 2.4 Discovery-call script (six questions)

1. What do you use today for ChatGPT, Perplexity, Google AI Mode and Gemini? Is that one vendor or several?
2. What do you pay, per month and per 1,000 hits?
3. Which engines fail most often? What happens to your product when the primary fails, and how long does a switch take?
4. Which fields are missing today: fan-out queries, brand entities, ads, map pack, HTML, citation position?
5. What volume, over which countries, and is it steady or batched at weekends?
6. Who is your fallback, and would you run us side by side for seven days on your own prompts?

Question 6 is the commercial hook. In the Writesonic call it moved the account from $850 a month toward a possible $5-7K.

### 2.5 HubSpot properties (copy-paste)

| Property | Type | Values |
|---|---|---|
| `aeo_current_providers` | Multi-select | Bright Data, Cloro, DataForSEO, Decodo, Oxylabs, SerpApi, Official API, In-house, Browser infra, Other, Unknown |
| `aeo_provider_role` | Dropdown | Primary, Fallback, Trial, In-house |
| `aeo_hits_per_day_est` | Number | Hits per day |
| `aeo_countries` | Multi-select | US, UK, DE, FR, other EU, rest of world |
| `aeo_engines_needed` | Multi-select | ChatGPT, ChatGPT ads, Google AI Mode, AI Overview, Gemini, Perplexity, Claude, Grok, Copilot, DeepSeek, other |
| `aeo_evidence_level` | Dropdown | A, B, C, D, E |
| `aeo_provider_verified_on` | Date | Date last confirmed |
| `aeo_contract_renewal` | Date | Renewal or review date |

### 2.6 Fourteen-day detection sprint

| Days | Action |
|---|---|
| 1-2 | Load `target-accounts.csv` into HubSpot with the properties above. Pull Anakin billed hits by account, engine and country. |
| 3-7 | Re-run the six-question script on every customer and pilot (about 25 accounts). Ask Peec, Writesonic and Bluefish for their vendor split. |
| 5-10 | Set page monitors on competitor docs, pricing and status pages, and on the top 15 targets' status pages. |
| 8-14 | Pull Google Ads search terms for the five competitor keywords; match companies to HubSpot (level E). |
| 14 | Re-run the Share Ledger. Target: at least 25 of the top 40 accounts at level A or B. Today it is 10 of 40. |

## 3. What value does each competitor offer?

### 3.1 Scorecard criteria

| # | Criterion | Weight | What counts |
|---|---|---|---|
| 1 | Price per successful 1K hit, ungated engines | 15 | Effective price (3.4) |
| 2 | Gated and blocked engines | 20 | Perplexity, Google AI Mode, Copilot, Claude, Grok, DeepSeek: coverage and success rate |
| 3 | Data completeness | 15 | Citations per answer, fan-out queries, ads, map pack, HTML, citation position |
| 4 | Scale and burst | 10 | Committed RPM and concurrency, behaviour under weekend batching |
| 5 | Reliability and transparency | 10 | Success rate, p95 latency, live uptime page, SLA |
| 6 | Geographic coverage | 10 | Countries supported, city or state targeting, EU locales |
| 7 | Compliance and trust | 10 | DPA, proxy provenance, legal posture |
| 8 | Support | 5 | Response time, engineering access |
| 9 | Integration | 5 | Async and webhook delivery, schema stability, documentation |

### 3.2 Scoring rules

- Score each criterion Ahead, Parity, Behind or Unknown, then add the evidence tag: **Verified** (we tested it), **Reported** (a customer or vendor page said it), **Hypothesis**.
- A cell without a Verified or Reported tag stays **Unknown**. Do not fill it from impressions.
- A competitor's total is only quoted once criteria 1-3 are Verified.

### 3.3 Benchmark protocol (replaces every Hypothesis cell)

| Item | Spec |
|---|---|
| Prompt set | 1,000 prompts: 800 non-brand and 200 brand; two verticals (retail and software) |
| Engines | ChatGPT, ChatGPT with ads, Google AI Mode, Gemini, Perplexity, Claude |
| Locales | US, UK, DE |
| Vendors | Anakin, Bright Data, Cloro, DataForSEO, Decodo (and Oxylabs if cheap to add) |
| Timing | Same hour, three days, including one weekend batch |
| Measured | Success rate, complete-answer rate, citations per answer, fan-out present, ads present, p50 and p95 latency, cost per successful result |
| Publication | **Demos only** for any vendor that also supplies Anakin (Bright Data, Decodo); publishing named results on the website was ruled out on 29 Sep |

Buy the competitor access on a company card; do not use a customer's account.

### 3.4 Effective price

```
Effective price per 1K = list price per 1K / (success rate x complete-answer rate)
```

Illustration only (not data): $1.50 at 75% success and 90% complete is $2.22 per usable 1K. $1.00 at 99.5% and 95% is $1.06. The benchmark replaces these placeholders.

## 4. Extracting GTM levers

A lever is a scorecard cell where Anakin leads (or can lead), joined to accounts that named that criterion as their pain, weighted by the volume at stake.

1. List every criterion where Anakin is **Ahead** or can become Ahead in 30 days. Each is a candidate lever.
2. For each, list the accounts whose stated pain matches (`pain_or_need` in `target-accounts.csv`).
3. Sum their hits/day (the volume at stake).
4. Score the lever 1-5 on: hits/day unlocked, time to first hit, effort, evidence strength.
5. Rank by `(hits/day x evidence) / effort`.
6. For every criterion where Anakin is **Behind**, add a fix item. Fixes that block an anchor account go first.
7. Give every lever an owner, a first action, a KPI and a review date.

Ranked output: findings, section 6.

## 5. Testing the LLM-gating thesis

**Thesis:** as engines add login walls and anti-bot controls, collection gets harder, hit volume still rises, and providers with deeper engineering and account pools gain share.

Track weekly:

| Indicator | Source | Reads as |
|---|---|---|
| Engine health table: engine, method (logged in or out), our success rate, date of last change | RPM monitor, Tijil, Vishal | Which engines are tightening |
| Gated share of Anakin hits | Product analytics | Whether the mix is shifting toward our edge |
| Gross margin per hit, by engine | COGS dashboard | Whether gated hits pay (AI Mode does not today) |
| Traffic moved to Anakin | Account notes (BotRank, GeoFlux on 25 Nov) | Whether buyers act on blocking |
| Competitor status pages and docs changes | Page monitors | Whether rivals are keeping up |
| Legal and terms events | News, terms changes (Microsoft Copilot sign-in terms from 18 Aug) | Whether the risk is rising |

**Thesis holds** if the gated share of hits rises, gated-engine margin stays at 50% or better, and migrations continue.

**Thesis breaks** if our success rate on a gated engine falls below a rival's for two straight weeks, if cost per gated hit rises faster than price, or if a first-party API or official data feed removes the need to scrape the engine.

## 6. Data to pull first (suggested owners; please confirm)

| # | Data | Suggested owner | Why |
|---|---|---|---|
| 1 | Billed hits per day by account, engine and country, Sep-Nov | Viraal Bambori | Real numerator; settles 1.0-1.6M vs 2-3M |
| 2 | Cost per hit by engine, with proxy and account cost | Viraal Bambori, Gurpreet Singh | Margin on gated engines; price floors |
| 3 | Customer-stated total volume and vendor split for the top 15 accounts | Nishith Konda, Akshay Ramesh, Tosh Kothari | Denominator |
| 4 | Success rate by engine and week, with failure reasons | Tijil Juneja, Vishal Rao | Reliability claim (99.5% vs competitors' 20-30% failure) |
| 5 | Search-term report for the five competitor keywords | Mahendra Sreekumar | Level E detection |
| 6 | Confirm "Peak" in transcripts is Peec and "RideSonic" is Writesonic | Tosh Kothari | Anchor-account facts |
| 7 | Decodo's real ChatGPT-ads price (test purchase) | Tosh Kothari | The $1 vs our $3 gap |
| 8 | Published capacity number (1,500 RPM) vs what we can commit (2,000+ RPM; 700-800 concurrent) | Viraal Bambori | Bluefish needs 2,000-3,500 RPM |

## 7. Cadence

| When | What |
|---|---|
| Weekly | Engine health table; detection sprint updates; new level A/B evidence into HubSpot |
| Monthly | Share Ledger refresh; lever review; scorecard cells moved from Hypothesis to Verified |
| Quarterly | Re-weight the scorecard; recalibrate tier assumptions in `share_model.py` |

This extends the signal catalogue in [`../web-automation-buyers/signal-playbook.md`](../web-automation-buyers/signal-playbook.md): signals V13 (AI-search visibility), T2 and T3 (vendor footprint), H15 (competitor named in a job post), X3 (negative vendor review), E9 (alternatives search), M1 and M3 (competitor incident or exit) apply directly.
