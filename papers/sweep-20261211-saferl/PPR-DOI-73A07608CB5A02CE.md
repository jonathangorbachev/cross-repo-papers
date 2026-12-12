---
type: paper
provenance: external-literature
paper_id: PPR-DOI-73A07608CB5A02CE
title: "How and Why to Train Your Control Barrier-Value Function"
authors: ["Manuel Hess", "Matthew Kim", "Dylan Hirsch", "Azra Begzadic", "Jorge Cortes", "Soeren Hohmann", "Sylvia Herbert"]
year: 2026
doi: "10.48550/arxiv.2612.06244"
doi_type: arxiv-repository-doi
arxiv: "2612.06244v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.06244"
latest_url: "https://arxiv.org/abs/2612.06244"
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
categories: ["eess.SY"]
primary_category: "eess.SY"
sweep_id: sweep-20261211-saferl
sweep_track: "Track C (2026): CBFs, HJ Reachability, Shielding, Diffusion & World Models"
reported_venue: "2026 preprint"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "7fc1791a4d45f214aae44d9b4fad85050a286890c1d81279099dd30986fc469c"
datacite_json_sha256: "9eae9bfad75f29fc67bad0d6e0281bcc9e59b9a58baa1d6122ef80b5ffa09584"
arxiv_abs_html_sha256: "5360f5bb8274a1baf42af295f57c47787dc0444b58b89b5ef744e0d1d5455c42"
metadata_verified_on: 2026-12-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261211-saferl
sweep_synthesis: "[[syntheses/sweep-20261211-saferl/SYN-SAFERL-LANDSCAPE-20261211|SafeRL Landscape Sweep (2026-12-11)]]"
tags: [paper, external-literature, sweep-20261211-saferl, safe-rl, metadata-only]
---

# How and Why to Train Your Control Barrier-Value Function

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2612.06244v1` (published 2026-12-03, updated 2026-12-03; live abs label `v1`; primary category `eess.SY`).
- **Sweep track:** Track C (2026): CBFs, HJ Reachability, Shielding, Diffusion & World Models (2026 preprint).
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Approximation errors in learned Control Barrier Functions (CBFs) can make the Quadratic Program (QP) of a safety filter infeasible. Relaxing the barrier condition with a slack improves feasibility, but it can allow the system to drift towards an obstacle. Typical methods combining Hamilton-Jacobi reachability and Reinforcement Learning (RL) produce CBFs that are particularly vulnerable to this tradeoff, as they lack recovery guarantees outside of the certified set. In this work, we propose to use RL to instead learn Control Barrier-Value Functions (CBVFs), which we show are able to ease this trade-off thanks to desirable recovery properties. However, because the Bellman Equation for CBVFs does not contract, we solve it with finite-horizon RL, producing a time-dependent value function. To obtain a time-invariant safety filter, we then freeze the learned value function at a time selected using empirical residuals. We also derive how much padding around the obstacle is needed for safety given some slack and an upper bound on the learning error. We first study a simple Dubins car example to illustrate how learning CBVFs alleviates this slack-drift trade-off. Further experiments on systems with up to 16 states demonstrate scalability and competitive performance compared with existing approaches.

## Triage summary (abstract-level; NOT full-text audited)

- Diagnosing CBF-QP infeasibility/slack drift and training Control Barrier-Value Functions.
- **Collection index:** [[papers/sweep-20261211-saferl/README|SafeRL Landscape Sweep (2026-12-11)]]
- **Sweep synthesis:** [[syntheses/sweep-20261211-saferl/SYN-SAFERL-LANDSCAPE-20261211|SafeRL Landscape Sweep (2026-12-11)]]
