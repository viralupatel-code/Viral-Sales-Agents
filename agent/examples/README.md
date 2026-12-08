# Canonical examples

Three account briefs, one per decision the agent can reach. They show the output format and the judgement expected. Put them in the prompt as examples; do not add a list of edge-case rules instead.

| File | Decision | What it teaches |
|---|---|---|
| `01-outreach-hot.md` | Outreach | Evidence with sources, score taken from the tool, one play, a draft that follows the five message rules |
| `02-no-outreach-watch.md` | No outreach | A real signal that is not enough; says what would change the decision |
| `03-blocked-open-deal.md` | Blocked | Suppression wins over a Hot score; a gap in the playbook is reported, not filled |

The companies are fictional. The first two are the playbook's own worked examples, so the scores match `evals/scoring-cases.json`.

**To replace before relying on these:** the draft wording in example 1 is a placeholder written from the hook column and the message rules. Swap in a real message that got a reply, in the sender's own voice. Add a fourth example only when testing shows a kind of account these three do not cover.
