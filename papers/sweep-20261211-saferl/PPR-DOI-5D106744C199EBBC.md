---
type: paper
provenance: external-literature
paper_id: PPR-DOI-5D106744C199EBBC
title: "Recoverability-Constrained Reach-Avoid Reinforcement Learning (R3L)"
authors: ["George Nehma", "Madhur Tiwari"]
year: 2026
doi: "10.48550/arxiv.2612.00249"
doi_type: arxiv-repository-doi
arxiv: "2612.00249v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.00249"
latest_url: "https://arxiv.org/abs/2612.00249"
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
categories: ["cs.LG", "math.OC"]
primary_category: "cs.LG"
arxiv_comment: "13 pages, 13 figures"
sweep_id: sweep-20261211-saferl
sweep_track: "Track C (2026): CBFs, HJ Reachability, Shielding, Diffusion & World Models"
reported_venue: "2026 preprint"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "7fc1791a4d45f214aae44d9b4fad85050a286890c1d81279099dd30986fc469c"
datacite_json_sha256: "9818ab32aef38cf61121819a52fe4c42602ba0b305d82ecee41ce046b5e539c1"
arxiv_abs_html_sha256: "18946077492a605a552aa40b81d375ae50fdf124065423cf0ad2ef672d4aefc1"
metadata_verified_on: 2026-12-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261211-saferl
sweep_synthesis: "[[syntheses/sweep-20261211-saferl/SYN-SAFERL-LANDSCAPE-20261211|SafeRL Landscape Sweep (2026-12-11)]]"
tags: [paper, external-literature, sweep-20261211-saferl, safe-rl, metadata-only]
---

# Recoverability-Constrained Reach-Avoid Reinforcement Learning (R3L)

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2612.00249v1` (published 2026-11-30, updated 2026-11-30; live abs label `v1`; primary category `cs.LG`).
- **Sweep track:** Track C (2026): CBFs, HJ Reachability, Shielding, Diffusion & World Models (2026 preprint).
- **arXiv comment:** 13 pages, 13 figures
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Reinforcement learning (RL) control systems have experienced tremendous success in application and problem complexity in the last few years, as such safe RL is an integral part of moving these control systems further toward real-time, trusted deployment. A state-of-the-art method for achieving trusted and theoretically guaranteed safety is Hamilton-Jacobi reachability analysis. Its application within reach-avoid (RA) games have enabled RL agents to learn recoverable sets from which the agent is able to both avoid unsafe regions, and reach the desired target region, a higher, global level of safety. RA safety however, is not immune to the unfavorable tradeoff between performance and safety as the policy behavior cannot be strictly enforced during training, like reward-based RL does. We propose to alleviate this issue by coupling constrained RL (CRL) and Hamilton-Jacobi RA safety to develop Recoverability-Constrained Reach-Avoid RL (R3L). R3L retains the high performance control of traditional RL whilst remaining within the learned recoverable set, all without the need for safety filtering. We demonstrate the ability of R3L to learn and execute a near-optimal control policy whilst reliably maintaining the superior, state space-wise notion of reach-avoid safety. R3L also takes advantage of a two-stage learning process to enhance the accuracy and efficiency of constraint satisfaction within the constrained problem. In the evaluation simulations, R3L is able to robustly achieve a success rate of 98.86% under an adversary capable of disturbances up to 20% of the maximum control authority. Furthermore, the two-stage learning procedure means that the safety value function learned in stage one is decoupled from the controller and hence, we can utilize the safety value function as a constraint within any controller design not just specifically RL.

## Triage summary (abstract-level; NOT full-text audited)

- R3L recoverability-constrained reach-avoid reinforcement learning.
- **Collection index:** [[papers/sweep-20261211-saferl/README|SafeRL Landscape Sweep (2026-12-11)]]
- **Sweep synthesis:** [[syntheses/sweep-20261211-saferl/SYN-SAFERL-LANDSCAPE-20261211|SafeRL Landscape Sweep (2026-12-11)]]
