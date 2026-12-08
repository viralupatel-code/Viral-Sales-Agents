---
answers: Which outbound play a signal starts, the opening angle, the buyer and the proof to bring.
load_when: An account has passed scoring and you are choosing how to open.
source: research/web-automation-buyers/signal-playbook.md section 5; signal lists mirrored in rules/playbook-rules.json
---
# Plays

`scripts/score.py` returns the plays an account's signals start. When more than one play matches, lead with the play of the freshest Trigger. [ASSUMED: the playbook does not rank plays.]

| Play | Signals that start it | Opening angle | Buyer | Proof to bring |
|---|---|---|---|---|
| **A. Displacement** | T3, T4, H15, X3, X10, M1, M2, M3, E2, E9 | Not "switch". "Use typed actions where a browser is overkill and keep browsers where they are needed." | Engineering lead | A Wire built on one of their own target sites |
| **B. Build pain** | H1, H2, H8, H9, X1, X2, X6, T10, G3 | "You are paying engineers to maintain this. We maintain it." | CTO or founding engineer | Cost per site maintained vs. their hiring plan |
| **C. Integration gap** | P1, P2, P3, P11, T6, T7, H3, H12, X5 | "Your next integration should not cost what your last one did." | Integrations lead or founder | Time to first endpoint on a long-tail portal |
| **D. Agent launch** | C1, P8, H4, H5, F7, G5, T9 | "Give the agent a reliable web layer through one MCP tool." | Head of AI or founder | MCP demo against their use case |
| **E. Vertical event** | V1-V18, M6, M10 | Name the vertical workload and the date pressure | Operations or pricing lead | Vertical-specific build |
| **F. Product-qualified** | E1-E5, E10 | Respond to what they did, within hours | Whoever signed up | Offer to extend limits and build their named site |
| **G. Champion move** | L1, L8, L9 | "You ran <workload> at <prior company>. At <new company> you will hit it again." | The mover | Reference past conversation if it exists |
| **H. Expansion** | E11 | New team at an existing customer | Existing champion | Internal reference |

54 scored signals start no play (for example L2, new CTO, and the Trigger X8). They add to the score only; open from the signal's own hook. `scripts/build_context.py` prints the list.
