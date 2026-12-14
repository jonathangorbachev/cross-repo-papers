---
type: paper
provenance: external-literature
paper_id: PPR-DOI-EEE6AF79378596AB
title: "AutoForge: Automated Environment Synthesis for Agentic Reinforcement Learning"
authors: ["Shihao Cai", "Runnan Fang", "Jialong Wu", "Baixuan Li", "Xinyu Wang", "Yong Jiang", "Liangcai Su", "Liwen Zhang", "Wenbiao Yin", "Zhen Zhang", "Fuli Feng", "Pengjun Xie", "Xiaobin Wang"]
year: 2025
doi: "10.48550/arxiv.2512.22857"
doi_type: arxiv-repository-doi
arxiv: "2512.22857v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2512.22857"
latest_url: "https://arxiv.org/abs/2512.22857"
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
categories: ["cs.CL", "cs.AI"]
primary_category: "cs.CL"
sweep_id: sweep-20261213-rl-envs
sweep_cluster: "C1: Automated RL Env & Task Synthesis"
short_label: "AutoForge"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "2546986752e81db6292a12730cd5cac5abe32b7aa937247aa74c5590ec698439"
datacite_json_sha256: "13d490ef0dee82d4964cf6ab7424dcc3bf1c6db356b1ce94aa5d20efd4299a22"
arxiv_abs_html_sha256: "53cb90e7f55318c141c6b4f4c52d0d7b5427b05a940b7cddfd9ce535dad237c1"
metadata_verified_on: 2026-12-13
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261213-rl-envs
tags: [paper, external-literature, sweep-20261213-rl-envs, rl-environments, agent-evals, verifiers, metadata-only]
---

# AutoForge: Automated Environment Synthesis for Agentic Reinforcement Learning

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2512.22857v1` (published 2025-12-28, updated 2025-12-28; live abs label `v1`; primary category `cs.CL`).
- **Sweep cluster:** C1: Automated RL Env & Task Synthesis (`AutoForge`).
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Conducting reinforcement learning (RL) in simulated environments offers a cost-effective and highly scalable way to enhance language-based agents. However, previous work has been limited to semi-automated environment synthesis or tasks lacking sufficient difficulty, offering little breadth or depth. In addition, the instability of simulated users integrated into these environments, along with the heterogeneity across simulated environments, poses further challenges for agentic RL. In this work, we propose: (1) a unified pipeline for automated and scalable synthesis of simulated environments associated with high-difficulty but easily verifiable tasks; and (2) an environment level RL algorithm that not only effectively mitigates user instability but also performs advantage estimation at the environment level, thereby improving training efficiency and stability. Comprehensive evaluations on agentic benchmarks, including tau-bench, tau2-Bench, and VitaBench, validate the effectiveness of our proposed method. Further in-depth analyses underscore its out-of-domain generalization.

## Triage summary (abstract-level; NOT full-text audited)

- End-to-end automated environment synthesis for agentic RL paired with verifiable tasks and env-level advantage estimation.
- **Collection index:** [[papers/sweep-20261213-rl-envs/README|RL Tasks, Environments, Verifiers & Evals Sweep (2024–2026)]]
- **Sweep synthesis:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]]
