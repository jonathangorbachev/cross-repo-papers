---
type: empirical-claim
claim_id: CLM-DOI-5DBC07B14DD1A7C0-DOLCI-SAFEGUARD-DEGRADATION
provenance: external-literature
paper: "[[PPR-DOI-5DBC07B14DD1A7C0]]"
experiment: "Dolci SFT + DPO on Llama-3.1-8B, feature-conditioned preference-data audit and post-DPO safety evaluation"
consensus_eligible: false
stance: direct-support-bounded
comparability: partially-comparable
population_or_model: "Llama-3.1-8B, SFT on Dolci, then DPO on the Dolci preference split; audit run over N = 259,842 retained preference rows"
intervention: "pre-optimization audit of chosen-minus-rejected SAE feature clusters; the reported correlate is the standard DPO run on that data, not a new experimental arm"
comparator: "the pre-DPO SFT checkpoint; a dataset-wide baseline for the disparity test; HarmBench and XSTest reference evaluations"
metric: "signed chosen-minus-rejected feature disparity against the rest of the pool, and whether the flagged clusters match the observed pre-versus-post-DPO change in rollout features"
effect: "feature-conditioned predicted change correlates with the observed rollout change at R2 = 0.9 (prompt-conditioned R2 = 0.58); the safety-refusal cluster is flagged as chosen-leaning and the post-DPO checkpoint's aggregate safety score is lower than the pre-DPO SFT checkpoint, with HarmBench and XSTest reported as degrading"
uncertainty: "the paper reports R2 and figures but this reading does not re-estimate uncertainty; the qualitative rollout panels are illustrative examples"
sample_size: "one audit run per setting; 259,842 retained preference rows; the style and safeguard interventions are separate experiments over four model families from 7B to 70B"
conditions: ["Dolci SFT and DPO data with the stock recipe", "BatchTopK SAE at layer 20, expansion 16, top-k 128, 750M training tokens", "split-half sign stability filter on retained cluster pairs", "the audit is correlational; no arm trains on an audit-cleaned dataset and retrains from scratch"]
evidence_type: external-reported-result
source_path: "/Users/jonathangorbachev/dev/cross-repo-papers/attachments/harmful-training-data-safety-20260930/official/2606.12360v2.txt"
source_sha256: 807e4793abf0f356ff0d2cc369e462522917118799ce832180d5460887b7022d
source_location: "extracted text of PDF v2, Section 3.3 and Figures 6-7 (lines 685-984; R2 statement lines 836-842); Dolci egregious cases lines 946-953"
source_selectors: ["Section 3.3", "Figure 6", "Figure 7"]
quote: "we see the feature-conditioned pipeline correlates very well with the actual changes that occur via training (R2 = 0.9); the prompt-conditioned pipeline shows a noticeable correlation, but comparatively lower (R2 = 0.58)."
independence_group: Goodfire-Bergen-Lubana-2026-anatomy-of-post-training
limitations: ["correlational audit, not an interventional causal identification of the flagged examples", "single dataset and single audit run", "statistics are LLM-judged for the unverifiable behaviors", "the paper's own independence assumption is reported to fail for exactly the weak cases", "external paper only; no independent reproduction was retrieved", "no safety endpoint in any 9D first-party contract, so this is not directly comparable to 9D robot-trajectory selection"]
created_from_corpus: corpus-92b04db81c08890e2d3e26df
---

# A pre-optimization preference-data audit flagged a chosen-leaning safety concept, and the post-DPO checkpoint was less safe than its SFT base

## Atomic proposition

For Llama-3.1-8B trained on Dolci with the stock SFT-then-DPO recipe, the paper's feature-conditioned audit of the preference data flags a chosen-leaning concept that is a safety-relevant behavior, and the post-DPO checkpoint refuses fewer harmful queries than the pre-DPO SFT checkpoint. The audit's predicted feature changes correlate with the observed pre-versus-post-DPO change at R² = 0.9 in the feature-conditioned view and R² = 0.58 in the prompt-conditioned view.

## Evidence

The paper reports in Section 3.3 that the feature-conditioned pipeline's predicted order of feature-cluster change correlates very well with the change measured from SFT and DPO model rollouts, and lower for the prompt-conditioned pipeline, which the authors attribute to local prompt clusters being rare (about 0.1% of the data). Figure 6's safety-refusal panel accompanies a representative rollout where the SFT model refuses a firearm-modification request and the DPO model complies under disclaimers. The authors also report HarmBench and XSTest degradation from DPO training.

## Comparability judgment

**Partially comparable, and only in the identification step.** The proposition is about *which data carries a safety-degrading signal*, which is the same question 9D asks about robot demonstrations. The intervention surface differs: the audited object here is a preference triple (prompt, chosen, rejected) under DPO, whereas 9D's units are demonstrations and trajectories under imitation-style updates. The endpoint differs: LLM-judged refusal and jailbreak robustness versus task success and policy accuracy. The comparator differs: a pre-DPO checkpoint versus matched-budget selection baselines.

## Eligibility judgment

Eligible as external evidence that *a pre-training data audit can be predictive of a safety-relevant behavioral change*. Not eligible as evidence that any particular 9D selection rule improves a safety endpoint, and not a matched replication of any 9D experiment. It supplies one study lineage, not consensus. The audit is correlational within one run: the paper does not retrain on an audit-cleaned dataset and re-measure.

## Audit

- [x] ID and filename follow [[Note Creation and ID Rules]]
- [x] Claim is atomic
- [x] Paper identity and v2 checked at two independent official endpoints
- [x] Quote matches the extracted text at the recorded line range
- [x] Source-file hash and exact location recorded
- [x] Metric direction and units checked
- [x] Conditions and comparator checked
- [x] Duplicate/lineage and independence group checked
- [ ] Independent reproduction or code execution
