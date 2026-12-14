---
type: paper
provenance: external-literature
paper_id: PPR-DOI-A08B9BDCFE261C0B
title: "Context-aware Constrained Reinforcement Learning Based Energy-Efficient Power Scheduling for Non-stationary XR Data Traffic"
authors: ["Kexuan Wang", "An Liu"]
year: 2025
doi: "10.48550/arxiv.2503.09391"
doi_type: arxiv-repository-doi
arxiv: "2503.09391v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2503.09391"
latest_url: "https://arxiv.org/abs/2503.09391"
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
categories: ["eess.SY", "cs.ET", "cs.LG"]
primary_category: "eess.SY"
sweep_id: sweep-20261214-saferl-p4-p5
sweep_cluster: "P5A: Continual & Non-Stationary SafeRL (COSRL) & Dynamics Shifts"
short_label: "CACRL (Dynamic-Parameter CMDP)"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "b200a6d0149ca84039245767dabe4edca99b66aacc9fb4cba610edc7287a1beb"
datacite_json_sha256: "df8123eed8a86eee21f0ffa39a0465b74039a309a07fdd7928c513cf4b1c7831"
arxiv_abs_html_sha256: "50011e0a74e79ab1d208541bb89e93f6c5906e74ce882c1e3055614d83bf74f6"
metadata_verified_on: 2026-12-14
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261214-saferl-p4-p5
tags: [paper, external-literature, sweep-20261214-saferl-p4-p5, safe-rl, safe-marl, saferl-p5-nonstationary, metadata-only]
---

# Context-aware Constrained Reinforcement Learning Based Energy-Efficient Power Scheduling for Non-stationary XR Data Traffic

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2503.09391v1` (published 2025-03-12, updated 2025-03-12; live abs label `v1`; primary category `eess.SY`).
- **Sweep track:** P5A: Continual & Non-Stationary SafeRL (COSRL) & Dynamics Shifts (`CACRL (Dynamic-Parameter CMDP)`).
- **Target survey open problem:** closes Section 6 gaps in [[PPR-DOI-C560051DB0DE15C8|Kushwaha et al. (2505.17342v2)]] (P4 Competitive SafeMARL / Constrained Markov Games and P5 Continual & Non-Stationary SafeRL / Dynamic SafeMARL).
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

In XR downlink transmission, energy-efficient power scheduling (EEPS) is essential for conserving power resource while delivering large data packets within hard-latency constraints. Traditional constrained reinforcement learning (CRL) algorithms show promise in EEPS but still struggle with non-convex stochastic constraints, non-stationary data traffic, and sparse delayed packet dropout feedback (rewards) in XR. To overcome these challenges, this paper models the EEPS in XR as a dynamic parameter-constrained Markov decision process (DP-CMDP) with a varying transition function linked to the non-stationary data traffic and solves it by a proposed context-aware constrained reinforcement learning (CACRL) algorithm, which consists of a context inference (CI) module and a CRL module. The CI module trains an encoder and multiple potential networks to characterize the current transition function and reshape the packet dropout rewards according to the context, transforming the original DP-CMDP into a general CMDP with immediate dense rewards. The CRL module employs a policy network to make EEPS decisions under this CMDP and optimizes the policy using a constrained stochastic successive convex approximation (CSSCA) method, which is better suited for non-convex stochastic constraints. Finally, theoretical analyses provide deep insights into the CADAC algorithm, while extensive simulations demonstrate that it outperforms advanced baselines in both power conservation and satisfying packet dropout constraints.

## Triage summary (abstract-level; NOT full-text audited)

- Formulates non-stationary traffic scheduling as a dynamic-parameter CMDP (DP-CMDP) solved via online context inference and constrained SSCA.
- **Collection index:** [[papers/sweep-20261214-saferl-p4-p5/README|SafeRL P4 & P5 Targeted Sweep (2023–2026)]]
- **Sweep synthesis:** [[SYN-SAFERL-P4-P5-COMPETITIVE-AND-NONSTATIONARY-20261214]]
