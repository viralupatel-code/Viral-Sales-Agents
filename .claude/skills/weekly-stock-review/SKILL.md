---
name: weekly-stock-review
description: Run the weekly portfolio review - evaluate every holding in stock-review/holdings.csv against the fundamental and technical principles, research the flagged ones, and produce next week's action sheet. Use when asked for the weekly stock review, "do my stocks need any action next week", or to evaluate the portfolio.
---
# Weekly stock review

Four layers: principles -> data -> processing -> result. Design: `stock-review/README.md`.
The principles themselves are in `stock-review/principles/` and are changed only through the
`compile-principles` skill, never during a review.

## 1. Quantitative pass (code)

```bash
pip install -q -r stock-review/requirements.txt
```
```bash
python stock-review/run_weekly.py
```
Read `stock-review/reports/<today>/scorecard.json`. Read `warnings` first: they say which inputs
were missing for the whole run. A holding with `error` is a data gap - report it, never guess its numbers.

## 2. Triage

Take forward every holding with `decision.action_required: true`, and nothing else. Skipping
quiet holdings is the point of the triage.

A doubt about a holding's data puts it on the list once, in the week it first appears
(`decision.data_questions`). A holding that is still marked `verify` for a question raised in an
earlier week is not taken forward again: carry the answer from that week's final action sheet in
`stock-review/reports/`, and say that you did.

If more than about eight are flagged, do risk overrides and non-HOLD actions first and say which were deferred.

## 3. Judgement pass (agents, in parallel, one message)

For each holding taken forward:
- `fundamental-analyst` gets: ticker, name, kind, thesis, the holding's `fundamental` and `data`
  blocks, and the `F-` entries of its `judgement_checklist`.
- `technical-analyst` gets: the holding's `technical` block, the `market` entry for its benchmark,
  and the `T-` entries of its `judgement_checklist`.

A holding on the list only for a new data question (every entry of `decision.why_listed` starts
with "new data question") gets the `fundamental-analyst` alone, asked to settle it.

## 4. Draft the final action

Start from the model's two views (`decision.fundamental_bucket`, `decision.technical_bucket`) and
its `decision.action`. For each judgement principle returned as **violated**, apply that
principle's `if_violated` text.

A **notch** is one step of a view: strong, neutral, weak for the fundamental view; bullish,
neutral, bearish for the technical view. Move the view, then read the action from the matrix
(`policy.matrix` in `stock-review/config.yaml`). At most one notch per principle and two in total.
A view already at the end of its scale stays there. If the view moves and the matrix gives the same
action, keep the action and say that the view moved.

"Cap at TRIM" turns any HOLD action into TRIM; SELL INTO STRENGTH and EXIT stand.

Rules that do not bend:
- Risk overrides (`EXIT REVIEW`, `TRIM TO CAP`) are not adjustable by analysts. Only the owner waives them.
- A verdict of "not found" moves nothing.
- A holding flagged "its benchmark is below its own 200-day average" (T-FLG-9) is not upgraded on
  technical grounds that week.
- An adjustment must name the principle id behind it. No id, no adjustment.
- `MANUAL REVIEW` means the model has no view: take both views as neutral (HOLD), apply the
  verdicts, and mark the holding **OWNER DECISION**.

## 5. Challenge

Send the scorecard, every analyst note and the draft actions to `risk-reviewer`. Then, per holding:
- `stands` - keep the draft.
- `soften` - take back the last notch a verdict added. If there is none to take back, the reviewer
  is disputing the model itself: keep the action, record the argument, mark **OWNER DECISION**.
- `strengthen` or `reverse` - do not pick a side. Present both cases and mark **OWNER DECISION**.
  The reviewer names no principle, so it cannot move a view on its own.

## 6. Result

Append to `stock-review/reports/<today>/report.md`:

```
## Final action sheet
| Ticker | Final action | Do what, at what level | Principles that decided it | Changed from model? | Confidence |
```
then next week's event calendar, the risk reviewer's portfolio paragraph, every data question with
its answer (for a kind question, the value to put in the `kind` column of `holdings.csv`), and a
list of anything that could not be verified.

Tell the owner the result, leading with the holdings that need action and saying plainly when none
do. If the same adjustment was made for the same reason on several holdings, say so and recommend
running `compile-principles` - the model is missing something. Never place trades.
