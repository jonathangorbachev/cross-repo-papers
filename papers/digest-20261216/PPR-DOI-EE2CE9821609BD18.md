---
type: paper
provenance: external-literature
paper_id: PPR-DOI-EE2CE9821609BD18
title: "Expert Modulated Safety Shields"
authors: ["Filip Cano", "Thomas Henzinger", "Konstantin Kueffner"]
year: 2026
doi: "10.48550/arxiv.2612.24183"
doi_type: arxiv-repository-doi
arxiv: "2612.24183v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.24183"
latest_url: "https://arxiv.org/abs/2612.24183"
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
categories: ["cs.AI"]
primary_category: "cs.AI"
github_repos: []
digest_date: 2026-12-16
digest_track: "SafeRL"
digest_section: "SafeRL"
digest_subcluster: "CBF-Shielding"
digest_primary_code: "T5.1"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_listing: Wed listing
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "3078c171a9499373e9840ce9b984767fdd16d8af70ed9fb98971dd394e8550b5"
arxiv_api_bytes_sha256: "4cee40fe6b89198ef204db279949194cdb440ffcedb35d09674e588c0bd157b9"
datacite_json_sha256: "3137c1077e1fd976a66decd69e8e3d730b4bc5cf5002c531b2739eb727513b27"
arxiv_abs_html_sha256: "980646f8be09c3cc3c07772909f64d8b4d4190a3a84e017d8477c4b569159f5d"
metadata_verified_on: 2026-12-16
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261216
digest_source: "[[syntheses/digest-20261216/SYN-ALL-TOPICS-ARXIV-DIGEST-20261216|December 16 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261216, metadata-only]
---

# Expert Modulated Safety Shields

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page. This digest is **first-party** triage, not independently audited external evidence. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2612.24183v1` (published 2026-12-15, updated 2026-12-15; live abs label `v1`; primary category `cs.AI`).
- **Digest track / section:** SafeRL — SafeRL (`T5.1`, `CBF-Shielding`); priority `P1`; review depth `targeted-full-text`.
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Digest-reported triage (NOT independently vault-audited)

- **Finding:** Introduces Expert Modulated Safety (EMS) shields, reframing shielding as a product of experts that separates a hard safety mask (strictly preserving admissible support and inheriting any uniform safety certificate P[Phi] >= beta regardless of modulation or learning) from a soft modulating expert that minimizes expected discounted long-run policy interference, solved via exact Bellman value iteration (closed-form Gibbs update for reverse KL) or on-policy RL without ever sampling disallowed actions. Across 7 HighwayEnv conditions (4 road geometries, RSS and 4-step simulator-viability masks, 4,800 paired scenarios / 14,400 method-episodes), an EMS modulator trained for 3,000 interactions on dense highway alone reduces normalized discounted reverse-KL interference over classical shielding by 0.0751 to 0.2322 (all 95% CIs below zero) while maintaining task noninferiority (-0.05 margin) and recording 0 collisions or road departures across all 7,200 viability-shield episodes. EMS roughly matches or beats online horizon-2 lookahead (Greedy-H2) on highways (by ~0.03, -0.0289 on fresh confirmation) while losing at intersections (+0.0555), at 3.90 s median episode time vs. 3.86 s for Classical (+4.4% aggregate CPU) and 18.15 s for Greedy-H2 (4.81x aggregate CPU).
- **Relevance & boundary:** Core SafeRL shielding advance that resolves abrupt last-moment hard interventions via forward-looking soft policy modulation while formally preserving the underlying shield's safety guarantees during both deployment and online RL training. Scope is currently restricted to discrete finite action spaces, full-support stochastic base policies, and pre-given action masks (inheriting mask misspecification failures such as RSS roundabout/intersection violations), leaving continuous control and partial observability to future work.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.24183
- Versioned PDF: https://arxiv.org/pdf/2612.24183v1
- Frozen digest artifact: `attachments/arxiv-digest-20261216/digest.md` (SHA-256 `3078c171a9499373e9840ce9b984767fdd16d8af70ed9fb98971dd394e8550b5`)
- Collection index: [[papers/digest-20261216/README|December 16 digest collection]]
- Import synthesis: [[SYN-ALL-TOPICS-ARXIV-DIGEST-20261216]]
