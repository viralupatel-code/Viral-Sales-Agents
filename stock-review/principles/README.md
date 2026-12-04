# Principle registry - rulebook

A principle is a belief about what makes a stock worth holding, written precisely enough that
it can be tested the same way every week. This folder is the single place those beliefs live.
Code does not contain thresholds or weights; it only evaluates what is written here.

| File | What it holds |
|---|---|
| `fundamental.yaml` | Is this still a business worth owning, at this price? |
| `technical.yaml` | Is the market agreeing, and is now the time to act? |
| `rejected.yaml` | Candidates that were considered and not adopted, and why |
| `COMPENDIUM.md` | Generated, readable view of all of the above. Do not edit by hand |

## Admission tests

A candidate becomes a principle only if it passes all six. One that fails is recorded in
`rejected.yaml` with the test it failed, so it is not proposed again without new information.

1. **Relevant** - it bears on the decision this framework serves: hold, add, trim or exit a
   stock *already owned*, looking weeks to months ahead. Stock-screening rules, intraday
   signals and macro views do not qualify.
2. **Testable** - it can be written as a rule over named metrics with explicit thresholds,
   or as a judgement with a stated list of evidence. "Good management" is not testable;
   "no promoter pledging, auditor change or related-party deal since last review" is.
3. **Data-backed** - every input is in `../data_catalog.yaml` with a source, a freshness limit
   and a stated behaviour when it is missing. If the data cannot be fetched by code, the
   principle is a `judgement` and names the evidence an analyst must find.
4. **Non-redundant** - it adds information the accepted set does not already carry. Two
   oscillators that say the same thing are one principle counted twice.
5. **Scoped** - it says which kinds of holding it applies to and is not evaluated outside that
   scope (debt against operating profit is not applied to lenders; no earnings multiple is applied to insurers).
6. **Attributed** - the idea traces to a named, checkable source: a book, a paper, a
   regulator's framework. Thresholds may be this framework's own calibration, but the idea
   may not be folklore.

## Roles

| Role | Effect | Evaluated by |
|---|---|---|
| `score` | Scores 0-100 and contributes its weight to the domain score | code |
| `gate` | A condition that must hold. Failing caps the domain at its worst bucket regardless of score | code |
| `flag` | An alert condition. Raises a note; with `attention: true` it puts the holding on next week's list | code |
| `judgement` | Cannot be computed. An analyst agent returns holds / weakened / violated with sourced evidence | agent |

## Schema

```yaml
- id: F-QUA-1                 # F- or T- prefix, unique, never reused
  name: Return on equity
  role: score                 # score | gate | flag | judgement
  applies_to: all             # all, or one or a list of: operating | lender | insurer | fund
  statement: "..."            # the belief, in one sentence
  source: "..."               # where the idea comes from
  # score only
  category: quality           # groups principles in the report
  weight: 10                  # relative weight inside the domain
  for_action: "..."           # what a bad reading means for the decision (score, gate)
  # score, gate, flag
  rule: {type: linear, metric: roe, bad: 0.08, good: 0.20}
  # flag only
  message: "overbought (RSI {rsi14:.0f})"
  attention: false
  # judgement only
  evidence: "..."             # what the analyst must look at
  if_violated: "..."          # what a 'violated' verdict does to the action
```

## Kinds of holding

`applies_to` selects by kind, because the same ratio means different things in different businesses.

| Kind | What it is | Detected from |
|---|---|---|
| `operating` | An ordinary company, including asset managers, exchanges and brokers | A balance sheet split into current and non-current |
| `lender` | Bank or NBFC | No such split |
| `insurer` | Life, general or health insurer | A line for policyholder benefits and claims |
| `fund` | ETF or fund | Only reliably by the `kind` column in `holdings.csv` |

Detection is a guess, and it misses some state-owned financiers and financial conglomerates. The
data checks question it where the source's industry label or the balance sheet points elsewhere;
the `kind` column in `holdings.csv` settles it.

A kind with no `score` principles in a domain is not scored there: its holdings are decided on
the judgement principles alone. That is deliberate. A thin or ill-fitting score is worse than none.

## Rule types

- `linear` - `{metric, bad, good}`. Score is 0 at `bad`, 100 at `good`, interpolated and
  clipped. Put the larger number in `bad` for lower-is-better metrics. Optional
  `nonpositive: worst` scores zero or negative values as 0 (a negative P/E is not cheap).
- `compare` - `{left, op, right}` with `op` one of `> >= < <= ==`; `left` and `right` are
  metric names or numbers. For a `score` it is 100 when true, 0 when false. For a `gate` it
  is the condition that must hold. For a `flag` it is the condition that raises the alert.

A rule whose metric is missing is "no data": it scores nothing, its weight is dropped, and
the domain's `coverage` falls. It is never treated as a pass or a fail.

Missing is not the same as meaningless. Where the inputs are present but the ratio has no
sensible value in the bad direction - a P/E on losses, growth of a continuing loss, a return on
equity that losses have consumed, debt against no operating profit - the metric takes a
worst-case value and the principle scores 0. Otherwise a troubled company would shed exactly the
principles it fails and be scored on the rest.

## How a domain score is built

1. Each applicable `score` principle with data gets 0-100.
2. Domain score = weighted average of those. Coverage = weight with data / applicable weight.
3. Verdict per principle: pass at 67 or more, fail at 33 or less, otherwise mixed.
4. Coverage below `policy.min_coverage` in `../config.yaml` makes the bucket `unknown`, and the
   action MANUAL REVIEW.
5. A failed `gate` caps the bucket at the worst one.

## Changing the registry

Use the `compile-principles` skill, or edit by hand and then run:

```bash
python stock-review/compile_principles.py
```

It refuses a registry that breaks the schema, references a metric the data catalogue does
not define, or leaves the catalogue and the code disagreeing. It prints the effective weight
mix and which datasets each principle depends on, and regenerates `COMPENDIUM.md`.

Every scorecard records the registry version it was produced with. When the version changes,
week-over-week score comparisons are suppressed for that run instead of raising false alarms.
