---
type: experiment
provenance: first-party-experiment
experiment_id: EXP-LRN-ROBOTWIN-GROUP-TRUTH
status: blocked-preflight
claim_allowed: true
allowed_claim_type: feasibility-preflight-only
embedded_contract_container: /Users/jonathangorbachev/dev/9d-learnability-robotwin/benchmarks/robotwin_group_truth_v1/RESULT.json
result_paths:
  - /Users/jonathangorbachev/dev/9d-learnability-robotwin/benchmarks/robotwin_group_truth_v1/RESULT.json
source_hashes:
  result_json_file_sha256: f6da29f4d7823e010209484dc0d1a9f811a771dfd37658c0ff5d014c23b6dcd1
embedded_contract_hashes:
  protocol_sha256: effff90a760500445c296a3f69364275451806bab1dfa6b20e50b8a685a8e761
evidence_selectors:
  - /task_identity_gate
  - /execution
  - /claim_boundary
source_repository_head: f48e0677ee9aca72d4e71e0ae27fec50a2ea6e26
source_tracked_clean_at_review: true
related_claims:
  - "[[claims/CLM-LRN-ROBOTWIN-NONINSTANTIABLE]]"
---

# RoboTwin task-group value preflight

## Decision

The requested experiment was not instantiated. The preflight itself is a valid blocked-design result; there is no LoRA, transfer, or rollout outcome.

## Requested estimand

Task-group add value and signed cross-task transfer under real LoRA retraining, evaluated by official RoboTwin rollout success.

## Frozen requested design

- Six tasks disjoint from checkpoint training
- 50 fresh expert demonstrations per task
- One 300-demo full arm plus six 250-demo leave-one-task-out arms
- 20 episodes per arm/task cell; 840 requested rollouts
- Start checkpoint: `madokalif/pi05-robotwin2-clean50-fbc-v2`
- Mandatory stop before data generation if fewer than six tasks are disjoint

## Preflight result

- Official pinned RoboTwin release: 50 runnable task modules
- Parent checkpoint declared training on the matching clean50 50-task suite
- Eligible disjoint tasks: 0
- Fresh demonstrations generated: 0
- Arms trained: 0
- Rollouts attempted: 0
- GPU hours/dollars: 0

## Allowed claim

The requested six-task add-value experiment cannot be instantiated using this checkpoint inside the pinned official RoboTwin 2.0 runnable task inventory because every available task is prior-exposed.

## Forbidden extrapolations

No conclusion about LoRA efficacy, task-group value, cross-task transfer, interference, selector quality, or rollout performance.

## Original source

[Open frozen RESULT.json](file:///Users/jonathangorbachev/dev/9d-learnability-robotwin/benchmarks/robotwin_group_truth_v1/RESULT.json)
