---
type: paper
provenance: external-literature
paper_id: PPR-DOI-059AD0C4B8E156AD
title: "TRIDENT: Breaking the Hybrid-Safety-Physics Coupling for Provably Safe Multi-Agent Reinforcement Learning"
authors: ["Zijie Meng", "Ziwei Li", "Yufei Liu", "Zhiyu Li", "Jiyuan Liu", "Wenhua Nie", "Bingcai Wei", "Miao Zhang"]
year: 2026
doi: "10.48550/arxiv.2606.18308"
doi_type: arxiv-repository-doi
arxiv: "2606.18308v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2606.18308"
latest_url: "https://arxiv.org/abs/2606.18308"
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
categories: ["cs.LG", "cs.AI"]
primary_category: "cs.LG"
arxiv_comment: "16 pages, 4 figures"
sweep_id: sweep-20261214-saferl-p4-p5
sweep_cluster: "P4A: Constrained Markov Games, Constrained Nash / GNE & Correlated Equilibria"
short_label: "TRIDENT"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "3530b6c6ef7dff323476cf167472a391dec246eff79af99c61b100fe4f953cfb"
datacite_json_sha256: "11b5ae66156ebc94d2da3ef90bc718bba7befa52d77ce059200d3031c6a2b727"
arxiv_abs_html_sha256: "53e32af3ec66b7a247923439947a73c0879d5dd47247a26a539d4f84ca8dd94e"
metadata_verified_on: 2026-12-14
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261214-saferl-p4-p5
tags: [paper, external-literature, sweep-20261214-saferl-p4-p5, safe-rl, safe-marl, saferl-p4-competitive-marl, metadata-only]
---

# TRIDENT: Breaking the Hybrid-Safety-Physics Coupling for Provably Safe Multi-Agent Reinforcement Learning

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2606.18308v1` (published 2026-06-16, updated 2026-06-16; live abs label `v1`; primary category `cs.LG`).
- **Sweep track:** P4A: Constrained Markov Games, Constrained Nash / GNE & Correlated Equilibria (`TRIDENT`).
- **Target survey open problem:** closes Section 6 gaps in [[PPR-DOI-C560051DB0DE15C8|Kushwaha et al. (2505.17342v2)]] (P4 Competitive SafeMARL / Constrained Markov Games and P5 Continual & Non-Stationary SafeRL / Dynamic SafeMARL).
- **arXiv comment:** 16 pages, 4 figures
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Safe coordination in networked cyber-physical systems forces learning algorithms to simultaneously handle hybrid discrete-continuous actions, hard training-time safety constraints, and physics-governed dynamics. We show that these three features form a directed cycle of biases that defeats any naive composition of off-the-shelf modules, and formalize this as a three-way coupling lemma. We then introduce TRIDENT, the first MARL framework whose three components are co-designed to cancel each leak: a Richardson-Romberg gradient correction reducing Gumbel-Softmax bias from O(tau) to O(tau^2), a Lyapunov-constrained sequential trust-region update enforcing per-iterate feasibility, and a physics-informed residual critic that decomposes value rather than reward. We prove an O~(1/sqrt(K)) convergence rate to a constrained Nash equilibrium and an O(sqrt(K)) cumulative-violation bound. On multi-UAV mobile-edge computing, autonomous intersection management, and a hybrid SMAC variant, TRIDENT cuts training-time violations by 95.5% over MADDPG and 76.3% over MACPO, while improving reward by 13.5% over the strongest unconstrained baseline.

## Triage summary (abstract-level; NOT full-text audited)

- Breaks hybrid-safety-physics coupling in SafeMARL via Richardson-Romberg correction and Lyapunov trust regions with O~(1/sqrt(K)) convergence to constrained Nash equilibrium.
- **Collection index:** [[papers/sweep-20261214-saferl-p4-p5/README|SafeRL P4 & P5 Targeted Sweep (2023–2026)]]
- **Sweep synthesis:** [[SYN-SAFERL-P4-P5-COMPETITIVE-AND-NONSTATIONARY-20261214]]
