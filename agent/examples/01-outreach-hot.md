## Example Co A (fictional): Hot, 65.7, outreach

**Evidence**

| Signal | Fact | Source | Date of fact | age_days |
|---|---|---|---|---|
| F7 | Agent-builder platform; docs list "web actions" as a tool its agents call | exampleco-a.test/docs/tools | n/a | n/a |
| F2 | Founded 2023, 40 staff | Apollo company record | n/a | n/a |
| F3 | 14 engineers | Apollo company record | n/a | n/a |
| F5 | Same workload as a High-confidence seed company (agent platform built on a cloud-browser vendor) | `lookup companies --confidence High --text "agent platform"` | n/a | n/a |
| H1 | Open role "Browser Automation Engineer (Playwright)", not a QA role | exampleco-a.test/careers/browser-automation-engineer | 2026-11-28 | 10 |

Suppression checked in HubSpot on 2026-12-08: not a customer, no open deal, no closed-lost deal, no do-not-contact flag.

**Score** (from `score_account`)

Fit 40 (core workload F7; engineering-led and young F2 + F3; lookalike F5). Signals 25.7 (H1, Trigger, 10 days old, 45-day half-life). No suppression. Stacking rule met: Trigger within 30 days. No warnings.

**Play:** B, Build pain (H1). Play D also matches through F7; B leads because H1 is the freshest Trigger.
**Buyer:** CTO / VP Eng / Head of Platform / founding engineer.
**Action:** AE plus solutions consultant, personal message, first touch within 1 business day.

**Draft for review**

> Subject: Your browser automation role
>
> Hi <first name>,
>
> Saw the Browser Automation Engineer role on your careers page.
>
> A lot of that job is keeping automations alive when the sites change. We maintain that layer for you: typed actions on sites with no API, and a browser only where one is needed.
>
> Name one site that matters to you and we will build a working action on it in 24 hours, so you can test it next to what you run today.
>
> Which site would you pick?
>
> <sender>

**Open items**

- The offer is [ASSUMED] (`context/offer.md`). The draft makes no numeric claim.
- Lead play chosen by freshest Trigger, which is [ASSUMED] (`context/open-questions.md`).
- Buyer name and email not looked up: that needs an Apollo people search.
