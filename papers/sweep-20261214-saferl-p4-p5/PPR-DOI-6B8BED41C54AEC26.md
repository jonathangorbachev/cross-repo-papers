---
type: paper
provenance: external-literature
paper_id: PPR-DOI-6B8BED41C54AEC26
title: "Regulation-Aware Game-Theoretic Motion Planning for Autonomous Racing"
authors: ["Francesco Prignoli", "Francesco Borrelli", "Paolo Falcone", "Mark Pustilnik"]
year: 2025
doi: "10.48550/arxiv.2508.20203"
doi_type: arxiv-repository-doi
arxiv: "2508.20203v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2508.20203"
latest_url: "https://arxiv.org/abs/2508.20203"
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
categories: ["eess.SY", "cs.RO"]
primary_category: "eess.SY"
arxiv_comment: "Accepted for presentation at the IEEE International Conference on Intelligent Transportation Systems (ITSC 2025)"
sweep_id: sweep-20261214-saferl-p4-p5
sweep_cluster: "P4A: Constrained Markov Games, Constrained Nash / GNE & Correlated Equilibria"
short_label: "RA-GTP (Regulation-Aware GNEP)"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "3530b6c6ef7dff323476cf167472a391dec246eff79af99c61b100fe4f953cfb"
datacite_json_sha256: "7a8ddbe52f3e0f347817b268974c2f01dee106b4d5bfc6130cb76730b5059c18"
arxiv_abs_html_sha256: "5e4b419bba17225156f717909713955554924d667d9d0dda2ecb9c96f67f0f31"
metadata_verified_on: 2026-12-14
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261214-saferl-p4-p5
tags: [paper, external-literature, sweep-20261214-saferl-p4-p5, safe-rl, safe-marl, saferl-p4-competitive-marl, metadata-only]
---

# Regulation-Aware Game-Theoretic Motion Planning for Autonomous Racing

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2508.20203v1` (published 2025-08-27, updated 2025-08-27; live abs label `v1`; primary category `eess.SY`).
- **Sweep track:** P4A: Constrained Markov Games, Constrained Nash / GNE & Correlated Equilibria (`RA-GTP (Regulation-Aware GNEP)`).
- **Target survey open problem:** closes Section 6 gaps in [[PPR-DOI-C560051DB0DE15C8|Kushwaha et al. (2505.17342v2)]] (P4 Competitive SafeMARL / Constrained Markov Games and P5 Continual & Non-Stationary SafeRL / Dynamic SafeMARL).
- **arXiv comment:** Accepted for presentation at the IEEE International Conference on Intelligent Transportation Systems (ITSC 2025)
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

This paper presents a regulation-aware motion planning framework for autonomous racing scenarios. Each agent solves a Regulation-Compliant Model Predictive Control problem, where racing rules - such as right-of-way and collision avoidance responsibilities - are encoded using Mixed Logical Dynamical constraints. We formalize the interaction between vehicles as a Generalized Nash Equilibrium Problem (GNEP) and approximate its solution using an Iterative Best Response scheme. Building on this, we introduce the Regulation-Aware Game-Theoretic Planner (RA-GTP), in which the attacker reasons over the defender's regulation-constrained behavior. This game-theoretic layer enables the generation of overtaking strategies that are both safe and non-conservative. Simulation results demonstrate that the RA-GTP outperforms baseline methods that assume non-interacting or rule-agnostic opponent models, leading to more effective maneuvers while consistently maintaining compliance with racing regulations.

## Triage summary (abstract-level; NOT full-text audited)

- Encodes right-of-way and collision rules via mixed-logical dynamical constraints inside a GNEP solved by iterative best response for competitive racing.
- **Collection index:** [[papers/sweep-20261214-saferl-p4-p5/README|SafeRL P4 & P5 Targeted Sweep (2023–2026)]]
- **Sweep synthesis:** [[SYN-SAFERL-P4-P5-COMPETITIVE-AND-NONSTATIONARY-20261214]]
