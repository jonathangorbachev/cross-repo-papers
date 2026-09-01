---
type: experiment
provenance: first-party-experiment
experiment_id: EXP-LRN-BIF-QUERY-WIDE
status: executed-bounded-negative
claim_allowed: true
allowed_claim_type: fixed-head-retrospective-qualification-only
embedded_contract_container: /Users/jonathangorbachev/dev/9d-learnability-integration/benchmarks/pi05_robomind_bif_query_wide_v1/RESULT.json
result_paths:
  - /Users/jonathangorbachev/dev/9d-learnability-integration/benchmarks/pi05_robomind_bif_query_wide_v1/RESULT.json
source_hashes:
  result_json_file_sha256: daa32775dc8dc26a6af0568357e5982ca77d0fdd8804e86f6a2f72707a1126f7
embedded_contract_hashes:
  query_protocol_sha256: 77a105906aacd2a0ffe1b869e4c9a77bb318061a5af90044c34c6d7d01299d4d
  source_bif_protocol_sha256: 97c07eb1dc936d6bc734b0d912f3dc2651b425c5c2e9bf499ad9c0c0b397905b
evidence_selectors:
  - /scientific_terminal
  - /complete_demo_query_result
  - /subepisode_result
  - /claim_boundary
source_repository_head: 0f66186fd29d264b6ae33803a4e13160ef2d4b43
source_tracked_clean_at_review: true
related_claims:
  - "[[claims/CLM-LRN-BIF-SUBEPI-NOT-QUALIFIED]]"
---

# π0.5 RoboMIND BIF query-wide qualification

## Decision

Executed and auditable, but negative for the advertised subepisode-selection capability. The record supports a narrow fixed-head retrospective finding—not rollout utility or production selection.

## Estimand

Whether complete-demo or five-bin BIF ranks deletion effects on held-out native flow-target loss for an anchored convex head over frozen π0.5 captured features.

## Frozen conditions

- Dataset: RoboMIND v1.2 AgileX dual-arm, pinned revision and fingerprint
- Model: OpenPI π0.5 base
- Update surface: frozen captured action-output-projection features plus anchored convex ridge head
- 120 train demos, 30 held-out demos, 15 tasks
- Five equal 10-position bins over a 50-position captured action horizon
- Two-way task bootstrap, 90% confidence; 1,000 permutations
- Pass gate: within-pair Spearman ≥ 0.20 with lower CI > 0; top-one lower CI > 0.20; permutation p-values ≤ 0.05

## Measured result

- Complete-demo double-centered Spearman: 0.1798, 90% CI [0.1153, 0.2444]
- Within-task episode specificity: not detected
- Subepisode within-pair centered Spearman: 0.0699, 90% CI [0.0344, 0.1044]
- Top-one bin accuracy: 0.2336 versus chance 0.20, 90% CI [0.2125, 0.2553]
- Permutation tests detect a weak signal, but the frozen operational effect gate fails
- Deterministic rerun: 11/11 files byte-identical

## Allowed claim

BIF carried statistically detectable but operationally weak task/bin structure under this frozen fixed-head evaluator; it did not qualify episode-specific or subepisode selection.

## Forbidden extrapolations

No evidence here for rollout benefit, full-model retraining value, deletion safety, wall-clock “seconds that matter,” transfer, or automatic keep/drop authority.

## Original source

[Open frozen RESULT.json](file:///Users/jonathangorbachev/dev/9d-learnability-integration/benchmarks/pi05_robomind_bif_query_wide_v1/RESULT.json)
