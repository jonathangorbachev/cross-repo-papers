---
type: empirical-claim
claim_id: CLM-DOI-A12D7FBD768C2DF9-RECOVERY-AUGMENTED-FOLDING
provenance: external-literature
paper: '[[PPR-DOI-A12D7FBD768C2DF9]]'
consensus_eligible: false
stance: supported-as-author-reported-comparison
comparability: mechanistically-relevant
population_or_model: pi0-with-training-time-RTC-four-garment-real-robot-folding
intervention: demonstrations-plus-human-recovery-data-policy-training
comparator: demonstrations-only-RTC-multi-task-policy
metric: average-complete-task-success-rate-percent
effect: 80.75-to-95.00-percent-plus-14.25-percentage-points
uncertainty: no-confidence-interval-or-training-seed-variation-reported
sample_size: stated-default-30-physical-trials-per-garment-category-unless-otherwise-specified
conditions: [real-robot, complete-long-horizon-episode, no-human-intervention-during-successful-evaluation, policy-training-not-frozen-actor-memory]
evidence_type: author-reported-table-visually-checked-and-arithmetic-recomputed
source_path: /Users/jonathangorbachev/dev/cross-repo-papers/attachments/papers/2609.10243v1.pdf
source_sha256: 19d5934d2c2c3091d895846dd7c301b7b690b9ef02b669a4bf9296ae2cfda53a
source_location: PDF-pp6-7-Tables2-3-and-Recovery-Data-Utilization
quote: "from 80.75% to 95.00%"
independence_group: FolDeX-Fudan-Midea-CMU-2026
limitations: [unmatched-added-data-amount, no-per-example-value-labels, incomplete-training-detail, heterogeneous-task-effects, raw-trial-counts-unavailable, composite-score-contract-mismatch]
created_from_corpus: corpus-92b04db81c08890e2d3e26df
---

# Recovery-augmented π0 training reports higher average complete-task folding success

## Atomic proposition

FolDeX Tables 2–3 report that a multi-task π0 policy trained with RTC and recovery-augmented data reaches **95.00% average complete-task success**, compared with **80.75%** for the demo-only RTC multi-task baseline. The difference computed from those reported means is **14.25 percentage points**.[3]

## Evidence

| Garment | Demo-only SR (%) | Recovery-augmented SR (%) | Difference (pp) |
|---|---:|---:|---:|
| Shirt | 93.00 | 90.00 | −3.00 |
| Skirt | 90.00 | 90.00 | 0.00 |
| Pants | 63.33 | 100.00 | +36.67 |
| Towel | 76.67 | 100.00 | +23.33 |
| Reported average | 80.75 | 95.00 | +14.25 |

PDF pp. 6–7 were rendered and visually checked against layout-preserving text. Decimal arithmetic is retained in `.cache/foldex-2609.10243/table-check.json`. The paper additionally reports FoldScore increasing from 75.59 to 82.53, but that composite's complete reproduction is limited by a missing appendix and disagreement with the published scoring text.[3][9]

The evaluation paragraph specifies 30 independent physical trials per garment category unless otherwise noted, randomized configurations and complete-task success without human intervention. It does not provide a training-seed distribution or confidence interval. The printed 93.00% Shirt baseline is retained literally rather than converted to an invented integer count.[3]

## Comparability judgment

**Mechanistically relevant** to using corrective experience for subsequent robot learning. This is a data-augmentation-plus-policy-training comparison, not fixed-weight episodic-memory retrieval. Data quantity, exposure and recovery-content specificity are not isolated by a matched-extra-data control in the supplied paper.[3]

The average improvement does not imply that every garment benefits; the two largest gains occur on Pants and Towel. It also does not supply causal keep/delete value for individual trajectories or predict the value of transferring those actions into LIBERO or another embodiment.

## Eligibility judgment

Eligible as a bounded author-reported physical result in the paper note. Not consensus-eligible for our frozen-actor memory mechanism, not an independent reproduction, and not a complete training/data-release audit.

## Audit

- [x] Canonical DOI/arXiv identity and local version-pinned PDF linked.
- [x] Exact table values, differences and non-improving categories retained.
- [x] Physical endpoint, comparator and policy-training intervention distinguished.
- [x] Unknown uncertainty, training budget and exact raw denominator left unknown.
- [x] Composite-scoring discrepancy kept separate from task-success reporting.
- [ ] Raw trial records and full recovery-data/optimization custody independently verified.

## Sources

[3] https://arxiv.org/pdf/2609.10243v1 — FolDeX full paper v1
[9] https://huggingface.co/datasets/Midea-AIRC/Foldbench/raw/b4fc38627b23ff1296f16038e507226367364061/score.txt — dataset-score at pinned revision
