#!/usr/bin/env node
// Turns the result of the competition-decision-tree workflow into files people can read.
//
//   node render.mjs <result.json> <outDir> [--product "Product name"] [--url <page>] [--date YYYY-MM-DD] [--edits <edits.json>]
//
// Writes README.md, competitors.csv, decision-tree.html and result.public.json into outDir.
// The result's `private` block (internal call notes and CRM evidence) is dropped as soon as
// the file is loaded, so nothing this script writes contains it.
//
// --edits takes corrections made by hand after checking the sources: a JSON array of
// { find, replace, why, redact }. Each one replaces an exact piece of text wherever the result
// holds it. An edit that matches nothing stops the run, the page says how many corrections were
// made, and result.public.json lists them (redact: true leaves the removed text out of that list).

import fs from 'node:fs'
import path from 'node:path'

const pos = []
const flags = {}
for (let i = 2; i < process.argv.length; i++) {
  const a = process.argv[i]
  if (a.startsWith('--')) flags[a.slice(2)] = process.argv[++i]
  else pos.push(a)
}
const [inFile, outDir] = pos
if (!inFile || !outDir) {
  console.error('usage: node render.mjs <result.json> <outDir> [--product "Product name"] [--url <page>] [--date YYYY-MM-DD] [--edits <edits.json>]')
  process.exit(1)
}

const R = JSON.parse(fs.readFileSync(inFile, 'utf8'))
delete R.private
if (!R.tree || !R.vendors || !R.frame) {
  console.error('this does not look like a competition-decision-tree result (no tree, vendors or frame)')
  process.exit(1)
}

// Hand corrections. Applied to every string in the result, so the tree, the vendor rows and the
// CSV stay in step (the CSV doubles its quotes, so that spelling is tried too).
if (flags.edits) {
  const edits = JSON.parse(fs.readFileSync(flags.edits, 'utf8')).filter(e => e && e.find && typeof e.replace === 'string')
  const csvq = t => t.replace(/"/g, '""')
  const missed = []
  for (const e of edits) {
    let hits = 0
    const swap = v => {
      if (typeof v === 'string') {
        if (v.includes(e.find)) { hits++; v = v.split(e.find).join(e.replace) }
        if (csvq(e.find) !== e.find && v.includes(csvq(e.find))) { hits++; v = v.split(csvq(e.find)).join(csvq(e.replace)) }
        return v
      }
      if (Array.isArray(v)) { for (let i = 0; i < v.length; i++) v[i] = swap(v[i]); return v }
      if (v && typeof v === 'object') { for (const k of Object.keys(v)) v[k] = swap(v[k]) }
      return v
    }
    swap(R)
    if (!hits) missed.push(e.find)
  }
  if (missed.length) {
    console.error('Nothing was written. These edits match no text in the result:\n' + missed.map(m => '- ' + m.slice(0, 120)).join('\n'))
    process.exit(1)
  }
  // redact: true keeps the removed text out of the log, for wording that should not be published at all
  R.edits = edits.map(e => ({ find: e.redact ? '(removed)' : e.find, replace: e.replace, why: e.why || '' }))
}

const F = R.frame
const tree = R.tree
const vendors = R.vendors
const panel = R.panel || {}
const pageUrl = flags.url || (R.plan && R.plan.url) || ''
const runDate = flags.date || (R.plan && R.plan.today) || new Date().toISOString().slice(0, 10)
const prettyDate = new Date(runDate + 'T00:00:00Z').toLocaleDateString('en-GB', { day: 'numeric', month: 'short', year: 'numeric', timeZone: 'UTC' })
const product = flags.product || ''
const subject = product ? F.own_name + "'s " + product : F.own_name
const pageLabel = pageUrl.replace(/^https?:\/\//, '').replace(/\/$/, '')

const CLASS_ORDER = ['DIRECT', 'UNPROVEN', 'SUBSTITUTE', 'BUILD', 'CUSTOMER_RIVAL_API', 'CUSTOMER_RIVAL', 'ADJACENT']
const CLASS_ROUTE = { DIRECT: 'fight', UNPROVEN: 'fight', SUBSTITUTE: 'flank', BUILD: 'flank', CUSTOMER_RIVAL_API: 'sell_to', CUSTOMER_RIVAL: 'sell_to', ADJACENT: 'walk' }
const ROUTE = {
  fight: { label: 'Fight head-on', color: '#B91C1C', tint: '#FEF2F2' },
  flank: { label: 'Flank: show the gap', color: '#B45309', tint: '#FFFBEB' },
  sell_to: { label: 'Sell to them', color: '#15803D', tint: '#F0FDF4' },
  redirect: { label: 'Redirect: different product', color: '#1D4ED8', tint: '#EFF6FF' },
  walk: { label: 'Walk away', color: '#475569', tint: '#F1F5F9' },
}
const VERIFY_LABEL = {
  confirmed_on_review: 'Confirmed on review, with the vendor\'s words',
  refuted_on_review: 'Refuted on review',
  confirmed: 'Confirmed by a second read',
  unverifiable: 'Second read could not confirm',
  refuted: 'Refuted by a second read',
  added_by_skeptic: 'Added by the second reader',
  not_checked: 'Read once',
}
const ENGINE = { chatgpt: 'ChatGPT', gemini: 'Gemini', perplexity: 'Perplexity', 'google-ai-overview': 'Google AI Overviews', 'ai-mode': 'Google AI Mode', copilot: 'Copilot', grok: 'Grok', 'meta-ai': 'Meta AI' }

const norm = s => String(s || '').toLowerCase().replace(/[^a-z0-9]+/g, '')
const count = k => (R.counts && R.counts[k]) || 0
const byClass = k => vendors.filter(v => v.klass === k)
const direct = vendors.filter(v => v.klass === 'DIRECT' || v.klass === 'UNPROVEN')
const klassLabel = k => (R.classes[k] || {}).label || k
const priceNum = v => { const p = parseFloat(String(v.price_per_unit_usd || '').replace(/[^0-9.]/g, '')); return isNaN(p) ? null : p }
const price = v => (priceNum(v) == null ? '' : '$' + priceNum(v).toFixed(2))
const covered = v => (v.score && v.score.coverage_hits) || []
const beyond = v => (v.score && v.score.coverage_beyond_product) || []
const note = v => [v.verifier_note, v.notes].filter(Boolean).join(' ')
const sources = v => (v.evidence || []).map(e => e.url).filter((u, i, a) => /^https?:\/\//.test(u || '') && a.indexOf(u) === i)
const plural = (n, one, many) => n + ' ' + (n === 1 ? one : many || one + 's')
const engineIds = panel.engines && panel.engines.length ? panel.engines : Object.keys((panel.ranked || []).reduce((m, t) => Object.assign(m, t.engines || {}), {}))
const engineNames = engineIds.map(e => ENGINE[e] || e)
const listAnd = a => (a.length < 2 ? a.join('') : a.slice(0, -1).join(', ') + ' and ' + a[a.length - 1])
const ownRow = (panel.ranked || []).find(t => norm(t.vendor) === norm(F.own_name)) || { vendor: F.own_name, answers: 0, first: 0, engines: {} }
// Engines write names their own way ("cloro", "SearchAPI"); show the spelling used in the vendor table.
const spelling = {}
for (const v of vendors) spelling[norm(v.name)] = v.name
const ranked = (panel.ranked || []).filter(t => norm(t.vendor) !== norm(F.own_name)).map(t => Object.assign({}, t, { vendor: spelling[norm(t.vendor)] || t.vendor }))
const hasPanel = !!panel.total_answers
const reviewedNames = (R.plan && R.plan.reviewed) || []
const reviewLine = reviewedNames.length ? 'Where that second read could not settle how a vendor captures its answers, a third read went back to the vendor\'s page; ' + listAnd(reviewedNames) + ' ' + (reviewedNames.length === 1 ? 'was' : 'were') + ' settled that way, and the vendor\'s own words are quoted in the notes.' : ''
const editCount = (R.edits || []).length
const editLine = editCount ? 'After the run, ' + plural(editCount, 'passage') + ' ' + (editCount === 1 ? 'was' : 'were') + ' corrected by hand after checking the sources; each change and its reason is listed in result.public.json.' : ''
const answersBy = panel.answers_by_engine || {}

// The plain-language path from the root to a node: the answers a buyer gives to get there.
function pathTo(target) {
  const Q = new Map(tree.questions.map(q => [q.id, q]))
  let found = null
  const walk = (id, trail, guard) => {
    if (found || guard.has(id)) return
    if (id === target) { found = trail; return }
    const q = Q.get(id)
    if (!q) return
    for (const o of q.options) walk(o.goto, trail.concat(o.label), new Set(guard).add(id))
  }
  walk(tree.root, [], new Set())
  return (found || []).join(' → ') || 'start'
}

// ====================================================================== README.md
const cell = s => String(s == null ? '' : s).replace(/\|/g, '/').replace(/\r?\n/g, ' ').trim()
const link = v => (v.url ? '[' + cell(v.name) + '](' + v.url + ')' : cell(v.name))
const table = (head, rows) => ['| ' + head.join(' | ') + ' |', '|' + head.map(() => '---').join('|') + '|'].concat(rows.map(r => '| ' + r.map(cell).join(' | ') + ' |')).join('\n')

function readme() {
  const out = []
  let n = 0
  const h2 = t => { out.push('## ' + ++n + '. ' + t, '') }
  out.push('# Who is the competition for ' + subject + '?', '')
  out.push('Researched ' + prettyDate + (pageUrl ? ' for ' + pageUrl : '') + ' by the `competition-decision-tree` orchestrator (' + plural(R.plan.agents, 'agent') + '). ' +
    'Vendor facts were read on each vendor\'s own site that day.' + (R.plan.verify.length ? ' The strongest vendors in the direct-competitor lanes were then re-read by a second agent whose job was to refute the listing.' : '') + (reviewLine ? ' ' + reviewLine : ''), '')
  out.push('**Short answer:** ' + tree.one_line_answer, '')
  out.push('Files: [`competitors.csv`](competitors.csv) has all ' + vendors.length + ' vendors, one row each, with class, coverage, price, verification status and source URLs. [`decision-tree.html`](decision-tree.html) is a click-through version of the tree below.', '')

  h2('The deal tree: who am I up against?')
  out.push('Ask the questions in order. Each path ends in a competitor set and a move.', '')
  if (R.tree_mermaid) out.push('```mermaid', R.tree_mermaid, '```', '')
  tree.questions.forEach((q, i) => out.push((i + 1) + '. **' + q.ask + '**' + (q.why ? ' ' + q.why : '')))
  out.push('')
  out.push(table(['If the buyer says', 'You are up against', 'Move', 'How to win', 'Proof to bring', 'Watch out'],
    tree.leaves.map(l => [pathTo(l.id), (l.competitors || []).join(', ') || 'no named vendor', ROUTE[l.route].label, l.how_we_win, l.proof_to_bring, l.watch_out])), '')

  h2('The rubric: is a given vendor a competitor?')
  out.push('The orchestrator applies this rule in code to every vendor, so the same evidence always gives the same class.', '')
  out.push('```mermaid', R.rubric_mermaid, '```', '')
  out.push('Written for this product: *the same kind of product* means ' + F.rubric.same_form + '. *The same way* means ' + F.rubric.method_same + '. *An approximation* means ' + F.rubric.method_approx + '.', '')
  out.push(table(['Class', 'Vendors', 'What to do'], CLASS_ORDER.filter(count).map(k => [klassLabel(k), count(k), R.classes[k].play])), '')
  if ((tree.rubric_exceptions || []).length) {
    out.push('Where the decision step disagreed with the rubric:', '')
    for (const x of tree.rubric_exceptions) out.push('- ' + x)
    out.push('')
  }

  if ((tree.shortlist || []).length) {
    h2('Who deserves a battlecard')
    out.push(table(['#', 'Vendor', 'Why', 'Move'], tree.shortlist.map((s, i) => [i + 1, s.name, s.why, s.action])), '')
  }

  if (direct.length) {
    h2('Direct competitors, side by side')
    out.push('Same job, same buyer, same form. ' + F.own_name + ' is the first row for reference. "Covers" counts the ' + F.coverage_units.length + ' units on ' + F.own_name + "'s page. The score only orders this list: coverage overlap (50), price against " + F.own_name +
      ' (20), how often AI engines name the vendor (20), named on ' + F.own_name + "'s own page (10). The weights are a judgement call.", '')
    out.push(table(['Vendor', 'Offering', 'Covers', 'Also covers', 'USD per ' + F.own_price.unit, 'Checked', 'Score'],
      [[F.own_name, product || 'this product', F.coverage_units.length + ' of ' + F.coverage_units.length, '', '$' + F.own_price.usd_per_unit.toFixed(2), 'own page', '']].concat(
        direct.map(v => [link(v), v.offering, covered(v).length + ' of ' + F.coverage_units.length + (covered(v).length ? ': ' + covered(v).join(', ') : '') + ((v.coverage_first_read_only || []).length ? '. First read also found: ' + v.coverage_first_read_only.join(', ') : ''), beyond(v).join(', '), price(v) || v.pricing, VERIFY_LABEL[v.verification] || v.verification, v.score.total]))), '')
    out.push('Notes on each:', '')
    for (const v of direct) if (note(v)) out.push('- **' + cell(v.name) + '.** ' + cell(note(v)))
    out.push('')
  }

  const sellTo = byClass('CUSTOMER_RIVAL_API').concat(byClass('CUSTOMER_RIVAL'))
  if (sellTo.length) {
    h2('Sell to, not against')
    out.push('Finished products built on this kind of data. An end user buys one of these instead of ' + F.own_name + ', and each of them needs the data from somewhere, so they are customers first. The ones that also sell the data can turn up as a rival.', '')
    out.push(table(['Vendor', 'Also sells the data', 'Who buys it', 'Pricing as published', 'Notes'], sellTo.map(v => [link(v), v.klass === 'CUSTOMER_RIVAL_API' ? 'yes' : v.sells_same_job === 'no' ? 'no' : 'unclear', v.primary_buyer, v.pricing, note(v)])), '')
  }

  const flank = byClass('SUBSTITUTE').concat(byClass('BUILD'))
  if (flank.length) {
    h2('Substitutes and build-it-yourself')
    out.push(table(['Vendor', 'Class', 'What it is', 'Pricing as published', 'Notes'], flank.map(v => [link(v), klassLabel(v.klass), v.offering || v.what_they_sell, v.pricing, note(v)])), '')
  }

  const adj = byClass('ADJACENT')
  if (adj.length) {
    h2('Not competitors for this use case')
    out.push(table(['Vendor', 'Why it comes up', 'Why it is not a competitor here'], adj.map(v => [link(v), F.named_on_page.some(x => norm(x) === norm(v.name)) ? 'Named on ' + F.own_name + "'s own page" : 'Looks similar', note(v) || v.what_they_sell])), '')
  }

  if (hasPanel) {
    h2('What AI engines say when a buyer asks')
    out.push('Buyers ask AI assistants which vendor to use, so the names the engines give are the competitors a buyer hears first. The orchestrator put ' + plural((panel.questions || []).length, 'buyer question') + ' to ' + listAnd(engineNames) + ' and got ' +
      plural(panel.total_answers, 'answer') + (panel.failed ? ' (' + plural(panel.failed, 'call') + ' failed and ' + (panel.failed === 1 ? 'is' : 'are') + ' left out)' : '') + '. **' + F.own_name + ' was named in ' + panel.own_named_in + ' of ' + panel.total_answers + '.**', '')
    const cols = engineIds.filter(e => answersBy[e])
    const row = t => [t.vendor, t.answers + ' of ' + panel.total_answers].concat(cols.map(e => (t.engines || {})[e] || 0)).concat([t.first || 0])
    out.push(table(['Vendor', 'Answers naming it'].concat(cols.map(e => (ENGINE[e] || e) + ' (of ' + answersBy[e] + ')')).concat(['Named first']), [row(ownRow)].concat(ranked.slice(0, 15).map(row))), '')
    if ((panel.questions || []).length) {
      out.push('The questions:', '')
      panel.questions.forEach((q, i) => out.push((i + 1) + '. ' + q))
      out.push('')
    }
    for (const o of panel.observations || []) out.push('- ' + o)
    out.push('')
  }

  if ((R.lane_notes || []).length) {
    h2('Market notes from the research')
    for (const x of R.lane_notes) if (!/, not found\]/.test(x)) out.push('- ' + x)
    out.push('')
  }

  if ((tree.open_questions || []).length) {
    h2('What the run could not settle')
    for (const o of tree.open_questions) out.push('- ' + o)
    out.push('')
  }

  out.push('## How this was produced, and how to run it again', '')
  out.push('1. **Frame.** The product page is read into a brief, a rubric and research lanes.')
  out.push('2. **Scout.** One agent per lane (' + R.plan.lanes.join(', ') + ') reads vendor sites.' + (R.plan.panel ? ' One more asks AI engines the buyer\'s questions.' : '') + (R.plan.internal ? ' A private lane reads the team\'s own call notes; it shapes emphasis and order only, and nothing from it is in these files.' : ''))
  out.push('3. **Verify.** ' + (R.plan.verify.length ? 'A second agent re-reads the strongest vendors in the direct lanes (' + R.plan.verify.join(', ') + ') and tries to refute each one.' : 'Skipped in this run.') + (reviewLine ? ' ' + reviewLine : ''))
  out.push('4. **Decide.** Code classifies every vendor with the rubric. One agent designs the deal tree, and code deletes any vendor name the scouts did not back with evidence.' + (editLine ? '\n5. **Correct.** ' + editLine : ''), '')
  out.push('Run it for another page with `/competition-tree <url>`. The orchestrator is `.claude/workflows/competition-decision-tree.js`; this file is written by `.claude/skills/competition-tree/render.mjs`.', '')
  out.push('## Caveats', '')
  out.push('- Every vendor fact comes from that vendor\'s own marketing, docs or pricing page on ' + prettyDate + '. Nothing was tested by calling a competitor\'s product. Re-check a price or a coverage list before quoting it to a prospect.')
  if (R.plan.verify.length) out.push('- "' + VERIFY_LABEL.unverifiable + '" means the second reader did not find the claim on the vendor\'s site. It does not mean the claim is false. "' + VERIFY_LABEL.not_checked + '" means no second reader looked.')
  if (hasPanel) out.push('- AI engine answers change from run to run. The counts above are one sample.')
  for (const p of R.problems || []) out.push('- Run note: ' + p)
  out.push('')
  return out.join('\n')
}

// ====================================================================== SVG trees
const esc = s => String(s == null ? '' : s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;')

// Approximate advance widths (Helvetica and Arial, in 1/1000 em), so labels can be wrapped without a browser.
const CW = {}
const setW = (chars, w) => { for (const c of chars) CW[c] = w }
setW(' !,./:;I[\\]ft', 278); setW("'", 191); setW('ijl', 222); setW('|', 260); setW('()-`r', 333); setW('{}', 334); setW('"', 355); setW('*', 389); setW('^', 469)
setW('Jcksvxyz', 500); setW('#$0123456789?L_abdeghnopqu', 556); setW('+<=>~', 584); setW('FTZ', 611); setW('&ABEKPSVXY', 667); setW('CDHNRUw', 722)
setW('GOQ', 778); setW('Mm', 833); setW('%', 889); setW('W', 944); setW('@', 1015)
const textW = (s, size, bold) => { let w = 0; for (const ch of String(s)) w += CW[ch] || 600; return (w * size * (bold ? 1.08 : 1)) / 1000 }
function wrapPx(s, max, size, bold) {
  const lines = []
  let cur = ''
  for (const w of String(s || '').split(/\s+/).filter(Boolean)) {
    const next = cur ? cur + ' ' + w : w
    if (cur && textW(next, size, bold) > max) { lines.push(cur); cur = w } else cur = next
  }
  if (cur) lines.push(cur)
  return lines
}

const FONT = "ui-sans-serif, -apple-system, BlinkMacSystemFont, 'SF Pro Display', 'Helvetica Neue', Arial, sans-serif"
const NW = 256, HG = 60, VG = 18, PAD = 10, PX = 14, TEXTW = NW - 2 * PX - 8

// spec: { root, questions: [{id, ask, options: [{label, goto}]}], leaves: [{id, title, sub, tag, route}], aria }
// Draws a left-to-right tree. A node reached by two paths is drawn once per path.
function drawTree(spec) {
  const Q = new Map(spec.questions.map(q => [q.id, q]))
  const L = new Map(spec.leaves.map(l => [l.id, l]))
  const expand = (id, label, col, trail) => {
    if (Q.has(id)) {
      const q = Q.get(id)
      const next = new Set(trail).add(id)
      return { kind: 'q', ref: q, label, col, kids: q.options.filter(o => !next.has(o.goto) && (Q.has(o.goto) || L.has(o.goto))).map(o => expand(o.goto, o.label, col + 1, next)) }
    }
    return { kind: 'l', ref: L.get(id), label, col, kids: [] }
  }
  const rootNode = expand(spec.root, 'Start here', 0, new Set())
  const all = []
  const measure = n => {
    all.push(n)
    n.band = wrapPx(n.label, TEXTW, 11.5, true)
    n.bandH = n.band.length * 14 + 10
    if (n.kind === 'q') {
      n.body = wrapPx(n.ref.ask, TEXTW, 13, true)
      n.h = n.bandH + n.body.length * 17 + 20
    } else {
      n.title = wrapPx(n.ref.title, TEXTW, 13, true)
      n.sub = n.ref.sub ? wrapPx(n.ref.sub, TEXTW, 12, false) : []
      n.h = n.bandH + 22 + n.title.length * 17 + (n.sub.length ? 1 + n.sub.length * 15 : 0) + 13
    }
    n.kids.forEach(measure)
  }
  measure(rootNode)

  let cursor = PAD
  const colBottom = {}
  const place = n => {
    n.kids.forEach(place)
    if (n.kids.length) {
      const a = n.kids[0], b = n.kids[n.kids.length - 1]
      n.y = (a.y + a.h / 2 + b.y + b.h / 2) / 2 - n.h / 2
    } else {
      n.y = cursor
    }
    if (colBottom[n.col] != null && n.y < colBottom[n.col]) n.y = colBottom[n.col]
    n.y = Math.max(PAD, Math.round(n.y))
    colBottom[n.col] = n.y + n.h + VG
    if (!n.kids.length) cursor = n.y + n.h + VG
    n.x = PAD + n.col * (NW + HG)
  }
  place(rootNode)

  const cols = Math.max(...all.map(n => n.col)) + 1
  const W = PAD * 2 + cols * NW + (cols - 1) * HG
  const H = Math.max(...all.map(n => n.y + n.h)) + PAD
  const p = []
  p.push('<svg viewBox="0 0 ' + W + ' ' + H + '" width="' + W + '" height="' + H + '" style="max-width:' + W + 'px;min-width:' + Math.round(W * 0.8) + 'px" role="img" aria-label="' + esc(spec.aria) + '" font-family="' + FONT + '">')
  const INK = '#0F172A', LINE = '#94A3B8'
  for (const n of all) {
    const x1 = n.x + NW, y1 = n.y + n.h / 2
    for (const k of n.kids) {
      const x2 = k.x, y2 = k.y + k.h / 2, xm = x1 + HG / 2
      let d
      if (Math.abs(y2 - y1) < 1) d = 'M' + x1 + ' ' + y1 + ' H' + (x2 - 7)
      else {
        const r = Math.min(8, Math.abs(y2 - y1) / 2), s = y2 > y1 ? 1 : -1
        d = 'M' + x1 + ' ' + y1 + ' H' + (xm - r) + ' Q' + xm + ' ' + y1 + ' ' + xm + ' ' + (y1 + s * r) + ' V' + (y2 - s * r) + ' Q' + xm + ' ' + y2 + ' ' + (xm + r) + ' ' + y2 + ' H' + (x2 - 7)
      }
      p.push('<path d="' + d + '" fill="none" stroke="' + LINE + '" stroke-width="1.5"/>')
      p.push('<polygon points="' + (x2 - 8) + ',' + (y2 - 4) + ' ' + x2 + ',' + y2 + ' ' + (x2 - 8) + ',' + (y2 + 4) + '" fill="' + LINE + '"/>')
    }
  }
  for (const n of all) {
    const x = n.x, y = n.y, r = 10, top = y + n.bandH
    const route = n.kind === 'l' ? ROUTE[n.ref.route] || ROUTE.walk : null
    const isRoot = n === rootNode
    p.push('<rect x="' + x + '" y="' + y + '" width="' + NW + '" height="' + n.h + '" rx="' + r + '" fill="' + (route ? route.tint : '#FFFFFF') + '"/>')
    // the strip across the top carries the answer that leads to this box
    p.push('<path d="M' + x + ' ' + top + ' V' + (y + r) + ' Q' + x + ' ' + y + ' ' + (x + r) + ' ' + y + ' H' + (x + NW - r) + ' Q' + (x + NW) + ' ' + y + ' ' + (x + NW) + ' ' + (y + r) + ' V' + top + ' Z" fill="' + (isRoot ? INK : '#E8EDF3') + '"/>')
    n.band.forEach((t, i) => p.push('<text x="' + (x + PX) + '" y="' + (y + 16 + i * 14) + '" font-size="11.5" font-weight="600" fill="' + (isRoot ? '#FFFFFF' : '#475569') + '">' + esc(t) + '</text>'))
    if (n.kind === 'q') {
      n.body.forEach((t, i) => p.push('<text x="' + (x + PX) + '" y="' + (top + 23 + i * 17) + '" font-size="13" font-weight="600" fill="' + INK + '">' + esc(t) + '</text>'))
    } else {
      p.push('<rect x="' + (x + 5) + '" y="' + (top + 8) + '" width="3.5" height="' + (n.h - n.bandH - 16) + '" rx="1.75" fill="' + route.color + '"/>')
      let ty = top + 22
      n.title.forEach(t => { p.push('<text x="' + (x + PX + 4) + '" y="' + ty + '" font-size="13" font-weight="700" fill="' + INK + '">' + esc(t) + '</text>'); ty += 17 })
      if (n.sub.length) { ty += 1; n.sub.forEach(t => { p.push('<text x="' + (x + PX + 4) + '" y="' + ty + '" font-size="12" fill="#334155">' + esc(t) + '</text>'); ty += 15 }) }
      p.push('<text x="' + (x + PX + 4) + '" y="' + (ty + 3) + '" font-size="10.5" font-weight="700" letter-spacing="0.5" fill="' + route.color + '">' + esc(String(n.ref.tag || route.label).toUpperCase()) + '</text>')
    }
    p.push('<rect x="' + x + '" y="' + y + '" width="' + NW + '" height="' + n.h + '" rx="' + r + '" fill="none" stroke="' + (route ? route.color : isRoot ? INK : '#64748B') + '" stroke-width="' + (isRoot ? 1.75 : 1.25) + '"/>')
  }
  p.push('</svg>')
  return { svg: p.join(''), cols, leaves: all.filter(n => n.kind === 'l').length }
}

const topNames = (names, n) => (names.length <= n ? names.join(', ') : names.slice(0, n).join(', ') + ' +' + (names.length - n) + ' more')
const dealTreeSpec = {
  root: tree.root,
  questions: tree.questions,
  leaves: tree.leaves.map(l => ({ id: l.id, title: l.title, sub: topNames(l.competitors || [], 4), route: l.route })),
  aria: 'Decision tree for who ' + F.own_name + ' is up against in a deal. ' + tree.one_line_answer,
}
const rubricTree = R.rubric_tree || null
const rubricSpec = rubricTree && {
  root: rubricTree.root,
  questions: rubricTree.questions,
  leaves: rubricTree.leaves.map(l => {
    const names = byClass(l.id).map(v => v.name)
    return { id: l.id, title: l.title, sub: names.length ? plural(names.length, 'vendor') + ': ' + topNames(names, 3) : 'None found in this run', tag: l.tag, route: l.route }
  }),
  aria: 'The rule that decides whether a vendor is a direct competitor, a substitute, a customer or not a competitor.',
}

// ====================================================================== decision-tree.html
function html() {
  const pill = (text, route) => '<span class="pill" style="--c:' + ROUTE[route].color + ';--t:' + ROUTE[route].tint + '">' + esc(text) + '</span>'
  const chips = CLASS_ORDER.filter(count).map(k => '<span class="stat">' + esc(klassLabel(k)) + ' <b>' + count(k) + '</b></span>').join('')
  const routesUsed = Object.keys(ROUTE).filter(r => tree.leaves.some(l => l.route === r))
  const legend = routes => '<ul class="legend">' + routes.map(r => '<li><i style="background:' + ROUTE[r].color + '"></i>' + esc(ROUTE[r].label) + '</li>').join('') + '<li><i class="strip"></i>Grey strip: the answer that leads to the box</li></ul>'
  const deal = drawTree(dealTreeSpec)
  const rubric = rubricSpec ? drawTree(rubricSpec) : null

  const leafCards = tree.leaves.map(l => {
    const r = ROUTE[l.route]
    return '<article class="leaf" id="leaf-' + esc(l.id) + '" style="--c:' + r.color + ';--t:' + r.tint + '">' +
      '<header><h4>' + esc(l.title) + '</h4>' + pill(r.label, l.route) + '</header>' +
      '<p class="path">' + esc(pathTo(l.id)) + '</p>' +
      ((l.competitors || []).length ? '<p class="who">' + l.competitors.map(c => '<span>' + esc(c) + '</span>').join('') + '</p>' : '') +
      '<dl>' +
      (l.why_they_win ? '<dt>Why they win</dt><dd>' + esc(l.why_they_win) + '</dd>' : '') +
      '<dt>How to win</dt><dd>' + esc(l.how_we_win) + '</dd>' +
      (l.proof_to_bring ? '<dt>Proof to bring</dt><dd>' + esc(l.proof_to_bring) + '</dd>' : '') +
      (l.watch_out ? '<dt>Watch out</dt><dd>' + esc(l.watch_out) + '</dd>' : '') +
      '</dl></article>'
  }).join('')

  const vendorRows = vendors.map(v => {
    const src = sources(v).slice(0, 4).map((u, i) => '<a href="' + esc(u) + '" title="' + esc(u) + '">' + (i + 1) + '</a>').join(' ')
    const long = note(v).length > 230 || String(v.pricing || '').length > 130 || String(v.offering || '').length > 120
    return '<tr data-class="' + v.klass + '">' +
      '<td class="name">' + (v.url ? '<a href="' + esc(v.url) + '">' + esc(v.name) + '</a>' : esc(v.name)) + '<small class="clip">' + esc(v.offering || '') + '</small></td>' +
      '<td>' + pill(klassLabel(v.klass), CLASS_ROUTE[v.klass]) + '</td>' +
      '<td class="cov">' + (covered(v).length ? '<b>' + covered(v).length + '/' + F.coverage_units.length + '</b> ' + esc(covered(v).join(', ')) : '<span class="dim">none listed</span>') + (beyond(v).length ? '<small class="clip">also ' + esc(beyond(v).join(', ')) + '</small>' : '') + ((v.coverage_first_read_only || []).length ? '<small class="clip">first read also found: ' + esc(v.coverage_first_read_only.join(', ')) + '</small>' : '') + '</td>' +
      '<td class="price">' + (price(v) ? '<b>' + esc(price(v)) + '</b>' : '<span class="dim">not worked out</span>') + (v.pricing ? '<small class="clip">' + esc(v.pricing) + '</small>' : '') + '</td>' +
      '<td class="chk">' + esc(VERIFY_LABEL[v.verification] || v.verification) + (src ? '<small class="src">Sources ' + src + '</small>' : '') + '</td>' +
      '<td class="note"><span class="clip">' + esc(note(v)) + '</span>' + (long ? '<button type="button" class="more" aria-expanded="false">Show all</button>' : '') + '</td></tr>'
  }).join('')
  const filterBtns = ['ALL'].concat(CLASS_ORDER.filter(count)).map((k, i) =>
    '<button type="button" class="chip' + (i === 0 ? ' on' : '') + '" data-filter="' + k + '" aria-pressed="' + (i === 0) + '">' + (k === 'ALL' ? 'All ' + vendors.length : esc(klassLabel(k)) + ' ' + count(k)) + '</button>').join('')

  let engines = ''
  if (hasPanel) {
    const cols = engineIds.filter(e => answersBy[e])
    const shade = (v, of) => (v ? 'background:rgba(29,78,216,' + (0.1 + 0.5 * (v / of)).toFixed(2) + ')' : '')
    const row = (t, own) => '<tr' + (own ? ' class="own"' : '') + '><th scope="row">' + esc(t.vendor) + '</th>' +
      '<td class="num tot"><b>' + t.answers + '</b> of ' + panel.total_answers + '</td>' +
      cols.map(e => { const v = (t.engines || {})[e] || 0; return '<td class="num heat" style="' + shade(v, answersBy[e]) + '">' + v + '</td>' }).join('') +
      '<td class="num">' + (t.first || 0) + '</td></tr>'
    engines = '<section id="engines" class="card">' +
      '<h2>What AI engines say when a buyer asks</h2>' +
      '<p class="lede">Buyers ask AI assistants which vendor to use, so the names the engines give are the competitors a buyer hears first. ' + plural((panel.questions || []).length, 'buyer question') + ' went to ' + esc(listAnd(engineNames)) + ' through ' + esc(F.own_name) + '\'s own API. ' +
      plural(panel.total_answers, 'answer') + ' came back' + (panel.failed ? ' and ' + plural(panel.failed, 'call') + ' failed' : '') + '.</p>' +
      '<p class="callout' + (panel.own_named_in ? '' : ' bad') + '"><b>' + esc(F.own_name) + ' was named in ' + panel.own_named_in + ' of ' + panel.total_answers + ' answers.</b></p>' +
      '<div class="tablewrap"><table class="matrix"><thead><tr><th>Vendor</th><th>Answers naming it</th>' + cols.map(e => '<th>' + esc(ENGINE[e] || e) + '<small>of ' + answersBy[e] + '</small></th>').join('') + '<th>Named first</th></tr></thead><tbody>' +
      row(ownRow, true) + ranked.slice(0, 14).map(t => row(t, false)).join('') + '</tbody></table></div>' +
      ((panel.questions || []).length ? '<details><summary>The ' + plural(panel.questions.length, 'question') + ' asked</summary><ol class="plain">' + panel.questions.map(q => '<li>' + esc(q) + '</li>').join('') + '</ol></details>' : '') +
      ((panel.observations || []).length ? '<h3>What the answers show</h3><ul class="plain measure">' + panel.observations.map(o => '<li>' + esc(o) + '</li>').join('') + '</ul>' : '') +
      '</section>'
  }

  const rules = CLASS_ORDER.map(k => '<tr><td>' + pill(klassLabel(k), CLASS_ROUTE[k]) + '</td><td class="num">' + count(k) + '</td><td>' + esc(R.classes[k].play) + '</td></tr>').join('')
  const shortlist = (tree.shortlist || []).map((s, i) => '<li><span class="rank">' + (i + 1) + '</span><div><b>' + esc(s.name) + '</b><p>' + esc(s.why) + '</p><p class="move">' + esc(s.action) + '</p></div></li>').join('')
  const openItems = (tree.open_questions || []).concat((tree.rubric_exceptions || []).map(x => 'Disagreement with the rubric: ' + x)).concat((R.problems || []).map(x => 'Run note: ' + x))
  const marketNotes = (R.lane_notes || []).filter(x => !/, not found\]/.test(x))
  const walkerData = JSON.stringify({
    root: tree.root,
    questions: tree.questions,
    leaves: tree.leaves.map(l => ({ id: l.id, title: l.title, route: l.route, competitors: l.competitors || [], why: l.why_they_win || '', how: l.how_we_win || '', proof: l.proof_to_bring || '', watch: l.watch_out || '' })),
    routes: ROUTE,
  }).replace(/</g, '\\u003c')

  return `<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>${esc(product || F.own_name)} Competition Tree</title>
<style>
:root{
  /* Anakin dashboard design system v2.1, light only by design. Layout: brand bar, a midnight band that states the answer, then one column of cards with the tree first. */
  --bg:#F9FAFB; --surface:#FFFFFF; --text:#0F172A; --muted:#64748B; --border:#E2E8F0;
  --accent:#1D4ED8; --danger:#B91C1C; --midnight:#1F2937;
  --font:ui-sans-serif,-apple-system,BlinkMacSystemFont,"SF Pro Display","Helvetica Neue",Arial,sans-serif;
  color-scheme:light;
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--text);font-family:var(--font);font-size:15px;line-height:1.55;-webkit-font-smoothing:antialiased}
a{color:var(--accent);text-decoration:none}a:hover{text-decoration:underline}
:focus-visible{outline:2px solid var(--accent);outline-offset:2px;border-radius:6px}
.wrap{max-width:1440px;margin:0 auto;padding:0 24px}
.brand{background:var(--surface);border-bottom:1px solid var(--border)}
.brand .wrap{display:flex;justify-content:space-between;align-items:center;gap:16px;padding-top:14px;padding-bottom:14px}
.brand .ctx{font-size:12px;letter-spacing:.5px;text-transform:uppercase;color:var(--muted);font-weight:600}
.logo{text-align:right;line-height:1.1}
.logo b{display:block;font-size:28px;font-weight:700;color:var(--accent);letter-spacing:.5px}
.logo span{font-size:11px;color:var(--muted)}
.hero{background:linear-gradient(135deg,#1F2937,#0F172A);color:#fff}
.hero .wrap{padding-top:40px;padding-bottom:36px}
.hero .src{font-size:12px;letter-spacing:.5px;text-transform:uppercase;color:#94A3B8;font-weight:600;margin:0 0 10px}
.hero h1{font-size:40px;letter-spacing:-1.2px;line-height:1.1;margin:0 0 14px;font-weight:700;text-wrap:balance}
.hero .answer{font-size:19px;line-height:1.5;max-width:70ch;margin:0;color:#E2E8F0}
.stats{display:flex;flex-wrap:wrap;gap:10px;margin-top:24px}
.stat{font-size:13px;color:#CBD5E1;border:1px solid #334155;border-radius:999px;padding:5px 12px}
.stat b{color:#fff;font-variant-numeric:tabular-nums}
nav.tabs{position:sticky;top:0;z-index:5;background:rgba(249,250,251,.94);backdrop-filter:blur(6px);border-bottom:1px solid var(--border)}
nav.tabs .wrap{display:flex;gap:4px;overflow-x:auto;padding-top:8px;padding-bottom:8px}
nav.tabs a{flex:none;font-size:13px;font-weight:600;color:var(--muted);padding:7px 12px;border-radius:999px}
nav.tabs a:hover{background:#EEF2FF;color:var(--accent);text-decoration:none}
main{display:flex;flex-direction:column;gap:32px;padding:32px 0 56px}
section{scroll-margin-top:60px;min-width:0}
.card{background:var(--surface);border:1px solid var(--border);border-radius:24px;padding:24px}
h2{font-size:24px;font-weight:600;letter-spacing:-.4px;margin:0 0 6px;text-wrap:balance}
h3{font-size:16px;font-weight:600;margin:0 0 10px}
.lede{color:var(--muted);margin:0 0 20px;max-width:75ch}
.measure{max-width:80ch}
.pill{display:inline-block;font-size:11px;font-weight:700;letter-spacing:.4px;text-transform:uppercase;color:var(--c);background:var(--t);border:1px solid var(--c);border-radius:999px;padding:2px 9px;white-space:nowrap}
/* walker */
.walker{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,1fr);gap:20px;align-items:start}
.step{border:1px solid var(--border);border-radius:16px;padding:22px;background:#FBFDFF}
.step .k{font-size:12px;letter-spacing:.5px;text-transform:uppercase;color:var(--muted);font-weight:600;margin:0 0 8px}
.step .q{font-size:21px;font-weight:600;line-height:1.3;margin:0 0 6px;text-wrap:balance}
.step .why{color:var(--muted);margin:0 0 16px;max-width:65ch}
.opts{display:flex;flex-direction:column;gap:10px;margin-top:14px}
.opts button{font:inherit;font-weight:600;text-align:left;color:var(--text);background:var(--surface);border:1px solid #CBD5E1;border-radius:12px;padding:12px 14px;cursor:pointer;display:flex;justify-content:space-between;gap:12px;align-items:center}
.opts button::after{content:"\\2192";color:var(--accent);font-weight:700}
.opts button:hover{border-color:var(--accent);background:#EFF6FF}
.trail{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:8px}
.trail li{font-size:13px;color:var(--muted);border-left:2px solid var(--border);padding:2px 0 2px 12px}
.trail li b{display:block;color:var(--text);font-weight:600}
.trail .empty{border:0;padding:0}
.result{border:1px solid var(--c);background:var(--t);border-radius:16px;padding:20px}
.result h3{font-size:20px;margin:10px 0 10px;text-wrap:balance}
.result .who{margin:0 0 6px}
.result dl{margin:0}
.result dt,.leaf dt{font-size:11px;letter-spacing:.5px;text-transform:uppercase;color:#475569;font-weight:700;margin-top:12px}
.result dd,.leaf dd{margin:2px 0 0;font-size:14px;max-width:70ch}
.ghost{font:inherit;font-size:13px;font-weight:600;color:var(--accent);background:var(--surface);border:1px solid var(--border);border-radius:999px;padding:6px 12px;cursor:pointer;margin-top:16px}
.ghost:hover{border-color:var(--accent)}
.who{display:flex;flex-wrap:wrap;gap:6px}
.who span{font-size:12.5px;font-weight:600;background:var(--surface);border:1px solid var(--border);border-radius:8px;padding:3px 8px}
/* trees */
figure{margin:0}
.scroll{overflow-x:auto;border:1px solid var(--border);border-radius:16px;background:#FCFCFD;padding:10px}
.scroll svg{display:block;width:100%;height:auto;margin:0 auto}
.legend{list-style:none;display:flex;flex-wrap:wrap;gap:6px 18px;margin:12px 0 0;padding:0;font-size:13px;color:var(--muted)}
.legend li{display:flex;align-items:center;gap:7px}
.legend i{width:10px;height:10px;border-radius:3px;flex:none}
.legend i.strip{width:18px;height:8px;background:#E8EDF3;border:1px solid #CBD5E1}
figcaption{font-size:13px;color:var(--muted);margin-top:8px;max-width:90ch}
.leaves{display:grid;grid-template-columns:repeat(auto-fill,minmax(330px,1fr));gap:20px;margin-top:28px}
.leaf{border:1px solid var(--border);border-top:4px solid var(--c);border-radius:16px;padding:18px;background:var(--surface);scroll-margin-top:70px}
.leaf header{display:flex;justify-content:space-between;gap:10px;align-items:flex-start}
.leaf h4{font-size:15.5px;margin:0;line-height:1.3}
.leaf .path{font-size:12.5px;color:var(--muted);margin:8px 0 10px}
.leaf dl{margin:12px 0 0}
/* shortlist */
.short{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:20px}
.short li{display:flex;gap:12px;border:1px solid var(--border);border-radius:16px;padding:16px}
.short .rank{flex:none;width:28px;height:28px;border-radius:50%;background:var(--midnight);color:#fff;font-weight:700;font-size:13px;display:grid;place-items:center;font-variant-numeric:tabular-nums}
.short p{margin:4px 0 0;font-size:13.5px;color:#334155}
.short .move{color:var(--accent);font-weight:600}
/* tables */
.chips{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:14px}
.chip{font:inherit;font-size:13px;font-weight:600;color:var(--muted);background:var(--surface);border:1px solid var(--border);border-radius:999px;padding:6px 12px;cursor:pointer}
.chip:hover{border-color:var(--accent);color:var(--accent)}
.chip.on{background:var(--midnight);color:#fff;border-color:var(--midnight)}
.tablewrap{overflow-x:auto}
table{border-collapse:collapse;width:100%;font-size:13.5px}
th{text-align:left;font-size:12px;letter-spacing:.5px;text-transform:uppercase;color:var(--muted);font-weight:600;padding:8px 10px;border-bottom:1px solid var(--border);white-space:nowrap}
th small{display:block;text-transform:none;letter-spacing:0;font-weight:400}
td{padding:10px;border-bottom:1px solid #EEF2F6;vertical-align:top}
td small{display:block;color:var(--muted);font-size:12px;margin-top:2px}
td.name{font-weight:600;min-width:150px;max-width:220px}td.name small{font-weight:400}
td.num{font-variant-numeric:tabular-nums;white-space:nowrap}
td.cov{min-width:190px;max-width:260px}
td.price{min-width:200px;max-width:300px;font-variant-numeric:tabular-nums}
td.chk{min-width:130px}
td.note{color:#334155;min-width:300px;max-width:520px}
td small.src a{margin-right:4px;font-weight:600}
#vt tr:not(.open) .clip{display:-webkit-box;-webkit-box-orient:vertical;-webkit-line-clamp:3;overflow:hidden}
#vt tr:not(.open) td.note .clip{-webkit-line-clamp:4}
.more{font:inherit;font-size:12px;font-weight:600;color:var(--accent);background:none;border:0;padding:0;margin-top:4px;cursor:pointer;display:block}
.more:hover{text-decoration:underline}
.dim{color:var(--muted)}
.matrix{max-width:980px}
.matrix th[scope=row]{text-transform:none;letter-spacing:0;font-size:13.5px;color:var(--text);font-weight:600;border-bottom:1px solid #EEF2F6}
.matrix td{text-align:right}.matrix thead th:not(:first-child){text-align:right}
.matrix td.heat{min-width:74px}
.matrix tr.own th,.matrix tr.own td{border-bottom:2px solid var(--text);background:#F8FAFC}
.callout{border-left:4px solid var(--accent);background:#EFF6FF;border-radius:0 12px 12px 0;padding:12px 16px;margin:0 0 18px;max-width:760px}
.callout.bad{border-left-color:var(--danger);background:#FEF2F2}
details{margin-top:16px}summary{cursor:pointer;font-weight:600;color:var(--accent);font-size:14px}
#engines h3{margin-top:22px}
.two{display:grid;grid-template-columns:repeat(auto-fit,minmax(320px,1fr));gap:24px}
ul.plain,ol.plain{margin:8px 0 0;padding-left:20px}.plain li{margin:6px 0}
.notes li{font-size:13.5px;color:#334155;overflow-wrap:anywhere}
footer{color:var(--muted);font-size:12.5px;padding-bottom:40px}
@media (max-width:860px){.walker{grid-template-columns:1fr}.hero h1{font-size:30px}.card{padding:18px;border-radius:18px}.wrap{padding:0 16px}}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
</style>
</head>
<body>
<div class="brand"><div class="wrap">
  <span class="ctx">Competition map${product ? ' · ' + esc(product) : ''}</span>
  <div class="logo"><b>${esc(F.own_name.toUpperCase())}</b>${norm(F.own_name) === 'anakin' ? '<span>Business Intelligence and Insights Platform</span>' : ''}</div>
</div></div>
<header class="hero"><div class="wrap">
  <p class="src">${esc(pageLabel ? pageLabel + ' · ' : '')}researched ${esc(prettyDate)}</p>
  <h1>Who is the competition?</h1>
  <p class="answer">${esc(tree.one_line_answer)}</p>
  <div class="stats">${chips}</div>
</div></header>
<nav class="tabs" aria-label="Sections"><div class="wrap">
  <a href="#walk">Walk the tree</a><a href="#tree">Whole tree</a>${shortlist ? '<a href="#battlecards">Battlecards</a>' : ''}<a href="#vendors">Vendors</a>${engines ? '<a href="#engines">AI engines</a>' : ''}<a href="#rubric">Rubric</a><a href="#method">Method</a>
</div></nav>
<div class="wrap"><main>

<section id="walk" class="card">
  <h2>Walk the tree</h2>
  <p class="lede">Answer as the buyer would. Each path ends in the competitors you will meet and the move to make.</p>
  <div class="walker">
    <div id="stage"></div>
    <div><h3>Your path</h3><ol class="trail" id="trail"></ol></div>
  </div>
</section>

<section id="tree" class="card">
  <h2>The whole tree</h2>
  <p class="lede">Read left to right. Each coloured box is an outcome: the competitors in that kind of deal and the move it calls for.</p>
  <figure><div class="scroll">${deal.svg}</div>
  ${legend(routesUsed)}
  <figcaption>${plural(tree.questions.length, 'question')} sort a deal into ${plural(tree.leaves.length, 'outcome')}. Boxes show up to four competitors; the cards below list all of them with the play.</figcaption></figure>
  <div class="leaves">${leafCards}</div>
</section>

${shortlist ? '<section id="battlecards" class="card"><h2>Who deserves a battlecard</h2><p class="lede">The vendors a seller will meet most, in priority order.</p><ol class="short">' + shortlist + '</ol></section>' : ''}

<section id="vendors" class="card">
  <h2>Every vendor, classified</h2>
  <p class="lede">${plural(vendors.length, 'vendor')} read on their own sites. Coverage counts the ${F.coverage_units.length} units on ${esc(F.own_name)}'s page. The bold price is USD per ${esc(F.own_price.unit)} at about $500 a month of spend, where the vendor publishes enough to work it out (${esc(F.own_name)}: $${F.own_price.usd_per_unit.toFixed(2)}). Long rows are cut short; use Show all to read the rest.</p>
  <div class="chips" role="group" aria-label="Filter by class">${filterBtns}</div>
  <div class="tablewrap"><table id="vt"><thead><tr><th>Vendor</th><th>Class</th><th>Covers</th><th>Price</th><th>Checked</th><th>Notes</th></tr></thead><tbody>${vendorRows}</tbody></table></div>
</section>

${engines}

<section id="rubric" class="card">
  <h2>How a vendor gets its class</h2>
  <p class="lede">This rule runs in code on every vendor, so the same evidence always gives the same class.</p>
  ${rubric ? '<figure><div class="scroll">' + rubric.svg + '</div><figcaption>For this product, the same kind of product means ' + esc(F.rubric.same_form) + '. The same way means ' + esc(F.rubric.method_same) + '. An approximation means ' + esc(F.rubric.method_approx) + '.</figcaption></figure>' : ''}
  <div class="tablewrap" style="margin-top:20px"><table><thead><tr><th>Class</th><th>Vendors</th><th>What to do</th></tr></thead><tbody>${rules}</tbody></table></div>
</section>

<section id="method" class="card">
  <h2>Method and limits</h2>
  <div class="two">
    <div><h3>How this was produced</h3><ul class="plain">
      <li>${plural(R.plan.agents, 'agent')}: one per research lane (${esc(R.plan.lanes.join(', '))})${R.plan.verify.length ? ', a second reader for the direct lanes' : ''}${R.plan.panel ? ', an AI-engine panel' : ''}${R.plan.internal ? ', a private lane over the team\'s own call notes' : ''}, and one decision step.</li>
      ${R.plan.internal ? '<li>The private lane shaped emphasis and order only. Nothing from it is quoted on this page.</li>' : ''}
      <li>Vendor facts were read on each vendor's own site on ${esc(prettyDate)}. Nothing was tested by calling a competitor's product.</li>
      ${reviewLine ? '<li>' + esc(reviewLine) + '</li>' : ''}
      <li>The decision step may only name vendors the research backed. Code deletes any other name.</li>
      ${editLine ? '<li>' + esc(editLine) + '</li>' : ''}
      <li>Re-check a price or a coverage list before quoting it to a prospect.</li>
    </ul></div>
    <div><h3>What it could not settle</h3><ul class="plain">${openItems.map(o => '<li>' + esc(o) + '</li>').join('') || '<li>Nothing flagged.</li>'}</ul></div>
  </div>
  ${marketNotes.length ? '<details><summary>' + plural(marketNotes.length, 'market note') + ' from the research, with sources</summary><ul class="plain notes">' + marketNotes.map(x => '<li>' + esc(x) + '</li>').join('') + '</ul></details>' : ''}
</section>

</main>
<footer>Built by the competition-decision-tree orchestrator.${hasPanel ? ' AI engine answers change from run to run; the counts above are one sample.' : ''}</footer>
</div>
<script type="application/json" id="data">${walkerData}</script>
<script>
(function(){
  var D = JSON.parse(document.getElementById('data').textContent);
  var Q = {}, L = {}; D.questions.forEach(function(q){Q[q.id]=q}); D.leaves.forEach(function(l){L[l.id]=l});
  var stage = document.getElementById('stage'), trail = document.getElementById('trail'), path = [];
  function el(tag, cls, text){ var e = document.createElement(tag); if(cls) e.className = cls; if(text != null) e.textContent = text; return e }
  function pair(dl, k, v){ if(!v) return; dl.appendChild(el('dt', null, k)); dl.appendChild(el('dd', null, v)) }
  function draw(id){
    stage.textContent = ''; trail.textContent = '';
    if(!path.length){ trail.appendChild(el('li','empty','No answers yet. Pick one on the left.')) }
    path.forEach(function(p){ var li = el('li', null, p.q); li.appendChild(el('b', null, p.a)); trail.appendChild(li) });
    if(Q[id]){
      var q = Q[id], box = el('div','step');
      box.appendChild(el('p','k','Question ' + (path.length + 1)));
      box.appendChild(el('p','q', q.ask));
      if(q.why) box.appendChild(el('p','why', q.why));
      var opts = el('div','opts');
      q.options.forEach(function(o){ var b = el('button', null, o.label); b.type = 'button'; b.addEventListener('click', function(){ path.push({q:q.ask, a:o.label}); draw(o.goto) }); opts.appendChild(b) });
      box.appendChild(opts);
      if(path.length){ var back = el('button','ghost','Start over'); back.type = 'button'; back.addEventListener('click', reset); box.appendChild(back) }
      stage.appendChild(box);
    } else if(L[id]){
      var l = L[id], r = D.routes[l.route] || D.routes.walk, res = el('div','result');
      res.style.setProperty('--c', r.color); res.style.setProperty('--t', r.tint);
      var pill = el('span','pill', r.label); pill.style.setProperty('--c', r.color); pill.style.setProperty('--t', '#fff'); res.appendChild(pill);
      res.appendChild(el('h3', null, l.title));
      if(l.competitors.length){ var who = el('p','who'); l.competitors.forEach(function(c){ who.appendChild(el('span', null, c)) }); res.appendChild(who) }
      var dl = el('dl'); pair(dl,'Why they win', l.why); pair(dl,'How to win', l.how); pair(dl,'Proof to bring', l.proof); pair(dl,'Watch out', l.watch); res.appendChild(dl);
      var again = el('button','ghost','Start over'); again.type = 'button'; again.addEventListener('click', reset); res.appendChild(again);
      stage.appendChild(res);
    }
  }
  function reset(){ path = []; draw(D.root) }
  reset();
  var chips = document.querySelectorAll('.chip'), rows = document.querySelectorAll('#vt tbody tr');
  document.querySelectorAll('#vt .more').forEach(function(b){ b.addEventListener('click', function(){
    var open = b.closest('tr').classList.toggle('open');
    b.textContent = open ? 'Show less' : 'Show all'; b.setAttribute('aria-expanded', open);
  }) });
  chips.forEach(function(c){ c.addEventListener('click', function(){
    chips.forEach(function(x){ x.classList.toggle('on', x === c); x.setAttribute('aria-pressed', x === c) });
    var f = c.getAttribute('data-filter');
    rows.forEach(function(r){ r.hidden = !(f === 'ALL' || r.getAttribute('data-class') === f) });
  }) });
})();
</script>
</body>
</html>
`
}

fs.mkdirSync(outDir, { recursive: true })
fs.writeFileSync(path.join(outDir, 'README.md'), readme())
fs.writeFileSync(path.join(outDir, 'competitors.csv'), R.csv)
fs.writeFileSync(path.join(outDir, 'decision-tree.html'), html())
fs.writeFileSync(path.join(outDir, 'result.public.json'), JSON.stringify(R, null, 1) + '\n')
console.log('wrote README.md, competitors.csv, decision-tree.html and result.public.json to ' + outDir + ' (' + plural(vendors.length, 'vendor') + ', ' + plural(tree.leaves.length, 'outcome') + ')')
