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
| lender | Scored on returns (on equity and on assets), growth and valuation, with a capital floor and a lender-health judgement | No current / non-current split, no operating-profit line |
| insurer | Not scored - judgement only | No current / non-current split, has an operating-profit line |
| fund | Not scored - judgement only | Marked in `holdings.csv` |

The detected kind is printed for every holding and can be overridden in the `kind` column.

## Layer 2 - Data: what is used, and what happens when it is missing

The data list is not chosen freely. It is exactly what the principles' rules read, declared in
[`data_catalog.yaml`](data_catalog.yaml) with a source, a reliability rating and a stated
behaviour when missing. `compile_principles.py` fails if a principle asks for a metric the
catalogue does not define, or if the catalogue and the code disagree.

| Dataset | Used for | Reliability |
|---|---|---|
| Daily prices, 2 years | All technical principles; price levels; valuation | High |
| Benchmark prices | Relative strength; market backdrop | High |
| Annual statements, trailing income, share count | Almost all fundamental principles | High availability; accuracy varies |
| Snapshot (latest-quarter growth, source's own ratios) | Two growth principles; cross-checking | Intermittent |
| Event calendar | Earnings / ex-dividend inside the window | Intermittent; dates are estimates |
| `holdings.csv` | Position size, cost, thesis, kind | Yours to keep current |
| Previous scorecard | Week-over-week comparison | High |
| Web research by analysts | Judgement principles | Varies; every claim carries source and date |

Four rules govern the data:

1. **Missing is never guessed.** A metric without inputs is `no data`; its principle drops out
   and the score's `coverage` falls. Below half coverage the holding goes to MANUAL REVIEW. That
   includes the currency a company reports in, which for an ADR is not the one its shares trade
   in: it is read from the statements feed, and valuation is not scored without it.
2. **Fundamentals come from the statements, not from pre-computed ratios**, so every number
   has a formula you can read in the catalogue and does not vanish when the snapshot is down.
3. **The numbers are tested.** Statement-derived ROE, P/E, P/B and debt/equity are cross-checked
   against the source's own snapshot; a material gap, stale prices, old statements, a share count
   well above the last balance sheet's (a new issue or merger the statements predate) or thin
   coverage mark the holding `verify`, and the analyst must settle it from the company's filings.
4. **Like is compared with like.** If the principle set changed, or a principle lost its data,
   week-over-week score alerts are suppressed for that run instead of raising a false alarm.

## Layer 3 - Processing: from metrics to a proposed action

| Step | What happens | Where |
|---|---|---|
| 1. Evaluate | Each applicable principle is tested: pass, mixed, fail or no data, with the value as evidence | `review/principles.py` |
| 2. Aggregate | Weighted score per domain, plus coverage; scores become buckets (strong / neutral / weak, bullish / neutral / bearish) | `review/principles.py`, `config.yaml` |
| 3. Decide | The two buckets select a proposed action from the matrix below | `review/decide.py`, `config.yaml` |
| 4. Override | Your risk limits beat the matrix: hard stop, position cap | `config.yaml` |
| 5. Triage | A holding goes on the list if its action calls for a decision (anything but the three hold-and-let-run actions), a limit or gate fired, an event is near, a trend-change flag fired, or a score moved | `review/decide.py`, `config.yaml` |
| 6. Judge | For listed holdings only, analysts evaluate the judgement principles and settle data questions | `fundamental-analyst`, `technical-analyst` |
| 7. Challenge | A reviewer argues the other side of every proposal and checks the portfolio as a whole | `risk-reviewer` |

| Fundamentals \ Technicals | Bullish | Neutral | Bearish |
|---|---|---|---|
| **Strong** | HOLD / ADD ON DIPS | HOLD | HOLD - WATCH |
| **Neutral** | HOLD - TRAIL STOP | HOLD | TRIM |
| **Weak** | SELL INTO STRENGTH | TRIM | EXIT |

Fundamentals decide *whether* to own it; technicals decide *when* to act. An analyst can move
the action only by naming a judgement principle found violated, one notch per principle and
two at most. Risk overrides are yours alone to waive.

## Layer 4 - Result

Each run writes two files to `reports/<date>/`:

- **`report.md`** - the action sheet. A summary table of every holding (proposed action, both
  scores, data status, why it is listed), then per holding: the principles that failed with
  their values, flags, support / resistance / stop levels, and the two price triggers for the
  week. The full review appends the **final action sheet**: final action, what to do at what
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
  a year behind; only the two latest-quarter growth principles and the analysts see newer results.
- **One scale for all sectors.** Apart from the kind of holding, thresholds are not
  sector-relative: a utility and a software company face the same P/E and ROCE bars. The
  normalised-earnings judgement exists to catch where that misleads.
- **Insurers and funds** get a technical view and analyst judgement only.
- **Kind detection** is a heuristic and is wrong for some state-owned financiers; the report
  warns when the source's industry label disagrees.
- **Keep `reports/` committed** - week-over-week comparison reads the previous scorecard.
- This is decision support, not investment advice, and it never places trades.
