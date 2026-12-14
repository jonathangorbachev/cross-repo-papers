---
type: paper
provenance: external-literature
paper_id: PPR-DOI-FCDCA45AF809876E
title: "Fair Play in the Fast Lane: Integrating Sportsmanship into Autonomous Racing Systems"
authors: ["Zhenmin Huang", "Ce Hao", "Wei Zhan", "Jun Ma", "Masayoshi Tomizuka"]
year: 2025
doi: "10.48550/arxiv.2503.03774"
doi_type: arxiv-repository-doi
arxiv: "2503.03774v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2503.03774"
latest_url: "https://arxiv.org/abs/2503.03774"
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
categories: ["cs.AI", "cs.GT", "cs.RO", "eess.SY"]
primary_category: "cs.AI"
sweep_id: sweep-20261214-saferl-p4-p5
sweep_cluster: "P4A: Constrained Markov Games, Constrained Nash / GNE & Correlated Equilibria"
short_label: "Fair Play Racing (Stackelberg + GNEP)"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "3530b6c6ef7dff323476cf167472a391dec246eff79af99c61b100fe4f953cfb"
datacite_json_sha256: "223eff337b475de3977a02188c30c7a380be586987df95fe204d2e1668370cfc"
arxiv_abs_html_sha256: "886a4b9731dd11c6f39ceb09d4f1ea0c8fd476241aabebdfd7f766b256cc1b7c"
metadata_verified_on: 2026-12-14
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261214-saferl-p4-p5
tags: [paper, external-literature, sweep-20261214-saferl-p4-p5, safe-rl, safe-marl, saferl-p4-competitive-marl, metadata-only]
---

# Fair Play in the Fast Lane: Integrating Sportsmanship into Autonomous Racing Systems

> **Verification boundary:** identity, ordered listed authors, year, current version (`v2`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2503.03774v2` (published 2025-03-04, updated 2025-03-12; live abs label `v2`; primary category `cs.AI`).
- **Sweep track:** P4A: Constrained Markov Games, Constrained Nash / GNE & Correlated Equilibria (`Fair Play Racing (Stackelberg + GNEP)`).
- **Target survey open problem:** closes Section 6 gaps in [[PPR-DOI-C560051DB0DE15C8|Kushwaha et al. (2505.17342v2)]] (P4 Competitive SafeMARL / Constrained Markov Games and P5 Continual & Non-Stationary SafeRL / Dynamic SafeMARL).
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Autonomous racing has gained significant attention as a platform for high-speed decision-making and motion control. While existing methods primarily focus on trajectory planning and overtaking strategies, the role of sportsmanship in ensuring fair competition remains largely unexplored. In human racing, rules such as the one-motion rule and the enough-space rule prevent dangerous and unsportsmanlike behavior. However, autonomous racing systems often lack mechanisms to enforce these principles, potentially leading to unsafe maneuvers. This paper introduces a bi-level game-theoretic framework to integrate sportsmanship (SPS) into versus racing. At the high level, we model racing intentions using a Stackelberg game, where Monte Carlo Tree Search (MCTS) is employed to derive optimal strategies. At the low level, vehicle interactions are formulated as a Generalized Nash Equilibrium Problem (GNEP), ensuring that all agents follow sportsmanship constraints while optimizing their trajectories. Simulation results demonstrate the effectiveness of the proposed approach in enforcing sportsmanship rules while maintaining competitive performance. We analyze different scenarios where attackers and defenders adhere to or disregard sportsmanship rules and show how knowledge of these constraints influences strategic decision-making. This work highlights the importance of balancing competition and fairness in autonomous racing and provides a foundation for developing ethical and safe AI-driven racing systems.

## Triage summary (abstract-level; NOT full-text audited)

- Bi-level Stackelberg MCTS + low-level GNEP enforcing sportsmanship and collision safety rules in competitive autonomous racing.
- **Collection index:** [[papers/sweep-20261214-saferl-p4-p5/README|SafeRL P4 & P5 Targeted Sweep (2023–2026)]]
- **Sweep synthesis:** [[SYN-SAFERL-P4-P5-COMPETITIVE-AND-NONSTATIONARY-20261214]]
