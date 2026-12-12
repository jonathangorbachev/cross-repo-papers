---
type: empirical-claim
claim_id: CLM-DOI-AF47243091F179D8-ESL-WASSERSTEIN-BOUND
provenance: external-literature
paper: "[[PPR-DOI-AF47243091F179D8]]"
experiment: null
consensus_eligible: false
stance: direct-support-theoretical
comparability: mechanistically-relevant
population_or_model: "smooth ensemble distributions connected by admissible continuity-equation transport; Theorem 1 stated for Fokker-Planck learning dynamics"
intervention: "transport q_0 to prescribed q_1 over a finite normalized horizon"
comparator: "minimum-action path defining the squared 2-Wasserstein distance"
metric: "integrated quadratic transport action Sigma_0:1"
effect: "Sigma_0:1 is at least W_2(q_0,q_1)^2; under duration T the lower bound scales as W_2(q_0,q_1)^2/T"
uncertainty: "exact theorem under stated regularity and dynamics assumptions; no sampling interval"
sample_size: "not applicable—theoretical result"
conditions: [continuous-density-transport, fixed-endpoints, finite-second-moments, normalized-time, Fokker-Planck-theorem-setting, regularity-and-boundary-conditions]
evidence_type: theorem
source_path: /Users/jonathangorbachev/dev/cross-repo-papers/attachments/papers/2601.17607v2.pdf
source_sha256: fbbd2107a6a3acb58748e57b932731e004e98afe415e7b265db1f074db17c00c
source_location: "PDF p. 5, Theorem 1 and eqs. (14)-(16); p. 6, Remark 1 and eq. (17)"
source_selectors: ["Theorem 1 (Epistemic Speed Limit under Fokker-Planck Dynamics)", "Remark 1 (Finite-time scaling of the Epistemic Speed Limit)"]
quote: "Since the actual learning trajectory (q_s, v_s) is one such admissible flow, the entropy production accumulated along learning must satisfy"
independence_group: Okanohara-Preferred-Networks-thermodynamic-learning
limitations: ["the action is a Wasserstein transport quantity rather than conventional physical entropy production", "the bound does not select a useful endpoint", "the fixed-objective free-energy identity has stronger assumptions than the geometric action bound", "no neural-training or behavioral experiment", "no direct VLA, memory, data-value or generalization result"]
created_from_corpus: corpus-92b04db81c08890e2d3e26df
---

# The Epistemic Speed Limit lower-bounds ensemble transport action by squared Wasserstein distance

## Atomic proposition

For the paper's finite-horizon ensemble-transport setting, the quadratic action of any admissible path from `q_0` to `q_1` is no smaller than the squared 2-Wasserstein distance between those endpoints. Under a physical horizon `T`, the paper's reparameterization gives a `1/T` scaling.

## Evidence

The v2 PDF states immediately before the theorem's action inequality:

> “Since the actual learning trajectory (`q_s`, `v_s`) is one such admissible flow, the entropy production accumulated along learning must satisfy”

and then gives

\[
\Sigma_{0:1}\ge W_2(q_0,q_1)^2.
\]

The argument is the variational definition of `W_2`: the actual path is one candidate among all admissible continuity-equation paths.[4]

## Comparability judgment

**Mechanistically relevant.** The theorem can discipline claims about the geometric cost of moving a model ensemble between specified endpoints. It is not directly comparable to a finite set of optimizer updates, action-conditioned memory retrieval, a VLA retry, or a behavioral success metric because those systems do not yet instantiate the paper's state, path and cost objects.

## Eligibility judgment

Eligible as an indirect theoretical constraint in [[SYN-NONERGODIC-BELIEF-AND-LEARNING-GEOMETRIES-20260909]]. Ineligible as direct evidence that lower transport action improves learning, that entropy loss causes forgetting, or that any 9D memory mechanism succeeds.

## Audit

- [x] ID and filename follow [[Note Creation and ID Rules]].
- [x] Claim is atomic.
- [x] Paper identity and current version are verified.
- [x] Quote matches the versioned original.
- [x] Source-file hash and exact location are recorded.
- [x] Metric direction and horizon scaling checked.
- [x] Conditions and comparator checked.
- [x] Series lineage and independence group recorded.

## Sources

[4] https://arxiv.org/pdf/2601.17607v2 — A Thermodynamic Theory of Learning I v2 PDF
