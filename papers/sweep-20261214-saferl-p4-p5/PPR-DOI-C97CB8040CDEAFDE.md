---
type: paper
provenance: external-literature
paper_id: PPR-DOI-C97CB8040CDEAFDE
title: "MA-SafeDiffuser: Safe Multi-Agent Planning with Diffusion Probabilistic Models"
authors: ["Kiran Ravish", "Ankita Kushwaha", "Preeti", "Pawan Kumar"]
year: 2026
doi: "10.48550/arxiv.2611.05524"
doi_type: arxiv-repository-doi
arxiv: "2611.05524v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.05524"
latest_url: "https://arxiv.org/abs/2611.05524"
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
categories: ["cs.AI", "cs.MA"]
primary_category: "cs.AI"
arxiv_comment: "Accepted at AAMAS 2026. 14 pages, including supplementary material"
sweep_id: sweep-20261214-saferl-p4-p5
sweep_cluster: "P5B: Non-Stationary, Time-Varying-Topology & Variable-Agent-Count SafeMARL"
short_label: "MA-SafeDiffuser"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "b200a6d0149ca84039245767dabe4edca99b66aacc9fb4cba610edc7287a1beb"
datacite_json_sha256: "69f93669442021418b6d2353348a38811b01451057f821e1d2c9ac604a4f2ceb"
arxiv_abs_html_sha256: "93ffb2129440bcb0ee48c5c785a21142658fbca62980d50b9f012b75078cc726"
metadata_verified_on: 2026-12-14
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261214-saferl-p4-p5
tags: [paper, external-literature, sweep-20261214-saferl-p4-p5, safe-rl, safe-marl, saferl-p5-nonstationary, metadata-only]
---

# MA-SafeDiffuser: Safe Multi-Agent Planning with Diffusion Probabilistic Models

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2611.05524v1` (published 2026-11-03, updated 2026-11-03; live abs label `v1`; primary category `cs.AI`).
- **Sweep track:** P5B: Non-Stationary, Time-Varying-Topology & Variable-Agent-Count SafeMARL (`MA-SafeDiffuser`).
- **Target survey open problem:** closes Section 6 gaps in [[PPR-DOI-C560051DB0DE15C8|Kushwaha et al. (2505.17342v2)]] (P4 Competitive SafeMARL / Constrained Markov Games and P5 Continual & Non-Stationary SafeRL / Dynamic SafeMARL).
- **arXiv comment:** Accepted at AAMAS 2026. 14 pages, including supplementary material
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

We propose MA-SafeDiffuser, a multi-agent extension of SafeDiffuser that equips diffusion-based trajectory planners with finite-time diffusion invariance guarantees for joint-agent safety specifications. Building on the single-agent construction that embeds control barrier function (CBF) constraints into reverse-diffusion updates, we: (i) formalize joint safe sets as intersections of per-agent and pairwise barrier sets; (ii) derive centralized and decentralized (communication-aware) constrained denoising procedures with provable invariance under mild assumptions; (iii) address local-trap and deadlock phenomena via time-varying specifications and liveness CBFs; and (iv) develop a lightweight benchmarking suite including a multi-agent Maze2D domain. Empirically, MA-SafeDiffuser reduces violation counts relative to unconstrained diffusion baselines, while retaining planning quality. We provide algorithms, proofs, and reference implementations.

## Triage summary (abstract-level; NOT full-text audited)

- Centralized and communication-aware decentralized multi-agent diffusion planner with joint/pairwise CBFs, time-varying specs, and liveness CBFs.
- **Collection index:** [[papers/sweep-20261214-saferl-p4-p5/README|SafeRL P4 & P5 Targeted Sweep (2023–2026)]]
- **Sweep synthesis:** [[SYN-SAFERL-P4-P5-COMPETITIVE-AND-NONSTATIONARY-20261214]]
