---
type: paper
provenance: external-literature
paper_id: PPR-DOI-EA039E49408DD27E
title: "First Order Constrained Optimization in Policy Space"
authors: ["Yiming Zhang", "Quan Vuong", "Keith W. Ross"]
year: 2020
doi: "10.48550/arxiv.2002.06506"
doi_type: arxiv-repository-doi
arxiv: "2002.06506v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2002.06506"
latest_url: "https://arxiv.org/abs/2002.06506"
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
sweep_id: sweep-20261211-saferl
sweep_track: "Foundations (2017–2025): Core CMDP & Policy Optimization"
reported_venue: "NeurIPS 2020"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "e9c6bc3ab53e43770564b95058ebd73f90603050a67f2dce6e56e26cf07a7a6c"
datacite_json_sha256: "159ec9bdc6866869b50bb62f33fa4e834497aae25c4b6acefa4c55e5269e9b8d"
arxiv_abs_html_sha256: "8c369699e6889ee34f8b7d6b26d1689be668192a9fa5b6197e7503833c4b85f3"
metadata_verified_on: 2026-12-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261211-saferl
sweep_synthesis: "[[syntheses/sweep-20261211-saferl/SYN-SAFERL-LANDSCAPE-20261211|SafeRL Landscape Sweep (2026-12-11)]]"
tags: [paper, external-literature, sweep-20261211-saferl, safe-rl, metadata-only]
---

# First Order Constrained Optimization in Policy Space

> **Verification boundary:** identity, ordered listed authors, year, current version (`v2`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2002.06506v2` (published 2020-02-16, updated 2020-10-25; live abs label `v2`; primary category `cs.LG`).
- **Sweep track:** Foundations (2017–2025): Core CMDP & Policy Optimization (NeurIPS 2020).
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

In reinforcement learning, an agent attempts to learn high-performing behaviors through interacting with the environment, such behaviors are often quantified in the form of a reward function. However some aspects of behavior-such as ones which are deemed unsafe and to be avoided-are best captured through constraints. We propose a novel approach called First Order Constrained Optimization in Policy Space (FOCOPS) which maximizes an agent's overall reward while ensuring the agent satisfies a set of cost constraints. Using data generated from the current policy, FOCOPS first finds the optimal update policy by solving a constrained optimization problem in the nonparameterized policy space. FOCOPS then projects the update policy back into the parametric policy space. Our approach has an approximate upper bound for worst-case constraint violation throughout training and is first-order in nature therefore simple to implement. We provide empirical evidence that our simple approach achieves better performance on a set of constrained robotics locomotive tasks.

## Triage summary (abstract-level; NOT full-text audited)

- First Order Constrained Optimization in Policy Space (FOCOPS) avoiding second-order Fisher inversions.
- **Collection index:** [[papers/sweep-20261211-saferl/README|SafeRL Landscape Sweep (2026-12-11)]]
- **Sweep synthesis:** [[syntheses/sweep-20261211-saferl/SYN-SAFERL-LANDSCAPE-20261211|SafeRL Landscape Sweep (2026-12-11)]]
