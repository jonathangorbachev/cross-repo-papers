---
type: paper
provenance: external-literature
paper_id: PPR-DOI-38C63E6B5A3BE7DC
title: "Chance-constrained Linear Quadratic Gaussian Games for Multi-robot Interaction under Uncertainty"
authors: ["Kai Ren", "Giulio Salizzoni", "Mustafa Emre Gürsoy", "Maryam Kamgarpour"]
year: 2025
doi: "10.48550/arxiv.2503.06776"
doi_type: arxiv-repository-doi
arxiv: "2503.06776v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2503.06776"
latest_url: "https://arxiv.org/abs/2503.06776"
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
categories: ["cs.RO", "eess.SY"]
primary_category: "cs.RO"
arxiv_comment: "Published in IEEE Control Systems Letters"
journal_ref: "IEEE Control Systems Letters, vol. 9, pp. 2061-2066, 2025"
sweep_id: sweep-20261214-saferl-p4-p5
sweep_cluster: "P4A: Constrained Markov Games, Constrained Nash / GNE & Correlated Equilibria"
short_label: "Chance-Constrained LQG Games"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "3530b6c6ef7dff323476cf167472a391dec246eff79af99c61b100fe4f953cfb"
datacite_json_sha256: "f68f31d6156fd936adbef92903a3cd6fc5de0914b6f476b73e2ee8d4aed314c2"
arxiv_abs_html_sha256: "c39f6ed16fec8ca263f931c2a76a6da845628f4c0e914374249a9bb781f1187f"
metadata_verified_on: 2026-12-14
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261214-saferl-p4-p5
tags: [paper, external-literature, sweep-20261214-saferl-p4-p5, safe-rl, safe-marl, saferl-p4-competitive-marl, metadata-only]
---

# Chance-constrained Linear Quadratic Gaussian Games for Multi-robot Interaction under Uncertainty

> **Verification boundary:** identity, ordered listed authors, year, current version (`v2`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2503.06776v2` (published 2025-03-09, updated 2025-07-18; live abs label `v2`; primary category `cs.RO`).
- **Sweep track:** P4A: Constrained Markov Games, Constrained Nash / GNE & Correlated Equilibria (`Chance-Constrained LQG Games`).
- **Target survey open problem:** closes Section 6 gaps in [[PPR-DOI-C560051DB0DE15C8|Kushwaha et al. (2505.17342v2)]] (P4 Competitive SafeMARL / Constrained Markov Games and P5 Continual & Non-Stationary SafeRL / Dynamic SafeMARL).
- **arXiv comment:** Published in IEEE Control Systems Letters
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

We address safe multi-robot interaction under uncertainty. In particular, we formulate a chance-constrained linear quadratic Gaussian game with coupling constraints and system uncertainties. We find a tractable reformulation of the game and propose a dual ascent algorithm. We prove that the algorithm converges to a feedback generalized Nash equilibrium of the reformulated game, ensuring the satisfaction of the chance constraints. We test our method in driving simulations and real-world robot experiments. Our method ensures safety under uncertainty and generates less conservative trajectories than single-agent model predictive control.

## Triage summary (abstract-level; NOT full-text audited)

- Tractable dual-ascent reformulation of chance-constrained LQG games with coupling constraints proving convergence to feedback GNE.
- **Collection index:** [[papers/sweep-20261214-saferl-p4-p5/README|SafeRL P4 & P5 Targeted Sweep (2023–2026)]]
- **Sweep synthesis:** [[SYN-SAFERL-P4-P5-COMPETITIVE-AND-NONSTATIONARY-20261214]]
