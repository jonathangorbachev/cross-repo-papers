---
type: paper
provenance: external-literature
paper_id: PPR-DOI-4C2449C820A9CDA5
title: "Cooperative Multi-Agent Assignment over Stochastic Graphs via Constrained Reinforcement Learning"
authors: ["Leopoldo Agorio", "Sean Van Alen", "Santiago Paternain", "Miguel Calvo-Fullana", "Juan Andres Bazerque"]
year: 2025
doi: "10.48550/arxiv.2502.20462"
doi_type: arxiv-repository-doi
arxiv: "2502.20462v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2502.20462"
latest_url: "https://arxiv.org/abs/2502.20462"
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
categories: ["eess.SY"]
primary_category: "eess.SY"
arxiv_comment: "15 pages, 5 figures, submitted to IEEE Transactions on Control of Network Systems"
sweep_id: sweep-20261214-saferl-p4-p5
sweep_cluster: "P5B: Non-Stationary, Time-Varying-Topology & Variable-Agent-Count SafeMARL"
short_label: "Constrained MARL over Stochastic Graphs"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "b200a6d0149ca84039245767dabe4edca99b66aacc9fb4cba610edc7287a1beb"
datacite_json_sha256: "0df118148fd54c1bc0bdec111ce6df9da0b552abeef9aba13f6c0287ae0779fc"
arxiv_abs_html_sha256: "8b89a27b468936056512e38b9c6da4c147293879c08275483f1b9b14f62a519a"
metadata_verified_on: 2026-12-14
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261214-saferl-p4-p5
tags: [paper, external-literature, sweep-20261214-saferl-p4-p5, safe-rl, safe-marl, saferl-p5-nonstationary, metadata-only]
---

# Cooperative Multi-Agent Assignment over Stochastic Graphs via Constrained Reinforcement Learning

> **Verification boundary:** identity, ordered listed authors, year, current version (`v2`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2502.20462v2` (published 2025-02-27, updated 2026-09-14; live abs label `v2`; primary category `eess.SY`).
- **Sweep track:** P5B: Non-Stationary, Time-Varying-Topology & Variable-Agent-Count SafeMARL (`Constrained MARL over Stochastic Graphs`).
- **Target survey open problem:** closes Section 6 gaps in [[PPR-DOI-C560051DB0DE15C8|Kushwaha et al. (2505.17342v2)]] (P4 Competitive SafeMARL / Constrained Markov Games and P5 Continual & Non-Stationary SafeRL / Dynamic SafeMARL).
- **arXiv comment:** 15 pages, 5 figures, submitted to IEEE Transactions on Control of Network Systems
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Constrained multi-agent reinforcement learning offers the framework to design scalable and almost surely feasible solutions for teams of agents operating in dynamic environments to carry out conflicting tasks. We address the challenges of multi-agent coordination through an unconventional formulation in which the dual variables are not driven to convergence but are free to cycle, enabling agents to adapt their policies dynamically based on real-time constraint satisfaction levels. The coordination relies on a light single-bit communication protocol over a network with stochastic connectivity. Using this gossiped information, agents update local estimates of the dual variables. Furthermore, we modify the local dual dynamics by introducing a contraction factor, which lets us use finite communication buffers and keep the estimation error bounded. Under this model, we provide theoretical guarantees of almost sure feasibility and corroborate them with numerical experiments in which a team of robots successfully patrols multiple regions, communicating under a time-varying ad-hoc network.

## Triage summary (abstract-level; NOT full-text audited)

- Almost-surely feasible multi-agent constrained RL over time-varying ad-hoc networks and stochastic assignment graphs without dual convergence.
- **Collection index:** [[papers/sweep-20261214-saferl-p4-p5/README|SafeRL P4 & P5 Targeted Sweep (2023–2026)]]
- **Sweep synthesis:** [[SYN-SAFERL-P4-P5-COMPETITIVE-AND-NONSTATIONARY-20261214]]
