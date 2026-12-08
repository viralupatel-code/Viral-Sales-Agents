---
answers: How an account's score, tier and action are worked out, including suppression and the stacking rule.
load_when: Explaining or checking a score. To compute one, call scripts/score.py instead of reading this.
source: research/web-automation-buyers/signal-playbook.md section 3; numbers in rules/playbook-rules.json
---
# Scoring and routing

**Weights are [ASSUMED].** Calibrate after about 50 outcomes per signal. The numbers live in `rules/playbook-rules.json`; if this file and that one disagree, the JSON is what `scripts/score.py` uses.

```
Score = Fit (0-40) + Signals (0-60, capped)

Fit:     core workload gate (F1, F6, F7, F8, F9 or F11)  = 20
         engineering-led, young, right size (F2 + F3)    = 10
         portal-heavy vertical or lookalike (F4 or F5)   = 10
         A company with no core-workload gate is out.

Signals: Trigger = 30, Strong = 12, Support = 5
         each multiplied by 0.5 ^ (age_days / half_life_days)
         sum capped at 60

Suppress: N1, N2, N3, N6, N10 block outright.
          N4, N5, N8 cut the score by half.
```

| Tier | Score | Action | Time to first touch |
|---|---|---|---|
| **Hot** | 65 and above | AE plus solutions consultant, personal message, offer to build one Wire on their named site | 1 business day |
| **Warm** | 45-64 | SDR sequence led by the signal | 3 business days |
| **Watch** | 30-44 | No outreach; re-score weekly | n/a |
| **Ignore** | under 30 | Leave out | n/a |

**Stacking rule:** a company enters outbound only with one Trigger in the last 30 days, or three Strong signals from at least two different categories. A Hot or Warm score without this is held.

## Worked examples (from the playbook; also the test cases in `evals/scoring-cases.json`)

- Seed-stage agent startup (Fit 40: F7 + F2/F3 + F5) that posted a Playwright engineer role 10 days ago (H1: 30 x 0.5^(10/45) = 25.7). Score 65.7: **Hot**.
- Series B vertical-AI company (Fit 30) with a new CTO 30 days ago (L2: 12 x 0.5^(30/90) = 9.5). Score 39.5: **Watch** until a second signal appears.
- Company on Browserbase (T3, Trigger) whose vendor posted a security notice (M1, Trigger): two Triggers, **Hot** if Fit is 30 or more.

## Where the playbook is silent

`scripts/score.py` handles these as below and prints a warning each time. Each is listed for a decision in `open-questions.md`.

- N7 and N9 are Suppress signals with no stated effect. The script applies nothing and asks for a human.
- F10 and F12 are Gate signals that the Fit formula does not score. The script gives no points.
- N3 ("Cold/Lost in the last 90 days with no new Trigger") is read as: a Trigger newer than the loss lifts the block.
- Two halving signals on one account halve the score once.
