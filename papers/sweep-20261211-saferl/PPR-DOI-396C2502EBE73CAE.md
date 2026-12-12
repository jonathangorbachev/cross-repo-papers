---
type: paper
provenance: external-literature
paper_id: PPR-DOI-396C2502EBE73CAE
title: "SRL-MPC: Shape-Aware Reinforcement Learned Model Predictive Control"
authors: ["Ruihua Han", "Rui Gao", "Zhe Liu", "Xinyi Wang", "Chang Chen", "Shuai Wang", "Qi Hao", "Jia Pan", "Hengshuang Zhao"]
year: 2026
doi: "10.48550/arxiv.2608.21175"
doi_type: arxiv-repository-doi
arxiv: "2608.21175v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2608.21175"
latest_url: "https://arxiv.org/abs/2608.21175"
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
categories: ["cs.RO", "cs.AI"]
primary_category: "cs.RO"
arxiv_comment: "Accepted by Neurips 2026"
sweep_id: sweep-20261211-saferl
sweep_track: "Track C (2026): CBFs, HJ Reachability, Shielding, Diffusion & World Models"
reported_venue: "NeurIPS 2026"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "7fc1791a4d45f214aae44d9b4fad85050a286890c1d81279099dd30986fc469c"
datacite_json_sha256: "0e0935fe50258d8ec393623f47850d1996f26ad031abfdaf932f55648ecf3102"
arxiv_abs_html_sha256: "86e400a6d6bf2424bc7a5a33823cf72dc1758274dc938f33bc5782dc529decb6"
metadata_verified_on: 2026-12-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261211-saferl
sweep_synthesis: "[[syntheses/sweep-20261211-saferl/SYN-SAFERL-LANDSCAPE-20261211|SafeRL Landscape Sweep (2026-12-11)]]"
tags: [paper, external-literature, sweep-20261211-saferl, safe-rl, metadata-only]
---

# SRL-MPC: Shape-Aware Reinforcement Learned Model Predictive Control

> **Verification boundary:** identity, ordered listed authors, year, current version (`v2`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2608.21175v2` (published 2026-08-21, updated 2026-11-27; live abs label `v2`; primary category `cs.RO`).
- **Sweep track:** Track C (2026): CBFs, HJ Reachability, Shielding, Diffusion & World Models (NeurIPS 2026).
- **arXiv comment:** Accepted by Neurips 2026
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Safe and efficient shape-aware navigation in heterogeneous crowds and robot fleets remains challenging. Traditional approaches often assume homogeneous robots, sparse workspaces, simplified geometry, offline computation, or handcrafted parameters to make the problem tractable, which limits their deployment in dense crowd scenarios. Toward this end, we propose Shape-Aware Reinforcement Learned Model Predictive Control (\textbf{SRL-MPC}), a method for efficient and adaptive navigation in crowds with heterogeneous shapes using explicit footprint models. To encourage shape-aware collision avoidance, we formulate high-order control barrier function (HOCBF) constraints from geometric separation features (GSFs) based on support function transformation. A reinforcement learning (RL) framework then learns a neural policy that reads GSFs and outputs real-time MPC parameter updates, enabling the MPC solver to adapt to neighboring crowd geometries. The key advantage of SRL-MPC is that it retains the explicit geometric and kinematic structure and generalizability of MPC while integrating the adaptability and intelligence of RL. Experiments in randomized crowd scenarios, out-of-distribution settings, and real-robot trials evaluate the performance of SRL-MPC. The results show dramatically improved success rates in dense scenarios through our combination of learned parameter adaptation and shape-aware HOCBF residual penalties. Project website: https://hku-sail.github.io/srl_mpc

## Triage summary (abstract-level; NOT full-text audited)

- SRL-MPC shape-aware reinforcement-learned MPC for safe crowd/multi-robot navigation.
- **Collection index:** [[papers/sweep-20261211-saferl/README|SafeRL Landscape Sweep (2026-12-11)]]
- **Sweep synthesis:** [[syntheses/sweep-20261211-saferl/SYN-SAFERL-LANDSCAPE-20261211|SafeRL Landscape Sweep (2026-12-11)]]
