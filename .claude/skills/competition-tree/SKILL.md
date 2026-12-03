---
name: competition-tree
description: Work out who competes with a product or use-case page and turn the answer into a deal-side decision tree. Runs the competition-decision-tree orchestrator (research lanes, a second-read check, a fixed rubric, one decision step), then renders a README, a CSV and an HTML page. Use for "who is the competition for <url>", "competitor map", "decision tree for competitors", "battlecard shortlist".
---

# Competition tree

Answers "who is the competition for this page?" in two parts:

1. **A deal tree.** A few questions a seller asks in the first five minutes. Each path ends in the
   competitors in that kind of deal and the move to make (fight, flank, sell to, redirect, walk).
2. **A rubric.** One fixed rule, applied in code to every vendor, that says whether it is a direct
   competitor, a substitute, a build-it-yourself option, a customer that may also be a rival, or not
   a competitor here.

Agents gather the facts. Code makes the call. The orchestrator is
`.claude/workflows/competition-decision-tree.js`; the renderer is `render.mjs` in this folder.

## Run it

`/competition-tree <url>` is the user's opt-in to a multi-agent run (9 agents by default).

1. **Plan first, for free.** Run the workflow `competition-decision-tree` with
   `{ url, today: 'YYYY-MM-DD', dryRun: true }` and a `frame` if you have one. A dry run starts no
   agent and returns the lanes and the prompt fingerprints.
2. **Run.** Same args without `dryRun`. Without a `frame`, a first agent reads the page and writes
   one (brief, rubric wording, coverage units, lanes). Writing the frame yourself after reading the
   page gives better lanes; `examples/llm-visibility.args.json` is a worked example.
3. **Save the result outside the repository** (the scratchpad). It has a `private` block with call
   notes and CRM evidence when `internal` is on.
4. **Settle what the second read left open** (see "Review reads" below), then resume so only the
   decision step runs again.
5. **Render:**

   ```bash
   node .claude/skills/competition-tree/render.mjs <result.json> <outDir> --product "Product name" [--edits edits.json]
   ```

   It writes `README.md`, `competitors.csv`, `decision-tree.html` and `result.public.json`, and drops
   the `private` block as it loads the file.
6. **Check before anyone else sees it** (see "Before sharing").

## Args

| Arg | What it does |
|---|---|
| `url`, `today` | The page to map, and today's date (scripts cannot read the clock). |
| `frame` | Skip the Frame agent. Holds the brief, the rubric wording, `coverage_units`, `feature_checks`, `own_price`, `named_on_page`, `lanes` and `panel_questions`. |
| `panel` | `{ enabled, engines, questions, model }`. Asks AI engines the buyer's questions and counts who they name. One engine per call. On unless `enabled: false`. It needs the AI-visibility connector and costs API credits (about 2 per answer). |
| `internal` | `{ enabled, pointers, sources, model }`. Reads the user's own meeting notes, team chat and CRM for which competitors come up in deals. `sources` names the connectors to use, one line each, most useful first; without it the agent finds them by kind. Private: never published. Off unless asked for. |
| `maxAgents`, `maxLanes` | Default 9 and 4. Verify lanes are dropped first when the plan is too big. |
| `verifyMax` | Default 10. How many same-form vendors per lane the second reader re-reads. |
| `frame.lanes[i].model`, `verifyModel`, `panel.model`, `internal.model`, `decideModel` | Run that step on a lighter model. Keep the lanes that feed the direct-competitor list, and the decision step, on the session's model. |
| `review` | Third reads, see below. |
| `expect` | Prompt fingerprints from an earlier run. The run stops before any agent starts if a prompt would differ. |
| `dryRun` | Return the plan only. |

## Review reads

The second reader marks a claim "unverifiable" when it does not find it on the pages it opened. That
is often a shallow read, not a false claim, and it moves a real rival into "direct on paper". For the
vendors that matter:

1. Open the page the scout cited and find the vendor's own words about the claim.
2. Check that the sentence is on the page word for word.
3. Pass it back: `review: [{ name, same_method: 'confirmed', url, quote, note }]` (`refuted` works the
   same way, and `sells_same_job` can be settled too).
4. Resume the run with the new args. The research is read from the journal; only the decision step
   runs again.

An entry without the vendor's URL and a quote is ignored. Do not confirm from a third-party page, and
do not confirm what the page only implies: leave it as "direct on paper" and say so.

## If a run stops part-way

A usage limit or a crash leaves the finished agents in the run's journal. Resume with the same args
and `resumeFromRunId`. Finished agents are reused only if their prompt and options are identical, so:

- keep the exact args (save them when you launch);
- pass the earlier run's `plan.fingerprints` as `expect`;
- change models only on steps that have not finished.

## Before sharing

- **Leaks.** The decision step sees the internal evidence so it can weigh what matters. Read every
  published field of `tree` for prospect or customer names, internal numbers and unannounced plans.
  The internal picture goes to the user in chat, never in a file.
- **Facts.** Every vendor fact is one read of the vendor's own site on the run date. Spot-check the
  prices and coverage of the top direct competitors against their source links before a seller quotes
  them, and read the third-party studies the tree quotes. A claim the run could not confirm is
  labelled; keep the label.
- **Corrections.** When a check proves a sentence wrong, loose or unsafe to publish, do not edit the
  output files. Write the fix into an edits file, a JSON list of `{ find, replace, why }`, and render
  with `--edits`. The text is replaced wherever the result holds it (tree, vendor rows, CSV), an edit
  that matches nothing stops the render, the page says how many passages were corrected, and
  `result.public.json` lists each one with its reason. Add `"redact": true` when the removed text
  itself should not be published.
- **Look once.** Open `decision-tree.html` and check the tree figure and the vendor table render.
- **Where it goes.** Publish the page as a private artifact and attach the CSV. Check whether the
  repository is public before committing the research output; a write-up with "how to win" plays
  does not belong in a public repository without the user saying so. Commit code, ask about the rest.

## Cost guide

A full run with four lanes, two second readers, the panel and the internal lane is 9 agents. The two
lanes that feed the direct list are the expensive ones (each reads a dozen vendor sites). The panel
is about 35 single-engine calls. Putting the other lanes, the panel, the internal lane and the second
readers on a lighter model cuts the cost by more than half; expect to do a few review reads yourself
afterwards.
