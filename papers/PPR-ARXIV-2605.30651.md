---
type: paper
provenance: external-literature
paper_id: PPR-ARXIV-2605.30651
title: "LARK: Learnability-Grounded Trajectory Selection for Efficient Reasoning Distillation"
authors: ["Tianrun Yu", "Kaixiang Zhao", "Chih-Chun Chen", "Amanda Hughes", "Taylor W. Killian", "Fenglong Ma", "Weitong Zhang", "Porter Jenkins"]
year: 2026
doi: null
arxiv: "2605.30651v1"
url: "https://arxiv.org/abs/2605.30651v1"
latest_url: "https://arxiv.org/abs/2605.30651"
identity_status: verified-arxiv
independence_group: "yu-zhao-chen-hughes-killian-ma-zhang-jenkins-2026-lark"
datasets: ["NuminaMath", "AIME-2024", "AMC", "GPQA-Diamond", "MATH-500"]
models: ["Qwen-2.5-7B", "Qwen-2.5-1.5B", "Llama-3.2-3B"]
tasks: ["reasoning distillation", "trajectory selection", "weighted supervised fine-tuning"]
categories: ["cs.LG", "cs.AI"]
primary_category: "cs.LG"
source_paths: ["https://arxiv.org/abs/2605.30651v1", "https://arxiv.org/pdf/2605.30651v1"]
extraction_status: full-text-audited-v1
metadata_verified_on: 2026-09-04
created_from_corpus: corpus-7ca780b83ff718e813410163
full_text_pdf_sha256: "4983a99c0bf73069f3bf98cdd5faaec29514ed80a3a1735a2df9d90b78796db5"
abstract_html_sha256: "28ba5909e053c2a7bf6a71520f4c6f43a93ebcc1089b6447b4df738060481130"
tags: [paper, external-literature, learnability, trajectory-selection, reasoning-distillation, model-conditioned]
---

# LARK: Learnability-Grounded Trajectory Selection for Efficient Reasoning Distillation

## Contribution

LARK scores multiple correct teacher trajectories for the same question using the current student model. It replaces surface quality or likelihood alone with an anchor-time learnability objective:

`ρ(θ;q) = ||∇θ L(θ;q)||² / L(θ;q)`.

Because exact trajectory gradients are expensive, the paper derives a forward-pass proxy from token probabilities, residual concentration, and loss. A local linearization around uniform weighting yields a marginal score `ĝ_k`; a chi-squared regularizer prevents collapse away from the full candidate distribution; and a closed-form soft top-`B` rule selects and weights trajectories.

## System and setting

The fixed candidate pool contains 5,000 NuminaMath problems, each with 33 correctness-verified trajectories from 11 teacher models and three rollouts per teacher. LARK is computed separately at each student's pretrained checkpoint and then used to form a weighted SFT objective.

Students are Qwen-2.5-7B, Qwen-2.5-1.5B, and Llama-3.2-3B. Selection budgets are `B=1` and `B=3` trajectories per question. Evaluation uses AIME-2024, AMC, GPQA-Diamond, and MATH-500 with Acc@5.

## Empirical findings

[[CLM-ARXIV-2605.30651-lark-beats-listed-selectors]] binds the main comparison. LARK has the highest reported four-benchmark mean in all six student-by-budget settings:

| Student | Budget | LARK | Strongest listed selector | Difference |
|---|---:|---:|---:|---:|
| Qwen-2.5-7B | 1 | 58.01 | 50.85 | +7.16 points |
| Qwen-2.5-7B | 3 | 63.74 | 56.67 | +7.07 points |
| Llama-3.2-3B | 1 | 26.29 | 22.75 | +3.54 points |
| Llama-3.2-3B | 3 | 29.13 | 24.03 | +5.10 points |
| Qwen-2.5-1.5B | 1 | 41.09 | 33.54 | +7.55 points |
| Qwen-2.5-1.5B | 3 | 43.14 | 35.34 | +7.80 points |

The reported standard deviations come from three decoding seeds with the selected data and SFT seed fixed. They are not training-seed uncertainty.

Diagnostics report:

- larger anchor-time learnability under LARK selections on a 500-question verification subset;
- faster SFT loss decay for Qwen-2.5-7B at `B=3`;
- teacher-level association between mean `ĝ_k` and downstream AMC Acc@5: Pearson `r=0.69`, `p=0.018`, `n=11`;
- lower correct-token probability and 26% greater wrong-token concentration among selected trajectories.

The teacher-level association is retrospective and grouped over 11 teachers; it is not candidate-level cross-fitted prediction or held-model transport.

## Methods and controls

- Baselines: random, maximum token length, rule-based quality, LLM-judged quality, GRAPE, Local Naturalness, and RSR.
- All methods share the candidate pool and a common full-parameter SFT recipe: five epochs, AdamW, effective batch size 64, and fixed training seed 42.
- Selection scoring is forward-pass only. LARK's asymptotic and measured scoring cost is similar to GRAPE and lower than the more expensive student-side baselines.
- The full experimental program reports approximately 1,600 A100-hours; each 5,000-trajectory SFT run takes roughly 3–5 hours on eight A100 80 GB GPUs.
- A character 8-gram audit finds zero exact train/evaluation matches among 811 evaluation problems, while 31 MATH problems have similarity at least 0.4 and one exceeds 0.85; the authors manually classify these as non-duplicate variants.

## Theory and assumptions

Proposition 1 bounds post-training loss using the anchor-time rate under an **anchor-relative condition**. The derivation additionally uses a local neighborhood around uniform weighting, structural conditions for the forward proxy, and approximate near-orthogonality of per-trajectory gradients. The theory is motivated by lazy/NTK-style fine-tuning behavior and is empirically checked on a bounded subset.

The exact learnability objective would collapse to one trajectory. The chi-squared regularizer and local linearization are therefore essential parts of the practical method, not optional decoration.

## Boundary conditions

- LARK is checkpoint-conditioned but one-shot: it scores at the initial student anchor and does not rescore after each training phase.
- It selects among multiple trajectories for the same fixed question; it does not decide which questions or tasks to collect.
- Every candidate retained in the study reaches the correct final answer, so correctness verification is supplied upstream.
- There is no 100%-of-33-trajectories training comparator in the main table and therefore no claim of beating all available data under matched compute.
- The method is rerun for each student. Its success across three students is not a frozen predictor transferred to an unseen model.
- It chooses support and within-support weights, but not temporal order, optimizer, multi-round dose, stopping, or an abstention action.

## Limitations

The authors identify two central limitations: the candidate pool excludes incorrect and partially correct trajectories, and full-parameter SFT cost limits uncertainty reporting to decoding seeds with training fixed. Independent training seeds remain unmeasured.

The empirical domain is reasoning distillation. Applying the score to vision, robot trajectories, closed-loop return, or partner-specific objectives requires a new measurement contract and outcome calibration.

## Exact source locations

- Identity/version/categories: arXiv v1 abstract page and submission history.
- Objective and anchor-relative condition: PDF v1, §§3.2 and 4.1; extracted text lines 178–240.
- Forward-pass proxy: §4.2.1, Lemma 1 and Eq. 7; extracted text lines 268–320.
- Chi-squared residual control and lower bound: §4.2.2, Lemma 2 and Theorem 1; extracted text lines 322–355.
- Closed-form selection rule: §4.3, Lemma 3; extracted text lines 357–408.
- Main results: §5, Table 1; extracted text lines 413–527.
- Utility diagnostic: Figure 3c; extracted text lines 566–628.
- Training protocol and fixed-seed boundary: Appendix C.3–C.4; extracted text lines 2383–2490.
- Contamination audit: Appendix C.5, Table 2; extracted text lines 2555–2618.
- Compute: Appendix D.1; extracted text lines 2620–2680.
- Author limitations: Appendix E; extracted text lines 2894–2907.

## Cross-reference to 9D learnability

LARK is stronger external evidence for a **model-conditioned proposal primitive** than representation-only leverage:

- its score is evaluated at the current student;
- it is defined against local training loss decay;
- selection and weighting are regularized against coverage loss;
- downstream outcomes are measured after full SFT.

This does not rescue first-party gradient magnitude, `rf_flev_lo`, or the failed RoboTwin relation model. The actor, data unit, objective, candidate quality, optimizer, and endpoint differ. LARK's ingredients should be treated as candidate telemetry and controller design, not imported as value ground truth. See [[SYN-TASK-CONDITIONED-SUFFICIENCY-DATA-CURRICULUM-20260904]].

## Related work

- [[PPR-ARXIV-2511.21056|Bilevel Data Curation]] provides a complementary online validation-conditioned controller.
- [[PPR-ARXIV-2505.21692|What Data Enables Optimal Decisions?]] gives a static task-conditioned sufficiency theorem under a different decision model.
- [[PPR-ARXIV-2505.09603|DataMIL]] is an existing robotics datamodel candidate whose vault note remains abstract-level.

## Extraction audit

- [x] Metadata and v1 identity verified against the official arXiv abstract page
- [x] PDF header/version checked
- [x] Quotations and formal assumptions checked
- [x] Main table, diagnostics, compute, contamination audit, and author limitations checked
- [x] Metric direction, comparator, and selection budgets checked
- [x] Decoding-seed versus training-seed uncertainty separated
- [x] Research-group, dataset, model, and teacher-pool lineage recorded
