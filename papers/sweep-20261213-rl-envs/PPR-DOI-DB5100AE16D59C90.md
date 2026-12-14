---
type: paper
provenance: external-literature
paper_id: PPR-DOI-DB5100AE16D59C90
title: "MLE-bench: Evaluating Machine Learning Agents on Machine Learning Engineering"
authors: ["Jun Shern Chan", "Neil Chowdhury", "Oliver Jaffe", "James Aung", "Dane Sherburn", "Evan Mays", "Giulio Starace", "Kevin Liu", "Leon Maksin", "Tejal Patwardhan", "Lilian Weng", "Aleksander Mądry"]
year: 2024
doi: "10.48550/arxiv.2410.07095"
doi_type: arxiv-repository-doi
arxiv: "2410.07095v6"
arxiv_version: v6
url: "https://doi.org/10.48550/arxiv.2410.07095"
latest_url: "https://arxiv.org/abs/2410.07095"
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
arxiv_comment: "10 pages, 17 pages appendix. Equal contribution by first seven authors, authors randomized. ICLR version"
sweep_id: sweep-20261213-rl-envs
sweep_cluster: "C7: Benchmark & Task Engineering Methodology"
short_label: "MLE-bench"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "3f2b30895426954f6b341df8ed9b92cbe3c4cf462e3b28287ed20db235b471d7"
datacite_json_sha256: "54b057c568f61af1fb1553af8e09f974c4ed9114f967499e5bb25a956f7e8558"
arxiv_abs_html_sha256: "3615a59caa31b9c657bbb1d7c1e6ca81f88c4d03f8254af467111ff9685e11f8"
metadata_verified_on: 2026-12-13
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261213-rl-envs
tags: [paper, external-literature, sweep-20261213-rl-envs, rl-environments, agent-evals, verifiers, metadata-only]
---

# MLE-bench: Evaluating Machine Learning Agents on Machine Learning Engineering

> **Verification boundary:** identity, ordered listed authors, year, current version (`v6`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2410.07095v6` (published 2024-10-09, updated 2025-02-26; live abs label `v6`; primary category `cs.CL`).
- **Sweep cluster:** C7: Benchmark & Task Engineering Methodology (`MLE-bench`).
- **arXiv comment:** 10 pages, 17 pages appendix. Equal contribution by first seven authors, authors randomized. ICLR version
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

We introduce MLE-bench, a benchmark for measuring how well AI agents perform at machine learning engineering. To this end, we curate 75 ML engineering-related competitions from Kaggle, creating a diverse set of challenging tasks that test real-world ML engineering skills such as training models, preparing datasets, and running experiments. We establish human baselines for each competition using Kaggle's publicly available leaderboards. We use open-source agent scaffolds to evaluate several frontier language models on our benchmark, finding that the best-performing setup--OpenAI's o1-preview with AIDE scaffolding--achieves at least the level of a Kaggle bronze medal in 16.9% of competitions. In addition to our main results, we investigate various forms of resource scaling for AI agents and the impact of contamination from pre-training. We open-source our benchmark code (github.com/openai/mle-bench/) to facilitate future research in understanding the ML engineering capabilities of AI agents.

## Triage summary (abstract-level; NOT full-text audited)

- 75 real Kaggle competitions with private test splits, compute budgets, anti-plagiarism checks, and human medal calibration.
- **Collection index:** [[papers/sweep-20261213-rl-envs/README|RL Tasks, Environments, Verifiers & Evals Sweep (2024–2026)]]
- **Sweep synthesis:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]]
