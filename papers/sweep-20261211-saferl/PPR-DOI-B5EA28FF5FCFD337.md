---
type: paper
provenance: external-literature
paper_id: PPR-DOI-B5EA28FF5FCFD337
title: "A Unified Bellman Operator for Safety-Critical Reinforcement Learning"
authors: ["Nishanth Arun Rao", "Royina Karegoudra Jayanth", "Benjamin Eysenbach", "Jaime Fernández Fisac"]
year: 2026
doi: "10.48550/arxiv.2610.12420"
doi_type: arxiv-repository-doi
arxiv: "2610.12420v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.12420"
latest_url: "https://arxiv.org/abs/2610.12420"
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
categories: ["cs.LG"]
primary_category: "cs.LG"
sweep_id: sweep-20261211-saferl
sweep_track: "Track A (2026): CMDP Theory, Last-Iterate Convergence & Parallelism"
reported_venue: "2026 preprint"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "9ea0c182e18c5dbc1a26bd419ecb533c864c008c0dfaed7c53029a4d0881926f"
datacite_json_sha256: "1650035627bb9eea99d5e2252c52873f1e760bd04ba7576ce1b8a4dae988fb48"
arxiv_abs_html_sha256: "35b11f007866042f26223d14697cd7e8648bcc165a1782491b81a1f33e01a1e0"
metadata_verified_on: 2026-12-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261211-saferl
sweep_synthesis: "[[syntheses/sweep-20261211-saferl/SYN-SAFERL-LANDSCAPE-20261211|SafeRL Landscape Sweep (2026-12-11)]]"
tags: [paper, external-literature, sweep-20261211-saferl, safe-rl, metadata-only]
---

# A Unified Bellman Operator for Safety-Critical Reinforcement Learning

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2610.12420v1` (published 2026-10-08, updated 2026-10-08; live abs label `v1`; primary category `cs.LG`).
- **Sweep track:** Track A (2026): CMDP Theory, Last-Iterate Convergence & Parallelism (2026 preprint).
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Reinforcement learning in safety-critical domains requires maximizing task performance while strictly adhering to safety constraints. Existing safe reinforcement learning paradigms typically force a trade-off: they either require a priori knowledge to provide strict safety guarantees (e.g., safety filters), or they enable joint learning but only satisfy safety constraints on average. In this work, we propose a novel Bellman operator that unifies performance and safety objectives into a joint value function. We show that temporal difference learning with the joint Bellman operator converges under a two-timescale stochastic approximation framework. On the fast timescale, the safety value of the learning joint policy is estimated, while the joint value is estimated on the slow timescale. Convergence is ensured by formulating the limiting dynamics as an occupation-averaged differential inclusion, and showing that it asymptotically converges to a set of limiting optimal safety-constrained task value functions. Theoretically, once converged, the resulting optimal policy maximizes task return while maintaining safety at all times. Empirical evaluations on continuous control tasks with neural approximations demonstrate stable convergence with near-zero safety violations at test time.

## Triage summary (abstract-level; NOT full-text audited)

- Unified Bellman operator bridging hard safety filters and soft CMDP learning.
- **Collection index:** [[papers/sweep-20261211-saferl/README|SafeRL Landscape Sweep (2026-12-11)]]
- **Sweep synthesis:** [[syntheses/sweep-20261211-saferl/SYN-SAFERL-LANDSCAPE-20261211|SafeRL Landscape Sweep (2026-12-11)]]
