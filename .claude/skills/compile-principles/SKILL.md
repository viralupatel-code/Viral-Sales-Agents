---
name: compile-principles
description: Compile or revise the principles the weekly stock review runs on - gather candidate fundamental and technical principles, screen them against the admission tests, map each to the data it needs, validate, and show the owner what would change before anything is accepted. Use when asked to add, remove, re-weight or audit principles, when a new kind of holding is added, or when the weekly review keeps overruling the model.
---
# Compile principles

The weekly review evaluates only what is written in `stock-review/principles/`. This skill is how
that registry changes. The rulebook is `stock-review/principles/README.md`; read it first. Thresholds
and weights live nowhere else - never put one in code.

## When to run

- First setup, then about once a quarter.
- A holding of a kind the registry does not score.
- The "Changed from model?" column of recent final action sheets shows the analysts overruling the
  model for the same reason on several holdings or several weeks. That reason is a missing or
  mis-weighted principle.
- The owner wants to change what the framework believes.

## 1. Scope - where is the registry falling short?

```bash
python stock-review/compile_principles.py --check
```
Read its weight mix, then the latest `stock-review/reports/*/scorecard.json`. List:
- kinds of holding with no scored principles, or a lopsided weight mix;
- holdings whose fundamental `coverage` is under 0.8, or whose `data.status` is `verify`;
- principles that are "no data" for most holdings - they are not earning their place;
- anything the owner asked for.

If the list is empty and the owner asked for nothing, stop and say so. Do not manufacture changes.

## 2. Gather - candidates

Launch one `principles-researcher` per item on the list, all in one message. Each returns candidates
in the registry schema, with a checked source and the data each needs.

## 3. Screen - the six admission tests

Send the candidates (and, for an audit, the existing entries) to `principles-auditor`. It did not
write them and its default is to reject. Never let the agent that proposed a principle screen it.

Apply its verdicts: `keep` goes forward; `amend` goes forward with the fix applied; `reject` is
recorded in `principles/rejected.yaml` with the test it failed and a `revisit_when`.

## 4. Map to data - what must exist for the principle to be testable

Every metric a surviving rule reads must be in `stock-review/data_catalog.yaml`:

| Situation | Do this |
|---|---|
| Metric already in the catalogue | Nothing |
| Computable from a dataset already there | Add it to the catalogue (dataset, unit, definition, plausible range) and to `review/metrics.py`, with a test in `tests/` |
| Needs a new source | Add the dataset to the catalogue first, with its reliability and `if_missing` behaviour; fetch it in `review/data.py`, the only module allowed to touch the network |
| Cannot be fetched by code | Make the principle a `judgement` with explicit `evidence` for the analyst |

Compute any new metric for at least three real holdings and look at the values before trusting it.
Source data has been inconsistent before; a metric that looks implausible deserves a check against the company's filings.

## 5. Formalise and validate

Edit the YAML. New principles take the next free id; an id is never reused. Then both must pass:

```bash
python stock-review/compile_principles.py
```
```bash
python -m pytest stock-review/tests -q
```
The first also regenerates `principles/COMPENDIUM.md`.

## 6. Show the effect

Run the weekly pipeline into a scratch folder before and after the change and compare the two
scorecards: per holding, both scores and the proposed action.

```bash
python stock-review/run_weekly.py --out <scratch folder>
```
A change to the principles is a change to what the owner will be told to do. They see that first.

## 7. Owner sign-off

Present briefly: what was added, amended and rejected, and why; the new weight mix per kind of
holding; which holdings' proposed action changes. Principles encode the owner's investment beliefs,
so nothing is committed until they agree. Then commit the YAML, the catalogue, any code and the
regenerated compendium together, so the registry and the engine never disagree.
