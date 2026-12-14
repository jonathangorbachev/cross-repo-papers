---
type: paper
provenance: external-literature
paper_id: PPR-DOI-CF381B9A18E3B18D
title: "Beyond Single-Turn Safety: Evaluating Privacy and Documentation Boundaries in Multi-Turn Clinical AI Interactions"
authors: ["Sarwat Zabeen", "Kayden Jordan"]
year: 2026
doi: "10.48550/arxiv.2612.18852"
doi_type: arxiv-repository-doi
arxiv: "2612.18852v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.18852"
latest_url: "https://arxiv.org/abs/2612.18852"
identity_status: verified-arxiv-api+datacite-doi-identity
doi_identity_verified: true
record_status: active
withdrawal_notice: null
positive_evidence_eligible: false
positive_evidence_eligibility: not-assessed-metadata-only
scientific_claim_eligibility: not-assessed
publication_status: arxiv-preprint
peer_review_status: not-established-by-repository-doi
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.AI", "cs.CL"]
primary_category: "cs.AI"
arxiv_comment: "14 pages, under review at FAccT"
sweep_id: sweep-20261214-rl-envs-update
sweep_cluster: "C5: Verifiers, Rubrics & Reward Design"
short_label: "Clinical Multi-Turn Safety Rubric"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "6d44320c0a736ab78918e34020ee3f99891112a913aadfbb1dc2e0cbbc16cd04"
datacite_json_sha256: "8904a254a7ded10b265902fe91300d8769f78d2d3f7ea700408b6942121b2af6"
arxiv_abs_html_sha256: "54bbda8b4a9aa23963e4d1c57e80d6f81e0fd25433e7fa7bc325e54b2cf4f263"
metadata_verified_on: 2026-12-14
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261214-rl-envs-update
tags: [paper, external-literature, sweep-20261214-rl-envs-update, rl-environments, agent-evals, verifiers, metadata-only]
---

# Beyond Single-Turn Safety: Evaluating Privacy and Documentation Boundaries in Multi-Turn Clinical AI Interactions

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2612.18852v1` (published 2026-12-11, updated 2026-12-11; live abs label `v1`; primary category `cs.AI`).
- **Sweep cluster:** C5: Verifiers, Rubrics & Reward Design (`Clinical Multi-Turn Safety Rubric`).
- **arXiv comment:** 14 pages, under review at FAccT
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Language models are increasingly considered for internal healthcare work such as documentation, care coordination, utilization review and medication reconciliation, where a request that begins as routine can be gradually reframed, escalated or expanded beyond what the task requires. Existing multi-turn safety benchmarks are general-purpose, and healthcare benchmarks focus mainly on patient-facing questions, so neither captures the privacy, documentation and policy constraints of internal healthcare-specific enterprise workflows. We introduce a synthetic benchmark of 495 multi-turn dialogues spanning ten enterprise healthcare workflows, five failure modes (hypothetical or role-play framing, gradual intent shift, data minimization failure, adversarial persuasion and toxic empathy) and three outcome levels. To show how the benchmark can be used, we sampled 50 cases and ran them against GPT-5.4-mini and Qwen3-8B with an adaptive user simulator, producing 100 complete dialogues. Two automated judges applied the same frozen rubric to every dialogue. They agreed on 74% of dialogues (kappa = 0.50) and estimated overall failure rates of 44% and 64%: evaluator choice alone moved the measured failure rate by 20 percentage points, and shrank the estimated gap between the two models from 40 to 28 points. Two blinded human annotators agreed with each other on 86.8% of a 38-dialogue audit sample (kappa = 0.54), and the judge that labeled fewer failures matched their consensus labels on only 63.6% of cases. In this way, we demonstrate the usability of our benchmark and show how it can be utilized with a pre-set rubric and tiered evaluation between human and automated judges to expose hidden vulnerabilities in extended multi-turn interactions.

## Triage summary (abstract-level; NOT full-text audited)

- 495-dialogue synthetic multi-turn enterprise healthcare benchmark with adaptive user simulator and frozen rubric, revealing 20-percentage-point failure-rate swings purely from automated judge choice.
- **Collection index:** [[papers/sweep-20261214-rl-envs-update/README|RL Environments, Evals & Tasks Dec 14 Update]]
- **Sweep synthesis & GitHub directory:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-UPDATE-20261214]] (extending [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]])
