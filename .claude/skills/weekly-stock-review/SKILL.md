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

Take forward:
- every holding with `decision.action_required: true`;
- every holding with `data.status: verify`, for a data check only (step 3);
- nothing else. Skipping quiet holdings is the point of the triage.

If more than about eight are flagged, do risk overrides and non-HOLD actions first and say which were deferred.

## 3. Judgement pass (agents, in parallel, one message)

For each holding taken forward:
- `fundamental-analyst` gets: ticker, name, kind, thesis, the holding's `fundamental` and `data`
  blocks, and the `F-` entries of its `judgement_checklist`.
- `technical-analyst` gets: the holding's `technical` block, the `market` entry for its benchmark,
  and the `T-` entries of its `judgement_checklist`.

A holding taken forward only for `data.status: verify` gets the `fundamental-analyst` alone, asked
to settle the data question.

## 4. Draft the final action

Start from `decision.action`. For each judgement principle returned as **violated**, apply that
principle's `if_violated` text. Move along this ladder, at most one notch per principle and two in total:

`EXIT < TRIM < HOLD - WATCH < HOLD < HOLD / ADD ON DIPS`

Rules that do not bend:
- Risk overrides (`EXIT REVIEW`, `TRIM TO CAP`) are not adjustable by analysts. Only the owner waives them.
- A verdict of "not found" moves nothing.
- An adjustment must name the principle id behind it. No id, no adjustment.
- `MANUAL REVIEW` means the model has no view: start from HOLD, apply the verdicts, and mark the
  holding **OWNER DECISION**.

## 5. Challenge

Send the scorecard, every analyst note and the draft actions to `risk-reviewer`. Apply its verdicts.
Where it says "reverse", do not pick a side: present both cases and mark the holding **OWNER DECISION**.

## 6. Result

Append to `stock-review/reports/<today>/report.md`:

```
## Final action sheet
| Ticker | Final action | Do what, at what level | Principles that decided it | Changed from model? | Confidence |
```
then next week's event calendar, the risk reviewer's portfolio paragraph, and a list of anything
that could not be verified.

Tell the owner the result, leading with the holdings that need action and saying plainly when none
do. If the same adjustment was made for the same reason on several holdings, say so and recommend
running `compile-principles` - the model is missing something. Never place trades.
