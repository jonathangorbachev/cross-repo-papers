---
type: paper
provenance: external-literature
paper_id: PPR-DOI-3D27B9FF5A6A0F35
title: "The Fidelity-Resolution Principle: When Fine-Grained Credit Helps or Hurts Reinforcement Learning"
authors: ["Giuseppe Ettorre", "Cosimo Galeone", "Anna Ettorre", "Minsu Park", "Daniele Ligorio"]
year: 2026
doi: "10.48550/arxiv.2612.24328"
doi_type: arxiv-repository-doi
arxiv: "2612.24328v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.24328"
latest_url: "https://arxiv.org/abs/2612.24328"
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
categories: ["cs.LG", "cs.AI", "cs.CL"]
primary_category: "cs.LG"
github_repos: []
digest_date: 2026-12-16
digest_track: "Tasks-Envs-Benchmarks-Verifiers"
digest_section: "Tasks, Environments, Benchmarks & Verifiers"
digest_subcluster: "C5"
digest_primary_code: "T3.1"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_listing: Wed listing
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "3078c171a9499373e9840ce9b984767fdd16d8af70ed9fb98971dd394e8550b5"
arxiv_api_bytes_sha256: "4cee40fe6b89198ef204db279949194cdb440ffcedb35d09674e588c0bd157b9"
datacite_json_sha256: "f2baaa1dae2ce72fabc09b22bce2991f3a75bb5bfd1d8aa49710d5da48567b4c"
arxiv_abs_html_sha256: "21010e4aee18e6a80f6996687693e8397c03e11db668f395513db6299b0f6a4b"
metadata_verified_on: 2026-12-16
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261216
digest_source: "[[syntheses/digest-20261216/SYN-ALL-TOPICS-ARXIV-DIGEST-20261216|December 16 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261216, metadata-only]
---

# The Fidelity-Resolution Principle: When Fine-Grained Credit Helps or Hurts Reinforcement Learning

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page. This digest is **first-party** triage, not independently audited external evidence. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2612.24328v1` (published 2026-12-15, updated 2026-12-15; live abs label `v1`; primary category `cs.LG`).
- **Digest track / section:** Tasks-Envs-Benchmarks-Verifiers — Tasks, Environments, Benchmarks & Verifiers (`T3.1`, `C5`); priority `P1`; review depth `targeted-full-text`.
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Digest-reported triage (NOT independently vault-audited)

- **Finding:** Maps a continuous transition-value fidelity (rho_DeltaV) frontier across 8 controlled finite MDPs (100 paired seeds), showing localized credit (delta_t) beats critic-free GRPO down to rho_DeltaV ~ 0.4, crosses over at median rho_DeltaV = 0.30 (0.20 vs same-objective coarse, 0.40 vs broadcast), and becomes significantly worse than critic-free training in 8/8 worlds at rho_DeltaV = 0.05. At matched rho_DeltaV, persistent error turns variance into a 3.4-4.2x ||g*|| gradient bias (cosine alignment >0.97 to 0.20-0.33 at 0.05) and class-structured error (kappa = 0.9) hurts in 8/8 worlds, doubling the interpolated critic-free crossing from 0.387 to 0.772; sweeping GAE lambda (62,400 runs) shifts optimal lambda* monotonically from 0.25 to 1 as rho_DeltaV falls 0.95 to 0.05 (mean rank correlation -0.96). On MATH L4-5 (556 eval prefixes, 32/32 disjoint branch split), a Qwen3-8B LoRA critic attains pooled rho(V) = +0.519 but rho_DeltaV = 0.106 (95% CI [-0.004, +0.213]), whereas MC branching reaches rho_DeltaV = 0.481-0.794 (K = 4-32, only K = 32 clearing 0.77) at a 3.2-29.7x interaction cost penalty over critic-free GRPO in stochastic MDPs (0/12 cells break even).
- **Relevance & boundary:** Establishes an essential diagnostic precondition for PRM/critic/step-verifier RL: evaluate transition-value fidelity rho_DeltaV (with disjoint references) and error shape rather than state-value accuracy, and dial GAE lambda or drop the critic below crossover. All causal frontiers and cost penalties are established only in finite tabular MDPs (not LLM-scale RL runs), error-shape classes are confounded with policy parameter sharing (72-98% of harm survives de-alignment), and the authors could not construct an unconfounded error-shape metric for the neural LLM critic.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.24328
- Versioned PDF: https://arxiv.org/pdf/2612.24328v1
- Frozen digest artifact: `attachments/arxiv-digest-20261216/digest.md` (SHA-256 `3078c171a9499373e9840ce9b984767fdd16d8af70ed9fb98971dd394e8550b5`)
- Collection index: [[papers/digest-20261216/README|December 16 digest collection]]
- Import synthesis: [[SYN-ALL-TOPICS-ARXIV-DIGEST-20261216]]
