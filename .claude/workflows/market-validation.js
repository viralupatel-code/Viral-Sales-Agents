export const meta = {
  name: 'market-validation',
  description: 'Research whether a pain point is worth building a product for: 7 parallel research workstreams, a red-team pass, then a go/no-go memo',
  whenToUse: 'Validate a product idea or pain point before building. Pass {brief, hypothesis, outDir, today} as args to reuse it for another pain point.',
  phases: [
    { title: 'Research', detail: '7 workstreams: market size, vendors by delivery model, buyer pain, two segment deep-dives, disruption, internal evidence' },
    { title: 'Red team', detail: 'one skeptic re-checks the load-bearing claims and argues the no-build case' },
    { title: 'Synthesis', detail: 'decision memo with scorecard, wedge options and kill criteria' },
  ],
}

const A = args || {}
const TODAY = A.today || 'unknown (ask nothing; just prefer the most recent sources you can find)'
const OUT = A.outDir || '/home/user/Viral-Sales-Agents/research/ci-product-validation'

const BRIEF = A.brief || [
  'Status quo: digital-native companies (ride-hailing, e-commerce, food delivery, quick commerce, consumer brands, CPG, retailers) buy competitive intelligence',
  '(competitor pricing, assortment, availability, promotions, delivery fees, digital shelf, share of search) in three delivery models:',
  '  1. Full service / managed data: the vendor scopes, scrapes, matches and delivers custom datasets and dashboards (example: DataWeave).',
  '  2. Hybrid: data products plus panels plus analyst services (example: NielsenIQ; Circana is similar).',
  '  3. Full product / SaaS: a packaged platform the buyer logs in to (examples: CommerceIQ, Stackline; Profitero is similar).',
  'The vendor examples are the sponsor\'s own classification. Check whether it holds today; say so if a vendor belongs in a different bucket or its ownership has changed.',
].join('\n')

const HYPOTHESIS = A.hypothesis || [
  '[ASSUMED - the sponsor stated the status quo but not the product idea] The pain is that none of the three models fits digital natives well:',
  'full service is slow, costly and people-dependent; hybrid is expensive and built around panels and syndicated data, not live competitor data;',
  'packaged products are rigid and centred on Amazon/Walmart-style marketplaces, so they miss apps, geo-level pricing and non-marketplace competitors.',
  'Product idea under test: a productized, largely self-serve, AI-native competitive-intelligence product that gives the coverage and customization of full service',
  'at the speed, price and usability of software. The research must TEST this, not confirm it, and must say if a different pain or a different product is the better bet.',
].join('\n')

const COMMON = [
  'You are one researcher in a multi-agent market-validation study. A separate agent will red-team your work and another will write the final go/no-go memo, so be precise and honest about what you could not establish.',
  '',
  '## Decision the study supports',
  'Is it worth building a product for this pain point, and if so which product, for which segment first?',
  '',
  '## Status quo as described by the sponsor',
  BRIEF,
  '',
  '## Hypothesis under test',
  HYPOTHESIS,
  '',
  '## Sponsor',
  'A roughly $3M-ARR, venture-backed, full-service competitive-intelligence vendor that already sells managed pricing and digital-shelf data to these same segments. Treat it as a small incumbent in bucket 1 deciding whether to build a product.',
  '',
  '## Rules',
  '- Today is ' + TODAY + '. Prefer sources from the last 24 months and give the date of each. Your training data is stale for this market; search instead of recalling.',
  '- Tools: call ToolSearch with "select:WebSearch" to load web search. To read a full page use WebFetch if you have it, otherwise load mcp__Anakin__scrape (or mcp__Anakin__search) through ToolSearch. Run about 15-25 searches; stop when new searches stop changing your conclusions.',
  '- Never put the sponsor\'s name, any person\'s name from the sponsor, or any non-public detail into a web query.',
  '- Every factual claim needs a source URL. Label each number as third-party, vendor-claimed, or your own estimate (show the arithmetic for estimates). Market-research-mill numbers (paid report landing pages) are low confidence; say so.',
  '- Look for disconfirming evidence as hard as confirming evidence. If you find none after looking, say where you looked.',
  '- Do not invent quotes. Paraphrase, and link the source.',
  '- Do not modify any file other than the one you are told to write.',
].join('\n')

const FINDINGS_SCHEMA = {
  type: 'object',
  properties: {
    file: { type: 'string', description: 'absolute path of the report you wrote' },
    headline: { type: 'string', description: 'the single most decision-relevant conclusion of this workstream, one or two sentences' },
    findings: {
      type: 'array',
      description: '6-12 findings, most decision-relevant first',
      items: {
        type: 'object',
        properties: {
          claim: { type: 'string' },
          evidence: { type: 'string', description: 'what the sources actually show, with dates and figures' },
          sources: { type: 'array', items: { type: 'string' }, description: 'URLs, or for internal data the system and query used' },
          confidence: { type: 'string', enum: ['high', 'medium', 'low'] },
          supports_building: { type: 'string', enum: ['for', 'against', 'neutral'] },
        },
        required: ['claim', 'evidence', 'sources', 'confidence', 'supports_building'],
      },
    },
    key_numbers: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          metric: { type: 'string' },
          value: { type: 'string' },
          basis: { type: 'string', enum: ['third-party', 'vendor-claimed', 'estimate', 'internal'] },
          source: { type: 'string' },
        },
        required: ['metric', 'value', 'basis', 'source'],
      },
    },
    gaps: { type: 'array', items: { type: 'string' }, description: 'questions you could not answer and what would answer them' },
  },
  required: ['file', 'headline', 'findings', 'gaps'],
}

const WORKSTREAMS = [
  {
    key: '01-market-size',
    title: 'Market size and growth',
    questions: [
      'Size the spend on competitive / pricing / digital-shelf intelligence by the seven buyer segments (ride-hailing, e-commerce, food delivery, quick commerce, consumer brands, CPG, retailers).',
      '- Top-down: collect published market estimates (digital shelf analytics, price intelligence / competitor price monitoring, retail analytics, alternative/web data). Note how definitions differ and why the numbers disagree.',
      '- Bottom-up: estimate the number of buying companies per segment and region (US, Europe, India, SEA, LATAM, MENA) above a sensible revenue threshold, times a realistic annual contract value per segment. Show the arithmetic.',
      '- Split the spend, as best you can, across the three delivery models (full service, hybrid, product). Vendor revenues are the best anchor: find revenue or ARR for the main vendors.',
      '- Growth rate, and which segment/region is growing fastest. Is quick commerce / instant delivery a real new budget line or a rebadged one?',
      '- Give TAM, SAM (segments and regions a ~$3M ARR full-service vendor can realistically reach) and a 3-year obtainable revenue range for a new product, with assumptions.',
    ].join('\n'),
  },
  {
    key: '02-vendors-by-delivery-model',
    title: 'Vendor landscape by delivery model',
    questions: [
      'Map the vendors into the three delivery models and test whether the classification holds.',
      '- Cover at least: DataWeave, Intelligence Node, Wiser, NielsenIQ (incl. its digital shelf offer), Circana, Numerator, CommerceIQ, Stackline, Profitero (Publicis), Flywheel/Edge (Omnicom), Pacvue, Salsify, Competera, Omnia Retail, Quicklizard, Prisync, Price2Spy, plus any vendor focused on ride-hailing, food-delivery or quick-commerce data.',
      '- For each: delivery model, current ownership, latest revenue/ARR or funding, headcount and the share that looks like services/ops, pricing model and typical contract size, flagship customers, segments served, and how much of the product is genuinely self-serve.',
      '- Which direction are vendors moving: services firms productizing, or product firms adding services? Give concrete 2025-2026 examples (launches, repositioning, AI agents/copilots, layoffs, M&A, shutdowns).',
      '- Unit economics by model where public: gross margin, growth, valuation multiples. Does the product model actually earn better economics in this category, or do product vendors quietly run large services teams?',
      '- Where is there no credible vendor at all (segment x geography x data type)?',
    ].join('\n'),
  },
  {
    key: '03-buyer-pain',
    title: 'Buyer pain and voice of customer',
    questions: [
      'Establish what buyers actually complain about in each delivery model, and how badly.',
      '- Mine G2, Gartner Peer Insights, TrustRadius, Capterra, Reddit, Hacker News, LinkedIn posts, conference talks, podcasts, engineering blogs and case studies for complaints and switching stories about the vendors in each bucket.',
      '- Classify each pain: data accuracy / product matching, coverage (sites, apps, geographies, store or zone level), freshness, time-to-onboard, price, rigidity / inability to customize, dependence on vendor people, lack of self-serve, poor integration into pricing or BI systems, trust and auditability.',
      '- For each pain: who feels it (role), how often, what it costs them, and what they do about it today (workaround, in-house build, second vendor).',
      '- Is the pain about the delivery model at all, or mostly about data quality regardless of model? This distinction decides the study; be explicit.',
      '- Evidence of willingness to pay for a fix: switching events, RFPs, multi-vendor setups, job postings for in-house pricing-intelligence or scraping teams.',
      '- Evidence that buyers do NOT want self-serve (they want someone accountable for the data) counts just as much. Look for it.',
    ].join('\n'),
  },
  {
    key: '04-segment-platforms',
    title: 'Segment deep-dive: platforms (ride-hailing, food delivery, quick commerce, e-commerce marketplaces)',
    questions: [
      'How do platform companies get competitive intelligence today, and would they buy a product?',
      '- Name the companies: Uber, Lyft, Bolt, Grab, Gojek, Ola, Rapido, inDrive, Careem, DoorDash, Deliveroo, Just Eat Takeaway, Delivery Hero, Swiggy, Zomato/Blinkit, Zepto, Instacart, Getir, Rappi, iFood, Glovo, and the large marketplaces. Roughly how many such companies exist worldwide above ~$100M revenue?',
      '- What they track (fares, surge, ETAs, delivery fees, menu prices, restaurant selection, dark-store assortment and availability, promos, subscriptions), at what granularity and refresh rate.',
      '- Build vs buy: evidence of in-house competitive-pricing or scraping teams (engineering blogs, job postings, talks), and of outside vendors used. Why do they build?',
      '- Who owns the budget (pricing, strategy, marketplace ops, data science), typical spend, and how they prefer to consume data (raw feed/API into their own models vs dashboards).',
      '- Constraints peculiar to this segment: app-only data, logged-in and geo-fenced prices, anti-bot defences, legal exposure of scraping a direct rival, few buyers with high concentration, industry consolidation.',
      '- Verdict for this segment: is a packaged product plausible, or is this structurally a data-feed / managed-service sale? Rank the four sub-segments by attractiveness.',
    ].join('\n'),
  },
  {
    key: '05-segment-brands-retailers',
    title: 'Segment deep-dive: consumer brands, CPG and retailers',
    questions: [
      'How do brands, CPG companies and retailers buy competitive and digital-shelf intelligence today, and is there room for a new product?',
      '- Brand/CPG side: what they buy (digital shelf, share of search, price and promo tracking, MAP, retail media measurement, quick-commerce availability), from whom, at what contract size, who owns the budget (e-commerce, revenue growth management, category, sales), and how saturated the large-enterprise tier is.',
      '- Retailer side: competitor price monitoring feeding pricing engines; store/zone-level needs; typical vendors; contract sizes; mid-market vs mega-retailer behaviour.',
      '- Mid-market and digitally native brands (DTC, challenger brands, regional chains): do they buy at all, what do they use (cheap tools, agencies, spreadsheets), and at what price point would they buy?',
      '- Where existing products fall short: non-Amazon retailers, emerging-market retailers, quick commerce, app-only channels, local competitors, cross-retailer product matching.',
      '- Evidence on consolidation of budgets into commerce-media suites (Publicis/Profitero, Omnicom/Flywheel, CommerceIQ, Pacvue) and whether a standalone intelligence product can still win budget.',
      '- Verdict: rank brand/CPG enterprise, brand mid-market, retailer enterprise, retailer mid-market by attractiveness for a new product, with reasons.',
    ].join('\n'),
  },
  {
    key: '06-disruption-and-timing',
    title: 'Disruption, substitutes and timing',
    questions: [
      'Is this the right moment to build, and what could make the product irrelevant?',
      '- AI-native entrants in competitive / pricing / digital-shelf intelligence founded or funded 2024-2026: who, how much raised, what they claim, any traction.',
      '- Scraping infrastructure moving up the stack (Bright Data datasets, Apify, Oxylabs, Zyte, Firecrawl, Browserbase and similar): can a buyer now assemble this with an LLM and an infra vendor? Find real examples of teams doing it, and what broke.',
      '- General-purpose AI agents and deep-research tools as a substitute for a CI product; and agent-readable delivery (APIs, MCP servers) as a new form factor.',
      '- Retailer and platform counter-moves: anti-bot escalation, paid first-party data programs and retail-media clean rooms (Walmart Luminate/Scintilla, Amazon, Instacart, Kroger 84.51), which may make scraped data less necessary or harder to get.',
      '- Legal and regulatory: recent scraping case law and platform ToS enforcement in the US, EU and India; competition-law risk of sharing competitor pricing; anything that changes the risk of a self-serve product versus a managed service.',
      '- Capital and M&A climate for the category in 2025-2026: who was acquired, at what multiples, who shut down.',
      '- Conclude: the two or three strongest reasons this is the moment, and the two or three strongest reasons to wait or not build.',
    ].join('\n'),
  },
  {
    key: '07-internal-evidence',
    title: 'Internal evidence from the sponsor\'s own systems',
    questions: [
      'This workstream uses the sponsor\'s own systems, not the web. It is READ-ONLY: do not create, update, send, post or delete anything in any system.',
      'Load tools through ToolSearch: HubSpot (search_crm_objects, query_crm_data, get_properties, discover_hubspot_schema), Granola (search_meetings, search_transcripts, get_meetings) and Slack (slack_search_public_and_private, slack_read_channel). If a system refuses or is not connected, say so in the report and carry on with the others; do not use web search in this workstream.',
      'Questions:',
      '- Closed-lost and stalled deals: what share cite a product-style competitor, price, an in-house build, or a missing self-serve dashboard/API? Use deal properties, lost reasons and notes. Give counts and the query you ran.',
      '- Won deals and current customers by segment (ride-hailing, food delivery, quick commerce, e-commerce, brand/CPG, retailer): count, typical contract size band, sales-cycle length. Which segments churn, and what reason is recorded?',
      '- In sales and customer calls over the last 12 months, how often do prospects ask for self-serve access, a login, an API, faster onboarding, or compare the sponsor with DataWeave, NielsenIQ, CommerceIQ, Stackline, Profitero or an in-house team? Search transcripts for those terms and read the surrounding passages before counting.',
      '- What do delivery and customer-success channels say about the cost of serving customers: custom builds, matching effort, data-quality escalations? This is the internal cost side of the full-service model.',
      '- Any prior internal discussion of building a self-serve product, and what was concluded.',
      'Confidentiality for the written report: report patterns and counts. Refer to accounts by segment and size band (for example "a top-3 ride-hailing platform in SEA") and to people by role, never by name. No per-account contract values. Competitor vendor names are fine.',
    ].join('\n'),
  },
]

function researchPrompt(w) {
  const file = OUT + '/workstreams/' + w.key + '.md'
  return [
    COMMON,
    '',
    '## Your workstream: ' + w.title,
    w.questions,
    '',
    '## Output',
    'Write your full report with the Write tool to: ' + file,
    'Format: markdown, 700-1,400 words plus tables. Start with a three-line "Bottom line". Then findings under plain headings, a table of key numbers (metric, value, basis, source, date), a "What I could not establish" section, and a numbered source list with URLs and dates. Plain direct language, no filler.',
    'Then return the structured summary. The findings in the summary must match the report.',
  ].join('\n')
}

phase('Research')
log('Starting ' + WORKSTREAMS.length + ' research workstreams; reports go to ' + OUT + '/workstreams')
const raw = await parallel(WORKSTREAMS.map(w => () =>
  agent(researchPrompt(w), { label: 'research:' + w.key, phase: 'Research', schema: FINDINGS_SCHEMA })
    .then(r => (r ? Object.assign({ key: w.key, title: w.title }, r) : null))
))
const research = raw.filter(Boolean)
const failed = WORKSTREAMS.filter(w => !research.some(r => r.key === w.key)).map(w => w.key)
if (failed.length) log('Workstreams that returned nothing: ' + failed.join(', '))
log(research.length + ' of ' + WORKSTREAMS.length + ' workstreams reported')
if (research.length < 3) {
  return { error: 'Too few workstreams completed to draw a conclusion', research, failed }
}

function digest(rs) {
  return rs.map(r => [
    '### ' + r.title + '  (file: ' + r.file + ')',
    'Headline: ' + r.headline,
    r.findings.map((f, i) => '  ' + (i + 1) + '. [' + f.confidence + ', ' + f.supports_building + '] ' + f.claim + ' -- ' + f.evidence + ' (' + f.sources.slice(0, 3).join(' ; ') + ')').join('\n'),
    'Gaps: ' + (r.gaps.length ? r.gaps.join(' | ') : 'none stated'),
  ].join('\n')).join('\n\n')
}

const REDTEAM_SCHEMA = {
  type: 'object',
  properties: {
    file: { type: 'string' },
    checks: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          claim: { type: 'string' },
          workstream: { type: 'string' },
          result: { type: 'string', enum: ['verified', 'weakened', 'refuted', 'unverifiable'] },
          why: { type: 'string' },
          sources: { type: 'array', items: { type: 'string' } },
        },
        required: ['claim', 'workstream', 'result', 'why', 'sources'],
      },
    },
    contradictions: { type: 'array', items: { type: 'string' }, description: 'places where two workstreams disagree' },
    case_against_building: { type: 'string' },
    case_for_building: { type: 'string' },
    missing_research: { type: 'array', items: { type: 'string' } },
  },
  required: ['file', 'checks', 'contradictions', 'case_against_building', 'case_for_building', 'missing_research'],
}

phase('Red team')
const redteam = await agent([
  'You are the red team for a market-validation study. Your job is to stop the sponsor from building a product on weak evidence. You are not the author of any of this research and owe it nothing.',
  '',
  '## Decision',
  'Is it worth building a product for this pain point, and if so which product, for which segment first?',
  '',
  '## Status quo as described by the sponsor',
  BRIEF,
  '',
  '## Hypothesis under test',
  HYPOTHESIS,
  '',
  '## Research summaries (full reports are at the file paths; read them)',
  digest(research),
  failed.length ? '\nWorkstreams that failed and are missing entirely: ' + failed.join(', ') : '',
  '',
  '## What to do',
  '1. Read every workstream file in full.',
  '2. Pick the 8-10 claims the build decision depends on most (market size, willingness to pay, whether the pain is about delivery model or data quality, whether the target segments buy products at all, timing). For each, open the cited source and run fresh searches for contradicting evidence. Mark it verified, weakened, refuted or unverifiable. Default to weakened when a claim rests on a single vendor-authored or report-mill source.',
  '3. List contradictions between workstreams.',
  '4. Write the strongest honest case AGAINST building, then the strongest honest case FOR. A common failure in studies like this is confusing "buyers complain about vendors" with "buyers will pay for a different product"; check for it. Another is a small services vendor assuming it can win a product market; check for that too.',
  '5. List research that is missing and would change the answer.',
  '',
  'Tools: ToolSearch "select:WebSearch" for web search; WebFetch or mcp__Anakin__scrape (via ToolSearch) to read pages. Today is ' + TODAY + '. Never put the sponsor\'s name or non-public details into a web query. Do not modify the workstream files.',
  '',
  'Write your report to ' + OUT + '/redteam.md (markdown, a table of the checks first, then the two cases, then missing research), then return the structured summary.',
].join('\n'), { label: 'red-team', phase: 'Red team', schema: REDTEAM_SCHEMA })
if (!redteam) log('Red team returned nothing; the memo will say the claims were not independently re-checked')

const VERDICT_SCHEMA = {
  type: 'object',
  properties: {
    memo_markdown: { type: 'string', description: 'the complete memo as markdown; the caller saves it to OUT/REPORT.md' },
    verdict: { type: 'string', enum: ['build', 'build-narrow-wedge', 'do-not-build', 'not-enough-evidence'] },
    confidence: { type: 'string', enum: ['high', 'medium', 'low'] },
    one_line: { type: 'string' },
    recommended_wedge: { type: 'string' },
    first_segment: { type: 'string' },
    top_reasons: { type: 'array', items: { type: 'string' } },
    biggest_risks: { type: 'array', items: { type: 'string' } },
    kill_criteria: { type: 'array', items: { type: 'string' } },
    next_steps: { type: 'array', items: { type: 'string' } },
    scorecard: {
      type: 'array',
      items: {
        type: 'object',
        properties: { criterion: { type: 'string' }, score_1_to_5: { type: 'number' }, basis: { type: 'string' } },
        required: ['criterion', 'score_1_to_5', 'basis'],
      },
    },
  },
  required: ['memo_markdown', 'verdict', 'confidence', 'one_line', 'recommended_wedge', 'first_segment', 'top_reasons', 'biggest_risks', 'kill_criteria', 'next_steps', 'scorecard'],
}

phase('Synthesis')
const verdict = await agent([
  'You are writing the decision memo for a market-validation study. The reader is a VP of Sales who will take it to the founders. They want a clear answer, the evidence behind it, and what to do next. They do not want a literature review.',
  '',
  '## Decision',
  'Is it worth building a product for this pain point, and if so which product, for which segment first?',
  '',
  '## Status quo as described by the sponsor',
  BRIEF,
  '',
  '## Hypothesis under test',
  HYPOTHESIS,
  '',
  '## Sponsor',
  'A roughly $3M-ARR, venture-backed, full-service competitive-intelligence vendor already selling to these segments.',
  '',
  '## Inputs (read every file in full before writing)',
  research.map(r => '- ' + r.title + ': ' + r.file).join('\n'),
  redteam ? '- Red team: ' + redteam.file : '- Red team: FAILED - say in the memo that claims were not independently re-checked',
  failed.length ? '- Missing workstreams (failed): ' + failed.join(', ') + ' - name them as gaps' : '',
  '',
  '## Research summaries',
  digest(research),
  '',
  redteam ? '## Red team summary\nChecks:\n' + redteam.checks.map(c => '- [' + c.result + '] ' + c.claim + ' -- ' + c.why).join('\n') + '\nContradictions: ' + redteam.contradictions.join(' | ') + '\nCase against: ' + redteam.case_against_building + '\nCase for: ' + redteam.case_for_building + '\nMissing: ' + redteam.missing_research.join(' | ') : '',
  '',
  '## How to decide',
  '- Use only claims the red team verified, or that have two independent sources. Carry weakened claims with their caveat. Drop refuted claims and say they were dropped.',
  '- Score 1-5 with a one-line basis each: pain severity; pain frequency; evidence of willingness to pay; reachable market size; competitive intensity (5 = open field); sponsor\'s right to win; timing; risk of cannibalizing the sponsor\'s services revenue (5 = low risk).',
  '- Verdict is one of: build, build-narrow-wedge, do-not-build, not-enough-evidence. Do not hedge between them. If the honest answer is that the stated hypothesis is wrong but a neighbouring product is right, say that plainly.',
  '- Compare at least three concrete product options (for example: self-serve product for one segment; API/agent-readable data product; productized tier of the existing service; do nothing) on buyer, price point, what must be built, and time to first revenue.',
  '- State what would have to be true for the recommendation to hold, the kill criteria, and the cheapest experiments in the next 30 days that would confirm or kill it (who to call, what to offer, what result counts).',
  '',
  '## Output',
  'Do not write any file: the harness refuses report writes from this step. Put the complete memo, as markdown, in the memo_markdown field; the caller saves it to ' + OUT + '/REPORT.md. Structure:',
  '1. Verdict (one paragraph, then a three-row table: verdict, confidence, first segment and wedge)',
  '2. What was tested, including the line that the product hypothesis was assumed, not supplied by the sponsor',
  '3. Scorecard table',
  '4. The market: size, split by delivery model, growth (state the range and why estimates disagree)',
  '5. Vendor landscape by delivery model (table) and where vendors are moving',
  '6. The pain: what buyers complain about, and whether it is the delivery model or the data',
  '7. Segment ranking (table)',
  '8. Product options compared (table) and the recommendation',
  '9. Why now, and why not',
  '10. What the red team changed',
  '11. What would have to be true; kill criteria',
  '12. 30-day validation plan',
  '13. Evidence quality and gaps',
  '14. Sources (numbered, URL and date)',
  'Style: plain direct sentences, tables where the content is tabular, every number with its basis (third-party, vendor-claimed, estimate, internal). Mark assumptions [ASSUMED]. Refer to accounts from the internal workstream by segment and size band, never by name. Aim for 1,800-2,800 words excluding the source list.',
  'Return the structured summary with the memo in memo_markdown; the other fields must match the memo.',
].join('\n'), { label: 'decision-memo', phase: 'Synthesis', schema: VERDICT_SCHEMA })

// The caller (main session) writes verdict.memo_markdown to OUT + '/REPORT.md'.
return {
  outDir: OUT,
  reportPath: OUT + '/REPORT.md',
  failed,
  workstreams: research.map(r => ({ key: r.key, title: r.title, file: r.file, headline: r.headline, findings: r.findings.length, gaps: r.gaps })),
  redteam: redteam ? {
    file: redteam.file,
    tally: redteam.checks.reduce((m, c) => { m[c.result] = (m[c.result] || 0) + 1; return m }, {}),
    refuted: redteam.checks.filter(c => c.result === 'refuted').map(c => c.claim),
    missing: redteam.missing_research,
  } : null,
  verdict,
}
