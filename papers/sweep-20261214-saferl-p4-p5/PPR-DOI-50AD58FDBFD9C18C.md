---
type: paper
provenance: external-literature
paper_id: PPR-DOI-50AD58FDBFD9C18C
title: "MAGICS: Adversarial RL with Minimax Actors Guided by Implicit Critic Stackelberg for Convergent Neural Synthesis of Robot Safety"
authors: ["Justin Wang", "Haimin Hu", "Duy Phuong Nguyen", "Jaime Fernández Fisac"]
year: 2024
doi: "10.48550/arxiv.2409.13867"
doi_type: arxiv-repository-doi
arxiv: "2409.13867v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2409.13867"
latest_url: "https://arxiv.org/abs/2409.13867"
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
categories: ["cs.RO", "cs.AI", "cs.LG", "eess.SY"]
primary_category: "cs.RO"
arxiv_comment: "Algorithmic Foundations of Robotics (WAFR) XVI"
sweep_id: sweep-20261214-saferl-p4-p5
sweep_cluster: "P4B: Constrained Mean-Field Games, Stackelberg & Competitive/Adversarial SafeMARL"
short_label: "MAGICS (Stackelberg Adversarial Safety)"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "b200a6d0149ca84039245767dabe4edca99b66aacc9fb4cba610edc7287a1beb"
datacite_json_sha256: "1a3c18c8205dead8fe651158a881ccdbfc4276c14b1d7a8806c5154ede376deb"
arxiv_abs_html_sha256: "485526e5ad3785d2b584a3e8f46e474b531187a59f23bc2634ccb53cc273c4c5"
metadata_verified_on: 2026-12-14
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261214-saferl-p4-p5
tags: [paper, external-literature, sweep-20261214-saferl-p4-p5, safe-rl, safe-marl, saferl-p4-competitive-marl, metadata-only]
---

# MAGICS: Adversarial RL with Minimax Actors Guided by Implicit Critic Stackelberg for Convergent Neural Synthesis of Robot Safety

> **Verification boundary:** identity, ordered listed authors, year, current version (`v2`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2409.13867v2` (published 2024-09-20, updated 2025-04-27; live abs label `v2`; primary category `cs.RO`).
- **Sweep track:** P4B: Constrained Mean-Field Games, Stackelberg & Competitive/Adversarial SafeMARL (`MAGICS (Stackelberg Adversarial Safety)`).
- **Target survey open problem:** closes Section 6 gaps in [[PPR-DOI-C560051DB0DE15C8|Kushwaha et al. (2505.17342v2)]] (P4 Competitive SafeMARL / Constrained Markov Games and P5 Continual & Non-Stationary SafeRL / Dynamic SafeMARL).
- **arXiv comment:** Algorithmic Foundations of Robotics (WAFR) XVI
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

While robust optimal control theory provides a rigorous framework to compute robot control policies that are provably safe, it struggles to scale to high-dimensional problems, leading to increased use of deep learning for tractable synthesis of robot safety. Unfortunately, existing neural safety synthesis methods often lack convergence guarantees and solution interpretability. In this paper, we present Minimax Actors Guided by Implicit Critic Stackelberg (MAGICS), a novel adversarial reinforcement learning (RL) algorithm that guarantees local convergence to a minimax equilibrium solution. We then build on this approach to provide local convergence guarantees for a general deep RL-based robot safety synthesis algorithm. Through both simulation studies on OpenAI Gym environments and hardware experiments with a 36-dimensional quadruped robot, we show that MAGICS can yield robust control policies outperforming the state-of-the-art neural safety synthesis methods.

## Triage summary (abstract-level; NOT full-text audited)

- Adversarial RL with minimax actors guided by implicit critic Stackelberg gradients for convergent neural synthesis of robot safety certificates.
- **Collection index:** [[papers/sweep-20261214-saferl-p4-p5/README|SafeRL P4 & P5 Targeted Sweep (2023–2026)]]
- **Sweep synthesis:** [[SYN-SAFERL-P4-P5-COMPETITIVE-AND-NONSTATIONARY-20261214]]
