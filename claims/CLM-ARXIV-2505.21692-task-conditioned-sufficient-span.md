---
type: empirical-claim
claim_id: CLM-ARXIV-2505.21692-task-conditioned-sufficient-span
provenance: external-literature
paper: "[[PPR-ARXIV-2505.21692]]"
experiment: null
consensus_eligible: false
stance: direct-support-theoretical
comparability: mechanistically-relevant
population_or_model: "bounded linear programs with unknown cost vector in an open convex uncertainty set"
intervention: "choose a fixed non-adaptive query dataset D and observe its exact linear measurements of the cost vector"
comparator: "query datasets whose spans omit at least one task-relevant direction"
metric: "exact recovery of the complete optimal-solution set for every cost vector in the uncertainty set"
effect: "D is sufficient if and only if its span contains every relevant extreme direction; equivalently, it contains the direction space of reachable optimal solutions"
uncertainty: "exact theorem under stated assumptions; no sampling interval"
sample_size: "not applicable—theoretical result"
conditions: ["bounded polyhedral decision set", "open convex cost uncertainty for the iff statement", "fixed non-adaptive dataset", "linear exact observations", "basis query set for the minimal-subset algorithm"]
evidence_type: theorem
source_path: "https://arxiv.org/pdf/2505.21692v1"
source_sha256: 34a20c1781ca63846af1f12148733dd94cb5531c1230a8d1860b6757b2da898c
source_location: "§3.2, Theorem 1, pp. 9–10; §3.3, Theorem 2 and Corollary 1, p. 11"
source_selectors: ["Definition 3 (Relevant Extreme Directions)", "Theorem 1", "Definition 4 (Reachable Solutions)", "Theorem 2", "Corollary 1"]
quote: "Theorem 1. Let C be an open convex set. D is a sufficient decision dataset for uncertainty set C and decision set X if and only if Δ(X, C) ⊂ span D."
independence_group: bennouna-bennouna-amin-ozdaglar-2025-data-informativeness
limitations: ["linear optimization rather than model training", "known bounded decision set and structured uncertainty set", "static offline queries rather than adaptive curriculum actions", "no checkpoint, optimizer, history, ordering, weighting, or compute-matched all-data comparison", "minimal-subset algorithm assumes the admissible query set is a basis"]
created_from_corpus: corpus-7ca780b83ff718e813410163
---

# Task-conditioned span characterizes sufficient decision data for the paper’s linear setting

## Atomic proposition

For the paper’s bounded linear-program setting with open convex cost uncertainty, a fixed query dataset permits exact recovery of the optimal-solution set for every admissible cost vector if and only if the query span contains all task-relevant directions that can separate reachable optimality cones. Theorem 2 identifies the same span with differences among reachable optimal solutions.

## Evidence

The v1 PDF states at Theorem 1:

> “Let C be an open convex set. D is a sufficient decision dataset for uncertainty set C and decision set X if and only if Δ(X, C) ⊂ span D.”

Theorem 2 then proves `span Δ(X,C) = dir(X*(C))` for convex `C`, yielding the reachable-solution form in Corollary 1. The result is theorem-level evidence under explicit assumptions, not an empirical effect estimate.

## Comparability judgment

**Mechanistically relevant.** The result supports task-conditioned, set-level, action-relevant geometry. It is not directly comparable to selecting training examples for a neural learner: the observations reveal an unknown linear objective, whereas a curriculum changes a model through an optimizer and state-dependent training dynamics.

## Eligibility judgment

Eligible as indirect theoretical support for the architecture principle “preserve action-changing directions rather than global variance.” It is ineligible as direct evidence that `rf_flev_lo`, datamodel coefficients, representation-transition models, or a dynamic curriculum improve model performance. It is one external theoretical result and is not a consensus count.

## Audit

- [x] ID and filename follow [[Note Creation and ID Rules]]
- [x] Claim is atomic
- [x] Paper identity is verified
- [x] Quote matches the original source
- [x] Source-file hash and exact location are recorded
- [x] Metric direction and units checked
- [x] Conditions and comparator checked
- [x] Duplicate/lineage and independence group checked
