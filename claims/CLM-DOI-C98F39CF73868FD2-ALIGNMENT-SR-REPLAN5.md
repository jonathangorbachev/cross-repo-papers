---
type: empirical-claim
claim_id: CLM-DOI-C98F39CF73868FD2-ALIGNMENT-SR-REPLAN5
provenance: external-literature
paper: PPR-DOI-C98F39CF73868FD2
consensus_eligible: false
stance: descriptive
comparability: mechanistically-relevant
population_or_model: MEMOBench-fine-tuned-pi05-RoboMME-memory-module
intervention: contrastive-memory-text-alignment-training-loss
comparator: same-memory-module-without-alignment-loss
metric: macro-average-task-success-rate-over-applicable-memory-types
effect: '34.7% versus 31.9%; +2.8 percentage points'
uncertainty: no-run-level-confidence-interval-for-this-contrast-reported
sample_size: '30 tasks; 50 evaluation episodes per task; evaluation seed base 7'
conditions: [replan-5, final-80000-update-checkpoint, actor-and-memory-trainable, simulation]
evidence_type: paper-reported-controlled-training-comparison
source_path: /Users/jonathangorbachev/dev/cross-repo-papers/attachments/papers/2609.07047v1.pdf
source_sha256: 7bd60d616b8d5e4506f3165a619c8bd04b6b8f209932c177f51682819fc16b2a
source_location: 'PDF p. 7 Table 3, step=5, Contrastive Memory Alignment and Memory module, Avg. SR; §5.6 and Appendix H'
independence_group: MEMOBench-Zhejiang-2026
limitations: [not-frozen-actor, not-cross-attempt-learning, no-reported-training-seed-interval, not-hardware]
created_from_corpus: corpus-92b04db81c08890e2d3e26df
---

# Contrastive alignment improves the reported MEMOBench replan-5 average SR

## Atomic proposition

At replan interval 5 in the paper's MEMOBench setting, contrastive memory alignment reports 34.7% macro-average SR versus 31.9% for the unaligned RoboMME π0.5 memory module.[3] The difference, computed from the reported rounded cells, is 2.8 percentage points.

## Evidence

Table 3's two Avg. SR cells were checked against rendered physical PDF page 7. The caption states:

> Alignment variants add auxiliary training losses, while Memory module is the unaligned baseline.[3]

The metric averages applicable memory-type results. It is not the unweighted pooled success fraction across all 1,500 evaluation episodes. Training keys are independently sampled, and the paper supplies no training-run confidence interval for this contrast.[3]

Appendix H states that the action expert, VLM expert, memory and alignment heads are trainable. The frozen component is SigLIP, not the whole π0.5 actor.[3]

## Comparability judgment

**Mechanistically relevant.** It motivates explicit supervision of what memory encodes and uses, but does not test our frozen-actor memory-side updates, checkpoint persistence or accumulated failure-to-success chain. It is not a paired test-time memory intervention.

## Eligibility judgment

Eligible as a bounded external reported result in [[SYN-ROBOT-MEMORY-FIVE-PAPER-GUIDE-20260909]], not as direct evidence for persistent-memory-caused robot recovery. Replan-20/35 contrasts do not share the positive direction; this claim is intentionally restricted to replan 5.[3]

## Audit

- [x] Canonical paper identity and filename matched.
- [x] One intervention/comparator/metric/condition set.
- [x] Versioned original PDF and SHA-256 bound.
- [x] Table cells visually checked; delta computed in Python.
- [x] Trainable actor, macro averaging and uncertainty limits retained.
- [x] No robot-memory superiority or replication claim.

Related: [[PPR-DOI-C98F39CF73868FD2]].

## Sources

[3] https://arxiv.org/pdf/2609.07047v1
