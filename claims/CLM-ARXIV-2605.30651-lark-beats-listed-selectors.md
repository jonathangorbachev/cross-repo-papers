---
type: empirical-claim
claim_id: CLM-ARXIV-2605.30651-lark-beats-listed-selectors
provenance: external-literature
paper: "[[PPR-ARXIV-2605.30651]]"
experiment: "Reasoning-distillation trajectory selection, Table 1"
consensus_eligible: false
stance: direct-support-bounded
comparability: mechanistically-relevant
population_or_model: "Qwen-2.5-7B, Qwen-2.5-1.5B, and Llama-3.2-3B students fine-tuned on selected NuminaMath reasoning trajectories"
intervention: "LARK anchor-time forward-pass score plus chi-squared-regularized soft top-B weighting at B=1 or B=3"
comparator: "Strongest listed non-LARK selector in each student-by-budget setting among random, token length, rule quality, LLM-judged quality, GRAPE, Local Naturalness, and RSR"
metric: "Unweighted mean Acc@5 percentage across AIME-2024, AMC, GPQA-Diamond, and MATH-500; higher is better"
effect: "LARK exceeded the strongest listed selector in all six student-by-budget settings by 3.54 to 7.80 percentage points"
uncertainty: "Mean plus/minus standard deviation over three inference-time decoding seeds; selected data and SFT seed were fixed"
sample_size: "5,000 training questions with 33 correctness-verified candidates each; three students; four benchmarks totaling 811 evaluation problems; one SFT seed per method and three decoding seeds"
conditions: ["fixed correctness-verified candidate pool", "method recomputed for each student anchor", "five full-parameter SFT epochs", "same training recipe across selectors", "B=1 or B=3 per question", "no all-33-trajectories trained comparator"]
evidence_type: external-empirical-result
source_path: "https://arxiv.org/pdf/2605.30651v1"
source_sha256: 4983a99c0bf73069f3bf98cdd5faaec29514ed80a3a1735a2df9d90b78796db5
source_location: "PDF v1, Section 5.1-5.2, Table 1, pp. 7-8; extracted text lines 413-527; fixed-seed boundary in Appendix C.3-C.4, lines 2444-2490"
source_selectors: ["Table 1", "Sections 5.1-5.2", "Appendix C.3", "Appendix C.4", "Appendix E"]
quote: "LARK achieves the best average Acc@5 in all six model-budget settings."
independence_group: "yu-zhao-chen-hughes-killian-ma-zhang-jenkins-2026-lark"
limitations: ["one fixed SFT seed per method", "reported dispersion is decoding variance, not training variance", "all candidates have correct final answers", "no full-candidate/all-data training comparator", "no unseen-student frozen-selector transfer", "no dynamic rescoring or abstention"]
created_from_corpus: corpus-7ca780b83ff718e813410163
---

# LARK exceeded the strongest listed trajectory selector in all six student-by-budget settings

## Atomic proposition

Under the paper's fixed correctness-verified NuminaMath candidate pool, common SFT recipe, and four-benchmark Acc@5 evaluation, LARK's four-benchmark mean exceeded the strongest listed alternative selector for each of three students at both `B=1` and `B=3`.

## Evidence

| Student | Budget | LARK mean | Strongest listed comparator | Comparator mean | Difference |
|---|---:|---:|---|---:|---:|
| Qwen-2.5-7B | 1 | 58.01 | RSR | 50.85 | +7.16 points |
| Qwen-2.5-7B | 3 | 63.74 | RSR | 56.67 | +7.07 points |
| Llama-3.2-3B | 1 | 26.29 | Local Naturalness | 22.75 | +3.54 points |
| Llama-3.2-3B | 3 | 29.13 | Local Naturalness | 24.03 | +5.10 points |
| Qwen-2.5-1.5B | 1 | 41.09 | Local Naturalness | 33.54 | +7.55 points |
| Qwen-2.5-1.5B | 3 | 43.14 | Local Naturalness | 35.34 | +7.80 points |

The comparison is matched on candidate pool, nominal trajectory budget, training recipe, and evaluation protocol. It is not replicated across training seeds: seed 42 is fixed, while the three reported repeats vary decoding only.

## Comparability judgment

**Mechanistically relevant.** LARK measures a student's local loss-decay geometry and verifies downstream SFT outcomes, making it a stronger analogue of a model-conditioned proposal feature than static representation leverage. It is not directly comparable to first-party robotics studies because the actor, data unit, candidate correctness, endpoint, training dynamics, and selection action differ.

## Eligibility judgment

Eligible as indirect external evidence that checkpoint-conditioned, outcome-tested selection and weighting can outperform listed static trajectory selectors in one reasoning-distillation regime. Ineligible as direct evidence for cross-partner transport, calibrated finite-update value, or matched-compute superiority over all available data. One paper lineage cannot establish consensus.

## Audit

- [x] ID and filename follow [[Note Creation and ID Rules]]
- [x] Claim is atomic
- [x] Paper identity and v1 checked
- [x] Quote matches the original source
- [x] Source-file hash and exact location recorded
- [x] Metric direction and percentage-point differences checked
- [x] Training-seed versus decoding-seed uncertainty separated
- [x] Conditions, comparator, duplicate lineage, and independence group checked
