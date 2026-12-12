---
type: synthesis
status: retrieved-evidence-pattern
synthesis_id: SYN-GRADIENT-SELECTION-DIGEST-20260925
question: Which supplied September 25, 2026 digest papers help interpret or evaluate the difference between target-gradient-herding-tuned, matched-random-tuned and no-update base models in the frozen PDF gradient-selection reconstruction, including selection effects, real task behavior, causal use of internal changes, training trajectories and harm on non-target tasks?
created_from_corpus: corpus-92b04db81c08890e2d3e26df
experiment_sources: []
eligibility_rule: every identity supplied by the frozen September 25, 2026 digest, including withdrawals; metadata/abstract-level only; no supplied paper is admitted as independent confirmation of the unexecuted replication.
direct_studies: []
reading_priority_ids: ["2609.29988", "2609.30185", "2609.28682", "2609.29278", "2609.29551", "2609.29951", "2609.29499", "2609.29546", "2609.28782", "2609.30264"]
indirect_studies: []
excluded_studies: ["2608.06825", "2608.24098", "2608.25326"]
---

# September 25, 2026 digest: gradient-selection reading synthesis

## Frozen question and what this synthesis is not

The frozen proposition and authoritative source hashes are preserved in `attachments/arxiv-digest-20260925-173008/FROZEN_QUESTION.md` (copied verbatim), together with the initial preparation brief (`attachments/arxiv-digest-20260925-173008/prep-brief.txt`) and the parent correction (`attachments/arxiv-digest-20260925-173008/PARENT_SOURCE_CORRECTION.md`). This synthesis is a reading judgment over supplied identities. It is not an experiment, not a change to the frozen PDF contract, and not a proof or full-text audit.

- Exact unknown: whether any of these broad components **predict or cause** the downstream and causal effects of selection in our actual matched three-model study. Component existence is not the question.
- Denominator: the closed-world set of normalized arXiv IDs supplied by the digest (68 unique IDs: 65 ledger rows and 3 withdrawal rows). The digest's claimed screening population is not independently recounted, and no claim is made that relevant literature was exhaustively searched.

## Reading order (from RELEVANCE_DRAFT.md)

| Order | arXiv | Paper | Why read now | Changed-estimand limit |
|---|---|---|---|---|
| 1 | 2609.29988 | Let Training Guide Selection: Online Synthetic Data Filtering via Real-Anchored Utility | Closest online gradient-selection comparator; real-gradient EMA, conditional batch filtering, matched-drop random controls, Spider executable evaluation. | Full fine-tuning of Qwen2.5-Coder-0.5B-Instruct with LM-head scoring, real-plus-SynSQL data; not fixed-initialization all-LoRA-B Tulu selection. Do not silently add a ninth method. |
| 2 | 2609.30185 | Intrinsic-Extrinsic Coupling in Learning Dynamics | Continuation-conditioned finite-intervention value directly informs restored-state forks, order/retention tests and optimizer-state accounting. | Constrained classifier-head writes and replay/distillation continuations, not candidate-batch value in our Qwen SFT run; interaction is not guaranteed controller benefit. |
| 3 | 2609.28682 | Thinking Leakage: A Causal Audit of NoThink Post-Training in Hybrid Reasoning Models | Bidirectional activation interventions are close to distinguishing newly learned capability from changed access to existing computation. | Think/NoThink post-training and mediation assumptions, not a matched subset-selection effect. |
| 4 | 2609.29278 | Reasoning Instructions Can Break Answer Decoding in Vision--Language Models | Direct evaluation-control relevance: poor immediate decoding can coexist with recoverable hidden-state information. | CoT-prefix multiple-choice VLM scoring, not proof that our native evaluators have this bug; do not equate NLL, probe accuracy and executable correctness. |
| 5 | 2609.29551 | HiPACE: Hierarchical Phase-Boundary Analysis and Controlled Evaluation of Feature Absorption in Sparse Autoencoders | SAE hierarchy and absorption directly affect interpreting crosscoders/SAEs and feature-level interventions. | Features are not automatically concepts; theory/TopK setting and failed instance-proxy limitations remain. |
| 6 | 2609.29951 | Tracking States or Tracking Cosets? An Algebraic Account of Learned State Tracking | Causal subspace swaps and quotient-state hypotheses connect to probes, interchange interventions and DAS. | Algebraic tracking tasks, not our task-tuned LLM; non-normal subgroups are not non-normal matrices. |
| 7 | 2609.29499 | Task-Aware Spectral Pruning: A Mixture-of-Masks Framework for Efficient LLM Inference | Close precedent for relating spectral descriptors to measured ablation effects, with applicability checks and explicit feature-construction cost. | Module pruning/routing rather than data selection; model-dependent rejection prevents importing a universal predictor claim. |
| 8 | 2609.29546 | Generalized Graph Variational Autoencoders: Bounded Divergences Control Posterior Collapse | A strong caution for interpreting probes, mutual information and representation geometry without task gains. | Graph VAEs/link prediction, not LLMs; use as a diagnostic boundary, not matching empirical evidence. |
| 9 | 2609.28782 | The Mechanics of Delta Learning: Target Design for Generalizable Scientific Machine Learning | Target roughness is relevant to target-conditioned gradient structure and why smaller residuals need not be easier to learn. | Molecular-energy GNN residual prediction, retrospective normalization caveats; not a validated data-value feature for this SFT study. |
| 10 | 2609.30264 | AD-WM: Action-Discriminative World Models for Counterfactual Model Predictive Control | Candidate-set-local regret is an informative analogy for evaluating selection decisions rather than global proxy correlation. | Environment-action MPC, not data-value prediction; the analogy is not validated for our candidate bank. |

Tier counts are reading priorities only. A Read-now placement is not study eligibility, and a non-shortlisted paper is not scientifically rejected.

## Complete identity disposition ledger

All 68 supplied identities are listed below; the machine-readable receipt is `generated/all-topics-arxiv-digest-20260925-173008-coverage.json`.

| arXiv | Note | Tier | Rank | Disposition | Record | Positive evidence |
|---|---|---|---|---|---|---|
| 2609.29988 | [[papers/digest-20260925/PPR-DOI-0AF31812DB81C3C6.md\|PPR-DOI-0AF31812DB81C3C6]] | Read now | 1 | new-canonical-note | active | not-assessed |
| 2609.30185 | [[papers/digest-20260925/PPR-DOI-C8CFDEE760673D43.md\|PPR-DOI-C8CFDEE760673D43]] | Read now | 2 | new-canonical-note | active | not-assessed |
| 2609.30264 | [[papers/digest-20260925/PPR-DOI-D030DF890E58A38D.md\|PPR-DOI-D030DF890E58A38D]] | Read now | 10 | new-canonical-note | active | not-assessed |
| 2609.29546 | [[papers/digest-20260925/PPR-DOI-000681D8E4EA20EA.md\|PPR-DOI-000681D8E4EA20EA]] | Read now | 8 | new-canonical-note | active | not-assessed |
| 2609.29499 | [[papers/digest-20260925/PPR-DOI-A467FAF80271EFB0.md\|PPR-DOI-A467FAF80271EFB0]] | Read now | 7 | new-canonical-note | active | not-assessed |
| 2609.28782 | [[papers/digest-20260925/PPR-DOI-C8E1F5B402F14965.md\|PPR-DOI-C8E1F5B402F14965]] | Read now | 9 | new-canonical-note | active | not-assessed |
| 2609.29551 | [[papers/digest-20260925/PPR-DOI-00AFA3D4D79F6C67.md\|PPR-DOI-00AFA3D4D79F6C67]] | Read now | 5 | new-canonical-note | active | not-assessed |
| 2609.29144 | [[papers/digest-20260925/PPR-DOI-E58B29C6441B603C.md\|PPR-DOI-E58B29C6441B603C]] | Supporting |  | new-canonical-note | active | not-assessed |
| 2609.29545 | [[papers/digest-20260925/PPR-DOI-07CF46362CAE8F1C.md\|PPR-DOI-07CF46362CAE8F1C]] | Other lane |  | new-canonical-note | active | not-assessed |
| 2609.29278 | [[papers/digest-20260925/PPR-DOI-6312183089C7B4D7.md\|PPR-DOI-6312183089C7B4D7]] | Read now | 4 | new-canonical-note | active | not-assessed |
| 2609.28609 | [[papers/digest-20260925/PPR-DOI-6004A2A466F28AF9.md\|PPR-DOI-6004A2A466F28AF9]] | Other lane |  | new-canonical-note | active | not-assessed |
| 2609.30063 | [[papers/digest-20260925/PPR-DOI-A16A794346FC711D.md\|PPR-DOI-A16A794346FC711D]] | Other lane |  | new-canonical-note | active | not-assessed |
| 2609.29109 | [[papers/digest-20260925/PPR-DOI-FD05DE860CCCC6B6.md\|PPR-DOI-FD05DE860CCCC6B6]] | Supporting |  | new-canonical-note | active | not-assessed |
| 2609.29166 | [[papers/digest-20260925/PPR-DOI-131024E1B41B3A54.md\|PPR-DOI-131024E1B41B3A54]] | Other lane |  | new-canonical-note | active | not-assessed |
| 2609.29000 | [[papers/digest-20260925/PPR-DOI-3B4E5A014BE32DFB.md\|PPR-DOI-3B4E5A014BE32DFB]] | Other lane |  | new-canonical-note | active | not-assessed |
| 2609.28807 | [[papers/digest-20260925/PPR-DOI-2EAAD5F817CB8874.md\|PPR-DOI-2EAAD5F817CB8874]] | Supporting |  | new-canonical-note | active | not-assessed |
| 2609.29060 | [[papers/digest-20260925/PPR-DOI-F1F36484F44BEF3A.md\|PPR-DOI-F1F36484F44BEF3A]] | Supporting |  | new-canonical-note | active | not-assessed |
| 2609.29409 | [[papers/digest-20260925/PPR-DOI-FC84047E39E1BF93.md\|PPR-DOI-FC84047E39E1BF93]] | Supporting |  | new-canonical-note | active | not-assessed |
| 2609.29951 | [[papers/digest-20260925/PPR-DOI-D05CFBC727654F70.md\|PPR-DOI-D05CFBC727654F70]] | Read now | 6 | new-canonical-note | active | not-assessed |
| 2609.30198 | [[papers/digest-20260925/PPR-DOI-DAD9A97303566119.md\|PPR-DOI-DAD9A97303566119]] | Supporting |  | new-canonical-note | active | not-assessed |
| 2609.29350 | [[papers/digest-20260925/PPR-DOI-F4F54FC637E911CA.md\|PPR-DOI-F4F54FC637E911CA]] | Other lane |  | new-canonical-note | active | not-assessed |
| 2609.29252 | [[papers/digest-20260925/PPR-DOI-6684A854F454EF1F.md\|PPR-DOI-6684A854F454EF1F]] | Other lane |  | new-canonical-note | active | not-assessed |
| 2609.29555 | [[papers/digest-20260925/PPR-DOI-D98EAB5B7F99B21A.md\|PPR-DOI-D98EAB5B7F99B21A]] | Supporting |  | new-canonical-note | active | not-assessed |
| 2609.28865 | [[papers/digest-20260925/PPR-DOI-FF67C7D3DD022323.md\|PPR-DOI-FF67C7D3DD022323]] | Other lane |  | new-canonical-note | active | not-assessed |
| 2609.29505 | [[papers/digest-20260925/PPR-DOI-085D492A1435876D.md\|PPR-DOI-085D492A1435876D]] | Supporting |  | new-canonical-note | active | not-assessed |
| 2609.28561 | [[papers/digest-20260925/PPR-DOI-22B37416792A0B2D.md\|PPR-DOI-22B37416792A0B2D]] | Other lane |  | new-canonical-note | active | not-assessed |
| 2609.29437 | [[papers/digest-20260925/PPR-DOI-FCC07764022F4F4C.md\|PPR-DOI-FCC07764022F4F4C]] | Other lane |  | new-canonical-note | active | not-assessed |
| 2609.27735 | [[papers/digest-20260925/PPR-DOI-D0CD3D6ECC5BEF8E.md\|PPR-DOI-D0CD3D6ECC5BEF8E]] | Supporting |  | new-canonical-note | active | not-assessed |
| 2609.21102 | [[papers/digest-20260925/PPR-DOI-492B7BE0F81BB7EA.md\|PPR-DOI-492B7BE0F81BB7EA]] | Supporting |  | new-canonical-note | active | not-assessed |
| 2609.29735 | [[papers/digest-20260925/PPR-DOI-1383680296E7820B.md\|PPR-DOI-1383680296E7820B]] | Other lane |  | new-canonical-note | active | not-assessed |
| 2609.28798 | [[papers/digest-20260925/PPR-DOI-E17D3FDA5A5D5024.md\|PPR-DOI-E17D3FDA5A5D5024]] | Other lane |  | new-canonical-note | active | not-assessed |
| 2609.29875 | [[papers/digest-20260925/PPR-DOI-4D35C75F1F710994.md\|PPR-DOI-4D35C75F1F710994]] | Supporting |  | new-canonical-note | active | not-assessed |
| 2609.29045 | [[papers/digest-20260925/PPR-DOI-748AC21C9A43632D.md\|PPR-DOI-748AC21C9A43632D]] | Supporting |  | new-canonical-note | active | not-assessed |
| 2603.27188 | [[papers/digest-20260925/PPR-DOI-D515EEF2016B42CF.md\|PPR-DOI-D515EEF2016B42CF]] | Other lane |  | new-canonical-note | active | not-assessed |
| 2609.28575 | [[papers/digest-20260925/PPR-DOI-F636F8E7EB5DCB40.md\|PPR-DOI-F636F8E7EB5DCB40]] | Other lane |  | new-canonical-note | active | not-assessed |
| 2609.29268 | [[papers/digest-20260925/PPR-DOI-1EE2A85CE931042D.md\|PPR-DOI-1EE2A85CE931042D]] | Other lane |  | new-canonical-note | active | not-assessed |
| 2609.29812 | [[papers/digest-20260925/PPR-DOI-5C35907E48AB5B58.md\|PPR-DOI-5C35907E48AB5B58]] | Other lane |  | new-canonical-note | active | not-assessed |
| 2609.29137 | [[papers/digest-20260925/PPR-DOI-9F699DDA4762B22E.md\|PPR-DOI-9F699DDA4762B22E]] | Other lane |  | new-canonical-note | active | not-assessed |
| 2609.28726 | [[papers/digest-20260925/PPR-DOI-4D15797FEB6B39FF.md\|PPR-DOI-4D15797FEB6B39FF]] | Other lane |  | new-canonical-note | active | not-assessed |
| 2609.29756 | [[papers/digest-20260925/PPR-DOI-70186AB8B18502B6.md\|PPR-DOI-70186AB8B18502B6]] | Other lane |  | new-canonical-note | active | not-assessed |
| 2609.29532 | [[papers/digest-20260925/PPR-DOI-74CB6E2F6B7E3887.md\|PPR-DOI-74CB6E2F6B7E3887]] | Other lane |  | new-canonical-note | active | not-assessed |
| 2609.28611 | [[papers/digest-20260925/PPR-DOI-4E47C790E97F25BD.md\|PPR-DOI-4E47C790E97F25BD]] | Supporting |  | new-canonical-note | active | not-assessed |
| 2609.28625 | [[papers/digest-20260925/PPR-DOI-2FF0F3436EC02AE4.md\|PPR-DOI-2FF0F3436EC02AE4]] | Supporting |  | new-canonical-note | active | not-assessed |
| 2609.28979 | [[papers/digest-20260925/PPR-DOI-6805231A036AD402.md\|PPR-DOI-6805231A036AD402]] | Supporting |  | new-canonical-note | active | not-assessed |
| 2609.28999 | [[papers/digest-20260925/PPR-DOI-DF870867693180D6.md\|PPR-DOI-DF870867693180D6]] | Other lane |  | new-canonical-note | active | not-assessed |
| 2609.28885 | [[papers/digest-20260925/PPR-DOI-CBB1DEB0BF40B002.md\|PPR-DOI-CBB1DEB0BF40B002]] | Other lane |  | new-canonical-note | active | not-assessed |
| 2609.28823 | [[papers/digest-20260925/PPR-DOI-B240FFF0F5E92FE5.md\|PPR-DOI-B240FFF0F5E92FE5]] | Other lane |  | new-canonical-note | active | not-assessed |
| 2609.29863 | [[papers/digest-20260925/PPR-DOI-C94D915DAEF0BD45.md\|PPR-DOI-C94D915DAEF0BD45]] | Other lane |  | new-canonical-note | active | not-assessed |
| 2609.29171 | [[papers/digest-20260925/PPR-DOI-34466CA47B89F1DD.md\|PPR-DOI-34466CA47B89F1DD]] | Other lane |  | new-canonical-note | active | not-assessed |
| 2609.30247 | [[papers/digest-20260925/PPR-DOI-6368A2B008C4F6A6.md\|PPR-DOI-6368A2B008C4F6A6]] | Other lane |  | new-canonical-note | active | not-assessed |
| 2609.28811 | [[papers/digest-20260925/PPR-DOI-82E4E5BE1FBDF8C7.md\|PPR-DOI-82E4E5BE1FBDF8C7]] | Other lane |  | new-canonical-note | active | not-assessed |
| 2609.30214 | [[papers/digest-20260925/PPR-DOI-488BC7203A68022A.md\|PPR-DOI-488BC7203A68022A]] | Other lane |  | new-canonical-note | active | not-assessed |
| 2609.28920 | [[papers/digest-20260925/PPR-DOI-0363514399F7CF84.md\|PPR-DOI-0363514399F7CF84]] | Other lane |  | new-canonical-note | active | not-assessed |
| 2609.29669 | [[papers/digest-20260925/PPR-DOI-5D5E514ED8B87773.md\|PPR-DOI-5D5E514ED8B87773]] | Supporting |  | new-canonical-note | active | not-assessed |
| 2609.29204 | [[papers/digest-20260925/PPR-DOI-91F3D02D2A0E5325.md\|PPR-DOI-91F3D02D2A0E5325]] | Other lane |  | new-canonical-note | active | not-assessed |
| 2609.29394 | [[papers/digest-20260925/PPR-DOI-FCBFF61E18A64EF7.md\|PPR-DOI-FCBFF61E18A64EF7]] | Other lane |  | new-canonical-note | active | not-assessed |
| 2609.29382 | [[papers/digest-20260925/PPR-DOI-DC8801562CEEC710.md\|PPR-DOI-DC8801562CEEC710]] | Other lane |  | new-canonical-note | active | not-assessed |
| 2609.30023 | [[papers/digest-20260925/PPR-DOI-7E05199FDBAF99CF.md\|PPR-DOI-7E05199FDBAF99CF]] | Other lane |  | new-canonical-note | active | not-assessed |
| 2609.29822 | [[papers/digest-20260925/PPR-DOI-E1D8C8F538814A67.md\|PPR-DOI-E1D8C8F538814A67]] | Supporting |  | new-canonical-note | active | not-assessed |
| 2606.13877 | [[papers/digest-20260925/PPR-DOI-6AD88E590D90B04E.md\|PPR-DOI-6AD88E590D90B04E]] | Supporting |  | new-canonical-note | active | not-assessed |
| 2609.30192 | [[papers/digest-20260925/PPR-DOI-9FB269E65F4D602F.md\|PPR-DOI-9FB269E65F4D602F]] | Other lane |  | new-canonical-note | active | not-assessed |
| 2609.28682 | [[papers/digest-20260925/PPR-DOI-14FDF601521C9D48.md\|PPR-DOI-14FDF601521C9D48]] | Read now | 3 | new-canonical-note | active | not-assessed |
| 2609.29530 | [[papers/digest-20260925/PPR-DOI-4BA66D2615FCFAF8.md\|PPR-DOI-4BA66D2615FCFAF8]] | Supporting |  | new-canonical-note | active | not-assessed |
| 2609.29664 | [[papers/digest-20260925/PPR-DOI-85DC508AE17173DC.md\|PPR-DOI-85DC508AE17173DC]] | Supporting |  | new-canonical-note | active | not-assessed |
| 2609.29496 | [[papers/digest-20260925/PPR-DOI-CA46058684BD9C75.md\|PPR-DOI-CA46058684BD9C75]] | Supporting |  | new-canonical-note | active | not-assessed |
| 2608.06825 | [[papers/digest-20260925/PPR-DOI-B09CB877E053C051.md\|PPR-DOI-B09CB877E053C051]] | Status exclusion |  | new-canonical-note | withdrawn-by-arxiv | ineligible-withdrawn |
| 2608.24098 | [[papers/digest-20260925/PPR-DOI-68C0956C5DFE36E8.md\|PPR-DOI-68C0956C5DFE36E8]] | Status exclusion |  | new-canonical-note | withdrawn-by-arxiv | ineligible-withdrawn |
| 2608.25326 | [[papers/digest-20260925/PPR-DOI-87DC701D83F7A8A6.md\|PPR-DOI-87DC701D83F7A8A6]] | Status exclusion |  | new-canonical-note | withdrawn-by-arxiv | ineligible-withdrawn |

## Prior-decision ledger (dated 2026-09-25, unchanged by this import)

- The current PDF selection/diagnostics contract stays **fixed**; this import changes no selector, budget, quota, controller or endpoint.
- **No ninth method is implemented.** FROST is recorded as the closest online selection comparator and is not added to the frozen matrix.
- **No experiment was launched**; no cloud job, training run or expensive measurement was authorized or performed by this curation.
- **No claim of replication completion**: the matched three-model study remains unexecuted.
- The PDF contract hash and its reviewed boundaries remain as recorded in FROZEN_QUESTION.md; they were reopened, not edited.

## Boundaries of this synthesis

- Corrected preparation-label gaps: preparation's `arxiv+doi-verified` label was treated as retrieval count only. The publisher re-derived DOI identity from the retrieved DataCite bytes and compared title, ordered listed authors, year, DOI id and arXiv landing identity; failures are recorded per record and blocked identities receive no invented PPR identifier.
- Source-containedness was re-checked as an exact UTF-8 byte slice of the private source message against the frozen digest (character offsets converted to byte offsets); the private message itself is not published.
- Scientific claim eligibility is `not-assessed` for active metadata and `ineligible-withdrawn` for the 3 withdrawn records. Withdrawal is not a mathematical refutation.
- No author abstract is reproduced and no paper-reported number is restated as verified here; the digest's findings remain clearly marked user-supplied triage in each note.

## Carry-over context

- [[papers/PPR-DOI-053971276C877F43|2609.21113v2 — Decoupling Internal Representational Changes and Causal Importance in Fine-Tuned Large Language Models]] is prior September 24 reading context and is explicitly not a member of this digest's 68-identity denominator.
## Parent review chronology (source-only reviews, copied verbatim as attachments)

- `attachments/arxiv-digest-20260925-173008/LATE_REPLICATION_SPEC_REVIEW.md` — source-only review of the paused replication SPEC (delegation `deleg_ea1178f7`), received during this September 25, 2026 curation and recorded as its dated addendum: reported verdict **SPEC FAIL** for the full frequency-conditioned exposure-control primitive, while the narrow weight-value guard itself passed. Its counterexample is source-derived and UNEXECUTED; the earlier real 551-test local parent pass stands but is insufficient for SPEC acceptance; no replication code or source was changed or run during curation and the original files stay read-only. Its reported source SHA-256 `a1dc14d67b60234e1cf67294903791df0c11ba5a06ad1b5b4958e22ed16334d4` is recorded here, not re-verified. This review is a SPEC-level limitation report only: it certifies no QUALITY pass, no runtime integration, no native evaluation and no scientific efficacy.
- `attachments/arxiv-digest-20260925-173008/EDITORIAL_REVIEW.json` — query-scoped reading-map editorial review of this digest's triage (delegation `deleg_3b21cc03`): verdict **PASS**, no material corrections, no writes or execution reported by the reviewer. It read FROZEN_QUESTION.md, RELEVANCE_DRAFT.md, the replication CONTRACT.md/REQUEST_DIAGNOSTICS.txt, the ten Read-now abstracts, the three official withdrawal notices and selected FROST v1 passages, and accepted that FROST is a changed model/data/gradient-block comparison rather than a directly matching replication or an automatic ninth method. Its limitations stand: it is not a full-paper or proof audit, it does not independently verify tier counts, it ran no fresh network check, and it grants no experiment-launch authority.
- Chronology of receipt in this curation: the replication-SPEC review arrived BEFORE this editorial review, not after it, and the two attachment timestamps record that order. Neither review changes the reading tiers below: those tiers are the analyst-generated current-work reading judgment (the RELEVANCE_DRAFT triage over this digest's own listings), which is distinct from the frozen user-supplied digest text that each note labels as user digest commentary. Neither review admits a hypothesis from this digest as a direct study of the frozen question.


## Audit trail

- Corpus snapshot bound in every new note: `corpus-92b04db81c08890e2d3e26df`
- Frozen digest SHA-256: `9d33408f85d3495777f619c71ec5109b15bcc19b356e78724b9e1aa36f72c9bc`
- Source message: session `20260925_173704_9080dc`, message `449098`, character offsets 14741..67931; contiguous slice equality re-checked by the publisher.
- Coverage receipt: `generated/all-topics-arxiv-digest-20260925-173008-coverage.json`
- Curated snapshot built after notes were final: `generated/curated-snapshot-20260925-173008.json`, status content-addressed-uncommitted.
- Retrieval paths credited: arXiv export API (batched), arXiv abstract pages, DataCite DOI records, all retrieved as raw bytes during preparation and re-hashed here.
