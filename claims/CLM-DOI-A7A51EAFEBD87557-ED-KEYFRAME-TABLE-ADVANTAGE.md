---
type: empirical-claim
claim_id: CLM-DOI-A7A51EAFEBD87557-ED-KEYFRAME-TABLE-ADVANTAGE
provenance: external-literature
paper: '[[PPR-DOI-A7A51EAFEBD87557]]'
consensus_eligible: false
stance: supported-by-reported-table-with-prose-discrepancy
comparability: mechanistically-relevant
population_or_model: fine-tuned-video-conditioned-pi0.5-on-RoboReel
intervention: VLM-annotated-keyframes-plus-proximity-weighted-frame-sampling
comparator: uniform-human-video-frame-sampling
metric: task-success-rate-percent
effect: eight-higher-one-equal-one-lower-reported-task-means-in-ED
uncertainty: SEM-across-three-evaluation-runs-per-Appendix-D4-not-training-seed-variation
sample_size: one-checkpoint-per-variant-60-rollouts-per-task-cell
conditions: [clean-training, distracted-demonstration-and-environment-at-evaluation, same-described-video-model-architecture, additional-keyframe-annotation-information]
evidence_type: author-reported-table-with-independent-arithmetic-and-visual-check
source_path: /Users/jonathangorbachev/dev/cross-repo-papers/attachments/papers/2609.08209v2.pdf
source_sha256: 4f0b2629e1e663390e169e7ae24496406246958dbec7bb20f3973de31a9e34ff
source_location: PDF-p6-Table4-and-pp29-30-Appendix-D4
quote: "The uniform and BPP variants differ only in the frame sampling rule; all other architectural components are shared."
independence_group: RoboReel-ASU-NVIDIA-2026
limitations: [paper-prose-says-seven-of-ten, no-training-seed-replication, annotation-cost-and-task-information, no-frozen-actor-memory-recovery-test, release-pending]
created_from_corpus: corpus-92b04db81c08890e2d3e26df
---

# Keyframe video conditioning has higher reported means on eight ED tasks, not every task

## Atomic proposition

In RoboReel v2 Table 4, keyframe-sampled video-conditioned π0.5 has a higher reported success-rate mean than uniform sampling on eight of the ten tasks, an equal mean on one, and a lower mean on one.[4] This is a recount of table means, not a significance test or a claim that eight independent studies support the method.

## Evidence

| ED task | Uniform (%) | Keyframe (%) | Difference (percentage points) |
|---|---:|---:|---:|
| Bowl in Plate | 31.7 | 25.0 | −6.7 |
| Close Drawer | 58.3 | 70.0 | +11.7 |
| Empty Basket | 18.3 | 21.7 | +3.4 |
| Open Lid | 61.7 | 63.3 | +1.6 |
| Pick Cube | 25.0 | 30.0 | +5.0 |
| Press Toaster | 15.0 | 26.7 | +11.7 |
| Push Cube | 6.7 | 31.7 | +25.0 |
| Stack Cups | 5.0 | 11.7 | +6.7 |
| Toys in Basket | 11.7 | 18.3 | +6.6 |
| Toy in Drawer | 6.7 | 6.7 | 0.0 |

Source: PDF p. 6, Table 4; values were parsed from layout-preserving extraction, checked against rendered table regions and aggregated in Python. Recount and original reported uncertainties are retained in `.cache/roboreel-2609.08209/table-recount.json`.[4]

The paper's §4.3 Q1 and project text instead say **seven out of ten**. Preserve that mismatch; do not silently replace the author's sentence or treat it as agreement with the recount.[4][3]

Appendix D.4 specifies one trained checkpoint per model/configuration and three evaluation passes of 20 rollouts each, with SEM over those passes. The project describes mean ± std, which is inconsistent terminology.[4][3] No training-seed uncertainty or formal significance test for the ten differences is supplied in this claim.

## Comparability judgment

**Mechanistically relevant** to phase-aware selection of observations for action conditioning. The architecture/training settings are described as shared between uniform and keyframe variants, but keyframes are pre-annotated using a VLM and task description; information/annotation cost is not matched to uniform sampling.[4]

It is not a comparison of our V8 and learned-v2 systems, a frozen-π0.5 recovery trial, a spectral-memory ablation, or a per-datapoint finite-update valuation result. The actors here are fine-tuned and the input is a human demonstration video.[4]

## Eligibility judgment

Eligible as a bounded, source-checked external descriptive finding in the RoboReel paper note. Not consensus-eligible for the current persistent-memory claim: different intervention, training regime, simulator and outcome history, one research lineage, and no independent reproduction of the released system.

## Audit

- [x] DOI/arXiv alias and canonical paper note linked.
- [x] Atomic table proposition, source hash and page recorded.
- [x] All ten task rows enumerated; differences and win/tie/loss counts computed rather than inferred from the prose.
- [x] Training, evaluation unit, comparator and annotation-information limits retained.
- [x] Table/prose and uncertainty-description disagreements preserved.
- [ ] Released code/data reproduced — official project still labels both Soon.[3]

## Sources

[3] https://roboreel.github.io — RoboReel project and resources
[4] https://arxiv.org/pdf/2609.08209v2 — RoboReel current full paper v2
