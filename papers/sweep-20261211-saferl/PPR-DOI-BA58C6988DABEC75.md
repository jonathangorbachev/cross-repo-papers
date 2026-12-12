---
type: paper
provenance: external-literature
paper_id: PPR-DOI-BA58C6988DABEC75
title: "Learning Inside Types: Epistemic Typestates for Safe Multi-Agent Reinforcement Learning"
authors: ["Lorenzo Bacchiani", "Mario Bravetti", "Giovanni Pau", "Roberto Girau"]
year: 2026
doi: "10.48550/arxiv.2611.27631"
doi_type: arxiv-repository-doi
arxiv: "2611.27631v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.27631"
latest_url: "https://arxiv.org/abs/2611.27631"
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
sweep_id: sweep-20261211-saferl
sweep_track: "Track D (2026): Safe Multi-Agent RL (SafeMARL)"
reported_venue: "2026 preprint"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "7cfdd38b1450d1e48092aeb0f18a52c76e6acb3ced328dcb6532f153758746de"
datacite_json_sha256: "d6e46202d99bb3b6706eb2545198af64a9199aa15cf809d0e6b339285d115c35"
arxiv_abs_html_sha256: "77937623ee1113151b5a8aecdbb7d2fee74a2d1992973742a8ad9af79513d1cb"
metadata_verified_on: 2026-12-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261211-saferl
sweep_synthesis: "[[syntheses/sweep-20261211-saferl/SYN-SAFERL-LANDSCAPE-20261211|SafeRL Landscape Sweep (2026-12-11)]]"
tags: [paper, external-literature, sweep-20261211-saferl, safe-rl, metadata-only]
---

# Learning Inside Types: Epistemic Typestates for Safe Multi-Agent Reinforcement Learning

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2611.27631v1` (published 2026-11-20, updated 2026-11-20; live abs label `v1`; primary category `cs.AI`).
- **Sweep track:** Track D (2026): Safe Multi-Agent RL (SafeMARL) (2026 preprint).
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Type disciplines make programs safe by construction: components checked against each other's types compose into programs that cannot go wrong in the ways the types exclude. Types suit reinforcement learning: a type constrains what an agent may choose, not how it chooses, so the guarantee holds for every policy a learner produces. We introduce epistemic typestates, a type discipline for safe multi-agent reinforcement learning. An agent's type is a protocol whose states record its beliefs, the worlds it cannot rule out from its own observations and actions, and permits only actions that are safe in every world of the belief, whatever the others do within their public types. Agents learn inside their types, which are built and checked one agent at a time and run without communication. We prove type soundness and team safety, give a synthesis that is sound and complete, build types from guards when worlds are infinite, and show that shields are a special case. All proofs are mechanised in Rocq. On nine benchmarks, no typed learner causes a safety violation, and task performance does not differ significantly from that of two recent multi-agent shielding methods. Where a contract-based method fails at five and ten agents, types for ten agents are built in under a second. In the two continuous benchmarks, Lagrangian learners cause thousands of violations in every training run.

## Triage summary (abstract-level; NOT full-text audited)

- Epistemic typestates enforcing multi-agent safety by construction independent of learned weights.
- **Collection index:** [[papers/sweep-20261211-saferl/README|SafeRL Landscape Sweep (2026-12-11)]]
- **Sweep synthesis:** [[syntheses/sweep-20261211-saferl/SYN-SAFERL-LANDSCAPE-20261211|SafeRL Landscape Sweep (2026-12-11)]]
