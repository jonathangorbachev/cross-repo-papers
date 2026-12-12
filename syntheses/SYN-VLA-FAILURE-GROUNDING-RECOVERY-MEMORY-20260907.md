---
type: synthesis
synthesis_id: SYN-VLA-FAILURE-GROUNDING-RECOVERY-MEMORY-20260907
title: "Failure timing, conditional grounding, and recovery: verdict for the π0.5 full-memory loop"
status: retrieved-evidence-pattern
question: "Do these three papers establish useful components or direct evidence for persistent failure memory causing better frozen-pi0.5 retries?"
created_from_corpus: corpus-92b04db81c08890e2d3e26df
experiment_sources:
  - /Users/jonathangorbachev/dev/9d-memory/experiments/pi05_libero_pro_online_memory_loop_v16_5/FINAL_ADJUDICATION.md
  - /Users/jonathangorbachev/dev/9d-memory/experiments/pi05_libero_pro_full_memory_system_v1/RESULTS.md
eligibility_rule: "Direct support requires native frozen-pi0.5 physical retry improvement caused by legally written persistent memory under matched state, noise, information, and budget controls. Other interventions are indirect only."
direct_studies: []
indirect_studies: [PPR-DOI-276FDE459BEBE39C, PPR-DOI-374B3B97ACD4E46B, PPR-DOI-CFEDB286429FF8CF]
excluded_studies: []
coverage_receipt: .cache/curation/vla-recovery-20260907/coverage-receipt.json
prior_decision_ledger: .cache/curation/vla-recovery-20260907/prior-decision-ledger.json
pre_experiment_recall_gate: RECALL_GATE_BLOCKED
new_experiment_proposed: false
consensus_allowed: false
tags: [synthesis, vla, pi05, memory, failure-detection, visual-grounding, recovery]
---

# Failure timing, conditional grounding, and recovery

> Follow-on companion: [[SYN-ROBOT-MEMORY-FIVE-PAPER-GUIDE-20260909]] adds MEMOBench and the substantively corrected Thermodynamic Learning Part II v3. The original three-paper assessment and historical source cut below are preserved; the companion is not a retrospective run amendment.

## Decision

These are complementary **component-level references**, not three demonstrations of our memory hypothesis.

- **What Matters, When?** is the most useful diagnostic lens for a placement problem: a policy can retain motor competence while selecting the wrong phase-dependent object or destination.
- **FailureSpot** offers a better account of when an attempt became unsuccessful. It does not produce a verified corrective action.
- **LIBERO-Recover** supplies a recovery-centered benchmark and potential scene/demo/history resources. It does not implement cross-attempt persistent memory learning.

Keep the current full canonical-memory objective. Do not replace it with ACT training, a new failure critic, or recovery-policy fine-tuning merely because those are the interventions the papers evaluate. No new experiment, worker prompt, launch, or source-repository edit follows from this curation.

## Target proposition and exclusions

The target is a frozen native π0.5 actor on a precisely bound LIBERO-PRO task. A completed attempt receives an external physical outcome; its event is written into durable HISTORY and LATEST_FAILURE and consolidated; a subsequent process/reset boundary reloads that memory; the read influences native action generation; the next physical attempt is evaluated under a declared attempt cap.

The relevant comparison holds the actor, legal observations, initialization, explicit policy noise, action budget, and shared learned components fixed while changing the persisted event or a real memory mechanism. The endpoint is physical task completion or a prospectively declared efficiency measure—not changed embeddings, lower predictor loss, AUROC, or merely a different action. Independent units are qualified source episodes/tasks/initializations, not timestamps, control branches, or repeated renderings of one fixture.

Exclude direct comparisons with a newly trained ACT actor, fine-tuned recovery policy, π0 rather than π0.5, different simulator states or horizons, and newly supplied target hints unless those changed identities and information budgets are declared. This is a literature relevance assessment, not a new experimental protocol.

## How the papers map onto the loop

```text
π0.5 attempt
    ↓
externally measured progress, failure and physical outcome
    ↓      FailureSpot: localize the failed interval;
           do not smear terminal failure across successful prefixes
legal event → durable HISTORY + LATEST_FAILURE → consolidation
    ↓      our system's persistence and memory-learning claim;
           none of these papers establishes this edge
reset/reload → phase-, object- and destination-bound memory read
    ↓      What Matters, When?: preserve the referent and geometry
           needed at this phase; invariance alone is insufficient
native generation → new physical attempt → outcome
           LIBERO-Recover: evaluate recovery from failed states,
           distinct from original-start retries and accumulated memory
```

This is an explanatory mapping, not a claim that the three methods already compose into a working system.

## Paper-specific findings

### 1. FailureSpot — failure timing, not corrective memory

[[PPR-DOI-276FDE459BEBE39C|FailureSpot]] evaluates π0, π0-FAST and OpenVLA on LIBERO-10. It trains a lightweight detector from policy representations using weak action-derived labels plus actively selected human timestamp labels.

The decisive label distinction is that a recovered successful episode can contain a failed interval, and a failed episode can contain useful successful prefixes. For example, **if** grasp succeeded but placement failed, the terminal label is not evidence to avoid the grasp itself. This is an illustrative implication, not a new diagnosis of our fixture.

For π0 on unseen tasks, FailureSpot-MLP reports 90.5 timestamp AUROC versus SAFE-MLP's 76.6. FailureSpot-LSTM does not beat SAFE-LSTM on unseen OpenVLA timestamp AUROC (66.5 versus 67.7). A subsequent original-figure audit narrows the weak-supervision conclusion: Table 2 gives π0 weak-only MLP 30.7, but Figure 3's nominal 60%-pretraining/0%-annotation cell gives 78.8. The paper does not reconcile the conditions or values, so the weak-only baseline and its improvement margin remain unresolved. The complete-method detector comparison does not by itself establish reliable label-free detection or corrective-action knowledge.

[[CLM-DOI-276FDE459BEBE39C-PI0-UNSEEN-TIMESTAMP-AUROC]] is eligible here only as an indirect detector result. There is no π0.5 recovery intervention, calibrated corrective cost, or writer/reset/read comparison.

### 2. What Matters, When? — preserve destination identity and geometry

[[PPR-DOI-374B3B97ACD4E46B|What Matters, When?]] distinguishes object selection during picking from receptacle selection during placement. Its main ACT package reaches 88.5% versus standard ACT's 14.0% end-to-end success in randomized-receptacle, mixed-distractor simulation; augmentation-only reaches 64.0%. The comparison includes training changes and extra target information.

The more useful representation observation is that augmentation-only produces **stronger clean/distractor invariance** than Modified ACT while retaining **weaker destination geometry** and worse conditional placement. A compact or stable representation can erase precisely the distinction needed for the next decision. These representation analyses remain correlational; the prompt-swap probe establishes input-level target redirection, not a complete internal mediation result.

The π0.5 case is much narrower: a checkpoint fine-tuned to expect an RGB cue succeeds in 20/25 trials without that cue and 25/25 when it is restored. That is not generic prompting of an untouched π0.5. The regularized checkpoint receives more explicit destination language, preventing a fair method ranking. The paper is a four-page, non-archival workshop extended abstract with five trials per VLA subgoal/condition.

See [[CLM-DOI-374B3B97ACD4E46B-ACT-T2-MIXED-DISTRACTORS]] and [[CLM-DOI-374B3B97ACD4E46B-PI05-EXPECTED-CUE-RESTORATION]]. Our relevance judgment is architectural: a useful Φ/read must retain the right object, destination, phase and consequence distinctions. The paper does not show that our current failure was caused by visual grounding or that a latent prefix projection is semantically compatible with π0.5.

### 3. LIBERO-Recover — useful substrate, different estimand

[[PPR-DOI-CFEDB286429FF8CF|LIBERO-Recover]] starts from recorded failure scenarios and measures subsequent recovery. Scene states, human recovery demonstrations, and pre-failure history can play different roles; complete released linkage and compatibility remain unverified.

Two results limit easy conclusions:

- Recovery-data fine-tuning improves OpenVLA-OFT's reported recovery score from 20.8% to 25.4%, but ordinary LIBERO changes from 97.1% to 96.6%. Training from recovery states does not automatically establish improved handling of a policy's own online errors.
- An initial-frame temporal reference improves the reported recovery score from 20.8% to 26.8%. A qualified short-history reference is therefore a serious alternative to attributing an improvement to long-term memory. See [[CLM-DOI-CFEDB286429FF8CF-INITIAL-FRAME-RECOVERY]].

A new full-text caution: §3.5 reports 2,178 scenarios, whereas Figure 5 and its suite counts give 2,117. Qwen3.5 supplies localization/type annotations, distinct from human recovery demonstrations. The paper's population and released-asset inventory cannot be assumed to be fully reconciled.

The earlier idea of a small recovery-scene slice is retained only as a **future resource candidate**, not a cleared next experiment. Replacing the current launcher would change reset semantics, gripper conditioning, perturbations, action horizon and input interface. The source/reset/native bridge still has to be valid independently of the dataset name.

## First-party cross-reference: what the retrieved sources actually say

These are historical, first-party implementation/report sources. They are not additional external literature studies, and this curation did not independently rerun their physical verifiers.

### Historical V16.5 loop report

[Original adjudication](file:///Users/jonathangorbachev/dev/9d-memory/experiments/pi05_libero_pro_online_memory_loop_v16_5/FINAL_ADJUDICATION.md), lines 5–11 and 23–36, SHA-256 `f2b87823621078dfbebd63fc71f577da98d74b16c5fc15f9ce2127b82f2259c3`.

It reports a source failure and three failed retries, with no post-success controls opened. Its wording explicitly rejects an accumulation-benefit or memory-success claim. This is a bounded historical negative report, not a null for every full canonical-memory system and not evidence that more recovery data is the missing ingredient.

### Historical consequence-score implementation

[Original implementation](file:///Users/jonathangorbachev/dev/9d-memory/experiments/pi05_libero_pro_online_memory_loop_v16_5/model/live_consequence.py), lines 86–112, 133–148, and 170–174, SHA-256 `62261159e00a382d447396ff28278d759bef8926ddc535dd97d1495a13343bb1`.

The historical `energy` returns negative squared normalized distance from a failure profile. Structurally, minimizing that score rewards deviation from the profile; it does not itself specify the correct destination or corrective consequence. That observation motivates care about failure timing and task-relevant geometry, but it does not establish that visual grounding caused the V16.5 outcomes. This file is an older lane, not an assertion about the newer canonical runtime.

### First full-memory integration job

[Original results](file:///Users/jonathangorbachev/dev/9d-memory/experiments/pi05_libero_pro_full_memory_system_v1/RESULTS.md), lines 13–22, SHA-256 `ec7e78abd2f03f8caf6e6097822ff8a86c9ffc043c5234b691c35479c7f67a12`.

This job's source succeeded after mismatched stabilization, so the full-memory writer and fresh reader never started. Local component tests were not full physical memory execution. The later reset/bridge assignment in the conversation is a separate bounded authorization; its newest execution is not adjudicated by this paper curation. Do not transfer the old job's status to an uninspected successor.

[Captured source copies and hashes](file:///Users/jonathangorbachev/dev/cross-repo-papers/.cache/curation/vla-recovery-20260907/original-sources.json) preserve the exact text used here even if active source files later change.

## Method identity and comparability

| Field | Current target | FailureSpot | What Matters, When? | LIBERO-Recover |
|---|---|---|---|---|
| Actor/model | Frozen native π0.5 | π0, π0-FAST, OpenVLA | Trained ACT variants; fine-tuned π0.5 case | Multiple VLA/WAM models; listed OFT comparisons |
| Features/projection | Canonical Φ/read and native-generation bridge under qualification | Policy internal representation | Phase-conditioned crops/masks, learned visual states | Failure-scene observations; initial-frame variant |
| Data unit/partition | Legal episode → memory → matched retry; exact local fixture identity | Timestamp labels; three seen/seven unseen tasks | Scripted demos and seed-clustered trials; small VLA subgoals | Recorded failure scenarios; release/split custody incomplete here |
| Score/polarity | Declared task-consequence energy, lower is better; physical endpoint authoritative | Failure probability/AUROC, higher detection quality is better | ACT training objective and task success | Recovery success rate, higher is better |
| Learner/update | Actor frozen across event write/reload | Detector training | Policy/architecture training changes | Recovery fine-tuning or added temporal input |
| Comparator | Actual memory-content/lesion controls with shared components | Other detectors/supervision | Standard and augmentation ACT; cue-deprivation VLA control | Standard task/recovery variants and temporal input |
| Budget/endpoint | Frozen attempt cap; physical task completion | Offline detection metrics, not retry success | 600 simulated or 20 hardware trials per ACT cell; 5 per VLA subgoal/condition | Recovery horizon and perturbed saved-state evaluation differ |
| Independent unit/verifier | Qualified episode/task; native predicate plus replay as declared | Clustered trajectory/task; human onset labels | Seed/task and physical/simulated trial; task success | Scene/task lineage; task completion and annotation taxonomy |

None is an exact replication. The papers answer different component questions; their positive numbers cannot be pooled into a full-system effect size or consensus claim.

## Retrieval coverage and recall boundary

The source cut is **`corpus-92b04db81c08890e2d3e26df`**, verified with `scripts/corpus.py verify`: manifest/database agreement and SQLite integrity passed. The source index itself was not rebuilt or refreshed.

Exact-title/identifier searches were performed in curated collections and source FTS before broader retrieval. The frozen source queries returned:

1. Three arXiv IDs, FailureSpot, conditional visual grounding, LIBERO-Recover: zero indexed matches.
2. `LIBERO OR pi05 OR pi0.5 OR TRANSPORT_NO_PLACEMENT`: 473 indexed matches.
3. `(failure AND timestamp) OR receptacle OR "visual grounding"`: 37 indexed matches.

Read-only SQLite counts confirm those results are not CLI-limit truncations. Their union is **499 index candidates**, not 499 studies. The pre-addition curated search yielded **32 distinct adjacent notes**; three exact local post-index sources and the three requested external studies were added separately. Every candidate has an explicit disposition/reason in the receipt. Unreopened discovery candidates are excluded from this synthesis, **not declared irrelevant to future experiment recall**.

- [Denominator-bound coverage receipt](file:///Users/jonathangorbachev/dev/cross-repo-papers/.cache/curation/vla-recovery-20260907/coverage-receipt.json)
- [Exact source-query counts and files](file:///Users/jonathangorbachev/dev/cross-repo-papers/.cache/curation/vla-recovery-20260907/fts_summary.json)
- [Prior-decision ledger](file:///Users/jonathangorbachev/dev/cross-repo-papers/.cache/curation/vla-recovery-20260907/prior-decision-ledger.json)
- [Verified arXiv metadata](file:///Users/jonathangorbachev/dev/cross-repo-papers/.cache/curation/vla-recovery-20260907/metadata.json)
- [Verified DOI aliases](file:///Users/jonathangorbachev/dev/cross-repo-papers/.cache/curation/vla-recovery-20260907/doi-metadata.json)

**`RECALL_GATE_BLOCKED` for any new experiment/spend recommendation.** This bounded curation does not reopen all source candidates, close current live-run/cloud custody, or adjudicate every historical stop rule. Prior session corrections and the current conversation were consulted, but no new experiment is proposed. This is a retrieved evidence pattern, not corpus-wide consensus or a completed pre-experiment authorization gate.

## Incremental unknown and final verdict

The explicit remaining unknown is:

> Does legally observed, phase- and destination-bound failure memory causally improve a subsequent native π0.5 physical attempt beyond matched empty/wrong/shuffled, latest-only or genuinely frozen-history controls and qualified short-history alternatives?

The three papers do not answer that conjunction. They clarify what a successful memory system must not confuse: failure timing with episode outcome, stable features with decision-sufficient geometry, a reference frame with durable learning, or recovery training with online memory-caused improvement. Preserve that distinction and the existing canonical-memory assignment rather than starting another experiment from this literature review.
