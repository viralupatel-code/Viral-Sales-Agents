---
answers: How signals are organised (layers, strength classes, half-life) and what each ID prefix means.
load_when: First time you classify an observation as a signal, or when a strength class is unclear.
source: research/web-automation-buyers/signal-playbook.md sections 2 and 4
---
# Signal model

139 signals in 12 categories. Each one answers one of five questions about an account.

| Layer | Question | Signals | Behaviour |
|---|---|---|---|
| **Fit** | Is this the kind of company that buys? | F (Gate) | Static. Must pass before anything else counts. |
| **Need** | Do they have the problem? | H, T, G, P, X | Slow-moving evidence of pain or architecture. |
| **Trigger** | Why now? | Trigger-strength signals in any category | Decays fast. Starts the clock. |
| **Intent** | Are they looking at us? | E | Decays fastest. Overrides sequence timing. |
| **Suppress** | Should we stay away? | N | Blocks or downgrades whatever the score. |

## Strength classes

| Class | Count | Meaning |
|---|---|---|
| Gate | 12 | Fit criterion. Required; not scored on timing. |
| Trigger | 30 | Act within 1-3 business days. Usually a public statement of pain, a competitor event, a new leader, or a visit to our pricing or docs. |
| Strong | 60 | Meaningful evidence. Needs one more signal or a Trigger to justify outreach. |
| Support | 27 | Context that sharpens the message or breaks ties. |
| Suppress | 10 | Blocks or downgrades. |

**Half-life:** every scored signal has a half-life in days. A signal 45 days old with a 45-day half-life counts half. `scripts/score.py` does this arithmetic.

## ID prefixes

| Prefix | Category | Count |
|---|---|---|
| F | Fit (who looks like the 192) | 12 |
| H | Hiring | 17 |
| T | Tech stack and vendor footprint | 11 |
| G | GitHub and developer ecosystem | 8 |
| P | Product and website footprint | 11 |
| X | Pain and friction (public) | 10 |
| M | Market and competitor events | 10 |
| C | Capital and company events | 11 |
| L | People and leadership moves | 9 |
| E | Engagement and intent | 12 |
| V | Vertical-specific triggers | 18 |
| N | Negative and suppression | 10 |

To see the signals themselves, use `scripts/lookup.py signals ...` or read `data/signals/index.csv`.
