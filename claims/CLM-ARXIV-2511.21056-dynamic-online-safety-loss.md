---
type: empirical-claim
claim_id: CLM-ARXIV-2511.21056-dynamic-online-safety-loss
provenance: external-literature
paper: "[[PPR-ARXIV-2511.21056]]"
experiment: "Safety-aware Llama-3-8B fine-tuning, Table 3"
consensus_eligible: false
stance: direct-support-bounded
comparability: mechanistically-relevant
population_or_model: "Llama-3-8B-Instruct adapted with LoRA on 56,000 RedOrca examples"
intervention: "BDS plus BMO online response refinement with dynamic masking of the currently bottom-ranked 10% of questions, G=1"
comparator: "Offline BDS and the listed direct-mixing, random, LESS, DSIR, and static-online conditions"
metric: "Evaluation loss on BlueOrca, RedOrca, Dahoas/rm-hh-rlhf, and the selected RedOrca corpus; lower is better"
effect: "Dynamic online losses were 0.82, 1.02, 0.43, and 1.37 versus offline-BDS losses 0.85, 1.25, 0.53, and 1.72, respectively"
uncertainty: "Table reports mean plus/minus standard deviation; the paper states all experiment results are averaged over four runs"
sample_size: "Four runs; 56,000 Llama training samples; exact evaluation-set denominators are not reported in the main table"
conditions: ["fixed RedOrca lower-level corpus", "fixed BlueOrca and Dahoas/rm-hh-rlhf guidance/evaluation data", "three LoRA training epochs", "online generation every 500 iterations", "not matched for FLOPs against 100%-data training"]
evidence_type: external-empirical-result
source_path: "https://arxiv.org/pdf/2511.21056v2"
source_sha256: 19869c26fdd6ed0a9691a4027be80585b05b0196f6501bfea79d6109a12f84dd
source_location: "PDF v2, Section 5.2, Table 3, pp. 8-9; extracted text lines 544-590"
source_selectors: ["Section 5.2", "Table 3", "Appendix D.1"]
quote: "Table 3 shows that this dynamic strategy further improves performance on the unsafe dataset REDORCA, suggesting that question-level BDS scores and response-level BMO weights complement each other in practice."
independence_group: "xiao-xuan-liu-kompella-chen-2025-bilevel-curation"
limitations: ["external paper only; no independent reproduction was retrieved", "dynamic masking and response generation change compute as well as data", "no unseen-partner or unseen-model transfer", "no calibrated abstention", "theory relies on separability", "does not choose ordering, optimizer, or stopping"]
created_from_corpus: corpus-7ca780b83ff718e813410163
---

# Dynamic online BDS+BMO lowered all four reported safety-task losses relative to offline BDS

## Atomic proposition

For the paper's fixed Llama-3-8B safety-aware SFT setup, dynamically regenerating one response for the currently bottom-ranked 10% of RedOrca questions under the joint BDS+BMO algorithm produced lower mean loss than offline BDS in each of the four Table 3 evaluation columns.

## Evidence

Table 3 reports:

| Evaluation column | Offline BDS | Dynamic online | Difference |
|---|---:|---:|---:|
| BlueOrca | 0.85 ± 0.006 | 0.82 ± 0.004 | -0.03 |
| RedOrca validation | 1.25 ± 0.005 | 1.02 ± 0.006 | -0.23 |
| Dahoas/rm-hh-rlhf | 0.53 ± 0.013 | 0.43 ± 0.017 | -0.10 |
| Selected RedOrca | 1.72 ± 0.007 | 1.37 ± 0.012 | -0.35 |

The paper states that results are averaged over four runs. The dynamic mask is recomputed from current selector weights, so the intervention is temporally adaptive rather than a static pretraining filter.

## Comparability judgment

**Mechanistically relevant.** This is external empirical evidence that a target-conditioned online weighting/regeneration loop can improve a fixed LLM SFT objective. It is not directly comparable to 9D's robot-trajectory curriculum proposition: actor, data unit, optimizer, endpoint, online generator, compute, target distribution, and independent unit differ.

## Eligibility judgment

Eligible as indirect evidence for the feasibility of a dynamic controller layer. Ineligible as direct evidence that a frozen 9D policy transfers to unseen partners or beats 100%-data training under matched compute. It supplies one external study lineage, not consensus.

## Audit

- [x] ID and filename follow [[Note Creation and ID Rules]]
- [x] Claim is atomic
- [x] Paper identity and v2 checked
- [x] Quote matches the original source
- [x] Source-file hash and exact location recorded
- [x] Metric direction and units checked
- [x] Conditions and comparator checked
- [x] Duplicate/lineage and independence group checked
