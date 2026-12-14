---
type: paper
provenance: external-literature
paper_id: PPR-DOI-72C118BB2E80D3FF
title: "Provably Efficient Model-Free Algorithms for Non-stationary CMDPs"
authors: ["Honghao Wei", "Arnob Ghosh", "Ness Shroff", "Lei Ying", "Xingyu Zhou"]
year: 2023
doi: "10.48550/arxiv.2303.05733"
doi_type: arxiv-repository-doi
arxiv: "2303.05733v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2303.05733"
latest_url: "https://arxiv.org/abs/2303.05733"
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
journal_ref: "AISTATS 2023"
sweep_id: sweep-20261214-saferl-p4-p5
sweep_cluster: "P5A: Continual & Non-Stationary SafeRL (COSRL) & Dynamics Shifts"
short_label: "Model-Free Non-Stationary CMDPs"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "b200a6d0149ca84039245767dabe4edca99b66aacc9fb4cba610edc7287a1beb"
datacite_json_sha256: "d1747d75df84f41717cb9067d8900498aeebf4e13d5fbd0e6ccae809f8e22bba"
arxiv_abs_html_sha256: "6b2ae1040e69a8e148bd2bc6cc8c9542443ebabb421063f2817eee7e5a978220"
metadata_verified_on: 2026-12-14
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261214-saferl-p4-p5
tags: [paper, external-literature, sweep-20261214-saferl-p4-p5, safe-rl, safe-marl, saferl-p5-nonstationary, metadata-only]
---

# Provably Efficient Model-Free Algorithms for Non-stationary CMDPs

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2303.05733v1` (published 2023-03-10, updated 2023-03-10; live abs label `v1`; primary category `cs.LG`).
- **Sweep track:** P5A: Continual & Non-Stationary SafeRL (COSRL) & Dynamics Shifts (`Model-Free Non-Stationary CMDPs`).
- **Target survey open problem:** closes Section 6 gaps in [[PPR-DOI-C560051DB0DE15C8|Kushwaha et al. (2505.17342v2)]] (P4 Competitive SafeMARL / Constrained Markov Games and P5 Continual & Non-Stationary SafeRL / Dynamic SafeMARL).
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

We study model-free reinforcement learning (RL) algorithms in episodic non-stationary constrained Markov Decision Processes (CMDPs), in which an agent aims to maximize the expected cumulative reward subject to a cumulative constraint on the expected utility (cost). In the non-stationary environment, reward, utility functions, and transition kernels can vary arbitrarily over time as long as the cumulative variations do not exceed certain variation budgets. We propose the first model-free, simulator-free RL algorithms with sublinear regret and zero constraint violation for non-stationary CMDPs in both tabular and linear function approximation settings with provable performance guarantees. Our results on regret bound and constraint violation for the tabular case match the corresponding best results for stationary CMDPs when the total budget is known. Additionally, we present a general framework for addressing the well-known challenges associated with analyzing non-stationary CMDPs, without requiring prior knowledge of the variation budget. We apply the approach for both tabular and linear approximation settings.

## Triage summary (abstract-level; NOT full-text audited)

- Provably efficient model-free RL algorithms for episodic non-stationary CMDPs where rewards, costs, and transition kernels all drift over time.
- **Collection index:** [[papers/sweep-20261214-saferl-p4-p5/README|SafeRL P4 & P5 Targeted Sweep (2023–2026)]]
- **Sweep synthesis:** [[SYN-SAFERL-P4-P5-COMPETITIVE-AND-NONSTATIONARY-20261214]]
