---
type: paper
provenance: external-literature
paper_id: PPR-DOI-A1F317F268E9FD84
title: "Turning Safety into Competence: Minimally Exploitable Robot Policies via Safety-Filtered Reinforcement Learning"
authors: ["Ruihan Wu", "Rui Yang", "Donggeon David Oh", "Duy Nguyen", "Haimin Hu"]
year: 2026
doi: "10.48550/arxiv.2609.27312"
doi_type: arxiv-repository-doi
arxiv: "2609.27312v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2609.27312"
latest_url: "https://arxiv.org/abs/2609.27312"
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
arxiv_comment: "8 pages, 4 figures"
sweep_id: sweep-20261214-saferl-p4-p5
sweep_cluster: "P4B: Constrained Mean-Field Games, Stackelberg & Competitive/Adversarial SafeMARL"
short_label: "Minimally Exploitable Safety-Filtered RL"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "3530b6c6ef7dff323476cf167472a391dec246eff79af99c61b100fe4f953cfb"
datacite_json_sha256: "93a9535bb799c78d07a93a5675fd99702f2abe18c9739e2883dca2eedbd59c31"
arxiv_abs_html_sha256: "2d783338a2b4067b3eadee5b43c43a9b8b2d70b1792192b599eaa5d937cdc11f"
metadata_verified_on: 2026-12-14
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261214-saferl-p4-p5
tags: [paper, external-literature, sweep-20261214-saferl-p4-p5, safe-rl, safe-marl, saferl-p4-competitive-marl, metadata-only]
---

# Turning Safety into Competence: Minimally Exploitable Robot Policies via Safety-Filtered Reinforcement Learning

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2609.27312v1` (published 2026-09-23, updated 2026-09-23; live abs label `v1`; primary category `cs.RO`).
- **Sweep track:** P4B: Constrained Mean-Field Games, Stackelberg & Competitive/Adversarial SafeMARL (`Minimally Exploitable Safety-Filtered RL`).
- **Target survey open problem:** closes Section 6 gaps in [[PPR-DOI-C560051DB0DE15C8|Kushwaha et al. (2505.17342v2)]] (P4 Competitive SafeMARL / Constrained Markov Games and P5 Continual & Non-Stationary SafeRL / Dynamic SafeMARL).
- **arXiv comment:** 8 pages, 4 figures
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Robots deployed for competitive tasks must outmaneuver their opponents without sacrificing safety. Existing approaches, including safe reinforcement learning (RL), train a single policy to achieve task success and avoid failures simultaneously. This coupling can complicate training and leave the learned policy exploitable by deliberate attacks. We propose Safety to Competence (S2C), a two-stage RL framework that separates safety synthesis from competitive task learning. We formulate competitive interactions as safety-critical Markov games and prove that perfect filtering preserves policy non-exploitability when all players commit to safe maneuvers. S2C learns a robust safety filter via adversarial RL, embeds it in the environment during task policy training, and retains the same filter at deployment. In simulated touchdown games, S2C outperforms eight safe RL baselines, achieving the highest win rate and Elo rating, and the lowest exploitability. Hardware stress tests against a human opponent confirm S2C's competence.

## Triage summary (abstract-level; NOT full-text audited)

- Decouples safety filtering from competitive task optimization to train minimally exploitable robot policies resilient against adversarial opponents.
- **Collection index:** [[papers/sweep-20261214-saferl-p4-p5/README|SafeRL P4 & P5 Targeted Sweep (2023–2026)]]
- **Sweep synthesis:** [[SYN-SAFERL-P4-P5-COMPETITIVE-AND-NONSTATIONARY-20261214]]
