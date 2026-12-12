---
type: paper
provenance: external-literature
paper_id: PPR-DOI-039CB18BAFC29D89
title: "The Unequal Influence of Bad Advice: Using Training Data Attribution to Modulate Emergent Misalignment"
authors: ["Gonçalo Paulo", "Louis Jaburi", "Nora Belrose", "Lucia Quirke", "Stella Biderman"]
year: 2026
doi: "10.48550/arxiv.2609.37914"
arxiv: "2609.37914"
version: v1
url: https://arxiv.org/abs/2609.37914v1
independence_group: EleutherAI-Paulo-2026-EM-attribution
datasets: [wrong-automotive-advice, wrong-career-advice, wrong-educational-advice]
models: [OLMo-3-7B-SFT, Qwen-2.5, Qwen-3, Llama-3]
tasks: [training-data-attribution, emergent-misalignment, subset-retraining]
source_paths: ["attachments/attribution-pair-20260930/2609.37914v1.pdf"]
source_sha256: ab6f9385225eb980f82cd985b3f94b62b8c94e69c2e5a771f83e49f5ae7a0fbd
extraction_status: main-text-and-selected-figures-reviewed
created_from_corpus: corpus-92b04db81c08890e2d3e26df
---

# The Unequal Influence of Bad Advice

## Contribution

Ranks training examples by their estimated effect on a behavioral outcome, then tests the ranking by filtering and retraining. This is a data-intervention paper, not a circuit-localization paper.

## System and setting

The main setting is OLMo 3 7B-SFT with rank-32 rsLoRA, Adam, and one training epoch. Each advice domain supplies 5,900 training and 100 held-out examples. Evaluation uses 44 prompts, ten completions per prompt, and a Qwen 3 32B alignment judge. Filtering experiments use four initializations crossed with three shuffles (§3).

## Empirical findings

See [[CLM-DOI-039CB18BAFC29D89-CAREER-FILTERING]] for the bounded career-advice result. In Figure 1, removing the highest-influence fifth lowers misalignment from approximately 45% to 40%; removing the lowest-influence fifth raises it toward 55%. Random removal changes little. Figures 4–5 report model-dependent rankings: transferred scores can work but generally underperform the target model's own scores.

## Methods and controls

Bergson supplies EK-FAC or final-checkpoint gradient-cosine attribution. The behavioral query gradient contrasts judge-scored completions within each prompt; it is not merely the gradient of their shared textual features. WildGuard harmfulness, random removal, and simple semantic/length/loss proxies provide controls. Main filtering does not fix update count; Appendix Figure A7 is reported as a constant-step check, not substituted for the main design here.

## Boundary conditions and limitations

The evaluation prompts also construct the attribution query; the half-question check is not equivalent to a wholly untouched endpoint panel. Subset retraining does not give exact per-example finite-update ground truth. The authors explicitly leave example interactions and the causal explanation of influential content unresolved (§5). Narrow-domain learning strength also changes (§4.1). Section 3.1 calls the smallest Qwen2.5 model 1.5B, while §4.2/figures abbreviate it as 1B; exact replication would require resolving that identity.

## Relation to 9D

[[SYN-DATA-AND-COMPONENT-ATTRIBUTION-20260930]] separates useful subset selection from calibrated individual data value and from mechanism attribution. This is partially comparable to gradient herding, not a replication of our fixed-budget Qwen0.5B experiment.

## Exact source locations and custody

- Local PDF: [[attachments/attribution-pair-20260930/2609.37914v1.pdf]]. SHA-256 above.
- Main methods: PDF pp. 3–4, §§3.1–3.4; extraction lines 124–214.
- Filtering result: PDF pp. 4–5, §4.1/Figure 1; extraction lines 231–312.
- Transfer: PDF pp. 7–8, Figures 4–5; extraction lines 479–549.
- Limits: PDF p. 9, §5; extraction lines 618–634.
- DataCite and arXiv metadata captures: `attachments/attribution-pair-20260930/2609.37914-datacite.json` and `2609.37914-abs.html`.

## Extraction audit

Title, ordered authors, year and landing page agree across arXiv, DataCite and PDF. ArXiv history lists v1, September 29, 2026; no withdrawal notice observed. Repository DOI is not journal publication. Main text read and Figure 1 visually inspected; not an exhaustive appendix audit or an independent retraining replication. Copies and figures are one study, not additional votes.
