# Weekly stock review - orchestration framework

Answers one question every weekend: **which of my holdings need action next week, and what action?**

It is built as four layers, each derived from the one before it. Nothing downstream can use a
belief, a number or a rule that the layer above did not declare.

```
1  PRINCIPLES   what we believe makes a stock worth holding          principles/*.yaml
        |       every principle names the metrics it tests
        v
2  DATA         only what the principles need, with known gaps       data_catalog.yaml
        |       every holding becomes named metrics, or "no data"    review/data.py, metrics.py
        v
3  PROCESSING   evaluate -> aggregate -> decide -> judge -> challenge review/principles.py, decide.py
        |                                                            .claude/agents/
        v
4  RESULT       action sheet, with the trail behind every action     reports/<date>/
```

Code does the arithmetic; agents do the judgement. The same holding gets the same score every
time, and research effort is spent only on the holdings that are flagged.

## Layer 1 - Principles: how they are compiled

A principle is a belief written precisely enough to be tested the same way every week. They
live in [`principles/`](principles/) as data, not code; the full current set, readable, is in
[`principles/COMPENDIUM.md`](principles/COMPENDIUM.md).

| Role | What it does | Evaluated by |
|---|---|---|
| score | Scores 0-100 and carries a weight in the domain score | code |
| gate | Must hold; failing caps the domain at its worst bucket | code |
| flag | Raises an alert; some put the holding on next week's list | code |
| judgement | Cannot be computed; an analyst returns holds / weakened / violated with sources | agent |

A candidate is admitted only if it passes six tests: **relevant** to a hold / add / trim / exit
decision on a stock already owned; **testable** as a rule or as a judgement with named evidence;
**data-backed** by the catalogue; **non-redundant** with what is already accepted; **scoped** to the
kinds of holding it fits; and **attributed** to a checkable source. Candidates that fail are kept
in [`principles/rejected.yaml`](principles/rejected.yaml) with the reason.

The compile loop, run by the `compile-principles` skill:

```
scope the gaps -> researchers propose -> independent auditor screens against the six tests
   -> map each survivor to data -> validate -> show which actions change -> owner signs off
```

Principles apply by **kind** of holding, because a debt ratio means nothing for a bank:

| Kind | Fundamentals | How it is recognised |
|---|---|---|
| operating | Scored on quality, growth, strength, earnings quality, valuation | Reports a current / non-current balance sheet |
| lender | Scored on returns (on equity and on assets), growth and valuation, with a capital floor and a lender-health judgement | No current / non-current split |
| insurer | Not scored - judgement only | Reports policyholder benefits and claims |
| fund | Not scored - judgement only | Marked in `holdings.csv` |

The detected kind is a guess, printed for every holding. Where the source's industry label or the
shape of the balance sheet points elsewhere, the holding is MANUAL REVIEW until you confirm its
kind in the `kind` column of `holdings.csv` - a score from the wrong set of principles is worse than none.

## Layer 2 - Data: what is used, and what happens when it is missing

The data list is not chosen freely. It is exactly what the principles' rules read, declared in
[`data_catalog.yaml`](data_catalog.yaml) with a source, a reliability rating and a stated
behaviour when missing. `compile_principles.py` fails if a principle asks for a metric the
catalogue does not define, or if the catalogue and the code disagree.

| Dataset | Used for | Reliability |
|---|---|---|
| Daily prices, 2 years | All technical principles; price levels; valuation | High |
| Benchmark prices | Relative strength; the benchmark-trend flag; market backdrop | High |
| Annual statements, trailing income, share count | All fundamental principles | High availability; accuracy varies |
| Snapshot (the source's own ratios and industry label) | Cross-checking only - no principle depends on it | Intermittent |
| Event calendar | Earnings / ex-dividend inside the window | Intermittent; dates are estimates |
| `holdings.csv` | Position size, cost, thesis, kind | Yours to keep current |
| Previous scorecard | Week-over-week comparison | High |
| Web research by analysts | Judgement principles | Varies; every claim carries source and date |

Four rules govern the data:

1. **Missing is never guessed - and meaningless is not missing.** A metric without inputs is
   `no data`; its principle drops out and the score's `coverage` falls. Below half coverage the
   holding goes to MANUAL REVIEW. That includes the currency a company reports in, which for an
   ADR is not the one its shares trade in: it is read from the statements feed, and valuation is
   not scored without it. But a ratio whose inputs are there and which has no sensible value in
   the bad direction - a P/E on losses, growth of a continuing loss, a return on equity that
   losses have wiped out - scores zero, so a troubled company does not shed the principles it fails.
2. **Fundamentals come from the statements, not from pre-computed ratios**, so every number
   has a formula you can read in the catalogue and does not vanish when the snapshot is down.
   Operating profit is the middle of three readings of the source's lines, which keeps one-off
   gains and write-downs out of ROCE, interest cover and leverage.
3. **The numbers are tested.** A holding is marked `verify` when: statement-derived ROE or P/E
   differs materially from the source's own snapshot; prices are stale or statements old; the
   price history has a one-day move the size of a demerger or an unadjusted split; the
   share count is well above the last balance sheet's (a new issue or merger the statements
   predate); one-off items are large against the year's operating profit; debt could not be
   tested for interest cover; the detected kind looks wrong; or coverage is thin. A question
   that was not there last week puts the holding on the list once, for the analyst to settle
   from the company's filings.
4. **Like is compared with like.** If the principle set changed, or a principle lost its data,
   week-over-week score alerts are suppressed for that run instead of raising a false alarm.

## Layer 3 - Processing: from metrics to a proposed action

| Step | What happens | Where |
|---|---|---|
| 1. Evaluate | Each applicable principle is tested: pass, mixed, fail or no data, with the value as evidence | `review/principles.py` |
| 2. Aggregate | Weighted score per domain, plus coverage; scores become buckets (strong / neutral / weak, bullish / neutral / bearish) | `review/principles.py`, `config.yaml` |
| 3. Decide | The two buckets select a proposed action from the matrix below | `review/decide.py`, `config.yaml` |
| 4. Override | Your risk limits beat the matrix: hard stop, position cap | `config.yaml` |
| 5. Triage | A holding goes on the list if its action calls for a decision (anything but the three hold-and-let-run actions), a limit or gate fired, an event is near, a trend-change flag fired, a score moved, or a new doubt about its data appeared | `review/decide.py`, `config.yaml` |
| 6. Judge | For listed holdings only, analysts evaluate the judgement principles and settle data questions | `fundamental-analyst`, `technical-analyst` |
| 7. Challenge | A reviewer argues the other side of every proposal and checks the portfolio as a whole | `risk-reviewer` |

| Fundamentals \ Technicals | Bullish | Neutral | Bearish |
|---|---|---|---|
| **Strong** | HOLD / ADD ON DIPS | HOLD | HOLD - WATCH |
| **Neutral** | HOLD - TRAIL STOP | HOLD | TRIM |
| **Weak** | SELL INTO STRENGTH | TRIM | EXIT |

Fundamentals decide *whether* to own it; technicals decide *when* to act.

A **notch** is one step of a view - strong, neutral, weak, or bullish, neutral, bearish - and the
action is whatever the matrix then says. Two things move a view after the scores are in:

- **An analyst**, only by naming a judgement principle found violated: one notch per principle,
  two at most.
- **Next week's prices.** Each holding is given two levels. A weekly close below the ATR stop
  lowers the technical view a notch; a close above the 20-day high on above-average volume raises
  it one, unless the holding's benchmark is itself below its 200-day average. The report names
  the action each would lead to.

Risk overrides are yours alone to waive.

## Layer 4 - Result

Each run writes two files to `reports/<date>/`:

- **`report.md`** - the action sheet. A summary table of every holding (proposed action, both
  scores, data status, why it is listed), then per holding: the principles that failed with
  their values, flags, support / resistance / stop levels, and the two price levels for the
  week with the action each leads to. The full review appends the **final action sheet**: final action, what to do at what
  level, the principles that decided it, whether it differs from the model, and confidence.
- **`scorecard.json`** - the audit trail. Every principle's score and evidence for every
  holding, every metric, the data checks, and the principle-set version it was produced with.

## Running it

1. Replace the example rows in `holdings.csv`. Tickers are Yahoo Finance symbols: `RELIANCE.NS`
   (NSE), `500325.BO` (BSE), `AAPL` (US). `thesis` is one line on why you own it; it is tested
   every week. Leave `kind` blank unless the detected one is wrong.
2. Set your limits in `config.yaml`. The position cap, hard stop and matrix are defaults, not
   your risk tolerance.
3. Read `principles/COMPENDIUM.md`. These are the beliefs your actions will follow from; change
   any you do not hold.

```bash
pip install -r requirements.txt
```
```bash
python run_weekly.py            # layers 1-3 in code, writes the report
```
```bash
python compile_principles.py    # after any change to principles/ or data_catalog.yaml
```
```bash
python -m pytest tests -q       # offline tests of the engine
```

In Claude Code, `/weekly-stock-review` runs the whole review including the analysts, and
`/compile-principles` runs the compile loop.

## Limits

- **Source.** Yahoo Finance is free and unofficial. Its annual statement figures have been seen
  to disagree with its own ratios for an Indian lender (shareholders' equity, by about a third),
  and coverage is thinner for small caps. The cross-checks catch disagreements, not errors both
  figures share.
- **Annual statements.** Structural principles use the last fiscal year, so they can be up to
  a year behind; only the two principles on growth since the year-end, the P/E and the analysts
  see newer results. That growth is an estimate from trailing-twelve-month figures (the source's
  quarterly table is unreliable) and is approximate for seasonal businesses.
- **One-off items** are kept out of operating profit but not out of net income, so ROE, earnings
  growth and P/E still carry them. The report says when they are large; the judgement is the analyst's.
- **One scale for all sectors and markets.** Apart from the kind of holding, thresholds are
  absolute: a utility and a software company face the same P/E, leverage and ROCE bars, and most
  Indian large caps score poorly on the P/E scale. The normalised-earnings judgement exists to
  catch where that misleads; the thresholds are yours to move.
- **The technical score describes; it does not forecast.** On five years of weekly data for 147
  stocks it did not rank the next quarter's return against the benchmark. It says whether the
  market currently agrees with the holding, which is what the timing of an action needs, and it
  still changes bucket in about one week in six.
- **The ATR stop is a reading, not an order.** It sits three ATRs under the latest close and is
  re-set every week, so it bounds one week's fall and does not ratchet up behind a rising price.
  In the same sample, holdings that broke it did the same against the benchmark over the next
  quarter as those that did not.
- **Insurers and funds** get a technical view and analyst judgement only.
- **Kind detection** is a heuristic and is wrong for some state-owned financiers and financial
  conglomerates. Setting `kind` in `holdings.csv` is the dependable fix.
- **Keep `reports/` committed** - week-over-week comparison reads the previous scorecard.
- This is decision support, not investment advice, and it never places trades.
