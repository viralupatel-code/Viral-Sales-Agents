---
answers: What is still assumed or undecided, and where the playbook's rules have gaps.
load_when: A task depends on an [ASSUMED] item, or the scoring tool prints a warning.
source: research/web-automation-buyers/signal-playbook.md section 9, plus gaps found while turning the rules into scripts/score.py
---
# Open questions

Treat every item here as unsettled. When work depends on one, say so in the output and do not pick an answer silently.

Several of these are answered in the private overlay on Viral's Mac (`~/Claude/anakin-sales-context/context/settled-questions.md`). Check there first when it is reachable; this public file does not repeat the answers.

## Decisions the playbook asks Viral for

1. **Offer.** Wire, browser tasks, scrape and MCP: confirm the exact product and the claims that can be made (112 catalogs, 746 live actions).
2. **Geography.** US first, then UK and EU.
3. **Segment 1 enterprise (RPA back office).** Recommended out of v1 because the cycles are long.
4. **Apollo credits.** A budget for list-building and the weekly refresh.
5. **Owner.** Assumed: the SDR leads (Rakesh, Moumita) own the weekly signal review.
6. **Retail and delivery.** Keep V7 and V8 on the existing price-intelligence motion, or fold them into this one.

Also assumed: all scoring weights, the weekly cadence, the retire rule.

## Gaps in the rules

Found when the scoring rules were written as code. `scripts/score.py` warns whenever one applies.

| Gap | What the script does now |
|---|---|
| N7 (pure-API business) and N9 (channel conflict) are Suppress signals, but the playbook lists neither under "block" nor "halve". | Applies nothing; flags the account for a person. |
| F10 (QA and testing companies) is a Gate signal, but is not in the core-workload list, so an F10-only company is "out". | Gives no points; warns. |
| F12 (US, UK or EU headquarters) is a Gate signal with no points and no stated effect when it fails. | Gives no points; warns. |
| N3: "Cold/Lost in the last 90 days with no new Trigger". Not stated what counts as new. | A Trigger newer than the loss lifts the block. |
| N4 and N5 have half-lives; the playbook does not say whether a stale one still halves, or whether two halvings compound. | Halves once whatever the age. |
| Stacking rule: not stated whether old Strong signals count toward "three Strong". | Counts any Strong signal given, whatever its age. |
| 54 of the 117 scored signals start no play (for example L2, C2, T1). One of them is a Trigger: X8, a public request for recommendations. | They add to the score; the agent has no opening angle for them and falls back to the signal's own hook. |
| An account's signals can start several plays; the playbook does not say which leads. | The agent leads with the play of the freshest Trigger. [ASSUMED] |
