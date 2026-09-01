---
type: empirical-claim
claim_id: CLM-LRN-CLOSED-LOOP-NOT-INTERPRETABLE
provenance: first-party-audit
experiment: "[[experiments/EXP-LRN-CLOSED-LOOP-SELECTOR-AUDIT]]"
consensus_eligible: false
stance: invalidated-instrument
claim_type: instrument-validity-only
evidence_status: audit-reported-not-independently-replayable
comparability: none
intervention: purported selected-subset training
comparator: naive random and full arms
metric: closed-loop utility
effect: uninterpretable because subset exposure was incomplete and utility was constant zero
source_location: /Users/jonathangorbachev/dev/9d-learnability-integration/tools/toolkit/CLOSED_LOOP_SELECTOR_AUDIT.md
source_sha256: 1a15b697c5f137782836da774d72c0726bba8a97e2ecbe7285156c43c20d25e4
source_selectors: [lines 5-7, lines 22-45, lines 47-88, lines 203-225]
---

# Closed-loop selector run was not interpretable

The first-party audit reports that the run did not execute complete subset interventions and that its primary utility was degenerate. Until the run receipts and raw results are bound, this supports only an audit-reported invalidity diagnosis and no evidence for or against intrinsic selector quality.
