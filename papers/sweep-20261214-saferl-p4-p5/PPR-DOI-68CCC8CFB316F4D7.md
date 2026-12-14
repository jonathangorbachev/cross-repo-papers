---
type: paper
provenance: external-literature
paper_id: PPR-DOI-68CCC8CFB316F4D7
title: "Safe Distributed Generalized Nash Equilibrium Seeking via Control Barrier Functions"
authors: ["Yihan Meng", "Weijian Li", "Lacra Pavel"]
year: 2026
doi: "10.48550/arxiv.2608.24077"
doi_type: arxiv-repository-doi
arxiv: "2608.24077v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2608.24077"
latest_url: "https://arxiv.org/abs/2608.24077"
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
sweep_cluster: "P4A: Constrained Markov Games, Constrained Nash / GNE & Correlated Equilibria"
short_label: "Safe Distributed GNE (CBF)"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "3530b6c6ef7dff323476cf167472a391dec246eff79af99c61b100fe4f953cfb"
datacite_json_sha256: "c897c2748e468d2e6d789eee115b6feebe247404f69601ec21042cf403640d74"
arxiv_abs_html_sha256: "c6149a2b42a43590e51c1cdccd28c569b601ba6b1826f6190c85395fbbcdfa11"
metadata_verified_on: 2026-12-14
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261214-saferl-p4-p5
tags: [paper, external-literature, sweep-20261214-saferl-p4-p5, safe-rl, safe-marl, saferl-p4-competitive-marl, metadata-only]
---

# Safe Distributed Generalized Nash Equilibrium Seeking via Control Barrier Functions

> **Verification boundary:** identity, ordered listed authors, year, current version (`v2`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2608.24077v2` (published 2026-08-25, updated 2026-09-23; live abs label `v2`; primary category `math.OC`).
- **Sweep track:** P4A: Constrained Markov Games, Constrained Nash / GNE & Correlated Equilibria (`Safe Distributed GNE (CBF)`).
- **Target survey open problem:** closes Section 6 gaps in [[PPR-DOI-C560051DB0DE15C8|Kushwaha et al. (2505.17342v2)]] (P4 Competitive SafeMARL / Constrained Markov Games and P5 Continual & Non-Stationary SafeRL / Dynamic SafeMARL).
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

In this paper, we consider generalized Nash equilibrium (GNE) seeking in non-cooperative games with coupled constraint sets. Specifically, we aim to enforce safety for distributed GNE seeking, whereby the safety specifications are encoded in the coupled constraint set. To achieve this, we introduce the control barrier function (CBF) in the design of the GNE seeking dynamics. We design the dynamics for both full- and partial-information setting, where each player has knowledge of the decision information of all other players or only neighboring players, respectively. We justify the proposed dynamics by showing that the coupled constraint set is forward invariant, the equilibrium of the dynamics coincides with the exact GNE of the game, and the dynamics is asymptotically stable. Furthermore, we extend the approach to games where the agents are multi-integrators. Numerical simulations are provided to verify our results.

## Triage summary (abstract-level; NOT full-text audited)

- Integrates Control Barrier Functions into distributed generalized Nash equilibrium seeking to enforce coupled safety constraints continuously.
- **Collection index:** [[papers/sweep-20261214-saferl-p4-p5/README|SafeRL P4 & P5 Targeted Sweep (2023–2026)]]
- **Sweep synthesis:** [[SYN-SAFERL-P4-P5-COMPETITIVE-AND-NONSTATIONARY-20261214]]
