---
type: empirical-claim
claim_id: CLM-DOI-1861A27CF4007993-MIB-PUBLIC-CPR
provenance: external-literature
paper: "[[PPR-DOI-1861A27CF4007993]]"
consensus_eligible: false
stance: indirect-support
comparability: mechanistically-relevant
population_or_model: MIB-twelve-task-model-pairs
intervention: learned-nested-component-ranking-with-MAttr
comparator: tuned-gradient-intervention-and-mask-baselines
metric: public-test-CPR
source_path: "/Users/jonathangorbachev/dev/cross-repo-papers/attachments/attribution-pair-20260930/2609.25518v1.pdf"
source_sha256: 9c49093f719aaace3f2c3dbe2ce5a9af80660f699f5ef579cc437460873cb8ca
source_location: "PDF pp. 5-6, Figure 2 and section 4 Result 1"
effect: "node MAttr 2.06, 10x-budget MAttr 2.30, mask-sweep baselines 1.85; edge MAttr 6.44 vs Edge Pruning 2.49"
uncertainty: "paper reports paired Wilcoxon with Holm-Bonferroni, p<0.05 against tested baselines"
sample_size: twelve-task-model-pairs
conditions: [counterfactual-component-patching, specified-circuit-bases, public-MIB-test]
evidence_type: reported-benchmark-interventions
quote: "MLP blocks drive disagreement on MIB."
independence_group: Stanford-Arora-2026-MAttr
limitations: [CPR-not-behavioral-accuracy, no-data-selection-test, no-independent-replication]
created_from_corpus: corpus-92b04db81c08890e2d3e26df
---

# Learned nested ranking improves the reported public MIB circuit metric

Figure 2 labels were visually checked against PDF page 5. These are public-test CPR scores, not the separate 5.6 versus 1.95 secret-leaderboard claim. CPR can exceed one; it is not a percentage of correct answers. Node default and 10x training-budget variants must not be merged into one result.

This supports the method's reported component-localization performance under its intervention setup, not the effectiveness of selecting training examples, recovering a cross-model message, or building long-term memory. The paper's compactness measure addresses limitations of CPR (§4). See [[SYN-DATA-AND-COMPONENT-ATTRIBUTION-20260930]].
