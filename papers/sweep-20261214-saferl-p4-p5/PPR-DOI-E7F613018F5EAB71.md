---
type: paper
provenance: external-literature
paper_id: PPR-DOI-E7F613018F5EAB71
title: "Distributed primal-dual algorithm for constrained multi-agent reinforcement learning under coupled policies"
authors: ["Pengcheng Dai", "He Wang", "Dongming Wang", "Wenwu Yu"]
year: 2025
doi: "10.48550/arxiv.2511.15053"
doi_type: arxiv-repository-doi
arxiv: "2511.15053v4"
arxiv_version: v4
url: "https://doi.org/10.48550/arxiv.2511.15053"
latest_url: "https://arxiv.org/abs/2511.15053"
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
categories: ["cs.MA"]
primary_category: "cs.MA"
sweep_id: sweep-20261214-saferl-p4-p5
sweep_cluster: "P5B: Non-Stationary, Time-Varying-Topology & Variable-Agent-Count SafeMARL"
short_label: "DSPD (Coupled-Policy CMARL)"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "b200a6d0149ca84039245767dabe4edca99b66aacc9fb4cba610edc7287a1beb"
datacite_json_sha256: "758b3b537635d3230ef9fedec0a0b5f0776f355615bc241526bc71ea8965a247"
arxiv_abs_html_sha256: "aa452fbd5dc8286b704d859b12f99f576215745399ffd333168f40733d71692d"
metadata_verified_on: 2026-12-14
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261214-saferl-p4-p5
tags: [paper, external-literature, sweep-20261214-saferl-p4-p5, safe-rl, safe-marl, saferl-p5-nonstationary, metadata-only]
---

# Distributed primal-dual algorithm for constrained multi-agent reinforcement learning under coupled policies

> **Verification boundary:** identity, ordered listed authors, year, current version (`v4`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2511.15053v4` (published 2025-11-19, updated 2026-08-29; live abs label `v4`; primary category `cs.MA`).
- **Sweep track:** P5B: Non-Stationary, Time-Varying-Topology & Variable-Agent-Count SafeMARL (`DSPD (Coupled-Policy CMARL)`).
- **Target survey open problem:** closes Section 6 gaps in [[PPR-DOI-C560051DB0DE15C8|Kushwaha et al. (2505.17342v2)]] (P4 Competitive SafeMARL / Constrained Markov Games and P5 Continual & Non-Stationary SafeRL / Dynamic SafeMARL).
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

This paper investigates constrained multi-agent reinforcement learning (CMARL) in coupled environments, where agents collaboratively maximize the sum of local objectives while satisfying individual safety constraints. Existing studies face two limitations: (1) most rely on independent policies that fail to capture complex interactions in coupled environments; and (2) agents require the global Lagrange multipliers, which are sensitive learned variables whose global sharing risks exposing private agent-specific information. To overcome these issues, we propose a framework where agents adopt coupled policies that depend on both the states and policy parameters of their $κ_p$-hop neighbors, where $κ_p>0$ denotes the coupling distance, and develop a distributed and scalable primal-dual (DSPD) algorithm wherein each agent accesses only information within a prescribed local neighborhood. In the proposed algorithm, agents exchange sensitive parameters only with immediate neighbors over a separate time-varying network, while maintaining local estimates to execute the coupled policy. We establish that the proposed algorithm achieves $ε$-policy stationary convergence with approximation error $\mathcal{O}(γ^{\frac{κ+1}{κ_{p}}})$, where $κ>0$ is the truncated distance and $γ\in(0,1)$ is discount factor. Simulations on a wireless access-control network demonstrate that the proposed algorithm outperforms existing state-of-the-art algorithms, validating its effectiveness.

## Triage summary (abstract-level; NOT full-text audited)

- Distributed scalable primal-dual CMARL over kappa-hop local neighborhoods without sharing global Lagrange multipliers across coupled agents.
- **Collection index:** [[papers/sweep-20261214-saferl-p4-p5/README|SafeRL P4 & P5 Targeted Sweep (2023–2026)]]
- **Sweep synthesis:** [[SYN-SAFERL-P4-P5-COMPETITIVE-AND-NONSTATIONARY-20261214]]
