---
type: empirical-claim
claim_id:
provenance: first-party-experiment
paper:
experiment:
consensus_eligible: false
stance: unresolved
claim_type:
comparability:
population_or_model:
requested_intervention:
executed_intervention:
comparator:
eligibility_gate:
metric:
effect:
uncertainty:
sample_size:
conditions: []
evidence_type:
source_path:
source_sha256:
source_selectors: []
source_repository_head:
independence_group:
limitations: []
created_from_corpus:
---

# First-Party Claim

## Atomic proposition

## Evidence binding

Distinguish embedded contract hashes, independently bound protocol files, result files, audits, and raw receipts. A mutable absolute path without a file hash and exact selector is not a complete binding.

## Claim type and boundary

State whether this is an effect claim, feasibility/preflight claim, instrument-validity claim, null, bounded negative, or other typed claim. First-party evidence is never eligible to satisfy external-consensus counts.

## Comparability judgment

Do not put a predictor and target into intervention/comparator fields. Record requested and executed interventions separately when a design stops before execution.

## Audit

- [ ] ID and filename follow [[Note Creation and ID Rules]]
- [ ] Claim is atomic
- [ ] Source-file SHA-256 and exact JSON pointer/line range recorded
- [ ] Protocol, result, audit, and replay status kept distinct
- [ ] Requested versus executed intervention distinguished
- [ ] Allowed and forbidden extrapolations explicit
- [ ] `consensus_eligible: false` retained for external consensus
