---
name: weekly-stock-review
description: Run the weekly portfolio review - score every holding in stock-review/holdings.csv on fundamentals and technicals, research the flagged ones, and produce next week's action sheet. Use when asked for the weekly stock review, "do my stocks need any action next week", or to evaluate the portfolio.
---
# Weekly stock review

Orchestrates five stages. Stages 1-3 are deterministic code; stages 4-5 are agents. Full design: `stock-review/README.md`.

## 1-3. Collect, score, decide (code)
```bash
pip install -q -r stock-review/requirements.txt
python stock-review/run_weekly.py
```
Read `stock-review/reports/<today>/scorecard.json`. If a holding has `error`, report it as a data gap - do not guess its numbers.

## 4. Qualitative pass (agents, in parallel)
For every holding where `decision.action_required` is true, launch **in one message**:
- `fundamental-analyst` with the ticker, name, thesis and that holding's scorecard row
- `technical-analyst` with the same row

Holdings with `action_required: false` skip this stage - that is the point of the triage. If more than
~8 holdings are flagged, do the non-HOLD actions and risk overrides first and say which ones were deferred.

## 5. Challenge and decide
Draft a final action per flagged holding by applying the analysts' adjustments to the scorecard action
along this ladder (one notch per adjustment, max two notches total):

`EXIT < TRIM < HOLD - WATCH < HOLD < HOLD / ADD ON DIPS`

Risk overrides (`EXIT REVIEW`, `TRIM TO CAP`) are not adjustable by analysts - only the owner can waive them.
A thesis marked **broken** caps the action at TRIM regardless of scores.

Send the draft, the scorecard and all analyst notes to `risk-reviewer`. Apply its verdicts; where it says
"reverse", do not pick a side - present both cases and mark the holding **OWNER DECISION**.

## Output
Append a `## Final action sheet` section to `stock-review/reports/<today>/report.md`:

| Ticker | Final action | Do what, at what level | Why (one line) | Changed from model? | Confidence |

followed by: next week's event calendar, the risk reviewer's portfolio paragraph, and anything not
verified. Then give the owner a summary that leads with the holdings that need action and says plainly
when nothing does. Never place trades; this is decision support.
