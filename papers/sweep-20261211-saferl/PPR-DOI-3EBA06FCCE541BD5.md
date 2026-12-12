---
type: paper
provenance: external-literature
paper_id: PPR-DOI-3EBA06FCCE541BD5
title: "OSIL: Learning Offline Safe Imitation Policies with Safety Inferred from Non-preferred Trajectories"
authors: ["Returaj Burnwal", "Nirav Pravinbhai Bhatt", "Balaraman Ravindran"]
year: 2026
doi: "10.48550/arxiv.2602.11018"
doi_type: arxiv-repository-doi
arxiv: "2602.11018v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2602.11018"
latest_url: "https://arxiv.org/abs/2602.11018"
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
categories: ["cs.LG", "cs.AI", "stat.ML"]
primary_category: "cs.LG"
arxiv_comment: "21 pages, Accepted at AAMAS 2026"
sweep_id: sweep-20261211-saferl
sweep_track: "Track F (2026): Safe In-Context RL, Meta-RL & Constraint Inference"
reported_venue: "AAMAS 2026"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "7cfdd38b1450d1e48092aeb0f18a52c76e6acb3ced328dcb6532f153758746de"
datacite_json_sha256: "f207c275e01bf7ec6042774ceea63b9b2bb2523ed27d09bdacf9f6fe1b4fdd85"
arxiv_abs_html_sha256: "2aea415250b421381e662754d1502882454c29efdc4db3fbd2bb08c53b94f5a0"
metadata_verified_on: 2026-12-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261211-saferl
sweep_synthesis: "[[syntheses/sweep-20261211-saferl/SYN-SAFERL-LANDSCAPE-20261211|SafeRL Landscape Sweep (2026-12-11)]]"
tags: [paper, external-literature, sweep-20261211-saferl, safe-rl, metadata-only]
---

# OSIL: Learning Offline Safe Imitation Policies with Safety Inferred from Non-preferred Trajectories

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2602.11018v1` (published 2026-02-11, updated 2026-02-11; live abs label `v1`; primary category `cs.LG`).
- **Sweep track:** Track F (2026): Safe In-Context RL, Meta-RL & Constraint Inference (AAMAS 2026).
- **arXiv comment:** 21 pages, Accepted at AAMAS 2026
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

This work addresses the problem of offline safe imitation learning (IL), where the goal is to learn safe and reward-maximizing policies from demonstrations that do not have per-timestep safety cost or reward information. In many real-world domains, online learning in the environment can be risky, and specifying accurate safety costs can be difficult. However, it is often feasible to collect trajectories that reflect undesirable or unsafe behavior, implicitly conveying what the agent should avoid. We refer to these as non-preferred trajectories. We propose a novel offline safe IL algorithm, OSIL, that infers safety from non-preferred demonstrations. We formulate safe policy learning as a Constrained Markov Decision Process (CMDP). Instead of relying on explicit safety cost and reward annotations, OSIL reformulates the CMDP problem by deriving a lower bound on reward maximizing objective and learning a cost model that estimates the likelihood of non-preferred behavior. Our approach allows agents to learn safe and reward-maximizing behavior entirely from offline demonstrations. We empirically demonstrate that our approach can learn safer policies that satisfy cost constraints without degrading the reward performance, thus outperforming several baselines.

## Triage summary (abstract-level; NOT full-text audited)

- OSIL offline safe imitation learning inferring safety boundaries from non-preferred trajectories.
- **Collection index:** [[papers/sweep-20261211-saferl/README|SafeRL Landscape Sweep (2026-12-11)]]
- **Sweep synthesis:** [[syntheses/sweep-20261211-saferl/SYN-SAFERL-LANDSCAPE-20261211|SafeRL Landscape Sweep (2026-12-11)]]
