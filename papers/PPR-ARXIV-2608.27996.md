---
type: paper
provenance: external-literature
paper_id: PPR-ARXIV-2608.27996
title: "Should I Use This Synthetic Dataset for Training? How to Test with Minimal Real Data"
authors: ["Zhenyu Tao", "Wei Xu", "Xiaohu You", "Petar Popovski", "Osvaldo Simeone"]
year: 2026
doi: null
arxiv: "2608.27996v1"
url: "https://arxiv.org/abs/2608.27996v1"
latest_url: "https://arxiv.org/abs/2608.27996"
identity_status: verified-arxiv
independence_group: unresolved
datasets: ["synthetic binary-classification trials", "real/DT wireless packet-scheduling trajectories", "high-/low-fidelity radio maps"]
models: ["L2-regularized logistic classifier", "offline DQN", "PMNet-style radio-map predictor"]
tasks: ["fixed synthetic-dataset usefulness testing", "sequential paired evaluation"]
categories: ["cs.AI"]
primary_category: "cs.AI"
source_paths: ["https://export.arxiv.org/api/query?id_list=2608.27996", "https://arxiv.org/abs/2608.27996v1"]
extraction_status: full-text-methods-and-key-results-verified-v1
digest_baseline_extraction_status: metadata-and-abstract-verified-full-text-not-read
digest_status: carry-forward
digest_lane: "sequential test / synthetic-data decision"
local_candidate_registry: present
metadata_verified_on: 2026-09-01
created_from_corpus: corpus-7ca780b83ff718e813410163
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260901]]"
additional_digest_sources: ["[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260902]]"]
metadata_rechecked_on: 2026-09-02
full_text_verified_on: 2026-09-02
pdf_sha256: "307211762491a540fe33dbea6cd63bb3339a51affbd5a79ddd0c9bfa4f9c543b"
text_extraction_sha256: "70ca3084cc435e73b97595841b692ed4cc4eab202cf39173e308e82329b6dbbe"
pipeline_map: "[[SYN-LEARNABILITY-PIPELINE-LAYER-MAP-20260902]]"
tags: [paper, external-literature, arxiv-digest, learnability, layer-3, sequential-testing]
---

# Should I Use This Synthetic Dataset for Training? How to Test with Minimal Real Data

> **Verification boundary:** arXiv identity and v1 full text were checked. The method, assumptions, and key reported experiments below are bound to the versioned PDF; they are author-reported findings, not an independent replication. Research-group and experiment-lineage independence remain unresolved.

## Contribution

### Author-reported abstract

> Digital twins (DTs) and learned world models are increasingly used to generate synthetic data that augment the scarce real datasets available for training artificial intelligence (AI) models in engineering systems. Owing to the inevitable simulation-to-reality (sim-to-real) gap, however, augmentation may fail to improve the performance of the trained model on the real data distribution. This paper addresses the resulting decision problem: Given a real dataset, a candidate synthetic dataset, and a fixed learning algorithm, decide whether training on the augmented dataset improves the true, population-level performance, while consuming as few real test data points as possible. Two formulations are considered: a direct test on the mean loss difference between the two trained models, and a symmetry-based test on the paired loss difference, which trades a stronger null assumption for faster evidence accumulation. For the latter, we introduce the {adaptive e-process sign-flip test} (aeSFT), a doubly adaptive procedure that adapts both the number of Monte Carlo sign-flip rounds, and hence the computational cost, and the amount of real test data consumed. aeSFT yields anytime-valid Type-I error control, with no need to pre-specify the test-set size. Experiments on a synthetic-data classification task, a DT-aided wireless packet-scheduling task, and a radio-map prediction task show that aeSFT identifies useful synthetic data using substantially fewer real test samples than mean-based sequential testing, matches the power of fixed-sample sign-flip testing and the paired $t$-test, while keeping the false-positive rate below the target level.

## Digest classification

- Digest role: **carry-forward**
- Lane: **sequential test / synthetic-data decision**
- Local identifier ledger: **present** at `corpus-7ca780b83ff718e813410163`

## Digest-provided relevance

The following interpretation came from the user-supplied Sep 1 digest; it is not a verified quotation or full-text finding.

**Why it matters:** Provides a strong batch-level decision certifier using minimal real data.

**9D read:** Retain as an abstaining sequential-decision comparator.

**Caveat:** Batch-level, not per-candidate; not newly discovered in the Sep 1 scan.

## Sep 2 carry-forward classification

The following interpretation came from the user-supplied Sep 2 digest; it is not a verified quotation or full-text finding.

- Digest label: **aeSFT**
- Digest role: **carry-forward**
- Family: **sequential decision certificate**
- Why it remains: Still the strongest batch-level decision certifier with honest non-rejection, not a per-candidate value estimator.
- 9D read: Retain as the abstaining batch-decision comparator.
- Boundary: Not a Sep 2 discovery; existing canonical note and immutable version are reused.

## System and setting

The paper fixes a learning algorithm `A`, a real training set `D`, and one candidate synthetic set `Dsyn`, trains `f=A(D)` and `fsyn=A(D ∪ Dsyn)`, and evaluates paired loss differences on fresh test units from the real distribution. The scalar loss may be prediction loss, shifted negative reward, completion time, or another declared criterion. The three experiments use synthetic binary classification, offline-DQN packet scheduling, and radio-map prediction (Section II and Section VI).

This is a **Layer-3 decision certifier**: both trained endpoints already exist and the test decides whether the fixed augmentation improves population loss. It has a **Layer-0 dependency** because validity requires a declared scalar evaluator, fresh test units, and the null-specific assumptions below. It is not a Layer-1 or Layer-2 candidate scorer.

## Empirical findings

- Binary classification, one illustrated useful instance: aeSFT crossed the rejection threshold after 680 test samples, versus about 1,410 for the adaptive mean test; fixed eSFT and the paired t-test consumed their prespecified 2,000 samples (Figure 6; extracted text lines 781–789 and 852–866).
- Binary classification, 1,000 independently generated dataset tests: the selected aeSFT parameters yielded reported mean TPR `0.612 ± 0.026`, empirical FPR `0.027 ± 0.007`, and mean alternative stopping time 1,024 samples at target `α=0.1` (Figures 8–9; lines 906–939). The paper explicitly notes that the formal null differs across methods.
- Packet scheduling: aeSFT reported TPR `0.657` after the initial 16 real-environment episodes and `0.778` at mean consumption 88.0; aMT reached `0.717` only at mean consumption 143.6 (Figure 12; lines 1050–1082). Ground-truth usefulness for the study was assigned using 200 held-out real-environment episodes.
- Radio-map MSE: aeSFT reported TPR `0.463` after 50 high-fidelity maps and `0.512` at mean consumption 227.4, with empirical FPR rising from `0.014` to `0.096` at target `α=0.1`; aMT made no rejection in the displayed range (Figures 14–15; lines 1124–1162).

These are author-reported results. No separate atomic effect claim is promoted here because the present task is pipeline placement, not independent reproduction.

## Methods and controls

- **Direct test:** tests whether the mean paired loss improvement is positive. Its anytime-valid adaptive mean test requires a known finite loss bound (Section III, Equations 14–17).
- **Fast symmetry test:** tests a stronger null under which the paired loss-difference distribution is symmetric about zero. aeSFT adapts both Monte Carlo sign-flip rounds and consumed test-data batches (Sections IV–V).
- **Validity conditions:** each new test batch is independent of prior batches, its size is chosen before it is drawn, and the within-batch round count is a stopping time based only on observed sign-flip history. Under the symmetry null, Theorem 1 and Ville's inequality give Type-I control at `α` (Theorem 1, Equation 39; lines 670–720).
- **Comparators:** adaptive mean testing, fixed-data e-process sign-flip testing, and a fixed-sample paired t-test (Section VI, lines 726–740).

## Boundary conditions

- The intervention is one fixed synthetic **batch**, not an unseen individual-candidate value prediction or subset-ranking rule.
- It evaluates already-trained `A(D)` versus `A(D ∪ Dsyn)`; it does not reduce the cost of the matched training interventions themselves.
- The fast guarantee is for a symmetry null, not merely non-positive mean improvement. The paper's empirical FPR plots use the direct mean null for every method while acknowledging that aeSFT's formal guarantee is under the symmetry null (lines 906–910 and 937–939).
- Fresh i.i.d. evaluation units and independent non-overlapping batches are substantive requirements. Reusing correlated robot scenarios, episodes from one latent rollout, or adaptively chosen batches without the stated predictability condition would not inherit the theorem.
- Rejecting certifies evidence of positive improvement at the chosen Type-I level. Failing to reject means unresolved under the available budget, not that the candidate batch is harmful or exactly zero-value.
- The paper does not establish selection-adjusted error control across many candidate datasets. A 9D multi-arm selector would need a separately frozen multiplicity/e-process design.

## Limitations

For 9D, aeSFT is immediately relevant only after a candidate curriculum or batch has been frozen. Its strongest assumptions—symmetry for the efficient variant, fresh independent test batches, and one fixed hypothesis—must be qualified against the actual rollout design. The experiments are classification and wireless/digital-twin tasks, not robot-manipulation replication, and the reported efficiencies do not establish efficiency under Bernoulli success with paired scenario dependence.

## Exact source locations

- Versioned abstract: https://arxiv.org/abs/2608.27996v1
- PDF: https://arxiv.org/pdf/2608.27996v1
- API metadata/abstract: https://export.arxiv.org/api/query?id_list=2608.27996
- Published: `2026-08-28T07:05:38Z`; updated: `2026-08-28T07:05:38Z`
- Locally extracted v1 PDF: `/tmp/learnability-paper-layer-map/2608.27996v1.pdf`, SHA-256 `307211762491a540fe33dbea6cd63bb3339a51affbd5a79ddd0c9bfa4f9c543b`
- Local text extraction: `/tmp/learnability-paper-layer-map/2608.27996v1.txt`, SHA-256 `70ca3084cc435e73b97595841b692ed4cc4eab202cf39173e308e82329b6dbbe`
- Problem and estimand: Section II, Equations 1–14; extracted text lines 172–223 and 266–355
- aeSFT algorithm and guarantee: Section V, Algorithm 1, Theorem 1; lines 600–833
- Experiments: Section VI, Figures 6–16; lines 726–1222
- Conclusions and transfer suggestions: Section VII; lines 1212–1275

## Related work

- [[SYN-ALL-TOPICS-ARXIV-DIGEST-20260901|All-Topics arXiv Digest for 9D Lanes, 2026-09-01]]
- [[SYN-ALL-TOPICS-ARXIV-DIGEST-20260902|All-Topics arXiv Digest for 9D Lanes, 2026-09-02]]
- [[SYN-LEARNABILITY-PIPELINE-LAYER-MAP-20260902|Learnability Literature by Pipeline Layer]]

## Extraction audit

- [x] Metadata verified against the arXiv source
- [x] Versioned arXiv identity recorded
- [x] Author abstract copied from the API
- [x] Full-text method and result passages checked
- [x] Key figures and reported result neighborhoods checked
- [x] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
