---
type: paper
provenance: external-literature
paper_id: PPR-DOI-35EA14D3B74CDCE2
title: "INTELLECT-3: Technical Report"
authors: ["Prime Intellect Team", "Mika Senghaas", "Fares Obeid", "Sami Jaghouar", "William Brown", "Jack Min Ong", "Daniel Auras", "Matej Sirovatka", "Jannik Straube", "Andrew Baker", "Sebastian Müller", "Justus Mattern", "Manveer Basra", "Aiman Ismail", "Dominik Scherm", "Cooper Miller", "Ameen Patel", "Simon Kirsten", "Mario Sieg", "Christian Reetz", "Kemal Erdem", "Vincent Weisser", "Johannes Hagemann"]
year: 2025
doi: "10.48550/arxiv.2512.16144"
doi_type: arxiv-repository-doi
arxiv: "2512.16144v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2512.16144"
latest_url: "https://arxiv.org/abs/2512.16144"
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
categories: ["cs.LG", "cs.AI"]
primary_category: "cs.LG"
arxiv_comment: "27 pages, 10 figures"
sweep_id: sweep-20261213-rl-envs
sweep_cluster: "C4: Env Infrastructure, RLVR Stacks & World Models"
short_label: "INTELLECT-3 (verifiers)"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "b7e47e87145f351a7a75d8e72c784c07c932475dd7b1459cb45ea08323823f11"
datacite_json_sha256: "593e2c5a1679f040291639d09ebaf47bc407d65e0f26d6aea01806153f7a4a04"
arxiv_abs_html_sha256: "184db86ef2a7ae37b58a370cde119113f457d56a0c86bcb0c8ac38742530cd69"
metadata_verified_on: 2026-12-13
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261213-rl-envs
tags: [paper, external-literature, sweep-20261213-rl-envs, rl-environments, agent-evals, verifiers, metadata-only]
---

# INTELLECT-3: Technical Report

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2512.16144v1` (published 2025-12-18, updated 2025-12-18; live abs label `v1`; primary category `cs.LG`).
- **Sweep cluster:** C4: Env Infrastructure, RLVR Stacks & World Models (`INTELLECT-3 (verifiers)`).
- **arXiv comment:** 27 pages, 10 figures
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

We present INTELLECT-3, a 106B-parameter Mixture-of-Experts model (12B active) trained with large-scale reinforcement learning on our end-to-end RL infrastructure stack. INTELLECT-3 achieves state of the art performance for its size across math, code, science and reasoning benchmarks, outperforming many larger frontier models. We open-source the model together with the full infrastructure stack used to create it, including RL frameworks, complete recipe, and a wide collection of environments, built with the verifiers library, for training and evaluation from our Environments Hub community platform. Built for this effort, we introduce prime-rl, an open framework for large-scale asynchronous reinforcement learning, which scales seamlessly from a single node to thousands of GPUs, and is tailored for agentic RL with first-class support for multi-turn interactions and tool use. Using this stack, we run both SFT and RL training on top of the GLM-4.5-Air-Base model, scaling RL training up to 512 H200s with high training efficiency.

## Triage summary (abstract-level; NOT full-text audited)

- 106B MoE asynchronous RL technical report detailing Prime Intellect's modular verifiers environment library and prime-rl.
- **Collection index:** [[papers/sweep-20261213-rl-envs/README|RL Tasks, Environments, Verifiers & Evals Sweep (2024–2026)]]
- **Sweep synthesis:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]]
