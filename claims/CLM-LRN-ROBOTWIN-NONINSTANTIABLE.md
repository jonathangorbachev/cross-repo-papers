---
type: empirical-claim
claim_id: CLM-LRN-ROBOTWIN-NONINSTANTIABLE
provenance: first-party-experiment
experiment: "[[experiments/EXP-LRN-ROBOTWIN-GROUP-TRUTH]]"
consensus_eligible: false
stance: blocked-design
comparability: checkpoint-and-release-specific
population_or_model: madokalif/pi05-robotwin2-clean50-fbc-v2
requested_intervention: proposed six-task leave-one-task-out LoRA experiment
executed_intervention: none
comparator: none; experimental arms were not instantiated
eligibility_gate: at least six checkpoint-disjoint runnable tasks
metric: eligible disjoint task count
effect: 0 eligible tasks; stopped after preflight and before demonstration generation, arm training, or rollout compute
source_location: /Users/jonathangorbachev/dev/9d-learnability-robotwin/benchmarks/robotwin_group_truth_v1/RESULT.json
source_sha256: f6da29f4d7823e010209484dc0d1a9f811a771dfd37658c0ff5d014c23b6dcd1
source_selectors: [/task_identity_gate, /execution, /claim_boundary]
---

# RoboTwin design was non-instantiable on the pinned checkpoint

The pinned checkpoint had prior exposure to the full official 50-task runnable suite, leaving no task-disjoint substrate for the requested six-task add-value estimand. No training or rollout result exists.
