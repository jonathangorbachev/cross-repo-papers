---
type: paper
provenance: external-literature
paper_id: PPR-DOI-9015FEAFBA18FD7F
title: "EnvBench: A Benchmark for Automated Environment Setup"
authors: ["Aleksandra Eliseeva", "Alexander Kovrigin", "Ilia Kholkin", "Egor Bogomolov", "Yaroslav Zharov"]
year: 2025
doi: "10.48550/arxiv.2503.14443"
doi_type: arxiv-repository-doi
arxiv: "2503.14443v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2503.14443"
latest_url: "https://arxiv.org/abs/2503.14443"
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
categories: ["cs.LG", "cs.SE"]
primary_category: "cs.LG"
arxiv_comment: "Accepted at the DL4Code workshop at ICLR'25"
sweep_id: sweep-20261213-rl-envs
sweep_cluster: "C2: Coding & SWE RL Environment Scaling"
short_label: "EnvBench"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "2546986752e81db6292a12730cd5cac5abe32b7aa937247aa74c5590ec698439"
datacite_json_sha256: "d96fcae851e1089967204396a517551d0a93c0c0a808558c1da9670af3f77697"
arxiv_abs_html_sha256: "9bec52afd681c35dff9d300e78f192ee6351c68e17cbff3a720ecc7af6beff57"
metadata_verified_on: 2026-12-13
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261213-rl-envs
tags: [paper, external-literature, sweep-20261213-rl-envs, rl-environments, agent-evals, verifiers, metadata-only]
---

# EnvBench: A Benchmark for Automated Environment Setup

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2503.14443v1` (published 2025-03-18, updated 2025-03-18; live abs label `v1`; primary category `cs.LG`).
- **Sweep cluster:** C2: Coding & SWE RL Environment Scaling (`EnvBench`).
- **arXiv comment:** Accepted at the DL4Code workshop at ICLR'25
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Recent advances in Large Language Models (LLMs) have enabled researchers to focus on practical repository-level tasks in software engineering domain. In this work, we consider a cornerstone task for automating work with software repositories-environment setup, i.e., a task of configuring a repository-specific development environment on a system. Existing studies on environment setup introduce innovative agentic strategies, but their evaluation is often based on small datasets that may not capture the full range of configuration challenges encountered in practice. To address this gap, we introduce a comprehensive environment setup benchmark EnvBench. It encompasses 329 Python and 665 JVM-based (Java, Kotlin) repositories, with a focus on repositories that present genuine configuration challenges, excluding projects that can be fully configured by simple deterministic scripts. To enable further benchmark extension and usage for model tuning, we implement two automatic metrics: a static analysis check for missing imports in Python and a compilation check for JVM languages. We demonstrate the applicability of our benchmark by evaluating three environment setup approaches, including a simple zero-shot baseline and two agentic workflows, that we test with two powerful LLM backbones, GPT-4o and GPT-4o-mini. The best approach manages to successfully configure 6.69% repositories for Python and 29.47% repositories for JVM, suggesting that EnvBench remains challenging for current approaches. Our benchmark suite is publicly available at https://github.com/JetBrains-Research/EnvBench. The dataset and experiment trajectories are available at https://jb.gg/envbench.

## Triage summary (abstract-level; NOT full-text audited)

- Benchmarks automated environment setup across 329 Python and 665 JVM repos with static import and compilation checks.
- **Collection index:** [[papers/sweep-20261213-rl-envs/README|RL Tasks, Environments, Verifiers & Evals Sweep (2024–2026)]]
- **Sweep synthesis:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]]
