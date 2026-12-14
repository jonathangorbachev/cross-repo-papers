---
type: paper
provenance: external-literature
paper_id: PPR-DOI-06E5FED2269DF838
title: "ProcessBench: Identifying Process Errors in Mathematical Reasoning"
authors: ["Chujie Zheng", "Zhenru Zhang", "Beichen Zhang", "Runji Lin", "Keming Lu", "Bowen Yu", "Dayiheng Liu", "Jingren Zhou", "Junyang Lin"]
year: 2024
doi: "10.48550/arxiv.2412.06559"
doi_type: arxiv-repository-doi
arxiv: "2412.06559v4"
arxiv_version: v4
url: "https://doi.org/10.48550/arxiv.2412.06559"
latest_url: "https://arxiv.org/abs/2412.06559"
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
categories: ["cs.AI", "cs.CL", "cs.LG"]
primary_category: "cs.AI"
arxiv_comment: "ACL 2025"
sweep_id: sweep-20261213-rl-envs
sweep_cluster: "C5: Verifiers, Rubrics & Reward Design"
short_label: "ProcessBench"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "3f2b30895426954f6b341df8ed9b92cbe3c4cf462e3b28287ed20db235b471d7"
datacite_json_sha256: "6c673e8e20ad3775bb0e4c61b462bafdc4dc7dbf4318a1c872ae2329d982ccd7"
arxiv_abs_html_sha256: "0c91e28b435c317b16743f961d3d011270421df92743c37923fbade5d2133c4e"
metadata_verified_on: 2026-12-13
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261213-rl-envs
tags: [paper, external-literature, sweep-20261213-rl-envs, rl-environments, agent-evals, verifiers, metadata-only]
---

# ProcessBench: Identifying Process Errors in Mathematical Reasoning

> **Verification boundary:** identity, ordered listed authors, year, current version (`v4`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2412.06559v4` (published 2024-12-09, updated 2025-05-26; live abs label `v4`; primary category `cs.AI`).
- **Sweep cluster:** C5: Verifiers, Rubrics & Reward Design (`ProcessBench`).
- **arXiv comment:** ACL 2025
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

As language models regularly make mistakes when solving math problems, automated identification of errors in the reasoning process becomes increasingly significant for their scalable oversight. In this paper, we introduce ProcessBench for measuring the ability to identify erroneous steps in mathematical reasoning. It consists of 3,400 test cases, primarily focused on competition- and Olympiad-level math problems. Each test case contains a step-by-step solution with error location annotated by human experts. Models are required to identify the earliest step that contains an error, or conclude that all steps are correct. We conduct extensive evaluation on ProcessBench, involving two types of models: process reward models (PRMs) and critic models, where for the latter we prompt general language models to critique each solution step by step. We draw two main observations: (1) Existing PRMs typically fail to generalize to more challenging math problems beyond GSM8K and MATH. They underperform both critic models (i.e., prompted general language models) and our own trained PRM that is straightforwardly fine-tuned on the PRM800K dataset. (2) The best open-source model, QwQ-32B-Preview, has demonstrated the critique capability competitive with the proprietary model GPT-4o, despite that it still lags behind the reasoning-specialized o1-mini. We hope ProcessBench can foster future research in reasoning process assessment, paving the way toward scalable oversight of language models.

## Triage summary (abstract-level; NOT full-text audited)

- Benchmarks PRMs and critic LLMs on pinpointing the earliest erroneous step in competition math solutions.
- **Collection index:** [[papers/sweep-20261213-rl-envs/README|RL Tasks, Environments, Verifiers & Evals Sweep (2024–2026)]]
- **Sweep synthesis:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]]
