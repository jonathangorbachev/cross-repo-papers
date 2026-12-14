---
type: paper
provenance: external-literature
paper_id: PPR-DOI-3E1DCB3C011F14A8
title: "HealthBench: Evaluating Large Language Models Towards Improved Human Health"
authors: ["Rahul K. Arora", "Jason Wei", "Rebecca Soskin Hicks", "Preston Bowman", "Joaquin Quiñonero-Candela", "Foivos Tsimpourlas", "Michael Sharman", "Meghan Shah", "Andrea Vallone", "Alex Beutel", "Johannes Heidecke", "Karan Singhal"]
year: 2025
doi: "10.48550/arxiv.2505.08775"
doi_type: arxiv-repository-doi
arxiv: "2505.08775v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2505.08775"
latest_url: "https://arxiv.org/abs/2505.08775"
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
categories: ["cs.CL"]
primary_category: "cs.CL"
arxiv_comment: "Blog: https://openai.com/index/healthbench/ Code: https://github.com/openai/simple-evals"
sweep_id: sweep-20261213-rl-envs
sweep_cluster: "C5: Verifiers, Rubrics & Reward Design"
short_label: "HealthBench"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "b7e47e87145f351a7a75d8e72c784c07c932475dd7b1459cb45ea08323823f11"
datacite_json_sha256: "58edad8d7f3d1870de946a91b86d4285d346eefaa3754652fce8e281c5215af4"
arxiv_abs_html_sha256: "bd90fc8a8c199c6ff044a443317646199e2a208419f55f5e964950dd9bc41d9a"
metadata_verified_on: 2026-12-13
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261213-rl-envs
tags: [paper, external-literature, sweep-20261213-rl-envs, rl-environments, agent-evals, verifiers, metadata-only]
---

# HealthBench: Evaluating Large Language Models Towards Improved Human Health

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2505.08775v1` (published 2025-05-13, updated 2025-05-13; live abs label `v1`; primary category `cs.CL`).
- **Sweep cluster:** C5: Verifiers, Rubrics & Reward Design (`HealthBench`).
- **arXiv comment:** Blog: https://openai.com/index/healthbench/ Code: https://github.com/openai/simple-evals
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

We present HealthBench, an open-source benchmark measuring the performance and safety of large language models in healthcare. HealthBench consists of 5,000 multi-turn conversations between a model and an individual user or healthcare professional. Responses are evaluated using conversation-specific rubrics created by 262 physicians. Unlike previous multiple-choice or short-answer benchmarks, HealthBench enables realistic, open-ended evaluation through 48,562 unique rubric criteria spanning several health contexts (e.g., emergencies, transforming clinical data, global health) and behavioral dimensions (e.g., accuracy, instruction following, communication). HealthBench performance over the last two years reflects steady initial progress (compare GPT-3.5 Turbo's 16% to GPT-4o's 32%) and more rapid recent improvements (o3 scores 60%). Smaller models have especially improved: GPT-4.1 nano outperforms GPT-4o and is 25 times cheaper. We additionally release two HealthBench variations: HealthBench Consensus, which includes 34 particularly important dimensions of model behavior validated via physician consensus, and HealthBench Hard, where the current top score is 32%. We hope that HealthBench grounds progress towards model development and applications that benefit human health.

## Triage summary (abstract-level; NOT full-text audited)

- Physician-authored clinical conversation benchmark using signed weighted rubrics and length-adjusted LLM judge scoring.
- **Collection index:** [[papers/sweep-20261213-rl-envs/README|RL Tasks, Environments, Verifiers & Evals Sweep (2024–2026)]]
- **Sweep synthesis:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]]
