---
type: program
program: learnability
provenance: mixed
tags: [program, learnability, robotics, data-value]
---

# Learnability Program

## Decision

Use `/Users/jonathangorbachev/dev/9d-learnability` as the human-facing program home. Use the integration, Jonat, and RoboTwin worktrees as branch-specific evidence sources—not as independent confirmations. Use `9d-learnability-research` for the research curriculum, proof-of-life workspaces, and preserved lineage.

## Source roles

| Source | Role |
|---|---|
| [[sources/repositories/9d-learnability\|program-home source card]] | Consolidated field scan, prior work, roadmap, engine, and current product narrative |
| [[sources/repositories/9d-learnability-integration\|integration source card]] | Newest broad integration branch; many benchmark receipts and the expanded literature scan |
| [[sources/repositories/9d-learnability-jonat\|Jonat source card]] | Earlier branch/worktree, including π0.5/RMBench spectral artifacts |
| [[sources/repositories/9d-learnability-robotwin\|RoboTwin source card]] | RoboTwin-specific task-group-value qualification lane |
| [[sources/repositories/9d-learnability-research\|research source card]] | Standalone learnability research program and inherited first-party archives |

The program-home README explicitly separates external knowledge (`foundations/`), first-party prior work (`previous/`), and future work (`research/`). Preserve that separation in this vault.

Evidence cut for measured lineage counts: [[Corpus Snapshot Receipt|`corpus-92724e5fff34f6f553b5fb31`]].

## Canonical reading path

1. Program statement: [README.md](file:///Users/jonathangorbachev/dev/9d-learnability/README.md)
2. External field scan: [foundations/README.md](file:///Users/jonathangorbachev/dev/9d-learnability-integration/foundations/README.md) and [foundations/lit.md](file:///Users/jonathangorbachev/dev/9d-learnability-integration/foundations/lit.md)
3. Theory landscape: [research/learnability.tex](file:///Users/jonathangorbachev/dev/9d-learnability/research/learnability.tex)
4. Research standard and inheritance rules: [9d-learnability-research/README.md](file:///Users/jonathangorbachev/dev/9d-learnability-research/README.md)
5. Current result records: benchmark `RESULT.json` files and their bound receipts—not README claims alone.

The two known copies of `learnability.tex` in the program home and research repository were byte-identical during the audit. Retain one curated theory note and keep both paths as aliases.

## Measured lineage

The deterministic manifest found extensive exact copying:

- integration ↔ RoboTwin: 239 shared byte-identical document groups;
- program home ↔ integration: 222 groups;
- program home ↔ RoboTwin: 222 groups;
- each branch family also shares large blocks with `9d-spectral-research` and `9d-learnability-research`.

These are one lineage, not hundreds of independent studies. See [[Duplicate and Lineage Map]].

## Claim-bearing examples and boundaries

### π0.5/RoboMIND BIF query

[The frozen result](file:///Users/jonathangorbachev/dev/9d-learnability-integration/benchmarks/pi05_robomind_bif_query_wide_v1/RESULT.json) records a bounded fixed-head negative. It reports weak task-level structure but does not qualify episode-specific attribution or subepisode selection. Its own boundary restricts the evidence to an anchored convex action head and retrospective held-out native loss; it does not establish rollout utility, full-model data value, deletion safety, or keep/drop authority.

### RoboTwin task-group value

[The frozen result](file:///Users/jonathangorbachev/dev/9d-learnability-robotwin/benchmarks/robotwin_group_truth_v1/RESULT.json) stopped at the task-disjointness gate: zero eligible disjoint tasks, zero generated demonstrations, zero trained arms, and zero rollouts. It establishes non-instantiability of that requested design on that checkpoint/task inventory—not a result about group value or transfer.

### Closed-loop selector

[The selector audit](file:///Users/jonathangorbachev/dev/9d-learnability-integration/tools/toolkit/CLOSED_LOOP_SELECTOR_AUDIT.md) says the plumbing ran but the comparison was invalid: training consumed only a small prefix of each subset, evaluator utility was constant zero, the composite was partial, and evaluation was underpowered. Treat it as an instrumentation failure record, not evidence that selection works or fails intrinsically.

## Meaning

The organizing scientific question is finite-update data value: which intervention helps, hurts, or has no effect for this model, optimizer, budget, task, and evaluator. Proxy scores are candidates until calibrated against that finite intervention. Structural or spectral descriptions can motivate hypotheses but cannot substitute for outcome-grounded value.

## Limits

- Repository prose contains both current findings and inherited assertions.
- Branches are active and some tracked trees were dirty during indexing.
- Exact duplication is handled; semantic duplication and experiment-lineage reuse still require curated IDs.
- Literature summaries are secondary notes until each paper-level claim is tied to an original paper location.

## Next curation unit

Create experiment notes for the three bounded records above, then extract paper notes from the field scan. Do not bulk-promote every historical JSON result into a claim.
