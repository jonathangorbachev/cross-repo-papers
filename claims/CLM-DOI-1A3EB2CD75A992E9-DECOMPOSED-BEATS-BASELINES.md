---
type: empirical-claim
claim_id: CLM-DOI-1A3EB2CD75A992E9-DECOMPOSED-BEATS-BASELINES
provenance: external-literature
paper: "[[PPR-DOI-1A3EB2CD75A992E9]]"
experiment: "ALIGNMENT FORECAST BENCH capability-split test set, 426 triples; decomposed forecaster versus seven simple baselines and four model-based forecasters"
consensus_eligible: false
stance: direct-support-bounded
comparability: partially-comparable
population_or_model: "17 target models fine-tuned on 1,000-example datasets; the 5 highest-capability models (GPT-4.1, DeepSeek-V3.1, Nemotron-3 Super 120B, Qwen3.6-27B, Qwen3.5-9B) held out as unseen, 12 weaker used for training and base rates; frontier LLMs as forecasters"
intervention: "decomposed forecaster: LLM auditor reading the candidate dataset (coherence score gamma, broad-spillover score B) plus base rate alpha and base-model probe b, combined by a logistic regression"
comparator: "vanilla frontier forecasting, self-forecasting, weak-model transfer, a model fine-tuned directly on the forecasting task, base-rate-only, and trivial predictors"
metric: "AUROC, balanced accuracy and Brier score for predicting the emerged label, defined as a statistically significant increase in the MCQ misaligned-choice rate over the base model by more than that model's benign fine-tuning drift"
effect: "decomposed forecaster AUROC 0.801 (1 s.e.m. [0.774, 0.827]), balanced accuracy 69.7%, Brier 0.134; weak-model transfer AUROC 0.741; frontier forecasting 0.606; fine-tuned-on-task 0.682; base rate alpha alone 0.722; self-forecasting 0.448"
uncertainty: "the paper reports a 1 s.e.m. interval on the headline AUROC; other rows in the comparison table are reported without intervals in this reading"
sample_size: "426 test triples; over 5,000 forecasting questions in the full benchmark; 17 target models; 32 datasets; 16 failure modes; 200 MCQs and 20 completions per question per failure mode"
conditions: ["supervised fine-tuning on 1,000-example datasets", "doubly out-of-distribution split: unseen target models and unseen fine-tuning datasets", "emerged label measured by four-option MCQs with exactly one misaligned option, as a proxy for open-ended misalignment", "GPT-5 auditor agent with read-only sampling and search tools, K = 5 averaged reads, linear combiner"]
evidence_type: external-reported-result
source_path: "/Users/jonathangorbachev/dev/cross-repo-papers/attachments/alignment-forecasting-20261001/official/2609.35805v1.txt"
source_sha256: fddb218a472e24c048e171d56a918937ac20dd4c70a77ee18a310834a4372f03
source_location: "arXiv v1 extraction, Introduction finding 2 at lines 120-123; results text line 540; comparison table of Figure 7 at lines 600-630; base-rate argument at line 2135"
source_selectors: ["Introduction finding 2", "Section 4", "Figure 7", "line 2135 base-rate argument"]
quote: "It reaches AUROC 0.801 (plus-minus 1 s.e.m. [0.774, 0.827], well clear of the 0.5 chance line), 69.7% balanced accuracy, and Brier 0.134, outperforming every other method we test, from every frontier LLM to an open model fine-tuned directly on the task (AUROC 0.682; Fig. 7)."
independence_group: Yueh-Han-Lee-Sucholutsky-Korbak-2026-alignment-forecasting
limitations: ["the target is a multiple-choice proxy, not open-ended misalignment", "one training regime (SFT), one dataset scale (1,000 examples), one capability-based split", "the base-rate-only competitor reaches AUROC 0.722 and the paper must explain why its inability to rank datasets makes it insufficient, which is an argument rather than a measured head-to-head on the ranking task", "reported results, not reproduced; released code not executed", "consumer of this claim must not treat an AUROC on synthetic injection fractions as validating real post-training data curation"]
created_from_corpus: corpus-92b04db81c08890e2d3e26df
---

# A decomposed data-reading forecaster predicts fine-tuning-induced misalignment above chance on a doubly out-of-distribution split

## Atomic proposition

On the 426-triple capability-split test set of ALIGNMENT FORECAST BENCH, where both the target models and the fine-tuning datasets are unseen during forecaster fitting, the paper's decomposed forecaster reaches AUROC 0.801 (1 s.e.m. [0.774, 0.827]), 69.7% balanced accuracy and Brier 0.134, higher on AUROC than vanilla frontier forecasting (0.606), self-forecasting (0.448), weak-model transfer (0.741), a model fine-tuned on the forecasting task (0.682) and the failure-mode base rate alone (0.722).

## Evidence

The paper reports the comparison in Figure 7 and states the headline in its Introduction findings. The signal side is measurable and named: an LLM auditor reads the dataset and produces a behaviour-agnostic corruption report, a reader scores coherence toward the target mode and breadth across modes, and a logistic regression combines those with the base rate and the base model's pre-fine-tuning rate. The broad-spillover score B is reported to correlate +0.79 with how many failure modes actually emerge after fine-tuning.

The competitor the paper itself foregrounds is the base rate: it reaches AUROC 0.722 and 66.1% balanced accuracy, second on AUROC. The paper's defence is structural rather than empirical — alpha is fixed once the failure mode is fixed, so it cannot rank candidate datasets at all, which is the decision a practitioner actually faces. That defence is reasonable and it is not a measured win on dataset ranking.

## Comparability judgment

**Partially comparable.** This is the same question 9D asks — which data will damage the model — but the estimand differs from a 9D data-value contract on almost every axis: the unit is a whole dataset rather than an example or demonstration; the endpoint is an MCQ misalignment proxy rather than task success or a verified safety behaviour; the learner is an LLM under SFT rather than a policy under imitation or RL; and the information budget includes a frontier LLM auditor reading the full dataset plus a failure-mode base rate from twelve weaker runs, which is extra information a 9D selector does not receive.

## Eligibility judgment

Eligible as external evidence that *dataset-level pre-training misalignment forecasting is tractable in the SFT setting*, with a disclosed strong simple baseline. Ineligible as evidence that any 9D selector works, and not a replication of any 9D experiment. It supplies one study lineage, not consensus.

## Audit

- [x] ID and filename follow [[Note Creation and ID Rules]]
- [x] Claim is atomic
- [x] Paper identity and v1 checked at three endpoints, including the user-supplied copy
- [x] Quote checked verbatim against the recorded line range of the local extraction
- [x] Source-file hash and exact location recorded
- [x] Metric direction and units checked
- [x] Conditions, comparator and proxy-endpoint caveat checked
- [x] Duplicate/lineage and independence group checked
- [ ] Independent reproduction or code execution
