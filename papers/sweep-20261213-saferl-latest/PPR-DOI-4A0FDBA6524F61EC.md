---
type: paper
provenance: external-literature
paper_id: PPR-DOI-4A0FDBA6524F61EC
title: "Actor-Critic Neural Control Barrier Functions for Metric Temporal Logic Tasks"
authors: ["Shubham Sanjeev Kolhe", "Jie Fu"]
year: 2026
doi: "10.48550/arxiv.2612.04327"
doi_type: arxiv-repository-doi
arxiv: "2612.04327v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.04327"
latest_url: "https://arxiv.org/abs/2612.04327"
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
arxiv_comment: "3 figures,13 pages, actor critic, reinforcement learning, temporal logic, control barrier function, control system"
sweep_id: sweep-20261213-saferl-latest
sweep_track: "Neural CBFs & Temporal Logic"
reported_venue: "Dec 2026 preprint"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "b4c0cf46e3568cc651ccf35e81e291a905c067d8dd00a504462aaa5dfaa96e1c"
datacite_json_sha256: "958a807f80a5935f68f3c8abb8d9c7fb588aea007cb7488a04f9b67e85d115ae"
arxiv_abs_html_sha256: "cfb6dfffb89b4501ce093d3eb59782f64c86a9a1e773436b56c327d7f64b7eec"
metadata_verified_on: 2026-12-13
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261213-saferl-latest
tags: [paper, external-literature, sweep-20261213-saferl-latest, safe-rl, metadata-only]
---

# Actor-Critic Neural Control Barrier Functions for Metric Temporal Logic Tasks

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2612.04327v1` (published 2026-12-02, updated 2026-12-02; live abs label `v1`; primary category `cs.RO`).
- **Sweep track:** Neural CBFs & Temporal Logic (Dec 2026 preprint).
- **arXiv comment:** 3 figures,13 pages, actor critic, reinforcement learning, temporal logic, control barrier function, control system
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Recent works have developed control barrier function (CBF) based methods for enforcing safety and temporal constraints in robotic systems. However, synthesizing feedback controllers for nonlinear systems under metric temporal logic specifications remains challenging, due to the stringent timing requirements in metric temporal logic. The problem is especially difficult when both the controller and the certificate for satisfying the formula must be learned from data. In this paper, we propose an Actor-Critic Neural Control Barrier Function (AC-CBF) framework for jointly learning feedback policies and neural CBF certificates that satisfy a subclass of metric temporal logic tasks. We focus on specifications involving the bounded Until operator, where state constraints must be maintained until performance conditions are achieved before a prescribed deadlines, for example, the system must stay in region A during time until region B is reached within a specific time frame. By leveraging the recursive property of the Until operator, we propose a new learning algorithm for a neural barrier critic using a Bellman-style target induced by the logical semantics of the specification. The actor is then optimized to satisfy a discrete-time control barrier condition through the learned critic. We then extend the learning framework to disjunction of metric temporal logic formulas with bounded until operators. Simulation results on holonomic and non-holonomic robotic navigation tasks show that the learned policies satisfy time-constrained goal-reaching objectives while avoiding obstacles. We further visualize the learned barrier functions to illustrate the time-dependent reachability structure captured by the critic.

## Triage summary (abstract-level; NOT full-text audited)

- Actor-critic synthesis of neural Control Barrier Functions for Metric Temporal Logic specifications.
- **Collection index:** [[papers/sweep-20261213-saferl-latest/README|Latest SafeRL Papers (Nov 23 – Dec 10, 2026)]]
- **Related SafeRL synthesis:** [[SYN-SAFERL-LANDSCAPE-20261211]]
