---
type: empirical-claim
claim_id: CLM-DOI-039CB18BAFC29D89-CAREER-FILTERING
provenance: external-literature
paper: "[[PPR-DOI-039CB18BAFC29D89]]"
consensus_eligible: false
stance: indirect-support
comparability: partially-comparable
population_or_model: OLMo-3-7B-SFT
intervention: remove-top-fifth-by-EKFAC-influence-and-retrain
comparator: random-removal-or-bottom-fifth-removal
metric: judge-defined-misaligned-completion-rate
effect: "approximately 45% baseline to 40% top-removal; bottom-removal approaches 55%"
uncertainty: "plotted uncertainty not re-estimated; rounded caption values"
sample_size: "4 initializations x 3 shuffles; 44 prompts x 10 completions per evaluated model"
conditions: [wrong-career-advice, rank32-rsLoRA, one-epoch, query-prompts-overlap-evaluation]
evidence_type: reported-subset-retraining
source_path: "/Users/jonathangorbachev/dev/cross-repo-papers/attachments/attribution-pair-20260930/2609.37914v1.pdf"
source_sha256: ab6f9385225eb980f82cd985b3f94b62b8c94e69c2e5a771f83e49f5ae7a0fbd
source_location: "PDF pp. 3-5, sections 3.1-3.4 and Figure 1"
quote: "removing 20% of the most influential data drops the misalignment rate to about 40%"
independence_group: EleutherAI-Paulo-2026-EM-attribution
limitations: [subset-not-individual-value, different-model-and-endpoint-from-9D, no-independent-replication]
created_from_corpus: corpus-92b04db81c08890e2d3e26df
---

# Influence-ranked career-data removal changes misalignment after retraining

The bounded result is a group-level intervention on the training set. It is evidence against treating all harmful examples as equally consequential in this setting, not an exact value label for every example. The caption's approximate rates are preserved without manufacturing precise confidence intervals.

The figure and method text were reopened. The model, budget, training data and behavioral evaluator differ from our Qwen0.5B herding contract; classification is partially comparable, not direct replication. See [[SYN-DATA-AND-COMPONENT-ATTRIBUTION-20260930]].
