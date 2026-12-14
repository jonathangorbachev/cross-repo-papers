---
type: paper
provenance: external-literature
paper_id: PPR-DOI-CB97F6F71CC1155D
title: "Safe Continual Reinforcement Learning in Non-stationary Environments"
authors: ["Austin Coursey", "Abel Diaz-Gonzalez", "Marcos Quinones-Grueiro", "Gautam Biswas"]
year: 2026
doi: "10.48550/arxiv.2604.19737"
doi_type: arxiv-repository-doi
arxiv: "2604.19737v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2604.19737"
latest_url: "https://arxiv.org/abs/2604.19737"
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
categories: ["cs.LG"]
primary_category: "cs.LG"
sweep_id: sweep-20261214-saferl-p4-p5
sweep_cluster: "P5A: Continual & Non-Stationary SafeRL (COSRL) & Dynamics Shifts"
short_label: "Safe Continual RL in Non-Stationary Envs"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "b200a6d0149ca84039245767dabe4edca99b66aacc9fb4cba610edc7287a1beb"
datacite_json_sha256: "0e4881a8a3d1c5f53ff2923c4a6e5e0bd0412682cd7a93fe17d8e1ac9acbfeab"
arxiv_abs_html_sha256: "58c06067cda7c07c2c6f7c5b4f747c825bde946cf55d374149143eeff7c03789"
metadata_verified_on: 2026-12-14
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261214-saferl-p4-p5
tags: [paper, external-literature, sweep-20261214-saferl-p4-p5, safe-rl, safe-marl, saferl-p5-nonstationary, metadata-only]
---

# Safe Continual Reinforcement Learning in Non-stationary Environments

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2604.19737v1` (published 2026-04-21, updated 2026-04-21; live abs label `v1`; primary category `cs.LG`).
- **Sweep track:** P5A: Continual & Non-Stationary SafeRL (COSRL) & Dynamics Shifts (`Safe Continual RL in Non-Stationary Envs`).
- **Target survey open problem:** closes Section 6 gaps in [[PPR-DOI-C560051DB0DE15C8|Kushwaha et al. (2505.17342v2)]] (P4 Competitive SafeMARL / Constrained Markov Games and P5 Continual & Non-Stationary SafeRL / Dynamic SafeMARL).
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Reinforcement learning (RL) offers a compelling data-driven paradigm for synthesizing controllers for complex systems when accurate physical models are unavailable; however, most existing control-oriented RL methods assume stationarity and, therefore, struggle in real-world non-stationary deployments where system dynamics and operating conditions can change unexpectedly. Moreover, RL controllers acting in physical environments must satisfy safety constraints throughout their learning and execution phases, rendering transient violations during adaptation unacceptable. Although continual RL and safe RL have each addressed non-stationarity and safety, respectively, their intersection remains comparatively unexplored, motivating the study of safe continual RL algorithms that can adapt over the system's lifetime while preserving safety. In this work, we systematically investigate safe continual reinforcement learning by introducing three benchmark environments that capture safety-critical continual adaptation and by evaluating representative approaches from safe RL, continual RL, and their combinations. Our empirical results reveal a fundamental tension between maintaining safety constraints and preventing catastrophic forgetting under non-stationary dynamics, with existing methods generally failing to achieve both objectives simultaneously. To address this shortcoming, we examine regularization-based strategies that partially mitigate this trade-off and characterize their benefits and limitations. Finally, we outline key open challenges and research directions toward developing safe, resilient learning-based controllers capable of sustained autonomous operation in changing environments.

## Triage summary (abstract-level; NOT full-text audited)

- Control-oriented safe continual RL architecture maintaining constraint satisfaction across changing system dynamics and operating conditions.
- **Collection index:** [[papers/sweep-20261214-saferl-p4-p5/README|SafeRL P4 & P5 Targeted Sweep (2023–2026)]]
- **Sweep synthesis:** [[SYN-SAFERL-P4-P5-COMPETITIVE-AND-NONSTATIONARY-20261214]]
