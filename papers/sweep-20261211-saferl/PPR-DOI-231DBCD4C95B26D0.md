---
type: paper
provenance: external-literature
paper_id: PPR-DOI-231DBCD4C95B26D0
title: "BarrierFormer: Transformer-Guided Predictive Barrier Enforcement for Safe Robot Control"
authors: ["Anandsingh Chauhan", "Kunal Garg"]
year: 2026
doi: "10.48550/arxiv.2609.23896"
doi_type: arxiv-repository-doi
arxiv: "2609.23896v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2609.23896"
latest_url: "https://arxiv.org/abs/2609.23896"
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
arxiv_comment: "23 pages, 2 figures, Accepted at 10th Conference on Robot Learning (CoRL 2026), Austin TX, USA"
sweep_id: sweep-20261211-saferl
sweep_track: "Track C (2026): CBFs, HJ Reachability, Shielding, Diffusion & World Models"
reported_venue: "CoRL 2026"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "7fc1791a4d45f214aae44d9b4fad85050a286890c1d81279099dd30986fc469c"
datacite_json_sha256: "4cf99653e0bf73015045ad45d4cdfca2db9eb03a30a76c4448b048ceee061ac8"
arxiv_abs_html_sha256: "4477bc0b02bbd013e6966792e1a8f8cb1201ae6050f31f97af7ce8c31dde7263"
metadata_verified_on: 2026-12-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261211-saferl
sweep_synthesis: "[[syntheses/sweep-20261211-saferl/SYN-SAFERL-LANDSCAPE-20261211|SafeRL Landscape Sweep (2026-12-11)]]"
tags: [paper, external-literature, sweep-20261211-saferl, safe-rl, metadata-only]
---

# BarrierFormer: Transformer-Guided Predictive Barrier Enforcement for Safe Robot Control

> **Verification boundary:** identity, ordered listed authors, year, current version (`v2`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2609.23896v2` (published 2026-09-20, updated 2026-10-30; live abs label `v2`; primary category `cs.RO`).
- **Sweep track:** Track C (2026): CBFs, HJ Reachability, Shielding, Diffusion & World Models (CoRL 2026).
- **arXiv comment:** 23 pages, 2 figures, Accepted at 10th Conference on Robot Learning (CoRL 2026), Austin TX, USA
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Control barrier functions (CBFs) have become one of the most popular tools for encoding and enforcing state constraints in safety-critical robotics. Standard CBF approaches are inherently myopic in nature as they enforce safety only at the current time step. Consequently, the system can be driven toward the boundary of the safe set where no feasible safe control exists at a future timestep. Model predictive control (MPC) based approaches address this by enforcing state constraints over a receding horizon. However, such approaches generally require the model to be known for solving a constrained optimization problem at every step, which is computationally expensive for real-time deployment. We propose BarrierFormer, a barrier-supervised transformer framework that addresses these limitations by encoding rollout-level CBF constraints in learning a model-free safe policy. A causal transformer encodes observation-action history, autoregressively generates a predictive rollout through the dynamics head to replace the model, and provides a residual correction to a nominal controller through the action head to replace the online computation. A barrier critic operating on local observations evaluates CBF constraint violations along this rollout, and a safety teacher computes barrier-consistent actions satisfying these constraints as direct supervision targets for the learned control policy. During inference, the policy maps observation-action history to control actions without any online optimization or model knowledge, enabling real-time model-free predictive safety enforcement. Evaluations across linear and nonlinear, 2D and 3D dynamical systems for safe goal-directed navigation demonstrate that BarrierFormer outperforms existing reinforcement learning (RL)-based, diffusion-based, MPC-based, and transformer-based approaches in safety rate and inference latency.

## Triage summary (abstract-level; NOT full-text audited)

- BarrierFormer transformer-guided multi-step predictive barrier enforcement replacing myopic CBFs.
- **Collection index:** [[papers/sweep-20261211-saferl/README|SafeRL Landscape Sweep (2026-12-11)]]
- **Sweep synthesis:** [[syntheses/sweep-20261211-saferl/SYN-SAFERL-LANDSCAPE-20261211|SafeRL Landscape Sweep (2026-12-11)]]
