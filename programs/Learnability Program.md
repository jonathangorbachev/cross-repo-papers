---
type: program
program: learnability
provenance: mixed
tags: [program, learnability, robotics, data-value]
---

# Learnability Program

## Decision

Use `/Users/jonathangorbachev/dev/9d-learnability` as the human-facing program home. Use the integration, Jonat, and RoboTwin worktrees as branch-specific evidence sources—not as independent confirmations. Use `9d-learnability-research` for the research curriculum, proof-of-life workspaces, and preserved lineage. [[SYN-LEARNABILITY-PRIOR-WORK-REGISTRY-20260903|The denominator-bound prior-work registry]] is the current recall authority at its recorded cuts. [[SYN-LEARNABILITY-ABSOLUTE-EVIDENCE-AGGREGATE-20260903|The provisional first-party aggregate]] remains useful only for source-traced facts and as the historical `RECALL_GATE_BLOCKED` failure record. Neither note authorizes new experimental spend.

## Source roles

| Source | Role |
|---|---|
| [[sources/repositories/9d-learnability\|program-home source card]] | Consolidated field scan, prior work, roadmap, engine, and current product narrative |
| [[sources/repositories/9d-learnability-integration\|integration source card]] | Newest broad integration branch; many benchmark receipts and the expanded literature scan |
| [[sources/repositories/9d-learnability-jonat\|Jonat source card]] | Earlier branch/worktree, including π0.5/RMBench spectral artifacts |
| [[sources/repositories/9d-learnability-robotwin\|RoboTwin source card]] | RoboTwin-specific task-group-value qualification lane |
| [[sources/repositories/9d-learnability-research\|research source card]] | Standalone learnability research program and inherited first-party archives |

The program-home README explicitly separates external knowledge (`foundations/`), first-party prior work (`previous/`), and future work (`research/`). Preserve that separation in this vault.

Evidence cut for measured lineage counts: [[Corpus Snapshot Receipt|`corpus-7ca780b83ff718e813410163`]].

## Canonical reading path

1. Recall authority: [[SYN-LEARNABILITY-PRIOR-WORK-REGISTRY-20260903|denominator-bound candidate registry, proposal map, and duplication chronology]].
2. Source-specific historical aggregate: [[SYN-LEARNABILITY-ABSOLUTE-EVIDENCE-AGGREGATE-20260903|code, results, validity, lineage, and original recall failure]].
3. Program statement: [README.md](file:///Users/jonathangorbachev/dev/9d-learnability/README.md)
4. External field scan: [foundations/README.md](file:///Users/jonathangorbachev/dev/9d-learnability-integration/foundations/README.md) and [foundations/lit.md](file:///Users/jonathangorbachev/dev/9d-learnability-integration/foundations/lit.md)
5. Theory landscape: [research/learnability.tex](file:///Users/jonathangorbachev/dev/9d-learnability/research/learnability.tex)
6. Research standard and inheritance rules: [9d-learnability-research/README.md](file:///Users/jonathangorbachev/dev/9d-learnability-research/README.md)
7. Current result records: benchmark `RESULT.json` files and their bound receipts—not README claims alone.

The two known copies of `learnability.tex` in the program home and research repository were byte-identical during the audit. Retain one curated theory note and keep both paths as aliases.

## Task- and model-conditioned data-selection bridge

### Pretraining acquisition reference

[[PPR-DOI-A12D7FBD768C2DF9|FolDeX]] directly frames the value of reusing physical experience across new learners, tasks, scenes and embodiments. Its recovery-augmented training result and preliminary interference/forgetting observations are relevant to learner-conditioned data reuse, but are not calibrated per-example values or a matched-extra-data causal comparison. The note binds public resource revisions and unresolved scoring/reproduction details; it does not authorize adoption or a run.

[[PPR-DOI-0DC18F0918373100|DISEIL]] was nominated by Jonathan on 2026-09-09 for the pretraining pipeline. Its intended role is acquiring new corrective demonstrations from current-policy failure modes before retraining, not scoring a frozen corpus or supplying exact finite-update value labels. The paper note preserves simulator-state dependencies, acquisition costs, control identities and unresolved implementation questions. Literature registration does not change the program's existing gates or authorize a run.

### Learning-from-observation benchmark reference

[[PPR-DOI-A7A51EAFEBD87557|RoboReel]] pairs human demonstration recordings with corresponding simulated robot tasks and compares representation/frame-sampling choices. It is useful for separating data representation, training regime and executable task success, but supplies neither per-example causal data-value labels nor a verified failure/correction corpus. Release availability and denominator inconsistencies remain explicit in the note.

### Other task- and learner-conditioned references

[[PPR-ARXIV-2505.21692|What Data Enables Optimal Decisions?]] proves an exact span criterion for task-conditioned data sufficiency in a bounded linear-program setting. [[PPR-ARXIV-2511.21056|Bilevel Data Curation]] supplies bounded external evidence for validation-conditioned online weighting and response regeneration. [[PPR-ARXIV-2605.30651|LARK]] supplies bounded evidence for a current-student learnability proxy and regularized trajectory weighting.

[[SYN-TASK-CONDITIONED-SUFFICIENCY-DATA-CURRICULUM-20260904|The query-scoped cross-reference]] treats these as complementary architecture precedents, not as evidence that static leverage, datamodel transport, or a held-partner dynamic curriculum is qualified. BDS/BMO does not test matched-compute transfer; LARK fixes the SFT seed and does not compare with all candidate data; neither supplies calibrated abstention.

The returned first-party extensions sharpen this boundary. The CIFAR-100 feature-headroom assay finds a source-rebinding-sensitive `2.116%` RMSE improvement from model/data relation features but misses its frozen absolute-headroom gate (`R²=0.5272` structure-only, `0.5470` with features; terminal `HEADROOM_TARGET_MISSED`). The RoboMimic Can-MH gate achieves an operator/random SNR ratio of `1.4426` but absolute operator SNR only `0.8533`; it correctly terminates `RESOLVABILITY_GATE_NOT_QUALIFIED` with decision `STOP_BEFORE_SUBSET_CORPUS_AND_DATAMODEL_FIT`. Neither result changes the product terminal.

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

[The original frozen result](file:///Users/jonathangorbachev/dev/9d-learnability-robotwin/benchmarks/robotwin_group_truth_v1/RESULT.json) stopped at the task-disjointness gate and remains a non-instantiability record. A later corrected programme produced a 21-cell full-policy task-group deletion matrix, then Layer-1, Layer-2, mechanistic, depth, and query-conditioned retrospective analyses over the same target table. None of their predictors qualified; all value decisions abstained. The PCA-20 E10 one-seed screen later received a prospectively sealed seed/episode confirmation whose terminal status was `CURATOR_PCA20_CONFIRMATION_NULL_OR_UNRESOLVED`; see [[SYN-LEARNABILITY-PRIOR-WORK-REGISTRY-20260903]] for the bound receipts and exact limits.

### Closed-loop selector

[The selector audit](file:///Users/jonathangorbachev/dev/9d-learnability-integration/tools/toolkit/CLOSED_LOOP_SELECTOR_AUDIT.md) says the plumbing ran but the comparison was invalid: training consumed only a small prefix of each subset, evaluator utility was constant zero, the composite was partial, and evaluation was underpowered. Treat it as an instrumentation failure record, not evidence that selection works or fails intrinsically.

## Meaning

The organizing scientific question is finite-update data value: which intervention helps, hurts, or has no effect for this model, optimizer, budget, task, and evaluator. Proxy scores are candidates until calibrated against that finite intervention. Structural or spectral descriptions can motivate hypotheses but cannot substitute for outcome-grounded value.

## Limits

- Repository prose contains both current findings and inherited assertions.
- Branches are active and some tracked trees were dirty during indexing.
- Exact duplication is handled; semantic duplication and experiment-lineage reuse still require curated IDs.
- Literature summaries are secondary notes until each paper-level claim is tied to an original paper location.

## Current curation unit

The 57-family selected evidence ledger, 87-file checksum appendix, worktree cut, and known-gap matrix remain in [[SYN-LEARNABILITY-ABSOLUTE-EVIDENCE-AGGREGATE-20260903]], but are not a completeness denominator. The current denominator-bound recall artifact is [[SYN-LEARNABILITY-PRIOR-WORK-REGISTRY-20260903]], including repository, untracked-file, session, retained-pane, provider-volume, cloud-payload, proposal, and chronology receipts at explicit cuts.
