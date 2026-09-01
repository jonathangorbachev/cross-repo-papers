---
type: experiment
audit_record_type: first-party-audit-of-invalid-run
provenance: first-party-audit
experiment_id: EXP-LRN-CLOSED-LOOP-SELECTOR-AUDIT
status: audit-invalidated
validity_claim_allowed: true
selector_effect_claim_allowed: false
allowed_claim_type: instrument-validity-only
independent_replayability: audit-reported-not-independently-replayable
run_artifacts_bound: false
audit_paths:
  - /Users/jonathangorbachev/dev/9d-learnability-integration/tools/toolkit/CLOSED_LOOP_SELECTOR_AUDIT.md
source_hashes:
  audit_markdown_file_sha256: 1a15b697c5f137782836da774d72c0726bba8a97e2ecbe7285156c43c20d25e4
evidence_selectors:
  - lines 5-7
  - lines 22-45
  - lines 47-88
  - lines 203-225
source_repository_head: 0f66186fd29d264b6ae33803a4e13160ef2d4b43
source_tracked_clean_at_review: true
related_claims:
  - "[[claims/CLM-LRN-CLOSED-LOOP-NOT-INTERPRETABLE]]"
---

# Closed-loop selector audit

## Decision

The first-party audit reports that the pipeline executed, but the run cannot answer whether the selected subset was useful. Preserve it as an audit-reported instrumentation and design failure record; the underlying run receipts and raw results are not yet bound here for independent replay.

## Audit findings

1. With two training steps and batches of four, each arm consumed at most eight chunks rather than its full subset.
2. Reported `examples_seen` overstated actual optimizer exposure.
3. The upstream reward channel left `max_reward` at zero, so primary utility was constant 0.0 even when episodes succeeded.
4. The “composite” selector omitted computed gradient norm, π0.5 geometry, and Layer-3 values.
5. High loss was treated as bad data without prospective calibration.
6. Each arm had only four rollout outcomes, too few to distinguish subsets.

## Allowed claim

The run was not a valid selected-subset versus baseline intervention and yielded no interpretable selector-utility evidence.

## Forbidden extrapolations

Do not claim that composite selection works, fails intrinsically, reaches near-full performance, or is superior/inferior to random based on this run.

## Required repair before repetition

- consume every selected item under a declared epoch/pass contract;
- report actual exposure;
- use verified success or another nondegenerate primary utility;
- freeze the actual selector components;
- prospectively calibrate loss semantics;
- provide enough arm/task/seed outcomes for the claimed resolution.

## Original source

[Open audit](file:///Users/jonathangorbachev/dev/9d-learnability-integration/tools/toolkit/CLOSED_LOOP_SELECTOR_AUDIT.md)
