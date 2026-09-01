---
type: empirical-claim
claim_id: CLM-LRN-BIF-SUBEPI-NOT-QUALIFIED
provenance: first-party-experiment
paper:
experiment: "[[experiments/EXP-LRN-BIF-QUERY-WIDE]]"
consensus_eligible: false
stance: bounded-negative
comparability: fixed-head-only
population_or_model: OpenPI pi0.5 base frozen features plus anchored convex ridge head
predictor: BIF ranking of complete demos and five action-horizon bins
target: exact retrospective deletion effect on held-out native loss
intervention: exact retrospective deletion of one complete demo or one frozen 10-position bin
comparator: corresponding undeleted anchored-head held-out evaluation
metric: within-pair Spearman and top-one bin accuracy
effect: weak detectable structure below frozen usefulness gate
uncertainty: two-way task bootstrap 90% confidence and 1000 permutations
sample_size: 120 train demos; 30 held-out demos; 15 tasks; 3600 train-heldout pairs
source_location: /Users/jonathangorbachev/dev/9d-learnability-integration/benchmarks/pi05_robomind_bif_query_wide_v1/RESULT.json
source_sha256: daa32775dc8dc26a6af0568357e5982ca77d0fdd8804e86f6a2f72707a1126f7
source_selectors: [/scientific_terminal, /complete_demo_query_result, /subepisode_result, /claim_boundary]
---

# BIF did not qualify subepisode selection

Under the frozen fixed-head RoboMIND evaluator, BIF showed a weak statistically detectable bin-ranking signal, but within-pair Spearman and top-one accuracy failed the declared operational gate. This does not address rollout or full-model finite-update utility.
