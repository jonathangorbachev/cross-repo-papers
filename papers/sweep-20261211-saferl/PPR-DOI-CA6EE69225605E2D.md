---
type: paper
provenance: external-literature
paper_id: PPR-DOI-CA6EE69225605E2D
title: "Safe Score Matching: Diffusion Policies with Hamilton-Jacobi Reachability for Online Safe Reinforcement Learning"
authors: ["Boyang Li", "Matthew Kim", "Sylvia Lee Herbert"]
year: 2026
doi: "10.48550/arxiv.2609.33337"
doi_type: arxiv-repository-doi
arxiv: "2609.33337v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2609.33337"
latest_url: "https://arxiv.org/abs/2609.33337"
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
categories: ["cs.LG", "cs.RO"]
primary_category: "cs.LG"
arxiv_comment: "Accepted to NeurIPS 2026 (camera-ready version). 29 pages, 4 figures. Code: https://github.com/byli888/safe-score-matching"
sweep_id: sweep-20261211-saferl
sweep_track: "Track C (2026): CBFs, HJ Reachability, Shielding, Diffusion & World Models"
reported_venue: "NeurIPS 2026"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "7fc1791a4d45f214aae44d9b4fad85050a286890c1d81279099dd30986fc469c"
datacite_json_sha256: "c2b4810d422ea57459523cdbc73798e7908fc77ac73f03c965e9103cf1a4db08"
arxiv_abs_html_sha256: "3c817882c2c4b5264e6bc6c0161e3bd6a7320605e992c5bdc24f34debe224327"
metadata_verified_on: 2026-12-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261211-saferl
sweep_synthesis: "[[syntheses/sweep-20261211-saferl/SYN-SAFERL-LANDSCAPE-20261211|SafeRL Landscape Sweep (2026-12-11)]]"
tags: [paper, external-literature, sweep-20261211-saferl, safe-rl, metadata-only]
---

# Safe Score Matching: Diffusion Policies with Hamilton-Jacobi Reachability for Online Safe Reinforcement Learning

> **Verification boundary:** identity, ordered listed authors, year, current version (`v2`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2609.33337v2` (published 2026-09-27, updated 2026-12-03; live abs label `v2`; primary category `cs.LG`).
- **Sweep track:** Track C (2026): CBFs, HJ Reachability, Shielding, Diffusion & World Models (NeurIPS 2026).
- **arXiv comment:** Accepted to NeurIPS 2026 (camera-ready version). 29 pages, 4 figures. Code: https://github.com/byli888/safe-score-matching
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Online safe reinforcement learning (RL) seeks policies that maximize reward while satisfying safety constraints. A popular line of research in safe RL relaxes safety to a soft expected-cost constraint and solves the resulting Constrained Markov Decision Process via primal-dual Lagrangian updates that only enforce safety on average. To address this limitation, hard, state-wise constraints are introduced and often imposed through Hamilton-Jacobi (HJ) reachability. Yet such constraints require solving different objectives in the feasible and infeasible regions: reward maximization in the former, recovery toward the feasible regions in the latter. The resulting target action distributions are inherently multimodal, and this structure poses a fundamental challenge for the Gaussian or deterministic actors used in existing HJ-based safe RL, which often collapse onto suboptimal modes. Diffusion policies provide the expressiveness needed to represent such distributions, and recent work on Q-score matching offers a route to training them for online RL by score regression -- but has been applied only to reward maximization. We propose Safe Score Matching (SSM), an off-policy actor-critic method that adapts Q-score matching to hard-constrained safe RL by gating a two-branch score target with HJ reachability: inside the feasible set, the denoising process degenerates to Q-score matching on actions classified as viable by the HJ critic; outside, a recovery branch biases denoising toward regions with lower worst-case violation. On quadrotor and fixed-wing trajectory-tracking and stabilize-and-avoid benchmarks, SSM attains the best or near-best task performance with low false-safe rates, whereas the primal-dual baseline admits more unsafe behavior and reachability-based baselines tend to be more conservative; on Safety-Gymnasium velocity tasks, SSM attains the lowest cost with competitive reward.

## Triage summary (abstract-level; NOT full-text audited)

- Safe Score Matching combining diffusion policies with Hamilton-Jacobi reachability for online SafeRL.
- **Collection index:** [[papers/sweep-20261211-saferl/README|SafeRL Landscape Sweep (2026-12-11)]]
- **Sweep synthesis:** [[syntheses/sweep-20261211-saferl/SYN-SAFERL-LANDSCAPE-20261211|SafeRL Landscape Sweep (2026-12-11)]]
