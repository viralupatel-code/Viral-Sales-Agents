export const meta = {
  name: 'competition-decision-tree',
  description: 'Decide who competes with a product page: scout each competitor lane, verify the direct ones, classify with a fixed rubric, build a deal-side decision tree',
  whenToUse: 'When the question is "who is the competition for this product or use-case page?" Pass args {url, today}; optionally frame, panel, internal, maxAgents, dryRun.',
  phases: [
    { title: 'Frame', detail: 'read the page and derive the brief, rubric and lanes (skipped when args.frame is supplied)' },
    { title: 'Scout', detail: 'one agent per competitor lane, an AI-engine panel, and internal deal evidence' },
    { title: 'Verify', detail: 'a skeptic re-reads vendor pages for each direct-competitor lane' },
    { title: 'Decide', detail: 'classify in code, then build and check the decision tree' },
  ],
}

// =====================================================================================
// Competition decision tree orchestrator
//
// Agents gather evidence. Code makes the call. The split is deliberate:
//   - scouts and skeptics fill in facts about each vendor, from the vendor's own pages;
//   - classify() below turns those facts into a class with a fixed rubric, so the same
//     evidence always gives the same answer and anyone can see why;
//   - one decision agent designs the deal-side tree, and checkTree() rejects any vendor
//     name that is not backed by a scouted record.
//
// args:
//   url        product or use-case page to map competition for (required unless frame given)
//   today      'YYYY-MM-DD' (required: workflow scripts cannot read the clock)
//   frame      optional. Same shape as FRAME_SCHEMA. Supply it to skip the Frame agent.
//   panel      optional. {enabled, engines, questions}. Asks AI engines who they recommend.
//   internal   optional. {enabled, pointers, sources}. Reads the user's own call notes, chat and CRM;
//              sources names the connectors to use, pointers says where to start.
//              Its output is returned under `internal` and must never be published.
//   maxAgents  optional, default 9. Verify lanes are dropped first when the plan is larger.
//   verifyMax  optional, default 10. The skeptic re-reads this many same-form vendors per lane, strongest first.
//   review     optional. A third read by whoever leads the run, for claims a skeptic could not settle:
//              [{ name, same_method?, sells_same_job?, url, quote, note? }], each answer 'confirmed' or 'refuted'.
//              An entry counts only with the vendor's own URL and the exact words found there. It is applied
//              in code after the skeptics, shown as "confirmed on review", and costs no research agent on a
//              resume: only the decision step runs again.
//   dryRun     optional. Return the plan without starting any agent.
//
// Every step runs on the session's model unless told otherwise. To run a step on a lighter
// model (the research lanes are mostly reading and form-filling), set a model family name:
//   frame.lanes[i].model, verifyModel, panel.model, internal.model, decideModel.
//
// If a run stops part-way (a usage limit, a crash), resume it with the same args and
// resumeFromRunId: finished agents are read from the run's journal and not paid for twice.
// That only works if the prompts come out the same, so every result (and dry run) lists a
// fingerprint per research prompt in plan.fingerprints. Pass them back as args.expect and the
// run stops before any agent starts if a prompt would differ.
// =====================================================================================

const A = args || {}
if (!A.today) throw new Error('args.today (YYYY-MM-DD) is required: workflow scripts cannot read the clock')
if (!A.url && !A.frame) throw new Error('pass args.url (a product or use-case page) or args.frame')

// ---------- schemas ----------
const S = { type: 'string' }
const SA = { type: 'array', items: S }
const YN = { type: 'string', enum: ['yes', 'no', 'unclear'] }
const TRI = { type: 'string', enum: ['confirmed', 'refuted', 'unverifiable'] }
const FEATURES = { type: 'array', items: { type: 'object', properties: { key: S, value: YN }, required: ['key', 'value'] } }

const FRAME_SCHEMA = {
  type: 'object',
  properties: {
    own_name: S,
    brief: S,
    job: S,
    rubric: {
      type: 'object',
      properties: { same_form: S, method_same: S, method_approx: S, downstream: S, official: S, diy: S },
      required: ['same_form', 'method_same', 'method_approx', 'downstream', 'official', 'diy'],
    },
    coverage_units: {
      type: 'array',
      items: { type: 'object', properties: { key: S, match: S, weight: { type: 'number' } }, required: ['key', 'match'] },
    },
    feature_checks: { type: 'array', items: { type: 'object', properties: { key: S, question: S }, required: ['key', 'question'] } },
    own_price: { type: 'object', properties: { unit: S, usd_per_unit: { type: 'number' } }, required: ['unit', 'usd_per_unit'] },
    named_on_page: SA,
    lanes: {
      type: 'array',
      items: {
        type: 'object',
        properties: { key: S, title: S, scope: S, seeds: SA, verify: { type: 'boolean' }, max: { type: 'number' } },
        required: ['key', 'title', 'scope', 'verify'],
      },
    },
    panel_questions: SA,
  },
  required: ['own_name', 'brief', 'job', 'rubric', 'coverage_units', 'feature_checks', 'own_price', 'named_on_page', 'lanes', 'panel_questions'],
}

const CANDIDATE = {
  type: 'object',
  properties: {
    name: S,
    offering: S,
    url: S,
    what_they_sell: S,
    form_factor: { type: 'string', enum: ['same_form', 'downstream_product', 'official_source', 'diy_input', 'adjacent_tool'] },
    sells_same_job: YN,
    method: { type: 'string', enum: ['same_as_product', 'approximation', 'unclear', 'not_applicable'] },
    coverage: SA,
    features: FEATURES,
    primary_buyer: S,
    pricing: S,
    price_per_unit_usd: S,
    named_customers: SA,
    evidence: { type: 'array', items: { type: 'object', properties: { claim: S, url: S }, required: ['claim', 'url'] } },
    confidence: { type: 'string', enum: ['high', 'medium', 'low'] },
    notes: S,
  },
  required: ['name', 'url', 'what_they_sell', 'form_factor', 'sells_same_job', 'method', 'coverage', 'pricing', 'evidence', 'confidence'],
}

const LANE_SCHEMA = {
  type: 'object',
  properties: { candidates: { type: 'array', items: CANDIDATE }, market_notes: SA, not_found: SA },
  required: ['candidates', 'market_notes'],
}

const VERIFY_SCHEMA = {
  type: 'object',
  properties: {
    verdicts: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          name: S,
          sells_same_job: TRI,
          same_method: TRI,
          coverage_confirmed: SA,
          pricing_as_written: S,
          price_per_unit_usd: S,
          features: FEATURES,
          status_note: S,
          evidence_urls: SA,
          note: S,
        },
        required: ['name', 'sells_same_job', 'same_method', 'coverage_confirmed', 'evidence_urls'],
      },
    },
    missed: { type: 'array', items: CANDIDATE },
  },
  required: ['verdicts'],
}

const PANEL_SCHEMA = {
  type: 'object',
  properties: {
    answers: {
      type: 'array',
      items: {
        type: 'object',
        properties: { question: S, engine: S, status: { type: 'string', enum: ['ok', 'failed'] }, vendors_in_order: SA, own_named: { type: 'boolean' } },
        required: ['question', 'engine', 'status', 'vendors_in_order', 'own_named'],
      },
    },
    observations: SA,
    credits_used: { type: 'number' },
  },
  required: ['answers', 'observations'],
}

const INTERNAL_SCHEMA = {
  type: 'object',
  properties: {
    competitors_named: {
      type: 'array',
      items: {
        type: 'object',
        properties: { name: S, raised_by: { type: 'string', enum: ['prospect', 'customer', 'internal', 'mixed'] }, mentions: { type: 'number' }, gist: S, sources: SA },
        required: ['name', 'raised_by', 'gist'],
      },
    },
    buyer_types_seen: { type: 'array', items: { type: 'object', properties: { type: S, examples: SA, what_they_wanted: S }, required: ['type', 'what_they_wanted'] } },
    how_the_team_positions_it: SA,
    plans_that_change_the_map: SA,
    objections_and_losses: SA,
    key_accounts: { type: 'array', items: { type: 'object', properties: { name: S, type: S, status: S }, required: ['name', 'type', 'status'] } },
    open_questions: SA,
    sources_read: SA,
  },
  required: ['competitors_named', 'buyer_types_seen', 'how_the_team_positions_it', 'plans_that_change_the_map', 'sources_read'],
}

const ROUTES = ['fight', 'flank', 'sell_to', 'redirect', 'walk']
const TREE_SCHEMA = {
  type: 'object',
  properties: {
    one_line_answer: S,
    root: S,
    questions: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          id: S,
          ask: S,
          why: S,
          options: { type: 'array', items: { type: 'object', properties: { label: S, goto: S }, required: ['label', 'goto'] } },
        },
        required: ['id', 'ask', 'options'],
      },
    },
    leaves: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          id: S,
          title: S,
          competitors: SA,
          route: { type: 'string', enum: ROUTES },
          why_they_win: S,
          how_we_win: S,
          proof_to_bring: S,
          watch_out: S,
        },
        required: ['id', 'title', 'competitors', 'route', 'how_we_win'],
      },
    },
    shortlist: { type: 'array', items: { type: 'object', properties: { name: S, why: S, action: S }, required: ['name', 'why', 'action'] } },
    sell_to_not_against: { type: 'array', items: { type: 'object', properties: { name: S, why: S }, required: ['name', 'why'] } },
    ignore: { type: 'array', items: { type: 'object', properties: { name: S, why: S }, required: ['name', 'why'] } },
    rubric_exceptions: SA,
    open_questions: SA,
    internal_notes: SA,
  },
  required: ['one_line_answer', 'root', 'questions', 'leaves', 'shortlist'],
}

// ---------- the rubric: "is X a competitor?" ----------
// This is the decision the orchestrator exists to make, so it is code, not a prompt.
const CLASSES = {
  DIRECT: { label: 'Direct competitor', play: 'Fight: same job, same buyer, same form. Compare coverage, fidelity and price head-on.' },
  UNPROVEN: { label: 'Direct on paper (unconfirmed)', play: 'Check the claim on the vendor site before building a battlecard.' },
  SUBSTITUTE: { label: 'Substitute', play: 'Flank: a different way to get a similar answer. Show what the approximation misses.' },
  BUILD: { label: 'Build-it-yourself input', play: 'Flank: compare against the cost of building and maintaining it.' },
  CUSTOMER_RIVAL_API: { label: 'Customer and rival, with its own API', play: 'Sell to them for raw data; expect them in agency and enterprise deals.' },
  CUSTOMER_RIVAL: { label: 'Customer and rival', play: 'Sell to them. Do not fight them for end-user budgets.' },
  ADJACENT: { label: 'Not a competitor here', play: 'Leave out of this use case.' },
}
const CLASS_ORDER = ['DIRECT', 'UNPROVEN', 'SUBSTITUTE', 'BUILD', 'CUSTOMER_RIVAL_API', 'CUSTOMER_RIVAL', 'ADJACENT']

function classify(c) {
  const f = c.form_factor, same = c.sells_same_job, m = c.method
  if (f === 'downstream_product') return same === 'yes' ? 'CUSTOMER_RIVAL_API' : 'CUSTOMER_RIVAL'
  if (f === 'official_source') return 'SUBSTITUTE'
  if (f === 'diy_input') return 'BUILD'
  if (f === 'same_form') {
    if (same === 'no') return 'ADJACENT'
    if (m === 'approximation') return 'SUBSTITUTE'
    if (same === 'yes' && m === 'same_as_product') return 'DIRECT'
    return 'UNPROVEN'
  }
  return 'ADJACENT'
}

// The same rubric as a tree, for the diagrams. Keep it in step with classify().
const CLASS_ROUTE = { DIRECT: 'fight', UNPROVEN: 'fight', SUBSTITUTE: 'flank', BUILD: 'flank', CUSTOMER_RIVAL_API: 'sell_to', CUSTOMER_RIVAL: 'sell_to', ADJACENT: 'walk' }
const CLASS_TAG = { DIRECT: 'Fight head-on', UNPROVEN: 'Check the claim first', SUBSTITUTE: 'Flank: show what it misses', BUILD: 'Flank: cost of building', CUSTOMER_RIVAL_API: 'Sell to them, expect them in deals', CUSTOMER_RIVAL: 'Sell to them', ADJACENT: 'Leave out' }
const RUBRIC_TREE = {
  root: 'kind',
  questions: [
    { id: 'kind', ask: 'What kind of thing does the vendor sell?', options: [
      { label: 'The same kind of product as ours', goto: 'buy' },
      { label: 'A finished product built on this kind of input', goto: 'api' },
      { label: 'The official first-party source', goto: 'SUBSTITUTE' },
      { label: 'Tools to build it yourself', goto: 'BUILD' },
      { label: 'Something else', goto: 'ADJACENT' },
    ] },
    { id: 'buy', ask: 'Can our buyer buy it today for the same job?', options: [
      { label: 'Yes, or the site is unclear', goto: 'method' },
      { label: 'No', goto: 'ADJACENT' },
    ] },
    { id: 'method', ask: 'Does it do the job the same way, or approximate it?', options: [
      { label: 'Same way, and both answers are confirmed on the vendor site', goto: 'DIRECT' },
      { label: 'Something could not be confirmed', goto: 'UNPROVEN' },
      { label: 'An approximation', goto: 'SUBSTITUTE' },
    ] },
    { id: 'api', ask: 'Does it also sell the input itself, in our form?', options: [
      { label: 'Yes', goto: 'CUSTOMER_RIVAL_API' },
      { label: 'No, or unclear', goto: 'CUSTOMER_RIVAL' },
    ] },
  ],
  leaves: CLASS_ORDER.map(k => ({ id: k, title: CLASSES[k].label, competitors: [], route: CLASS_ROUTE[k], tag: CLASS_TAG[k] })),
}

// ---------- helpers (pure) ----------
// A short, stable fingerprint of a prompt (FNV-1a, 32 bit).
function fingerprint(s) {
  let h = 0x811c9dc5
  for (let i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 0x01000193) >>> 0 }
  return ('0000000' + h.toString(16)).slice(-8)
}

function norm(s) {
  return String(s || '')
    .toLowerCase()
    .replace(/\(.*?\)/g, ' ')
    .replace(/\.(com|io|ai|dev|co|so|net|org)\b/g, ' ')
    .split(/[^a-z0-9]+/)
    .filter(t => t && t !== 'ai' && t !== 'inc' && t !== 'the')
    .join('')
}

function unitMatches(unit, text) {
  try {
    return new RegExp(unit.match, 'i').test(text)
  } catch (e) {
    return text.toLowerCase().indexOf(String(unit.key).toLowerCase()) >= 0
  }
}

function mergeFeatures(a, b) {
  const out = {}
  for (const f of a || []) out[f.key] = f.value
  for (const f of b || []) if (f.value !== 'unclear' || !out[f.key]) out[f.key] = f.value
  return Object.keys(out).map(key => ({ key, value: out[key] }))
}

function applyVerdict(c, v) {
  if (!v) return c
  const both = v.sells_same_job === 'confirmed' && v.same_method === 'confirmed'
  const any = v.sells_same_job === 'refuted' || v.same_method === 'refuted'
  c.verification = both ? 'confirmed' : any ? 'refuted' : 'unverifiable'
  if (v.sells_same_job === 'confirmed') c.sells_same_job = 'yes'
  if (v.sells_same_job === 'refuted') c.sells_same_job = 'no'
  if (v.sells_same_job === 'unverifiable' && c.sells_same_job === 'yes') c.sells_same_job = 'unclear'
  if (v.same_method === 'confirmed') c.method = 'same_as_product'
  if (v.same_method === 'refuted') c.method = 'approximation'
  if (v.same_method === 'unverifiable' && c.method === 'same_as_product') c.method = 'unclear'
  if (v.coverage_confirmed && v.coverage_confirmed.length) {
    // Count only what the skeptic saw. Keep the scout's other items on the record: not seeing
    // one on a second read is not a refutation, and the reader should know it was found once.
    const scouted = c.coverage || []
    const same = (x, y) => norm(x) === norm(y) || F.coverage_units.some(u => unitMatches(u, x) && unitMatches(u, y))
    c.coverage_first_read_only = scouted.filter(x => !v.coverage_confirmed.some(y => same(x, y)))
    c.coverage = v.coverage_confirmed
  }
  if (v.pricing_as_written) c.pricing = v.pricing_as_written
  if (v.price_per_unit_usd) c.price_per_unit_usd = v.price_per_unit_usd
  if (v.features && v.features.length) c.features = mergeFeatures(c.features, v.features)
  c.verifier_note = [v.status_note, v.note].filter(Boolean).join(' ')
  c.evidence = (c.evidence || []).concat((v.evidence_urls || []).map(u => ({ claim: 'read by the skeptic', url: u })))
  return c
}

// A third read (args.review) settles a claim only with the vendor's own page and its exact words.
function reviewProblem(r) {
  if (!r || !r.name) return 'it has no vendor name'
  if (!/^https?:\/\//.test(r.url || '')) return 'it has no URL on the vendor\'s site'
  if (!String(r.quote || '').trim()) return 'it has no quote from the page'
  const answers = [r.same_method, r.sells_same_job].filter(Boolean)
  if (!answers.length || answers.some(a => a !== 'confirmed' && a !== 'refuted')) return 'same_method or sells_same_job must be "confirmed" or "refuted"'
  return ''
}

function applyReview(c, r) {
  if (r.sells_same_job === 'confirmed') c.sells_same_job = 'yes'
  if (r.sells_same_job === 'refuted') c.sells_same_job = 'no'
  if (r.same_method === 'confirmed') c.method = 'same_as_product'
  if (r.same_method === 'refuted') c.method = 'approximation'
  const quote = String(r.quote).trim()
  c.verification = r.sells_same_job === 'refuted' || r.same_method === 'refuted' ? 'refuted_on_review' : 'confirmed_on_review'
  c.review = { url: r.url, quote, note: r.note || '' }
  c.verifier_note = 'On review, the vendor\'s page says: "' + quote + '"' + (r.note ? ' (' + r.note + ')' : '') + '.' + (c.verifier_note ? ' Before that, the second read had noted: ' + c.verifier_note : '')
  c.evidence = [{ claim: 'review read: "' + quote + '"', url: r.url }].concat(c.evidence || [])
  return c
}

function tallyPanel(panel) {
  const byVendor = {}, byEngine = {}
  let total = 0, own = 0, failed = 0
  for (const a of (panel && panel.answers) || []) {
    if (a.status !== 'ok') { failed++; continue }
    total++
    byEngine[a.engine] = (byEngine[a.engine] || 0) + 1
    if (a.own_named) own++
    const seen = {}
    ;(a.vendors_in_order || []).forEach((v, i) => {
      const k = norm(v)
      if (!k || seen[k]) return
      seen[k] = true
      const e = byVendor[k] || (byVendor[k] = { vendor: v, answers: 0, first: 0, engines: {} })
      e.answers++
      if (i === 0) e.first++
      e.engines[a.engine] = (e.engines[a.engine] || 0) + 1
    })
  }
  const ranked = Object.keys(byVendor).map(k => byVendor[k]).sort((x, y) => y.answers - x.answers || y.first - x.first)
  return { total, own, failed, byVendor, byEngine, ranked }
}

// Ordering aid for the direct list. Weights are a judgement call; change them here.
function threatScore(c, F, tally) {
  let sum = 0, got = 0
  const hits = [], beyond = []
  for (const u of F.coverage_units) {
    const w = u.weight || 1
    sum += w
    if ((c.coverage || []).some(item => unitMatches(u, item))) { got += w; hits.push(u.key) }
  }
  for (const item of c.coverage || []) if (!F.coverage_units.some(u => unitMatches(u, item))) beyond.push(item)
  const coverage = sum ? Math.round((50 * got) / sum) : 0
  const p = parseFloat(String(c.price_per_unit_usd || '').replace(/[^0-9.]/g, ''))
  const own = F.own_price.usd_per_unit
  const price = isNaN(p) ? 8 : p <= own ? 20 : p <= 2 * own ? 14 : p <= 5 * own ? 8 : 4
  const t = tally.byVendor[norm(c.name)]
  const engines_named_it = tally.total ? Math.round((20 * (t ? t.answers : 0)) / tally.total) : 0
  const named_on_own_page = F.named_on_page.map(norm).indexOf(norm(c.name)) >= 0 ? 10 : 0
  return {
    total: coverage + price + engines_named_it + named_on_own_page,
    parts: { coverage, price, engines_named_it, named_on_own_page },
    coverage_hits: hits,
    coverage_beyond_product: beyond,
  }
}

function csvCell(v) {
  const s = String(v == null ? '' : v).replace(/\r?\n/g, ' ').trim()
  return /[",]/.test(s) ? '"' + s.replace(/"/g, '""') + '"' : s
}

function toCsv(rows, F) {
  const fk = F.feature_checks.map(f => f.key)
  const head = ['Vendor', 'Offering', 'Class', 'Play', 'Lane', 'What they sell', 'Form factor', 'Sells same job', 'Method', 'Coverage', 'Coverage beyond the product', 'Coverage only the first read found']
    .concat(fk)
    .concat(['Primary buyer', 'Pricing as published', 'USD per ' + F.own_price.unit, 'Named customers', 'Verification', 'Threat score', 'Confidence', 'Notes', 'Vendor URL', 'Evidence URLs'])
  const lines = [head.map(csvCell).join(',')]
  for (const c of rows) {
    const feats = {}
    for (const f of c.features || []) feats[f.key] = f.value
    const row = [c.name, c.offering, CLASSES[c.klass].label, CLASSES[c.klass].play, c.lane, c.what_they_sell, c.form_factor, c.sells_same_job, c.method,
      (c.coverage || []).join('; '), (c.score.coverage_beyond_product || []).join('; '), (c.coverage_first_read_only || []).join('; ')]
      .concat(fk.map(k => feats[k] || ''))
      .concat([c.primary_buyer, c.pricing, c.price_per_unit_usd, (c.named_customers || []).join('; '), c.verification, c.score.total, c.confidence,
        [c.notes, c.verifier_note].filter(Boolean).join(' '), c.url, (c.evidence || []).map(e => e.url).filter((u, i, a) => u && a.indexOf(u) === i).join(' ')])
    lines.push(row.map(csvCell).join(','))
  }
  return lines.join('\n') + '\n'
}

function mm(s) {
  return String(s || '').replace(/\s*\(([^)]*)\)/g, ', $1').replace(/["`]/g, "'").replace(/&/g, 'and').replace(/[\[\]{}()<>|#;]/g, ' ').replace(/\s+/g, ' ').trim()
}
function wrapLabel(s, n) {
  const lines = []
  let cur = ''
  for (const w of mm(s).split(' ')) {
    if (cur && (cur + ' ' + w).length > n) { lines.push(cur); cur = w } else cur = cur ? cur + ' ' + w : w
  }
  if (cur) lines.push(cur)
  return lines.join('<br/>')
}

const ROUTE_LABEL = { fight: 'FIGHT head-on', flank: 'FLANK: show the gap', sell_to: 'SELL TO them', redirect: 'REDIRECT: different product', walk: 'WALK away' }

function renderTree(tree) {
  const ids = {}
  let n = 0
  const id = x => ids[x] || (ids[x] = 'n' + n++)
  const L = ['flowchart TD']
  for (const q of tree.questions) L.push('  ' + id(q.id) + '{"' + wrapLabel(q.ask, 26) + '"}')
  for (const lf of tree.leaves) {
    const who = (lf.competitors || []).slice(0, 6).join(', ')
    L.push('  ' + id(lf.id) + '["' + wrapLabel(lf.title, 34) + (who ? '<br/>' + wrapLabel(who, 34) : '') + '<br/>' + mm(lf.tag ? lf.tag.toUpperCase() : ROUTE_LABEL[lf.route] || lf.route) + '"]')
  }
  for (const q of tree.questions) for (const o of q.options) L.push('  ' + id(q.id) + ' -->|"' + wrapLabel(o.label, 24) + '"| ' + id(o.goto))
  L.push('  classDef fight fill:#fde8e8,stroke:#b91c1c,color:#111')
  L.push('  classDef flank fill:#fef3c7,stroke:#b45309,color:#111')
  L.push('  classDef sell_to fill:#dcfce7,stroke:#15803d,color:#111')
  L.push('  classDef redirect fill:#dbeafe,stroke:#1d4ed8,color:#111')
  L.push('  classDef walk fill:#f1f5f9,stroke:#64748b,color:#111')
  for (const r of ROUTES) {
    const members = tree.leaves.filter(l => l.route === r).map(l => id(l.id))
    if (members.length) L.push('  class ' + members.join(',') + ' ' + r)
  }
  return L.join('\n')
}

// Structural problems make the tree unusable; unsupported names are removed and reported.
function checkTree(tree, known) {
  const structural = [], removed = []
  const ids = {}
  for (const q of tree.questions || []) ids[q.id] = 'q'
  for (const l of tree.leaves || []) ids[l.id] = 'l'
  if (!ids[tree.root]) structural.push('root "' + tree.root + '" is not a node')
  for (const q of tree.questions || []) {
    if (!q.options || q.options.length < 2) structural.push('question "' + q.id + '" has fewer than two options')
    for (const o of q.options || []) if (!ids[o.goto]) structural.push('question "' + q.id + '" option "' + o.label + '" points to a missing node "' + o.goto + '"')
  }
  const seen = {}
  const stack = [tree.root]
  while (stack.length) {
    const x = stack.pop()
    if (seen[x] || !ids[x]) continue
    seen[x] = true
    const q = (tree.questions || []).filter(y => y.id === x)[0]
    if (q) for (const o of q.options || []) stack.push(o.goto)
  }
  for (const x of Object.keys(ids)) if (!seen[x]) structural.push('node "' + x + '" cannot be reached from the root')
  for (const l of tree.leaves || []) {
    const keep = []
    for (const name of l.competitors || []) {
      if (known[norm(name)]) keep.push(known[norm(name)])
      else removed.push({ leaf: l.id, name })
    }
    l.competitors = keep
  }
  return { structural, removed }
}

// ---------- prompts ----------
const TOOLS = [
  'Tools. Load WebSearch with ToolSearch (query "select:WebSearch") to discover vendors and pages; if it is not available, load',
  'mcp__Anakin__search instead. To read a page use WebFetch if you have it; otherwise load mcp__Anakin__scrape (ToolSearch query',
  '"select:mcp__Anakin__scrape") and call it with only the url (add useBrowser=true only when a page comes back empty).',
  'Use no other mcp__Anakin__ tool.',
].join(' ')

const EVIDENCE = [
  'Evidence rule. A fact about a vendor counts only if you read it on the vendor\'s own site (product page, docs, pricing, changelog, status page)',
  'during this run. Round-ups, affiliate lists and comparison posts written by a rival are leads to follow, never evidence. When the vendor\'s own',
  'site does not say, write "unclear". Do not fill gaps from memory: this market changes monthly and your memory is out of date.',
].join(' ')

const PRIVACY = 'Privacy. Search only for vendor, product and category terms. Put no person, customer or company-internal detail into a query.'

function framePrompt() {
  return [
    'You are the first step of a competitive-intelligence run. Today is ' + A.today + '. Your output is data for a script, not a message to a person.',
    '',
    'Read the product page ' + A.url + ' and the pages on the same site that describe the same product (docs, pricing, comparison pages, FAQ).',
    TOOLS,
    'Use public facts only, as written on those pages.',
    '',
    'Return:',
    '- own_name: the company name.',
    '- brief: 150 to 250 words of public facts: what the product is, its form (API, app, service), the unit of value it is priced on, who the page says buys it, the price, what it covers, its proof claims, and which competitors the page itself names.',
    '- job: one sentence naming the job a buyer hires it for.',
    '- rubric: six one-line definitions written for this product. same_form: what another vendor must sell to be the same kind of product. method_same: what it means to do the job the same way. method_approx: what counts as an approximation of the job (a cheaper or easier way that gives a similar-looking result). downstream: the finished product that end users buy and that is built on this kind of input. official: the first-party source a buyer could go to instead. diy: the infrastructure a team would use to build it themselves.',
    '- coverage_units: the units of coverage buyers compare vendors on (for a data API: the sources or engines covered). Each has key, a case-insensitive regular expression in match that catches the ways vendors write it, and weight 3 for units most buyers need, 2 for common ones, 1 for the long tail. The expression is tested against one listed item at a time, so anchor it where a loose match would catch a different unit ("^ai mode|google ai mode", so that "Bing AI Mode" does not count as Google AI Mode).',
    '- feature_checks: 3 to 6 yes-or-no capability questions that separate vendors in this market, each with a short snake_case key.',
    '- own_price: the unit buyers compare price on and the product\'s USD price for one unit at about $500 a month of spend.',
    '- named_on_page: competitor names the product\'s own pages mention.',
    '- lanes: 3 or 4 research lanes that together cover every way a buyer could get the job done without this product: direct look-alikes (split in two when there are two distinct kinds of vendor), finished downstream products, and do-it-yourself routes (official sources, building in-house, look-alike tools). Each lane has key, title, scope (3 to 6 sentences telling a researcher what to look for and what to record), seeds (vendor names to check first) and verify (true for lanes of direct look-alikes).',
    '- panel_questions: 5 to 7 questions a buyer would type into an AI assistant when choosing a vendor in this market: one per buyer type, and one "best alternatives to <a competitor the page names>".',
  ].join('\n')
}

function rubricText(F) {
  return [
    '- same form: ' + F.rubric.same_form,
    '- same method (method = same_as_product): ' + F.rubric.method_same,
    '- approximation (method = approximation): ' + F.rubric.method_approx,
    '- downstream product: ' + F.rubric.downstream,
    '- official source: ' + F.rubric.official,
    '- build-it-yourself input (diy_input): ' + F.rubric.diy,
    '- adjacent tool: does a different job and only looks similar.',
  ].join('\n')
}

function productBlock(F) {
  return ['THE PRODUCT (public facts from its own pages' + (A.url ? ', ' + A.url : '') + ')', F.brief, 'The job a buyer hires it for: ' + F.job].join('\n')
}

function scoutPrompt(lane, F) {
  return [
    'You are one research lane in a competitive-intelligence run. Today is ' + A.today + '. Your output is data for a script, not a message to a person.',
    '',
    productBlock(F),
    '',
    'THE QUESTION THE WHOLE RUN ANSWERS',
    'If a buyer did not buy ' + F.own_name + ', what would they use instead? Each lane covers one kind of answer. Yours:',
    '',
    'LANE: ' + lane.title,
    lane.scope,
    '',
    'Leads to check first (not a finished list: add vendors you find, and drop any that do not fit): ' + ((lane.seeds || []).join(', ') || 'none given'),
    '',
    'HOW TO WORK',
    '1. ' + TOOLS + ' Budget: about 15 searches and 25 page reads.',
    '2. ' + EVIDENCE,
    '3. ' + PRIVACY,
    '4. Stop when you have the vendors that matter (about ' + (lane.max || 12) + '), strongest first. Depth on those beats a long list.',
    '',
    'HOW TO FILL THE FIELDS',
    'name is the company name only (for example "Bright Data"); the product or endpoint goes in offering.',
    'form_factor and method follow this rubric, written for this product:',
    rubricText(F),
    'sells_same_job is "yes" only if this product\'s buyer could buy the offering today to do the same job in the same form.',
    'coverage: which of these the vendor\'s own pages list: ' + F.coverage_units.map(u => u.key).join(', ') + '. Add any others the vendor lists, by name.',
    'features: answer each from the vendor\'s site: ' + F.feature_checks.map(f => f.key + ' = ' + f.question).join(' | '),
    'pricing: the public price as written. price_per_unit_usd: the cost of ' + F.own_price.unit + ' at roughly $500 a month of spend, as a plain number, only when the page gives enough to compute it; otherwise "".',
    'evidence: the URLs you actually read for this vendor, each with the claim it supports.',
    'confidence: high = product, coverage and price all read on the vendor\'s site; medium = product read on the vendor\'s site, some fields unclear; low = could not open the vendor\'s own pages.',
    '',
    'ALSO RETURN',
    'market_notes: lane-level facts that change how a seller should think about this lane (launches, shutdowns, acquisitions, price moves, benchmark results), each with its date and source URL in the text.',
    'not_found: what you looked for and could not find or confirm.',
  ].join('\n')
}

function verifyPrompt(lane, targets, F) {
  const listings = targets.map(c => ({
    name: c.name, offering: c.offering, url: c.url, what_they_sell: c.what_they_sell, form_factor: c.form_factor,
    sells_same_job: c.sells_same_job, method: c.method, coverage: c.coverage, pricing: c.pricing, price_per_unit_usd: c.price_per_unit_usd,
    evidence: (c.evidence || []).map(e => e.url),
  }))
  return [
    'You are the skeptic for one lane of a competitive-intelligence run. Today is ' + A.today + '. Your output is data for a script, not a message to a person.',
    '',
    productBlock(F),
    '',
    'A scout listed the vendors below as competitors in the lane "' + lane.title + '". Listings like this are often wrong in ways that matter: the vendor delivers an approximation instead of the real thing, an endpoint was discontinued, the price comes from an old plan, or the claim came from a rival\'s comparison post. Try to refute each listing by reading the vendor\'s own pages today.',
    '',
    'FOR EACH VENDOR, CHECK ON THE VENDOR\'S OWN SITE',
    '1. sells_same_job: can this product\'s buyer buy the offering today to do the same job in the same form (' + F.rubric.same_form + ')? confirmed, refuted or unverifiable.',
    '2. same_method: is it "' + F.rubric.method_same + '" and not "' + F.rubric.method_approx + '"? Go by the vendor\'s own words. confirmed, refuted or unverifiable. If the vendor sells both kinds, judge the offering named in the listing and explain in note.',
    '3. coverage_confirmed: which of [' + F.coverage_units.map(u => u.key).join(', ') + '] the vendor\'s pages list today, plus any others they list.',
    '4. pricing_as_written, and price_per_unit_usd: the cost of ' + F.own_price.unit + ' at about $500 a month of spend as a plain number ("" when the page does not give enough to compute it).',
    '5. features, yes, no or unclear each: ' + F.feature_checks.map(f => f.key + ' = ' + f.question).join(' | '),
    '6. status_note: anything that changes the picture (renamed, acquired, shut down, endpoint discontinued, new launch), with its date.',
    'Default to "unverifiable" or "unclear" whenever the vendor\'s own site does not say. A third-party page never confirms anything.',
    '',
    TOOLS + ' Budget: about 3 page reads per vendor.',
    PRIVACY,
    '',
    'ALSO: in missed, add up to 3 vendors the scout left out that clearly belong in this lane, each as a full record with the vendor page that shows it.',
    'Use the vendor names exactly as given below so the script can match your verdicts to the listings.',
    '',
    'THE SCOUT\'S LISTINGS',
    JSON.stringify(listings),
  ].join('\n')
}

function panelPrompt(F, P) {
  return [
    'You are the "ask the engines" lane of a competitive-intelligence run. Today is ' + A.today + '. Your output is data for a script, not a message to a person.',
    '',
    productBlock(F),
    '',
    'Buyers now ask AI assistants which vendor to use, so the vendors the engines name are the competitors a buyer hears about first. Find out who the engines name for this product\'s job, and whether they name ' + F.own_name + '.',
    '',
    'Tool: mcp__Anakin__ai_visibility_search (load it with ToolSearch, query "select:mcp__Anakin__ai_visibility_search"). Rules learned from testing it:',
    '- Pass exactly one engine in sources per call. A call with several engines runs past the 60-second tool timeout.',
    '- country "us". Leave include_full_content off: it returns about 40 KB per answer.',
    '- The summary field holds only the first 500 or so characters of the answer, so end every question with this sentence: "Reply with only the vendor names, best first, comma-separated, 8 at most."',
    '- Run at most 4 calls at a time. If a call fails or times out, retry it once, then record it with status "failed" and an empty list. Failed calls are not billed.',
    '- Use no other tool, and do not search the web.',
    '',
    'Engines: ' + P.engines.join(', '),
    'Questions (ask each one on each engine):',
    P.questions.map((q, i) => (i + 1) + '. ' + q).join('\n'),
    '',
    'For each answer record the vendor names in the order the engine gave them (company names only, as written), and own_named = true if ' + F.own_name + ' is among them.',
    'In observations, note patterns worth a seller knowing: which vendors each engine favours, where engines disagree, and anything an engine said about how to choose. In credits_used, the total credits the calls reported.',
  ].join('\n')
}

// Which of the user's own systems the inside-out lane reads. Name the actual connectors in
// args.internal.sources (one line each, most useful first); this default finds them by kind.
const INTERNAL_SOURCES = [
  '- Meeting notes and call transcripts (find the connector with ToolSearch, query "meeting notes transcripts"). This is the main source.',
  '- Team chat search (ToolSearch query "chat search messages"). Second.',
  '- The CRM (ToolSearch query "CRM deals search"). Optional, 6 calls at most: deals whose name or use-case field points at this product, with stage, amount, and any competitor or loss-reason fields.',
].join('\n')

function internalPrompt(F, I) {
  return [
    'You are the inside-out lane of a competitive-intelligence run. Today is ' + A.today + '. Your output is data for a script and stays private: it is never published.',
    '',
    productBlock(F),
    '',
    'The other lanes read the public web. Your job is the evidence only this company has: what real prospects, customers and colleagues have said about competition for this product.',
    '',
    'SOURCES (read-only, all belonging to the user)',
    (I && I.sources) || INTERNAL_SOURCES,
    'Never send, post, create, update or delete anything. Use no web tool in this lane, and never put a prospect, customer or colleague name into any tool outside those three sources. Budget: about 30 tool calls.',
    '',
    'POINTERS FROM THE ORCHESTRATOR\'S OWN SCOUTING',
    (I && I.pointers) || 'None. Start by searching meeting notes for the product name and its category terms over the last six months.',
    '',
    'WHAT TO RETURN (paraphrase; do not quote anyone)',
    '- competitors_named: every vendor named as an alternative, an incumbent, or a comparison, with who raised it (prospect, customer, internal or mixed), roughly how many times, the gist, and the meetings or threads it came from (title and date).',
    '- buyer_types_seen: the kinds of buyer the team has actually met for this product, with example account names and what each kind wanted.',
    '- how_the_team_positions_it: how colleagues describe the product\'s edge when they sell it.',
    '- plans_that_change_the_map: product, pricing or go-to-market plans that would change who counts as a competitor (for example launching a product that competes with today\'s customers).',
    '- objections_and_losses: objections heard, deals lost or stalled, and to whom or why.',
    '- key_accounts: named accounts with type and status.',
    '- open_questions: what the team itself has left undecided about competition.',
    '- sources_read: title and date of each meeting, thread or record you actually read.',
    'Report only what the sources say. If a source is ambiguous about who said something, say "mixed".',
  ].join('\n')
}

function decidePrompt(F, rows, tally, notes, internal, repair) {
  const table = rows.map(c =>
    [c.name, CLASSES[c.klass].label, c.offering || c.what_they_sell, 'covers: ' + ((c.coverage || []).join('/') || 'n/a') + ((c.coverage_first_read_only || []).length ? ' (found by the first read only: ' + c.coverage_first_read_only.join('/') + ')' : ''),
      'price: ' + (c.price_per_unit_usd ? '$' + c.price_per_unit_usd + ' per ' + F.own_price.unit : c.pricing || 'unclear'),
      'verification: ' + c.verification, 'buyer: ' + (c.primary_buyer || 'unclear'), 'score: ' + c.score.total,
      [c.verifier_note, c.notes].filter(Boolean).join(' ').slice(0, 900)].join(' | ')).join('\n')
  const panel = tally.total
    ? tally.ranked.slice(0, 25).map(t => t.vendor + ': ' + t.answers + '/' + tally.total + (t.first ? ' (first in ' + t.first + ')' : '')).join('; ') +
      '. ' + F.own_name + ' was named in ' + tally.own + ' of ' + tally.total + ' answers.'
    : 'The panel did not run.'
  return [
    'You are the decision step of a competitive-intelligence run. Today is ' + A.today + '. Your output is data for a script that renders a decision tree. Everything except internal_notes will be published. Everything you need is in this message: do not open files, search or run commands.',
    '',
    productBlock(F),
    '',
    'WHAT THE RUN FOUND',
    'Vendors, already classified by a fixed rubric applied in code. You may disagree with a class: say so in rubric_exceptions with your reason, and do not silently reclassify.',
    CLASS_ORDER.map(k => '- ' + CLASSES[k].label + ': ' + CLASSES[k].play).join('\n'),
    '',
    'name | class | offering | coverage | price | verification | buyer | threat score | note',
    table,
    '',
    'What AI engines answer when a buyer asks who to use (answers naming the vendor): ' + panel,
    '',
    'Lane notes:',
    notes.map(n => '- ' + n).join('\n') || '- none',
    '',
    'Internal evidence (private; use it to decide emphasis and order only):',
    internal ? JSON.stringify(internal) : 'none',
    '',
    'YOUR JOB',
    'Design the decision tree a seller runs in the first five minutes of a conversation to know who they are up against. "Who is the competition" has no single answer here: it depends on what the buyer is trying to end up with. The tree turns a few plain questions into the right competitor set and the right move.',
    '',
    'RULES',
    '- Each question is one a seller can ask a prospect in one sentence and get a clear answer to, or read off the prospect\'s website. Use words the prospect would use.',
    '- Ask first the question that removes the most competitors. At most 5 questions, 9 leaves, depth 4.',
    '- Every leaf lists its competitors using vendor names exactly as written in the table above, strongest first, 6 at most. The script deletes any name that is not in the table.',
    '- Every leaf has a route: fight (compete head-on), flank (the alternative is a different way to do the job: show what it costs or misses), sell_to (the "competitor" is really a customer), redirect (the need is a different product), walk (not a deal for this product).',
    '- how_we_win must rest on a public, checkable fact from the brief or the table (a price, a coverage difference, a confirmed capability). No superlatives. Where the competitor is the better pick in that leaf, say so in watch_out.',
    '- Include the leaf where the buyer wants a finished product instead of this product\'s form: who they would buy from, and what the seller should do.',
    '- shortlist: the 5 or so vendors that deserve a battlecard, most important first, each with why and the one move to make.',
    '- sell_to_not_against: vendors a seller should treat as customers or partners. ignore: names that come up but do not compete for this product.',
    '- open_questions: what the evidence could not settle.',
    '- one_line_answer: the answer to "who is the competition?" in one sentence a sales leader could say out loud.',
    '- Published fields must not mention any prospect, customer, internal number or internal plan. Anything that depends on internal evidence goes in internal_notes.',
    repair ? '\nYOUR PREVIOUS TREE HAD THESE PROBLEMS. Return a corrected tree:\n' + repair.map(p => '- ' + p).join('\n') : '',
  ].join('\n')
}

// ---------- plan ----------
let F = A.frame || null
const needFrame = !F
const panelOn = !(A.panel && A.panel.enabled === false)
const internalOn = !!(A.internal && A.internal.enabled !== false)
const maxAgents = A.maxAgents || 9
const laneCap = A.maxLanes || 4

if (needFrame && !A.dryRun) {
  phase('Frame')
  F = await agent(framePrompt(), { label: 'frame', phase: 'Frame', schema: FRAME_SCHEMA })
  if (!F) throw new Error('the Frame agent could not read ' + A.url)
}

let lanes = F ? F.lanes.slice(0, laneCap) : []
if (F && F.lanes.length > laneCap) log('Dropped ' + (F.lanes.length - laneCap) + ' lane(s) over the cap of ' + laneCap + ': ' + F.lanes.slice(laneCap).map(l => l.key).join(', '))

const fixed = (needFrame ? 1 : 0) + lanes.length + (panelOn ? 1 : 0) + (internalOn ? 1 : 0) + 1
let verifyRoom = Math.max(0, maxAgents - fixed)
const verifyKeys = []
for (const l of lanes) if (l.verify && verifyRoom > 0) { verifyKeys.push(l.key); verifyRoom-- }
const skippedVerify = lanes.filter(l => l.verify && verifyKeys.indexOf(l.key) < 0).map(l => l.key)
if (skippedVerify.length) log('Not verifying ' + skippedVerify.join(', ') + ': the plan is capped at ' + maxAgents + ' agents (raise args.maxAgents to verify them)')

const plan = {
  url: A.url || null,
  today: A.today,
  agents: fixed + verifyKeys.length,
  frame: needFrame,
  lanes: lanes.map(l => l.key),
  verify: verifyKeys,
  panel: panelOn,
  internal: internalOn,
}
const P = {
  engines: (A.panel && A.panel.engines) || ['chatgpt', 'gemini', 'perplexity', 'google-ai-overview', 'ai-mode'],
  questions: (A.panel && A.panel.questions) || (F ? F.panel_questions : []),
}
if (F) {
  plan.fingerprints = {}
  for (const l of lanes) plan.fingerprints['scout:' + l.key] = fingerprint(scoutPrompt(l, F))
  if (panelOn) plan.fingerprints['scout:ai-engine-panel'] = fingerprint(panelPrompt(F, P))
  if (internalOn) plan.fingerprints['scout:deal-evidence'] = fingerprint(internalPrompt(F, A.internal))
  const off = Object.keys(A.expect || {}).filter(k => plan.fingerprints[k] !== A.expect[k])
  if (off.length) throw new Error('args.expect does not match for ' + off.join(', ') + ': these prompts differ from the earlier run, so its saved results would not be reused. Pass the same args text, or drop args.expect to run those lanes again.')
}
if (A.dryRun) return { dryRun: true, plan: needFrame ? Object.assign(plan, { note: 'lanes are decided by the Frame agent; this count assumes ' + laneCap + ' lanes and 2 verify lanes at most' }) : plan }
log('Plan: ' + plan.agents + ' agents. Lanes: ' + plan.lanes.join(', ') + '. Verify: ' + (plan.verify.join(', ') || 'none') + '. Panel: ' + (panelOn ? 'on' : 'off') + '. Internal: ' + (internalOn ? 'on' : 'off') + '.')

// ---------- scout, then verify each direct lane as soon as its scout returns ----------
const items = lanes.map(l => ({ kind: 'lane', lane: l }))
if (panelOn) items.push({ kind: 'panel' })
if (internalOn) items.push({ kind: 'internal' })

// opts stay exactly {label, phase, schema} unless a model is asked for, so a resumed run still matches its journal.
const on = (opts, model) => (model ? Object.assign(opts, { model }) : opts)
const verifyMax = A.verifyMax || 10

const done = await pipeline(
  items,
  (prev, item) => {
    const it = item || prev
    if (it.kind === 'lane') return agent(scoutPrompt(it.lane, F), on({ label: 'scout:' + it.lane.key, phase: 'Scout', schema: LANE_SCHEMA }, it.lane.model))
    if (it.kind === 'panel') return agent(panelPrompt(F, P), on({ label: 'scout:ai-engine-panel', phase: 'Scout', schema: PANEL_SCHEMA }, A.panel && A.panel.model))
    return agent(internalPrompt(F, A.internal), on({ label: 'scout:deal-evidence', phase: 'Scout', schema: INTERNAL_SCHEMA }, A.internal.model))
  },
  async (res, item) => {
    if (item.kind !== 'lane' || verifyKeys.indexOf(item.lane.key) < 0 || !res) return { res, verify: null, sent: null }
    // The skeptic's job is the direct-or-not call, so it gets the same-form vendors, strongest first.
    const sameForm = (res.candidates || []).filter(c => c.form_factor === 'same_form')
    const targets = sameForm.slice(0, verifyMax)
    if (!targets.length) return { res, verify: null, sent: null }
    if (sameForm.length > targets.length) log('Lane ' + item.lane.key + ': the skeptic re-reads ' + targets.length + ' of ' + sameForm.length + ' same-form vendors; not re-read: ' + sameForm.slice(verifyMax).map(c => c.name).join(', '))
    const verify = await agent(verifyPrompt(item.lane, targets, F), on({ label: 'verify:' + item.lane.key, phase: 'Verify', schema: VERIFY_SCHEMA }, A.verifyModel))
    return { res, verify, sent: targets.map(c => norm(c.name)) }
  }
)

// ---------- decide ----------
phase('Decide')
const problems = []
const notes = []
let panel = null, internal = null
const all = []

items.forEach((item, i) => {
  const d = done[i]
  const res = d && d.res
  if (!res) { problems.push((item.kind === 'lane' ? 'lane ' + item.lane.key : item.kind) + ' returned nothing'); return }
  if (item.kind === 'panel') { panel = res; return }
  if (item.kind === 'internal') { internal = res; return }
  const lane = item.lane
  for (const n of res.market_notes || []) notes.push('[' + lane.key + '] ' + n)
  for (const n of res.not_found || []) notes.push('[' + lane.key + ', not found] ' + n)
  const verdicts = {}
  if (d.sent && !d.verify) problems.push('the skeptic for lane ' + lane.key + ' returned nothing; its vendors are marked not_checked')
  for (const v of (d.verify && d.verify.verdicts) || []) verdicts[norm(v.name)] = v
  for (const raw of res.candidates || []) {
    const c = Object.assign({}, raw)
    c.lane = lane.key
    c.verification = 'not_checked'
    applyVerdict(c, verdicts[norm(c.name)])
    all.push(c)
  }
  for (const raw of (d.verify && d.verify.missed) || []) {
    const c = Object.assign({}, raw)
    c.lane = lane.key
    c.verification = 'added_by_skeptic'
    all.push(c)
  }
})

const tally = tallyPanel(panel)

// Same vendor and same form factor reported twice: keep the better-evidenced record. A scout's
// record always beats a line another lane's skeptic added in passing, which carries less detail.
const rank = { confirmed: 5, unverifiable: 4, not_checked: 3, refuted: 2, added_by_skeptic: 1 }
const byKey = {}
for (const c of all) {
  const k = norm(c.name) + '|' + c.form_factor
  const cur = byKey[k]
  if (!cur) { byKey[k] = c; continue }
  const weight = x => (rank[x.verification] || 0) * 1000 + (x.coverage || []).length * 10 + Math.min(9, (x.evidence || []).length)
  const keep = weight(c) > weight(cur) ? c : cur
  const drop = keep === c ? cur : c
  if (keep.lane !== drop.lane) keep.also_in_lanes = (keep.also_in_lanes || []).concat(drop.lane)
  if (keep.verification === 'refuted' && drop.verification === 'added_by_skeptic') problems.push(keep.name + ': the skeptic for lane ' + keep.lane + ' refuted it and the skeptic for lane ' + drop.lane + ' listed it; the refuted record was kept, check it by hand')
  byKey[k] = keep
}
const rows = Object.keys(byKey).map(k => byKey[k])

// Third reads supplied by whoever leads the run (args.review), applied to same-form vendors.
const reviewed = []
for (const r of A.review || []) {
  const bad = reviewProblem(r)
  if (bad) { problems.push('a review entry' + (r && r.name ? ' for ' + r.name : '') + ' was ignored: ' + bad); continue }
  const hits = rows.filter(c => c.form_factor === 'same_form' && norm(c.name) === norm(r.name))
  if (!hits.length) { problems.push('the review entry for ' + r.name + ' matched no vendor of the same form; ignored'); continue }
  for (const c of hits) applyReview(c, r)
  reviewed.push(hits[0].name)
}
plan.reviewed = reviewed
if (reviewed.length) log('Applied ' + reviewed.length + ' review read(s): ' + reviewed.join(', '))

for (const c of rows) {
  c.klass = classify(c)
  c.score = threatScore(c, F, tally)
}
rows.sort((x, y) => CLASS_ORDER.indexOf(x.klass) - CLASS_ORDER.indexOf(y.klass) || y.score.total - x.score.total)
if (!rows.length) throw new Error('no lane returned any vendor: ' + problems.join('; '))

const known = {}
for (const c of rows) known[norm(c.name)] = c.name

let tree = await agent(decidePrompt(F, rows, tally, notes, internal, null), on({ label: 'decide:tree', phase: 'Decide', schema: TREE_SCHEMA }, A.decideModel))
if (!tree) throw new Error('the decision agent returned nothing')
tree = JSON.parse(JSON.stringify(tree))
let check = checkTree(tree, known)
if (check.structural.length) {
  log('The tree had ' + check.structural.length + ' structural problem(s); asking for one repair')
  const fixedTree = await agent(decidePrompt(F, rows, tally, notes, internal, check.structural), on({ label: 'decide:repair', phase: 'Decide', schema: TREE_SCHEMA }, A.decideModel))
  if (fixedTree) { tree = JSON.parse(JSON.stringify(fixedTree)); check = checkTree(tree, known) }
}
for (const p of check.structural) problems.push('tree: ' + p)
for (const r of check.removed) problems.push('tree leaf "' + r.leaf + '" named "' + r.name + '", which no lane backed with evidence; removed')

const counts = {}
for (const c of rows) counts[c.klass] = (counts[c.klass] || 0) + 1

// `internal` and `tree.internal_notes` come from private sources. Keep them out of anything published.
const internalNotes = tree.internal_notes || []
delete tree.internal_notes

return {
  plan,
  frame: F,
  counts,
  classes: CLASSES,
  rubric_tree: RUBRIC_TREE,
  rubric_mermaid: renderTree(RUBRIC_TREE),
  tree,
  tree_mermaid: check.structural.length ? null : renderTree(tree),
  vendors: rows,
  csv: toCsv(rows, F),
  panel: {
    engines: panelOn ? P.engines : [],
    questions: panelOn ? P.questions : [],
    total_answers: tally.total,
    failed: tally.failed,
    own_named_in: tally.own,
    answers_by_engine: tally.byEngine,
    ranked: tally.ranked,
    answers: (panel && panel.answers) || [],
    observations: (panel && panel.observations) || [],
    credits_used: panel && panel.credits_used,
  },
  lane_notes: notes,
  problems,
  private: { internal, internal_notes: internalNotes },
}
