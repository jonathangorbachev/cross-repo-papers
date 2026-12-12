---
type: paper
provenance: external-literature
paper_id: PPR-DOI-CCBF15B6C0DDF62B
title: "Constrained Group Relative Policy Optimization"
authors: ["Roger Girgis", "Rodrigue de Schaetzen", "Luke Rowe", "Azalée Robitaille", "Christopher Pal", "Liam Paull"]
year: 2026
doi: "10.48550/arxiv.2602.05863"
doi_type: arxiv-repository-doi
arxiv: "2602.05863v4"
arxiv_version: v4
url: "https://doi.org/10.48550/arxiv.2602.05863"
latest_url: "https://arxiv.org/abs/2602.05863"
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
categories: ["cs.LG", "cs.CL", "cs.RO"]
primary_category: "cs.LG"
sweep_id: sweep-20261211-saferl
sweep_track: "Track E (2026): Safe RLHF, Constrained GRPO & LLM Post-Training"
reported_venue: "2026 preprint"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "7cfdd38b1450d1e48092aeb0f18a52c76e6acb3ced328dcb6532f153758746de"
datacite_json_sha256: "47bfdfec850b99b27bbf9c93e5d18d292c8e5b2a93f7a4371f9ab6f249163d4b"
arxiv_abs_html_sha256: "2ce7cd8f68022b6b4f816a7728d7a099bd94be779048bb7e8ca72c2652246c83"
metadata_verified_on: 2026-12-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261211-saferl
sweep_synthesis: "[[syntheses/sweep-20261211-saferl/SYN-SAFERL-LANDSCAPE-20261211|SafeRL Landscape Sweep (2026-12-11)]]"
tags: [paper, external-literature, sweep-20261211-saferl, safe-rl, metadata-only]
---

# Constrained Group Relative Policy Optimization

> **Verification boundary:** identity, ordered listed authors, year, current version (`v4`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2602.05863v4` (published 2026-02-05, updated 2026-09-02; live abs label `v4`; primary category `cs.LG`).
- **Sweep track:** Track E (2026): Safe RLHF, Constrained GRPO & LLM Post-Training (2026 preprint).
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Group Relative Policy Optimization (GRPO) remains the dominant critic-free approach for fine-tuning LLMs and VLMs, but its compatibility with constrained policy optimization (e.g. for safety-critical domains) has not been carefully examined. In this work, we introduce Constrained GRPO, a Lagrangian-based extension of GRPO for constrained policy optimization. We show that the standard practice of scalarizing rewards before normalization introduces a critical Lagrangian-specific failure mode: GRPO's within-group normalization makes constrained optimization highly sensitive to how multi-component learning signals are aggregated. We show that scalarizing rewards before normalization introduces shared-denominator coupling, so that changing one multiplier alters not only the emphasis on its corresponding constraint, but also the relative weighting of the reward and other constraints. We address this with a simple but crucial modification: scalarizing standardized advantages rather than rewards. This yields a better-conditioned update by addressing the coupling induced by reward scalarization, resulting in better-behaved multiplier dynamics and more stable constraint enforcement in practice. Empirically, across a controlled gridworld, a real-world autonomous driving benchmark, and a mathematical reasoning task, Constrained GRPO consistently achieves better adherence to specified constraints while maintaining or improving task performance.

## Triage summary (abstract-level; NOT full-text audited)

- Constrained GRPO critic-free Lagrangian extension of GRPO for safety-constrained LLM/VLM fine-tuning.
- **Collection index:** [[papers/sweep-20261211-saferl/README|SafeRL Landscape Sweep (2026-12-11)]]
- **Sweep synthesis:** [[syntheses/sweep-20261211-saferl/SYN-SAFERL-LANDSCAPE-20261211|SafeRL Landscape Sweep (2026-12-11)]]
