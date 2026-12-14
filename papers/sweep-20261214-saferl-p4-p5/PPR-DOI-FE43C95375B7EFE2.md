---
type: paper
provenance: external-literature
paper_id: PPR-DOI-FE43C95375B7EFE2
title: "Constrained Mean Field Games with Grushin type dynamics"
authors: ["Alessandra Cutrì", "Paola Mannucci", "Claudio Marchi", "Nicoletta Tchou"]
year: 2026
doi: "10.48550/arxiv.2602.12807"
doi_type: arxiv-repository-doi
arxiv: "2602.12807v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2602.12807"
latest_url: "https://arxiv.org/abs/2602.12807"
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
categories: ["math.OC"]
primary_category: "math.OC"
sweep_id: sweep-20261214-saferl-p4-p5
sweep_cluster: "P4B: Constrained Mean-Field Games, Stackelberg & Competitive/Adversarial SafeMARL"
short_label: "Constrained MFG (Grushin Dynamics)"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "3530b6c6ef7dff323476cf167472a391dec246eff79af99c61b100fe4f953cfb"
datacite_json_sha256: "55673e7a8145f0fd8936bbce04387966c9430171487b8b9f040427213a87638c"
arxiv_abs_html_sha256: "b818b71c1815bf4db6dd4204646cf722ec5d51ef7c06d7d7bca68cae2fe93f6d"
metadata_verified_on: 2026-12-14
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261214-saferl-p4-p5
tags: [paper, external-literature, sweep-20261214-saferl-p4-p5, safe-rl, safe-marl, saferl-p4-competitive-marl, metadata-only]
---

# Constrained Mean Field Games with Grushin type dynamics

> **Verification boundary:** identity, ordered listed authors, year, current version (`v2`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2602.12807v2` (published 2026-02-13, updated 2026-11-02; live abs label `v2`; primary category `math.OC`).
- **Sweep track:** P4B: Constrained Mean-Field Games, Stackelberg & Competitive/Adversarial SafeMARL (`Constrained MFG (Grushin Dynamics)`).
- **Target survey open problem:** closes Section 6 gaps in [[PPR-DOI-C560051DB0DE15C8|Kushwaha et al. (2505.17342v2)]] (P4 Competitive SafeMARL / Constrained Markov Games and P5 Continual & Non-Stationary SafeRL / Dynamic SafeMARL).
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

This paper is devoted to a class of finite horizon deterministic mean field games with Grushin type dynamics, state constraints and nonlocal coupling. First, we consider the optimal control problem that each agent aims to solve when the evolution of the population is given and we establish some properties as: the existence of an optimal trajectory for any starting point $(x,t)$, the closed graph property for the multivalued map which associates to each point $(x,t)$ the set of optimal trajectories starting from that point, endowed with a suitable notion of convergence, the continuity of the value function. The main issue to overcome is due to the local interplay at boundary points between the set of state constraints and the degenerate dynamics. To this end, we shall point out two different sets of assumptions which are both sufficient for these properties. Afterwards, we tackle the mean field games; taking advantage of the aforementioned properties, we prove the existence of a relaxed equilibrium (which describes the evolution of the game in terms of a probability on the set of admissible trajectories) and derive the existence of a mild solution (which is a couple formed by the value function for the generic player and a family of time dependent measures on the state).

## Triage summary (abstract-level; NOT full-text audited)

- Establishes optimal-trajectory and equilibrium existence for finite-horizon deterministic state-constrained mean-field games with Grushin dynamics.
- **Collection index:** [[papers/sweep-20261214-saferl-p4-p5/README|SafeRL P4 & P5 Targeted Sweep (2023–2026)]]
- **Sweep synthesis:** [[SYN-SAFERL-P4-P5-COMPETITIVE-AND-NONSTATIONARY-20261214]]
