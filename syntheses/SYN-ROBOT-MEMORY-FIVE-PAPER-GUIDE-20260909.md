---
type: synthesis
synthesis_id: SYN-ROBOT-MEMORY-FIVE-PAPER-GUIDE-20260909
title: "Five-paper guide for the current frozen-π0.5 full-memory experiment"
status: retrieved-evidence-pattern
question: "How do these five papers constrain interpretation of the existing full-memory failure-write-update-fresh-retry experiment without changing its frozen contract?"
created_from_corpus: corpus-92b04db81c08890e2d3e26df
experiment_sources:
  - /Users/jonathangorbachev/.hermes/handoffs/memory-verdict-accumulating-real-run-v1/ASSIGNMENT.md
eligibility_rule: "Direct support requires the same frozen actor, legal memory-side updates, fresh-process accumulated checkpoint lineage, matched state/noise/budget controls and physical endpoint; other contributions are indirect."
direct_studies: []
indirect_studies: [PPR-DOI-276FDE459BEBE39C, PPR-DOI-374B3B97ACD4E46B, PPR-DOI-CFEDB286429FF8CF, PPR-DOI-C98F39CF73868FD2, PPR-DOI-5186AF2D0A26749C]
excluded_studies: []
coverage_receipt: .cache/curation/robot-memory-five-papers-20260909/coverage-receipt.json
prior_decision_ledger: .cache/curation/robot-memory-five-papers-20260909/prior-decision-ledger.json
pre_experiment_recall_gate: RECALL_GATE_BLOCKED
new_experiment_proposed: false
consensus_allowed: false
tags: [synthesis, robotics, pi05, memory, failure-recovery, literature-guide]
---

# Five-paper guide for the current frozen-π0.5 full-memory experiment

## Decision

Use these five papers together as a **diagnostic and interpretation guide** for the existing experiment. They address different links in the chain; they do not jointly prove that our memory improves retries.

The two additions are [[PPR-DOI-C98F39CF73868FD2|MEMOBench]] and [[PPR-DOI-5186AF2D0A26749C|A Thermodynamic Theory of Learning Part II, v3]]. The previous three remain [[PPR-DOI-276FDE459BEBE39C|FailureSpot]], [[PPR-DOI-374B3B97ACD4E46B|What Matters, When?]] and [[PPR-DOI-CFEDB286429FF8CF|LIBERO-Recover]]. This guide extends [[SYN-VLA-FAILURE-GROUNDING-RECOVERY-MEMORY-20260907]]; it does not rewrite that historical evidence cut.

**Important correction:** thermodynamic-learning v3 explicitly withdraws the older scalar-capacity threshold, unconditional volume monotonicity and universal dissipation-to-forgetting inference.[7] Do not use those withdrawn claims to explain our robot results.

## Target proposition and protected experiment identity

The existing question is whether experience from an actual physical failure, written and trained into the complete canonical memory, survives a writer exit and is consumed by a fresh frozen-π0.5 attempt in a way that improves its verified physical outcome relative to matched controls.

The referenced assignment specifies one existing LIBERO-PRO development fixture, full learned-v2 memory, a frozen actor, at most four main attempts, checkpoint succession, and EMPTY, FROZEN_START, CORRECT_REPEAT, WRONG_BOUND and SHUFFLED_BINDING comparisons. The authoritative conditions and bounds are in the assignment, not in this literature note.

Independent scientific units are qualified episodes/initializations or histories appropriate to the claim, not per-decision memory events, stored rows, checkpoints, aliases or repeated rendering of one trajectory. A single consumed development fixture does not establish transfer or broad superiority.

## How the five papers fit together

| Reference | What it actually contributes | Question to ask of our existing evidence | What it does not establish |
|---|---|---|---|
| FailureSpot | Timestamp-level failure detection; avoids treating every prefix of a failed episode as failed.[9] | Which action interval actually failed, and is the external consequence attached to the actions that produced it? | A verified corrective action, successful retry, or durable-memory benefit. |
| What Matters, When? | Conditional grounding: relevant object or destination depends on phase and task state.[10] | Did memory bind the correct object, arm/referent, destination and phase when it influenced the next decision? | That a changed embedding or restored cue is automatically useful cross-attempt memory. |
| LIBERO-Recover | Recovery-centred scenes and an action-retry → adaptation → object/environment-recovery taxonomy.[11] | Was there a qualifying failure, what recovery was required, and did the later physical action actually recover? | That restarting successfully is caused by accumulated experience. |
| MEMOBench | Storage/update/compression-labelled executable checkpoints alongside end-to-end success.[3] | Did we retain the right event, revise stale information, preserve needed distinctions through consolidation, and use the result? | Direct access to latent memory state, byte-compression quality, or cross-process learned recovery. |
| Thermodynamic Learning Part II, v3 | Target-specific finite-horizon reachability under specified future updates, state and cost.[7] | Can the allowed memory update and frozen actor interface affect the corrective behavior within this contract, rather than merely move an internal quantity? | Universal rank-collapse diagnosis, guaranteed learning, or a validated robot plasticity predictor. |

```text
actual π0.5 failure
    → external action/consequence and failure-interval evidence       FailureSpot
    → correctly bound object / destination / phase                  What Matters, When?
    → full memory write → actual memory-side update → consolidation
    → writer exits → fresh process loads the successor checkpoint
    → retained / revised / consolidated information is used        MEMOBench lens
    → native candidate choice within the fixed allowed interface    Reachability lens
    → physical recovery or failure under matched controls           LIBERO-Recover lens
```

This is our synthesis. The papers do not implement this combined 9D architecture or supply a ready-made five-paper algorithm.

## Use now: interpret existing receipts, do not amend the run

The requested use is recorded for the current experiment and future reviews of its return. There is no new worker message, cloud submission, model installation, training loss, benchmark switch, or evaluator change in this curation.

Read the already-required artifacts in this order:

1. **Qualifying failure.** Identify the initial physical failure and exact external predicate. A source episode that already succeeds does not provide the requested failure/retry chain.
2. **What entered memory.** Check action/outcome custody and any recorded entity/phase binding. Do not smear a terminal failure across valid earlier actions, use an unexecuted suffix as if it happened, or claim an unavailable annotation was observed.
3. **What changed and persisted.** Separate event growth, actual optimizer updates, consolidation state and checkpoint hashes. Distinguish a repeat from an update-bearing attempt. Fresh-reader input must equal the preceding main writer's successor, not merely have the same event count.
4. **Whether the changed content mattered.** Read candidate scores and selected actions only at matched observations/noise and under the existing process-identity rules. Changed scores show influence, not corrective competence. If the fixed menu's corrective-action coverage was not measured, mark it unknown; do not infer it from the presence of multiple candidates or a nonzero gradient.
5. **Physical outcome and comparisons.** Read the exact task predicate and EMPTY/no-new-write/same-memory-repeat/wrong/shuffled controls. Failure localisation, lower prediction loss or more memories cannot substitute for this endpoint. A control success or irreproducible same-memory repeat constrains attribution even if FULL succeeds.
6. **Missing observables.** Mark unlogged storage/update/compression or retention details **unmeasured**. Do not retroactively label existing counters as certified MEMOBench metrics or claim new gates were frozen before outcomes.

A first success is an acquisition endpoint. It is not proof of retention, transfer or reliable future correction. At the cap, report the physical result, lineage, content-specific evidence, reproducibility and censoring separately.

## Paper-specific findings and strongest limits

### MEMOBench: useful decomposition, changed training regime

[[CLM-DOI-C98F39CF73868FD2-ALIGNMENT-SR-REPLAN5]] records its bounded positive alignment contrast. All main rows are fine-tuned; the controlled alignment setting trains the actor's action and VLM experts as well as memory.[3] It cannot serve as a frozen-actor memory-side-only replication.

Its process rates are simulator-checkpoint completion measures, not latent-state readouts. Checkpoint reachability and execution remain potential confounds. Its oracle uses additional truth text during **both fine-tuning and evaluation**, and its shuffled-memory control shuffles subgoals **during training**.[3] Neither is identical to our current inference/reload controls.

For any later MEMOBench adoption, first consult the paper note's **Public evaluator and release caveats**: the public script defaults to 400 rather than 1,200 steps, reports pooled rather than paper-table macro rates, and independently latches checkpoint predicates.[12][3]

Its release license also differs from the paper's announced code/data terms.[13][14]

These are verified source-custody warnings, not instructions to change the current experiment or a claim that its results are invalid.

### Thermodynamic Learning v3: useful distinction, not a diagnosis

The formal minimum-energy result concerns an arbitrary-input linear response model with a fixed target, reference trajectory, horizon and metric. Nonlinear updates, data-mixture constraints and a fixed loss can make that reachable set unattainable for the actual learner.[7] The relation to our discrete candidates and memory-side optimizer is conceptual until separately instantiated and validated.

Preserve [[CLM-DOI-5186AF2D0A26749C-PILOT-GRADIENT-BEATS-RESPONSE]]: its exploratory response proxy loses to the simple gradient baseline on the reported twenty-step correlation in every seed.[7] This does not test the full Gramian theorem, but it prevents citing the paper as empirical validation of a superior general diagnostic.

### Earlier papers: retain their original exclusions

Failure detection, phase-dependent grounding and within-episode recovery are complementary to the memory question, not substitutes for its causal test.[9][10][11] The earlier synthesis retains the source-specific numeric, information-budget and release-custody caveats; adding these papers does not remove those limits.

## Eligible direct evidence and shared bounded proposition

**No directly comparable external study among this user-defined set establishes our complete frozen-actor, learned-memory, write-exit-reload, accumulated-retry claim.** This is a retrieved evidence pattern, not consensus or a claim about all literature.

The useful common interpretation is narrower: outcome-only evaluation and undifferentiated “memory works/fails” language hide distinct failure modes. Keep evidence of storage, update, binding, usable influence and physical execution separate; make improvement claims only at the endpoint and under the controls actually run.

## Retrieval coverage and exclusions

Evidence cut: `corpus-92b04db81c08890e2d3e26df`; corpus verification passed before curation. Newly retrieved PDFs are separately content-addressed external additions, not retroactively part of that source scan.

- User-defined denominator: the two supplied identities plus the three already-curated identities, verified as five unique papers in `coverage-receipt.json`.
- Curated notes, claims, syntheses and the identifier ledger were searched before adding the two identities; no existing canonical note for either new ID was found.
- Source FTS exact-ID/title queries for the five papers returned no indexed-body hits. A broader task-preserving/reachability query returned three first-party literature-file candidates. All were reopened and excluded because the matched row concerns CFNBC, not either new paper; copied rows are not independent evidence.
- Returned FTS counts were checked against read-only SQLite counts and were unsaturated. Queries and full result files are preserved in `.cache/curation/robot-memory-five-papers-20260909/`.
- The source snapshot predates these September paper additions and does not index the curated notes. Empty FTS results do not mean a paper or current experiment is absent.
- v2 and v3 of 2602.07950 are one study, not two votes. v2's withdrawn claims are explicitly superseded.

**New-experiment recall remains `RECALL_GATE_BLOCKED`.** This task did not enumerate every historical plan/result/stop rule or reconcile live cloud work. It curates this paper set and preserves the existing contract; it does not recommend or clear additional spend. The incremental unknown remains the existing empirical question—whether actual accumulated memory causes a better physical retry—and the literature does not answer it.

## Audit trail and chronology

The current assignment was reopened at `/Users/jonathangorbachev/.hermes/handoffs/memory-verdict-accumulating-real-run-v1/ASSIGNMENT.md`, SHA-256 `19ab7bf470ccf3ec94fedb753080b2e96849d27b1bd63470f796e32554e5cab9`; relevant ranges are lines 5–7, 34–51 and 55–59. This is a **protocol**, not evidence that its execution has completed. No new live run status was inspected or asserted here.

This memo follows the prior assignment. It is not a prospective gate, a retrospective amendment, or permission to resume/replace a stopped job. On any later code/data/evaluator change, freeze a child method identity and complete the full recall gate before new experimental work.

Receipts:

- `.cache/curation/robot-memory-five-papers-20260909/coverage-receipt.json`
- `.cache/curation/robot-memory-five-papers-20260909/prior-decision-ledger.json`
- `.cache/curation/robot-memory-five-papers-20260909/current-protocol-binding.json`
- `.cache/curation/robot-memory-five-papers-20260909/identity-verification.json`
- `.cache/curation/robot-memory-five-papers-20260909/primary-pdf-manifest.json`
- `.cache/curation/robot-memory-five-papers-20260909/pdf-page-anchors.json`
- `.cache/curation/robot-memory-five-papers-20260909/pilot-table-audit.json`

[[Memory Program]] · [[Literature Map]] · [[SYN-VLA-FAILURE-GROUNDING-RECOVERY-MEMORY-20260907]]

## Sources

[3] https://arxiv.org/pdf/2609.07047v1
[7] https://arxiv.org/pdf/2602.07950v3
[9] https://arxiv.org/pdf/2609.04277v1
[10] https://arxiv.org/pdf/2609.05376v1
[11] https://arxiv.org/pdf/2609.05178v1
[12] https://raw.githubusercontent.com/Collab-Gen/MEMOBench/9f5c8511697ef427d6340f7b5eba9d1f710f6995/src/eval.py
[13] https://raw.githubusercontent.com/Collab-Gen/MEMOBench/9f5c8511697ef427d6340f7b5eba9d1f710f6995/LICENSE
[14] https://huggingface.co/api/datasets/SunSeaLucky/MEMOBench
