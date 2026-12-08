export const meta = {
  name: 'pain-point-research',
  description: 'Research current buyer complaints and pain points from public internet sources: 6 source sweeps, clustering, red team, then a role-by-pain report',
  whenToUse: 'Find and rank what buyers, influencers and budget holders complain about in a market, from public data only. Pass {today, topic} as args to reuse.',
  phases: [
    { title: 'Collect', detail: '6 agents, one per source type, each logging pain rows against one template' },
    { title: 'Cluster', detail: 'merge duplicate complaints into themes with counts by role, segment and vendor' },
    { title: 'Red team', detail: 're-check the top themes, their sources and whether vendor marketing inflates them' },
    { title: 'Synthesis', detail: 'role x pain matrix, top pains per role, quotes, implications' },
  ],
}

const A = args || {}
const TODAY = A.today || 'unknown'
const TOPIC = A.topic || [
  'Competitive, pricing and digital-shelf intelligence bought by digital-native companies: ride-hailing, e-commerce and marketplaces, food delivery, quick commerce, consumer brands, CPG companies and retailers.',
  'Delivery models: full service / managed data (DataWeave, Intelligence Node, Bright Data datasets, managed scraping firms), hybrid (NielsenIQ incl. Data Impact, Circana, Numerator),',
  'packaged software (Profitero+, Stackline, CommerceIQ, Pacvue, Flywheel/Edge, Salsify digital shelf, Wiser, Competera, Omnia Retail, Quicklizard, Prisync, Price2Spy, GobbleCube, 42Signals),',
  'and in-house builds (own scraping and matching teams, often on Bright Data, Apify, Oxylabs or Zyte).',
].join('\n')

const ROLES = 'user/analyst (pricing analyst, category or e-commerce analyst, data scientist); influencer (category manager, e-commerce manager, pricing manager, KAM, digital-shelf lead, revenue growth management); budget holder (head or VP of e-commerce, pricing, RGM, strategy, data; CXO); procurement or vendor management; unknown'
const SEGMENTS = 'ride-hailing; food delivery; quick commerce; e-commerce/marketplace; brand/CPG; retailer; cross-segment/unknown'
const CATEGORIES = 'accuracy/matching; freshness/latency; coverage (sites, apps, geographies, pincode/store level); price/cost; value/actionability (cannot act on the data, no ROI); rigidity/customisation; integration/export/API; trust/auditability/transparency; vendor dependence/service quality; onboarding/time to value; usability/UI; scale/performance; legal/access/blocking; other'

const ROW_SCHEMA = {
  type: 'object',
  properties: {
    role: { type: 'string', description: 'one of: user/analyst, influencer, budget holder, procurement, unknown' },
    role_evidence: { type: 'string', description: 'job title or how the role was inferred; say "inferred" if not stated' },
    segment: { type: 'string' },
    vendor_or_setup: { type: 'string', description: 'vendor named, "in-house", or "unspecified"' },
    delivery_model: { type: 'string', enum: ['full service', 'hybrid', 'packaged software', 'in-house', 'unspecified'] },
    category: { type: 'string', description: 'one category from the fixed list' },
    pain: { type: 'string', description: 'the complaint in one plain sentence' },
    severity: { type: 'integer', description: '1 = annoyance, 2 = costs time or money, 3 = caused a switch, churn, escalation or in-house build' },
    workaround: { type: 'string', description: 'what they do about it today, or "none stated"' },
    quote: { type: 'string', description: 'exact words copied from the page, max 30 words, or empty if you only paraphrase. Never invent.' },
    source_url: { type: 'string' },
    source_type: { type: 'string', enum: ['review site', 'community/forum', 'social/blog/podcast/talk', 'job posting', 'engineering blog', 'survey/analyst report', 'tender/RFP', 'news', 'vendor marketing'] },
    source_date: { type: 'string', description: 'YYYY-MM or YYYY; "undated" if none' },
    independence: { type: 'string', enum: ['buyer first-hand', 'third-party', 'vendor-sourced'], description: 'vendor-sourced = a vendor describing a competitor or the market' },
  },
  required: ['role', 'role_evidence', 'segment', 'vendor_or_setup', 'delivery_model', 'category', 'pain', 'severity', 'workaround', 'quote', 'source_url', 'source_type', 'source_date', 'independence'],
}

const SOURCE_SCHEMA = {
  type: 'object',
  properties: {
    report_markdown: { type: 'string', description: 'full report, 600-1,200 words plus tables' },
    rows: { type: 'array', items: ROW_SCHEMA, description: '20-60 rows, one per distinct complaint per source' },
    sources_tried: { type: 'array', items: { type: 'string' }, description: 'sites or queries tried, including ones that failed or were blocked, and why' },
    gaps: { type: 'array', items: { type: 'string' } },
  },
  required: ['report_markdown', 'rows', 'sources_tried', 'gaps'],
}

const COMMON = [
  'You are one researcher in a multi-agent study of CURRENT buyer complaints and pain points. A separate agent clusters every researcher\'s rows, another red-teams them, and a last one writes the report. Your rows are the raw evidence, so precision matters more than volume.',
  '',
  '## Market in scope',
  TOPIC,
  '',
  '## The template (every complaint you find becomes one row)',
  'Roles: ' + ROLES,
  'Segments: ' + SEGMENTS,
  'Categories: ' + CATEGORIES,
  'Severity: 1 = annoyance; 2 = costs time or money; 3 = caused a switch, churn, escalation or an in-house build.',
  '',
  '## Rules',
  '- PUBLIC INTERNET DATA ONLY. Do not use HubSpot, Granola, Slack, Gmail, Google Drive, Notion, Apollo or any other private or company system, even if the tools are available.',
  '- Today is ' + TODAY + '. Collect complaints from roughly 2024 onwards and give each a date. Older items only if clearly still relevant; mark them.',
  '- Tools: load WebSearch with ToolSearch "select:WebSearch". If WebSearch is refused or its budget is spent, use mcp__Anakin__search (load through ToolSearch) for discovery. Read pages with WebFetch if you have it, else mcp__Anakin__scrape.',
  '- Respect access controls. If a site refuses automated access (403, login wall, bot check, robots or terms that forbid it), do not try to get around it with other tools, browsers or proxies: record it in sources_tried and use what is openly available instead, such as publicly indexed review text, search-result pages that quote reviews (treat these as weaker evidence and say so), vendor-published review excerpts (vendor-sourced), comparison articles, archived public pages, and other sites.',
  '- Use at most about 15 WebSearch calls; the search budget is shared with five other agents. Spend the rest of your effort reading openly available pages in full.',
  '- One row per distinct complaint per source. Prefer a page you actually opened; if the only access is a search snippet, mark source_type and independence honestly and say "snippet" in role_evidence. A quote must be copied exactly from text you saw, max 30 words; otherwise leave quote empty and paraphrase in pain.',
  '- Vendor content about competitors or about "the market" is vendor-sourced: log it, mark it, never treat it as a buyer voice.',
  '- Role: use the stated job title where there is one. Otherwise infer it (reviewer title, author headline, job-posting department) and say "inferred"; if you cannot tell, use unknown. Budget-holder complaints (price, ROI, renewal, value, build vs buy) are the scarcest evidence; look for them deliberately.',
  '- Look for praise and non-complaints too: if buyers of a model say something works, note it in the report. Absence of a complaint after a real search is a finding.',
  '- Never put any private company name, person or internal detail into a search query.',
  '- Do not write any files. Return everything in the structured output.',
].join('\n')

const SOURCES = [
  {
    key: 's1-reviews-digital-shelf',
    title: 'Review sites: digital-shelf and commerce software',
    brief: [
      'Collect complaints from public software reviews of packaged digital-shelf and commerce-intelligence software: Profitero+, Stackline, CommerceIQ, Pacvue, Flywheel/Edge by Ascential, Salsify (digital shelf and PXM), Syndigo, Skai, Perpetua, Teikametrics, Jungle Scout Cobalt, GobbleCube.',
      'Review sources: G2, Gartner Peer Insights (incl. the Digital Shelf Analytics market), TrustRadius, Capterra/GetApp, Software Advice, PeerSpot, SourceForge, Slashdot reviews. Use whichever pages are openly accessible; note the ones that are not.',
      'Prefer the most recent and most critical reviews. Capture reviewer title and company size, which give you the role and segment.',
      'Report per vendor: number of reviews read, the top 3 complaints, and anything reviewers consistently praise.',
    ].join('\n'),
  },
  {
    key: 's2-reviews-price-intelligence',
    title: 'Review sites: price intelligence, managed data and hybrid vendors',
    brief: [
      'Collect complaints from public reviews of price-intelligence, managed-data and hybrid vendors: DataWeave, Intelligence Node, Wiser, NielsenIQ (incl. Data Impact and Byzzer), Circana (Unify+, Liquid Data), Numerator, Competera, Omnia Retail, Quicklizard, Prisync, Price2Spy, Minderest, Pricen (formerly Sniffie), 42Signals, Bright Data and its datasets, Import.io, Zyte data services, PromptCloud, Grepsr.',
      'Review sources: G2, Gartner Peer Insights, TrustRadius, Capterra/GetApp, Trustpilot (for data and scraping services), PeerSpot, Clutch (managed data services), SourceForge. Use whichever pages are openly accessible; note the ones that are not.',
      'Prefer newest and most critical reviews. Capture reviewer title and company size.',
      'Report per vendor: number of reviews read, the top 3 complaints, and what reviewers praise. Say explicitly whether full-service buyers complain about turnaround, onboarding or dependence on vendor staff.',
    ].join('\n'),
  },
  {
    key: 's3-communities-practitioners',
    title: 'Communities and practitioner voices',
    brief: [
      'Collect first-hand complaints from practitioners in openly accessible public discussion:',
      '- Community threads (Reddit, Hacker News, Quora, Stack Exchange, Amazon Seller Forums, Shopify Community) on competitor price monitoring, digital shelf, share of search, price tracking tools, scraping competitor prices, quick commerce data. Use search engines to find threads; read the ones that open.',
      '- Public posts and articles by e-commerce, pricing, RGM, category and digital-shelf leaders, found through web search.',
      '- Practitioner blogs and newsletters (Substack, Medium), podcast show notes and transcripts, conference talk write-ups (Shoptalk, CommerceNext, Digital Shelf Institute, P2PI, eTail, Professional Pricing Society).',
      'Focus on what people say goes wrong with the data, the tools, the vendors, or their in-house setup, and what they did about it.',
    ].join('\n'),
  },
  {
    key: 's4-hiring-and-inhouse',
    title: 'Hiring signals and in-house builds',
    brief: [
      'Infer pains from what companies hire for and build themselves.',
      '- Public job postings (company career sites, Greenhouse, Lever, SmartRecruiters, Wellfound, job aggregators) for roles such as competitive intelligence analyst/scientist, pricing analyst, revenue growth manager, digital shelf manager, quick commerce manager, web scraping / data acquisition engineer, at ride-hailing, food delivery, quick commerce, e-commerce, CPG and retail companies. The responsibilities and "problems you will solve" sections reveal the pain; log one row per distinct pain, role = the hiring function.',
      '- Engineering blogs and conference talks where companies describe building competitor price, product matching or scraping systems (for example Uber, DoorDash, Instacart, Swiggy, Zomato/Blinkit, Meesho, Flipkart, Walmart, Zalando, Ocado, Mercado Libre, Rappi, Grab) and why they built rather than bought.',
      '- Posts from teams that moved off a vendor or back to one.',
      'Severity 3 applies to anything that shows an in-house build replacing a vendor. Report what an in-house team costs where the source gives salaries or headcount.',
    ].join('\n'),
  },
  {
    key: 's5-platforms-quick-commerce',
    title: 'Platforms and quick commerce',
    brief: [
      'Collect pains specific to platform companies (ride-hailing, food delivery, quick commerce, marketplaces) and to brands selling on quick commerce, with India as the priority and SEA, MENA, LATAM and Europe next.',
      '- Platforms: what they say about tracking rival fares, surge, ETAs, delivery fees, commissions, menu prices, dark-store assortment and availability, promotions; difficulties with app-only data, geo-fencing and data access.',
      '- Brands on quick commerce (Blinkit, Zepto, Swiggy Instamart, BigBasket, Flipkart Minutes, Amazon Now; Talabat, Noon, Getir, Gopuff): complaints about pincode-level visibility, availability and out-of-stock tracking, share of search, ad and promotion tracking, data from platform tools such as Zepto Atom or brand dashboards, and cheap data vendors.',
      'Sources: trade press (Inc42, Economic Times Retail, Moneycontrol, Entrackr, YourStory, Afaqs, Exchange4media, Retail Dive), public founder and brand-lead posts, podcasts, industry reports (Redseer, Kearney, Bain on quick commerce), and community threads.',
    ].join('\n'),
  },
  {
    key: 's6-surveys-analysts-tenders',
    title: 'Surveys, analyst reports and tenders',
    brief: [
      'Collect quantified or formal evidence of pain:',
      '- Buyer surveys and benchmarks 2024-2026: Digital Commerce Gurus/DCG, Digital Shelf Institute, CommerceIQ/Qualtrics, Salsify research, Profitero/Publicis studies, public summaries of Gartner and Forrester reports, McKinsey, BCG, Bain, L.E.K., Kearney on RGM and pricing analytics, Professional Pricing Society surveys, Apify / Zyte / Bright Data state-of-web-data reports. Each survey statistic is one row; note sample, sponsor and date, and mark vendor-sponsored surveys.',
      '- Public tenders and RFPs for price monitoring, competitor price data, digital shelf or market data services (EU TED, UK Contracts Finder, US SAM.gov, India GeM and state portals, published RFP documents). Requirements and evaluation criteria reveal what buyers have been burned by; log the pains they guard against (role = procurement).',
      '- Analyst or consultant commentary on why digital-shelf and pricing analytics fail to deliver value.',
    ].join('\n'),
  },
]

function sourcePrompt(s) {
  return COMMON + '\n\n## Your source sweep: ' + s.title + '\n' + s.brief + '\n\n## Output\nReturn report_markdown (a "Bottom line" of 3 lines, findings by vendor or source, a table of the top complaints with counts, what buyers praise, sources that refused access, and a numbered source list with URLs and dates), the rows, sources_tried and gaps.'
}

phase('Collect')
log('Starting ' + SOURCES.length + ' source sweeps (public data only)')
const collected = (await parallel(SOURCES.map(s => () =>
  agent(sourcePrompt(s), { label: 'collect:' + s.key, phase: 'Collect', schema: SOURCE_SCHEMA })
    .then(r => (r ? Object.assign({ key: s.key, title: s.title }, r) : null))
))).filter(Boolean)
const failed = SOURCES.filter(s => !collected.some(c => c.key === s.key)).map(s => s.key)
if (failed.length) log('Sweeps that returned nothing: ' + failed.join(', '))

const rows = []
collected.forEach(c => c.rows.forEach((r, ri) => rows.push(Object.assign({ id: 'S' + (SOURCES.findIndex(s => s.key === c.key) + 1) + '-' + String(ri + 1).padStart(2, '0'), sweep: c.key }, r))))
log(rows.length + ' pain rows from ' + collected.length + ' sweeps')
if (rows.length < 20) return { error: 'Too few rows to cluster', collected, failed }

function compact(r) {
  return [r.id, r.role, r.segment, r.vendor_or_setup, r.delivery_model, r.category, 'sev' + r.severity, r.independence, r.source_type, r.source_date, r.pain, r.workaround ? 'WA: ' + r.workaround : '', r.quote ? 'Q: "' + r.quote + '"' : '', r.source_url].join(' | ')
}

const THEME_SCHEMA = {
  type: 'object',
  properties: {
    themes: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          theme: { type: 'string', description: 'short name of the pain' },
          category: { type: 'string' },
          description: { type: 'string', description: 'what exactly goes wrong, two sentences' },
          row_ids: { type: 'array', items: { type: 'string' } },
          by_role: { type: 'object', properties: { user_analyst: { type: 'integer' }, influencer: { type: 'integer' }, budget_holder: { type: 'integer' }, procurement: { type: 'integer' }, unknown: { type: 'integer' } }, required: ['user_analyst', 'influencer', 'budget_holder', 'procurement', 'unknown'] },
          segments: { type: 'string', description: 'segments with counts, e.g. "brand/CPG 9, quick commerce 4"' },
          delivery_models: { type: 'string', description: 'delivery models with counts' },
          vendors: { type: 'string', description: 'vendors most named' },
          buyer_first_hand: { type: 'integer', description: 'rows that are buyer first-hand' },
          vendor_sourced: { type: 'integer' },
          max_severity_share: { type: 'string', description: 'share of rows at severity 3' },
          workarounds: { type: 'string' },
          best_evidence: { type: 'array', items: { type: 'string' }, description: 'ids of the 3 strongest rows' },
        },
        required: ['theme', 'category', 'description', 'row_ids', 'by_role', 'segments', 'delivery_models', 'vendors', 'buyer_first_hand', 'vendor_sourced', 'max_severity_share', 'workarounds', 'best_evidence'],
      },
    },
    not_pains: { type: 'array', items: { type: 'string' }, description: 'things a reader might expect that buyers do not complain about, with how hard it was looked for' },
    unassigned_row_ids: { type: 'array', items: { type: 'string' } },
  },
  required: ['themes', 'not_pains', 'unassigned_row_ids'],
}

phase('Cluster')
const clustered = await agent([
  'You are clustering raw complaint rows from six public-source sweeps into pain themes. Work only from the rows below; you need no tools. Do not write files.',
  '',
  '## Market',
  TOPIC,
  '',
  '## Rules',
  '- Merge rows that describe the same underlying pain, even if worded differently or from different vendors. Split a theme if it mixes two different fixes (for example "wrong product matches" vs "prices collected late").',
  '- Aim for 10-18 themes. Every row goes to exactly one theme or to unassigned_row_ids.',
  '- Count roles, segments and delivery models from the rows; do not estimate. Keep vendor-sourced rows in the theme but count them separately: a theme carried mostly by vendor marketing is weak.',
  '- Order themes by buyer first-hand rows, then by severity.',
  '- In not_pains, list pains a reader might expect (lack of self-serve, slow onboarding, dependence on vendor staff, etc.) that the rows show little or no buyer evidence for, with the row count.',
  '',
  '## Sweep notes (what each sweep could and could not reach)',
  collected.map(c => '- ' + c.title + ': ' + c.rows.length + ' rows. Tried/refused: ' + c.sources_tried.slice(0, 8).join('; ')).join('\n'),
  '',
  '## Rows (id | role | segment | vendor | model | category | severity | independence | source type | date | pain | workaround | quote | url)',
  rows.map(compact).join('\n'),
].join('\n'), { label: 'cluster', phase: 'Cluster', schema: THEME_SCHEMA })
if (!clustered) return { error: 'Clustering failed', rows, collected: collected.map(c => ({ key: c.key, report_markdown: c.report_markdown })) }
log(clustered.themes.length + ' themes')

const byId = {}
rows.forEach(r => { byId[r.id] = r })
const top = clustered.themes.slice(0, 10)

const REDTEAM_SCHEMA = {
  type: 'object',
  properties: {
    report_markdown: { type: 'string' },
    checks: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          theme: { type: 'string' },
          verdict: { type: 'string', enum: ['holds', 'overstated', 'understated', 'mostly vendor-sourced', 'unverifiable'] },
          rows_checked: { type: 'array', items: { type: 'string' } },
          rows_failed: { type: 'array', items: { type: 'string' }, description: 'rows whose page did not support the row (quote missing, wrong vendor, wrong date, snippet only)' },
          why: { type: 'string' },
          new_evidence: { type: 'array', items: { type: 'string' }, description: 'new URLs found for or against, with one line each' },
        },
        required: ['theme', 'verdict', 'rows_checked', 'rows_failed', 'why', 'new_evidence'],
      },
    },
    missing_pains: { type: 'array', items: { type: 'string' }, description: 'pains found while checking that no theme covers' },
  },
  required: ['report_markdown', 'checks', 'missing_pains'],
}

phase('Red team')
const redteam = await agent([
  'You are the red team for a study of buyer pain points. Your job is to stop weak or inflated themes from reaching the report. You owe the collectors nothing.',
  '',
  '## Rules for tools and sources',
  COMMON.split('## Rules\n')[1],
  '',
  '## What to do',
  '1. For each of the ' + top.length + ' themes below, open the pages behind its best-evidence rows plus two more rows of your choosing (prefer buyer first-hand ones). Check that the page exists, says what the row says, is from the stated date and vendor, and that any quote is exact. List rows that fail. A page that refuses access counts as unverifiable, not failed; do not try to get around it.',
  '2. Judge whether the theme is real and correctly sized: overstated (carried by a few loud sources, old items or vendor marketing), understated, or holds. Run 1-2 fresh searches per theme for counter-evidence or stronger evidence.',
  '3. Note any significant pain you meet that no theme covers.',
  '4. Return report_markdown (a table of verdicts first, then notes per theme, then missing pains) and the structured checks. Do not write files.',
  '',
  '## Themes and their rows',
  top.map((t, i) => [
    '### ' + (i + 1) + '. ' + t.theme + ' (' + t.category + ')',
    t.description,
    'Roles: ' + JSON.stringify(t.by_role) + '; first-hand ' + t.buyer_first_hand + ', vendor-sourced ' + t.vendor_sourced + '; best evidence: ' + t.best_evidence.join(', '),
    t.row_ids.map(id => byId[id] ? '  ' + compact(byId[id]) : '  ' + id + ' (missing)').join('\n'),
  ].join('\n')).join('\n\n'),
].join('\n'), { label: 'red-team', phase: 'Red team', schema: REDTEAM_SCHEMA })
if (!redteam) log('Red team returned nothing; the report will say themes were not re-checked')

const FINAL_SCHEMA = {
  type: 'object',
  properties: {
    report_markdown: { type: 'string', description: 'the complete report' },
    top_pains_by_role: {
      type: 'object',
      properties: {
        user_analyst: { type: 'array', items: { type: 'string' } },
        influencer: { type: 'array', items: { type: 'string' } },
        budget_holder: { type: 'array', items: { type: 'string' } },
        procurement: { type: 'array', items: { type: 'string' } },
      },
      required: ['user_analyst', 'influencer', 'budget_holder', 'procurement'],
    },
    headline: { type: 'string' },
  },
  required: ['report_markdown', 'top_pains_by_role', 'headline'],
}

phase('Synthesis')
const final = await agent([
  'You are writing the final report of a study of CURRENT buyer complaints and pain points, from public internet data only. Readers: a VP of Sales and founders deciding what to build and how to pitch. They want to know what hurts, for whom, how badly, and how sure we are. Everything you need is below; you need no tools. Do not write files; return the report in report_markdown.',
  '',
  '## Market',
  TOPIC,
  '',
  '## Themes (from clustering)',
  clustered.themes.map((t, i) => (i + 1) + '. ' + t.theme + ' [' + t.category + '] - ' + t.description + ' | roles ' + JSON.stringify(t.by_role) + ' | segments: ' + t.segments + ' | models: ' + t.delivery_models + ' | vendors: ' + t.vendors + ' | first-hand ' + t.buyer_first_hand + ', vendor-sourced ' + t.vendor_sourced + ' | sev3 share ' + t.max_severity_share + ' | workarounds: ' + t.workarounds + ' | best rows: ' + t.best_evidence.join(', ')).join('\n'),
  '',
  '## Not pains (little or no buyer evidence)',
  clustered.not_pains.join('\n'),
  '',
  redteam ? '## Red team verdicts\n' + redteam.checks.map(c => '- ' + c.theme + ': ' + c.verdict + ' - ' + c.why + (c.rows_failed.length ? ' Failed rows: ' + c.rows_failed.join(', ') : '') + (c.new_evidence.length ? ' New: ' + c.new_evidence.join(' ; ') : '')).join('\n') + '\nMissing pains: ' + redteam.missing_pains.join(' | ') : '## Red team: FAILED, themes were not re-checked; say so.',
  '',
  '## Evidence rows (cite by URL; never cite a row the red team failed)',
  rows.map(compact).join('\n'),
  '',
  '## Sweep coverage',
  collected.map(c => '- ' + c.title + ': ' + c.rows.length + ' rows; gaps: ' + c.gaps.slice(0, 4).join('; ')).join('\n'),
  failed.length ? '- Failed sweeps: ' + failed.join(', ') : '',
  '',
  '## Report structure',
  '1. Bottom line: the 3-5 most important pains in one paragraph each, with who feels them.',
  '2. Role x pain matrix: rows = themes, columns = user/analyst, influencer, budget holder, procurement, total, first-hand share, red-team verdict. Counts from the clustering.',
  '3. Top pains per role (users/analysts, influencers, budget holders, procurement): for each role the top 3-5 pains, what triggers them, what they cost, the workaround, and 1-2 short exact quotes with links. If a role has thin evidence, say so plainly.',
  '4. Pains by segment (platforms vs brands/CPG vs retailers vs quick commerce) and by delivery model (full service, hybrid, packaged software, in-house).',
  '5. Workarounds and what buyers already spend on them (second vendors, manual checks, in-house teams).',
  '6. What buyers do NOT complain about, and how hard we looked.',
  '7. What the red team changed.',
  '8. Implications: which pains a vendor could win on, and the 5-10 questions to take into buyer interviews to confirm severity and willingness to pay.',
  '9. Evidence quality and gaps (sites that refused access, vendor-sourced share, date range).',
  '10. Sources: numbered, URL and date, only pages actually cited.',
  'Style: plain direct sentences, tables where content is tabular, every count traceable to rows, no adjectives where a number fits. 2,000-3,000 words excluding sources.',
].join('\n'), { label: 'report', phase: 'Synthesis', schema: FINAL_SCHEMA })

return {
  failed,
  counts: { rows: rows.length, themes: clustered.themes.length },
  sweeps: collected.map(c => ({ key: c.key, title: c.title, report_markdown: c.report_markdown, sources_tried: c.sources_tried, gaps: c.gaps, rows: c.rows.length })),
  rows,
  themes: clustered,
  redteam,
  final,
}
