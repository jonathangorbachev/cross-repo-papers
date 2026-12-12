---
type: paper
provenance: external-literature
paper_id: PPR-DOI-C7E658B02FB3D18F
title: "Off-Policy Safe Reinforcement Learning with Constrained Optimistic Exploration"
authors: ["Guopeng Li", "Matthijs T. J. Spaan", "Julian F. P. Kooij"]
year: 2026
doi: "10.48550/arxiv.2603.23889"
doi_type: arxiv-repository-doi
arxiv: "2603.23889v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2603.23889"
latest_url: "https://arxiv.org/abs/2603.23889"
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
arxiv_comment: "21 pages, 9 figures, accepted by ICLR 2026 poster"
sweep_id: sweep-20261211-saferl
sweep_track: "Track B (2026): Zero-Violation Exploration, Tail-Risk & Distribution Shift"
reported_venue: "ICLR 2026"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "9ea0c182e18c5dbc1a26bd419ecb533c864c008c0dfaed7c53029a4d0881926f"
datacite_json_sha256: "dd7513b03f65c9f6ea53202dbd9a9190457bf68583c5ca70dad4338e30143e90"
arxiv_abs_html_sha256: "ca08d096f8af49455161eb2265b28c2300ea849d1d68ef376d5ee3b1725c06ea"
metadata_verified_on: 2026-12-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261211-saferl
sweep_synthesis: "[[syntheses/sweep-20261211-saferl/SYN-SAFERL-LANDSCAPE-20261211|SafeRL Landscape Sweep (2026-12-11)]]"
tags: [paper, external-literature, sweep-20261211-saferl, safe-rl, metadata-only]
---

# Off-Policy Safe Reinforcement Learning with Constrained Optimistic Exploration

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2603.23889v1` (published 2026-03-25, updated 2026-03-25; live abs label `v1`; primary category `cs.LG`).
- **Sweep track:** Track B (2026): Zero-Violation Exploration, Tail-Risk & Distribution Shift (ICLR 2026).
- **arXiv comment:** 21 pages, 9 figures, accepted by ICLR 2026 poster
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

When safety is formulated as a limit of cumulative cost, safe reinforcement learning (RL) aims to learn policies that maximize return subject to the cost constraint in data collection and deployment. Off-policy safe RL methods, although offering high sample efficiency, suffer from constraint violations due to cost-agnostic exploration and estimation bias in cumulative cost. To address this issue, we propose Constrained Optimistic eXploration Q-learning (COX-Q), an off-policy safe RL algorithm that integrates cost-bounded online exploration and conservative offline distributional value learning. First, we introduce a novel cost-constrained optimistic exploration strategy that resolves gradient conflicts between reward and cost in the action space and adaptively adjusts the trust region to control the training cost. Second, we adopt truncated quantile critics to stabilize the cost value learning. Quantile critics also quantify epistemic uncertainty to guide exploration. Experiments on safe velocity, safe navigation, and autonomous driving tasks demonstrate that COX-Q achieves high sample efficiency, competitive test safety performance, and controlled data collection cost. The results highlight COX-Q as a promising RL method for safety-critical applications.

## Triage summary (abstract-level; NOT full-text audited)

- Off-policy SafeRL with constrained optimistic exploration reducing training violations.
- **Collection index:** [[papers/sweep-20261211-saferl/README|SafeRL Landscape Sweep (2026-12-11)]]
- **Sweep synthesis:** [[syntheses/sweep-20261211-saferl/SYN-SAFERL-LANDSCAPE-20261211|SafeRL Landscape Sweep (2026-12-11)]]
