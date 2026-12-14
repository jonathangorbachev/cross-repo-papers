---
type: paper
provenance: external-literature
paper_id: PPR-DOI-5ACA778952BD3E2C
title: "Safe Multi-Agent Reinforcement Learning with Bilevel Optimization in Autonomous Driving"
authors: ["Zhi Zheng", "Shangding Gu"]
year: 2024
doi: "10.48550/arxiv.2405.18209"
doi_type: arxiv-repository-doi
arxiv: "2405.18209v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2405.18209"
latest_url: "https://arxiv.org/abs/2405.18209"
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
categories: ["cs.RO", "cs.LG"]
primary_category: "cs.RO"
sweep_id: sweep-20261214-saferl-p4-p5
sweep_cluster: "P4B: Constrained Mean-Field Games, Stackelberg & Competitive/Adversarial SafeMARL"
short_label: "CSQ & CS-MADDPG (Bilevel SafeMARL)"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "b200a6d0149ca84039245767dabe4edca99b66aacc9fb4cba610edc7287a1beb"
datacite_json_sha256: "01160b0370f1344f510ef98dac36a5ebdaf79ac448286d564d809149d805ff9e"
arxiv_abs_html_sha256: "38cb5094bfeb50b98727c5d675dee34afdf2e705b922411f465560620618e5c3"
metadata_verified_on: 2026-12-14
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261214-saferl-p4-p5
tags: [paper, external-literature, sweep-20261214-saferl-p4-p5, safe-rl, safe-marl, saferl-p4-competitive-marl, metadata-only]
---

# Safe Multi-Agent Reinforcement Learning with Bilevel Optimization in Autonomous Driving

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2405.18209v1` (published 2024-05-28, updated 2024-05-28; live abs label `v1`; primary category `cs.RO`).
- **Sweep track:** P4B: Constrained Mean-Field Games, Stackelberg & Competitive/Adversarial SafeMARL (`CSQ & CS-MADDPG (Bilevel SafeMARL)`).
- **Target survey open problem:** closes Section 6 gaps in [[PPR-DOI-C560051DB0DE15C8|Kushwaha et al. (2505.17342v2)]] (P4 Competitive SafeMARL / Constrained Markov Games and P5 Continual & Non-Stationary SafeRL / Dynamic SafeMARL).
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Ensuring safety in MARL, particularly when deploying it in real-world applications such as autonomous driving, emerges as a critical challenge. To address this challenge, traditional safe MARL methods extend MARL approaches to incorporate safety considerations, aiming to minimize safety risk values. However, these safe MARL algorithms often fail to model other agents and lack convergence guarantees, particularly in dynamically complex environments. In this study, we propose a safe MARL method grounded in a Stackelberg model with bi-level optimization, for which convergence analysis is provided. Derived from our theoretical analysis, we develop two practical algorithms, namely Constrained Stackelberg Q-learning (CSQ) and Constrained Stackelberg Multi-Agent Deep Deterministic Policy Gradient (CS-MADDPG), designed to facilitate MARL decision-making in autonomous driving applications. To evaluate the effectiveness of our algorithms, we developed a safe MARL autonomous driving benchmark and conducted experiments on challenging autonomous driving scenarios, such as merges, roundabouts, intersections, and racetracks. The experimental results indicate that our algorithms, CSQ and CS-MADDPG, outperform several strong MARL baselines, such as Bi-AC, MACPO, and MAPPO-L, regarding reward and safety performance. The demos and source code are available at {https://github.com/SafeRL-Lab/Safe-MARL-in-Autonomous-Driving.git}.

## Triage summary (abstract-level; NOT full-text audited)

- Stackelberg bi-level SafeMARL (CSQ and CS-MADDPG) with convergence guarantees outperforming MACPO and MAPPO-L in interactive driving.
- **Collection index:** [[papers/sweep-20261214-saferl-p4-p5/README|SafeRL P4 & P5 Targeted Sweep (2023–2026)]]
- **Sweep synthesis:** [[SYN-SAFERL-P4-P5-COMPETITIVE-AND-NONSTATIONARY-20261214]]
