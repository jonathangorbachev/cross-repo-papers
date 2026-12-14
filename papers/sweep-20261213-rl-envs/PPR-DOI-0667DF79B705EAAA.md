---
type: paper
provenance: external-literature
paper_id: PPR-DOI-0667DF79B705EAAA
title: "Repo2Run: Automated Building Executable Environment for Code Repository at Scale"
authors: ["Ruida Hu", "Chao Peng", "Xinchen Wang", "Junjielong Xu", "Cuiyun Gao"]
year: 2025
doi: "10.48550/arxiv.2502.13681"
doi_type: arxiv-repository-doi
arxiv: "2502.13681v4"
arxiv_version: v4
url: "https://doi.org/10.48550/arxiv.2502.13681"
latest_url: "https://arxiv.org/abs/2502.13681"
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
categories: ["cs.SE", "cs.AI", "cs.CL", "cs.LG"]
primary_category: "cs.SE"
sweep_id: sweep-20261213-rl-envs
sweep_cluster: "C2: Coding & SWE RL Environment Scaling"
short_label: "Repo2Run"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "2546986752e81db6292a12730cd5cac5abe32b7aa937247aa74c5590ec698439"
datacite_json_sha256: "06fbb86f1c32989db7fc9704f57b38e8d9aa08755886ebacc5d78c6725c716bd"
arxiv_abs_html_sha256: "07d20626d4bace822b9d62f46a6bab220f3d014ab471364555374b6c9dc29406"
metadata_verified_on: 2026-12-13
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261213-rl-envs
tags: [paper, external-literature, sweep-20261213-rl-envs, rl-environments, agent-evals, verifiers, metadata-only]
---

# Repo2Run: Automated Building Executable Environment for Code Repository at Scale

> **Verification boundary:** identity, ordered listed authors, year, current version (`v4`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2502.13681v4` (published 2025-02-19, updated 2025-10-19; live abs label `v4`; primary category `cs.SE`).
- **Sweep cluster:** C2: Coding & SWE RL Environment Scaling (`Repo2Run`).
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Scaling up executable code data is significant for improving language models' software engineering capability. The intricate nature of the process makes it labor-intensive, time-consuming and expert-knowledge-dependent to build a large number of executable code repositories, limiting the scalability of existing work based on running tests. The primary bottleneck lies in the automated building of test environments for different repositories, which is an essential yet underexplored task. To mitigate the gap, we introduce Repo2Run, the first LLM-based agent aiming at automating the building of executable test environments for any repositories at scale. Specifically, given a code repository, Repo2Run iteratively builds the Docker image, runs unit tests based on the feedback of the building, and synthesizes the Dockerfile until the entire pipeline is executed successfully. The resulting Dockerfile can then be used to create Docker container environments for running code and tests. We created a benchmark containing 420 Python repositories with unit tests for evaluation. The results illustrate that Repo2Run achieves an 86.0% success rate, outperforming SWE-agent by 77.0%. The resources of Repo2Run are available at https://github.com/bytedance/Repo2Run.

## Triage summary (abstract-level; NOT full-text audited)

- Iterative Dockerfile synthesis and build-error repair agent achieving 86% automated executable container builds across 420 repos.
- **Collection index:** [[papers/sweep-20261213-rl-envs/README|RL Tasks, Environments, Verifiers & Evals Sweep (2024–2026)]]
- **Sweep synthesis:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]]
