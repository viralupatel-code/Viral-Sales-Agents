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
4. **Checked against the SDR lists:** the AEO Universe sheet's TAM tab (9,812 domains), the Dec tabs and the Excluded tabs (67 clients, 298 others). The raw sheet extracts are internal and are not committed. Rerun `list-deduper` to refresh them.
5. **Cross-check:** for each segment, the compiled count is compared with an independent universe count (see `tam-crosscheck.csv`).

```bash
python3 research/ai-visibility-buyers/scripts/build_master.py --segments research/ai-visibility-buyers/segments --prior <folder with the earlier lists> --sdr <folder with the sheet extracts> --out research/ai-visibility-buyers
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

**Volume vs. reply rate.** The November SDR data showed broad lists replying at 0.04-0.8% and core AEO/GEO at 1.5-3.2% (see [`../aeo-geo-adjacent-accounts`](../aeo-geo-adjacent-accounts/README.md) on its branch). This list maximises coverage, as asked. **Sequence tier 1 first**, and send tier 3 only in automated, low-touch campaigns.

## 4. Sources by segment

_(Filled in from the agents' reports; see below.)_
