---
type: paper
provenance: external-literature
paper_id: PPR-DOI-5A12B98780E0EFAD
title: "SHAPO: Sharpness-Aware Policy Optimization for Safe Exploration"
authors: ["Kaustubh Mani", "Yann Pequignot", "Vincent Mai", "Liam Paull"]
year: 2026
doi: "10.48550/arxiv.2606.10228"
doi_type: arxiv-repository-doi
arxiv: "2606.10228v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2606.10228"
latest_url: "https://arxiv.org/abs/2606.10228"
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
categories: ["cs.LG", "cs.AI", "cs.RO"]
primary_category: "cs.LG"
arxiv_comment: "ICLR 2026"
sweep_id: sweep-20261211-saferl
sweep_track: "Track B (2026): Zero-Violation Exploration, Tail-Risk & Distribution Shift"
reported_venue: "ICLR 2026"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "9ea0c182e18c5dbc1a26bd419ecb533c864c008c0dfaed7c53029a4d0881926f"
datacite_json_sha256: "502464f0c954f2755ff2ceb2b329f77d003a8dd293faeac60793a6848949a4a1"
arxiv_abs_html_sha256: "69d1103c24fc5a1a8e2b2b90365fa11de26b53659025669cbb85be2ca8a770e5"
metadata_verified_on: 2026-12-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261211-saferl
sweep_synthesis: "[[syntheses/sweep-20261211-saferl/SYN-SAFERL-LANDSCAPE-20261211|SafeRL Landscape Sweep (2026-12-11)]]"
tags: [paper, external-literature, sweep-20261211-saferl, safe-rl, metadata-only]
---

# SHAPO: Sharpness-Aware Policy Optimization for Safe Exploration

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2606.10228v1` (published 2026-06-08, updated 2026-06-08; live abs label `v1`; primary category `cs.LG`).
- **Sweep track:** Track B (2026): Zero-Violation Exploration, Tail-Risk & Distribution Shift (ICLR 2026).
- **arXiv comment:** ICLR 2026
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Safe exploration is a prerequisite for deploying reinforcement learning (RL) agents in safety-critical domains. In this paper, we approach safe exploration through the lens of epistemic uncertainty, where the actor's sensitivity to parameter perturbations serves as a practical proxy for regions of high uncertainty. We propose Sharpness-Aware Policy Optimization (SHAPO), a sharpness-aware policy update rule that evaluates gradients at perturbed parameters, making policy updates pessimistic with respect to the actor's epistemic uncertainty. Analytically we show that this adjustment implicitly reweighs policy gradients, amplifying the influence of rare unsafe actions while tempering contributions from already safe ones, thereby biasing learning toward conservative behavior in under-explored regions. Across several continuous-control tasks, our method consistently improves both safety and task performance over existing baselines, significantly expanding their Pareto frontiers.

## Triage summary (abstract-level; NOT full-text audited)

- SHAPO sharpness-aware policy optimization using parameter sensitivity as epistemic uncertainty for safe exploration.
- **Collection index:** [[papers/sweep-20261211-saferl/README|SafeRL Landscape Sweep (2026-12-11)]]
- **Sweep synthesis:** [[syntheses/sweep-20261211-saferl/SYN-SAFERL-LANDSCAPE-20261211|SafeRL Landscape Sweep (2026-12-11)]]
