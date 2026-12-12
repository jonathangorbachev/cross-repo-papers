---
type: paper
provenance: external-literature
paper_id: PPR-DOI-EE3EAF2E9AA5A9D1
title: "Safe Reinforcement Learning via Shielding"
authors: ["Mohammed Alshiekh", "Roderick Bloem", "Ruediger Ehlers", "Bettina Könighofer", "Scott Niekum", "Ufuk Topcu"]
year: 2017
doi: "10.48550/arxiv.1708.08611"
doi_type: arxiv-repository-doi
arxiv: "1708.08611v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.1708.08611"
latest_url: "https://arxiv.org/abs/1708.08611"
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
categories: ["cs.LO", "cs.AI", "cs.LG"]
primary_category: "cs.LO"
sweep_id: sweep-20261211-saferl
sweep_track: "Foundations (2017–2025): Core CMDP & Policy Optimization"
reported_venue: "AAAI 2018"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "e9c6bc3ab53e43770564b95058ebd73f90603050a67f2dce6e56e26cf07a7a6c"
datacite_json_sha256: "098afbd0999c7a7e3f52dc19b4c1cc03f810ee30264ae92284c3cfec90930c0f"
arxiv_abs_html_sha256: "16e5fbcf5cc9c6a5e4bc63abfb3f50dd4c57904ba6c9c63ad3b5c1e329ae5b7a"
metadata_verified_on: 2026-12-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261211-saferl
sweep_synthesis: "[[syntheses/sweep-20261211-saferl/SYN-SAFERL-LANDSCAPE-20261211|SafeRL Landscape Sweep (2026-12-11)]]"
tags: [paper, external-literature, sweep-20261211-saferl, safe-rl, metadata-only]
---

# Safe Reinforcement Learning via Shielding

> **Verification boundary:** identity, ordered listed authors, year, current version (`v2`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `1708.08611v2` (published 2017-08-29, updated 2017-09-03; live abs label `v2`; primary category `cs.LO`).
- **Sweep track:** Foundations (2017–2025): Core CMDP & Policy Optimization (AAAI 2018).
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Reinforcement learning algorithms discover policies that maximize reward, but do not necessarily guarantee safety during learning or execution phases. We introduce a new approach to learn optimal policies while enforcing properties expressed in temporal logic. To this end, given the temporal logic specification that is to be obeyed by the learning system, we propose to synthesize a reactive system called a shield. The shield is introduced in the traditional learning process in two alternative ways, depending on the location at which the shield is implemented. In the first one, the shield acts each time the learning agent is about to make a decision and provides a list of safe actions. In the second way, the shield is introduced after the learning agent. The shield monitors the actions from the learner and corrects them only if the chosen action causes a violation of the specification. We discuss which requirements a shield must meet to preserve the convergence guarantees of the learner. Finally, we demonstrate the versatility of our approach on several challenging reinforcement learning scenarios.

## Triage summary (abstract-level; NOT full-text audited)

- Formal-verification reactive shielding guaranteeing temporal-logic safety during RL.
- **Collection index:** [[papers/sweep-20261211-saferl/README|SafeRL Landscape Sweep (2026-12-11)]]
- **Sweep synthesis:** [[syntheses/sweep-20261211-saferl/SYN-SAFERL-LANDSCAPE-20261211|SafeRL Landscape Sweep (2026-12-11)]]
