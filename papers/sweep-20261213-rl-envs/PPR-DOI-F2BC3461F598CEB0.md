---
type: paper
provenance: external-literature
paper_id: PPR-DOI-F2BC3461F598CEB0
title: "Dr. Zero: Self-Evolving Search Agents without Training Data"
authors: ["Zhenrui Yue", "Kartikeya Upasani", "Xianjun Yang", "Suyu Ge", "Shaoliang Nie", "Yuning Mao", "Zhe Liu", "Dong Wang"]
year: 2026
doi: "10.48550/arxiv.2601.07055"
doi_type: arxiv-repository-doi
arxiv: "2601.07055v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2601.07055"
latest_url: "https://arxiv.org/abs/2601.07055"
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
categories: ["cs.AI"]
primary_category: "cs.AI"
arxiv_comment: "COLM 2026"
sweep_id: sweep-20261213-rl-envs
sweep_cluster: "C3: Self-Play, Curriculum & UED"
short_label: "Dr. Zero"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "b7e47e87145f351a7a75d8e72c784c07c932475dd7b1459cb45ea08323823f11"
datacite_json_sha256: "20068a1091fa7da001f784d3319ad0f1d36395aaf9a339304b06f22d903b03fb"
arxiv_abs_html_sha256: "054b0b61933bfc1b8c5baf4470928f70557b6497f97ffaff57dc6e0d15286168"
metadata_verified_on: 2026-12-13
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261213-rl-envs
tags: [paper, external-literature, sweep-20261213-rl-envs, rl-environments, agent-evals, verifiers, metadata-only]
---

# Dr. Zero: Self-Evolving Search Agents without Training Data

> **Verification boundary:** identity, ordered listed authors, year, current version (`v2`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2601.07055v2` (published 2026-01-11, updated 2026-07-21; live abs label `v2`; primary category `cs.AI`).
- **Sweep cluster:** C3: Self-Play, Curriculum & UED (`Dr. Zero`).
- **arXiv comment:** COLM 2026
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

As high-quality data becomes increasingly difficult to obtain, self-evolution without curated training data has emerged as a promising paradigm. This approach allows large language models (LLMs) to autonomously generate and solve complex problems, thereby improving their reasoning capabilities. However, multi-turn search agents struggle in this setting due to limited question diversity and the substantial compute required for multi-step reasoning and tool use. In this work, we introduce Dr. Zero, a framework that enables search agents to effectively self-evolve without human-annotated training data, relying solely on an external search engine as their knowledge environment. In particular, we design a self-evolution feedback loop where a proposer generates structurally diverse questions to train a solver initialized from the same base model. As the solver evolves, it incentivizes the proposer to produce increasingly difficult yet solvable tasks, thus establishing an automated curriculum to refine both agents. To enhance training efficiency, we also introduce hop-grouped relative policy optimization (HRPO). This method clusters structurally similar questions to construct group-level baselines, effectively minimizing the sampling overhead in evaluating each query's individual difficulty and solvability. Consequently, HRPO significantly reduces the compute requirements for proposer training and reward estimation without compromising performance or stability. Extensive experimental results demonstrate that Dr. Zero matches or surpasses fully supervised search agents on several question answering benchmarks, showing that strong agentic search and evidence-grounded reasoning can emerge solely through self-evolution.

## Triage summary (abstract-level; NOT full-text audited)

- Zero-data self-evolving multi-hop search agents with Hop-Grouped Relative Policy Optimization (HRPO).
- **Collection index:** [[papers/sweep-20261213-rl-envs/README|RL Tasks, Environments, Verifiers & Evals Sweep (2024–2026)]]
- **Sweep synthesis:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]]
