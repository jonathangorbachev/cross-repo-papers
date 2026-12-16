---
type: paper
provenance: external-literature
paper_id: PPR-DOI-1B51B9CAAE79E0D7
title: "An Empirical Study of the Nuances in Probe Design for Reward Hacking Monitoring in RL"
authors: ["Siddharth Gadepalli", "Lan Dinh", "Arnav Mahajan"]
year: 2026
doi: "10.48550/arxiv.2612.23605"
doi_type: arxiv-repository-doi
arxiv: "2612.23605v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.23605"
latest_url: "https://arxiv.org/abs/2612.23605"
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
github_repos: []
digest_date: 2026-12-16
digest_track: "Tasks-Envs-Benchmarks-Verifiers"
digest_section: "Tasks, Environments, Benchmarks & Verifiers"
digest_subcluster: "C6"
digest_primary_code: "T5.1"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_listing: Wed listing
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "3078c171a9499373e9840ce9b984767fdd16d8af70ed9fb98971dd394e8550b5"
arxiv_api_bytes_sha256: "58ec681d0785dd1c11530856d796f5b979b626cedb42f4837b69075835848a76"
datacite_json_sha256: "df000d3dfb428a3d7f6c6030d45d245f0baf349fbdf7abafae8069cb6ccb18eb"
arxiv_abs_html_sha256: "3cbd378c86bb003fd0f1a5a6d0e7b919ebc000cdfa2ab49f919294de2394209e"
metadata_verified_on: 2026-12-16
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261216
digest_source: "[[syntheses/digest-20261216/SYN-ALL-TOPICS-ARXIV-DIGEST-20261216|December 16 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261216, metadata-only]
---

# An Empirical Study of the Nuances in Probe Design for Reward Hacking Monitoring in RL

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page. This digest is **first-party** triage, not independently audited external evidence. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2612.23605v1` (published 2026-12-15, updated 2026-12-15; live abs label `v1`; primary category `cs.LG`).
- **Digest track / section:** Tasks-Envs-Benchmarks-Verifiers — Tasks, Environments, Benchmarks & Verifiers (`T5.1`, `C6`); priority `P2`; review depth `targeted-full-text`.
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Digest-reported triage (NOT independently vault-audited)

- **Finding:** Runs a 144-run GRPO LoRA sweep (200 steps, 0.7 penalty on top-20% probe scores) in MBPP-Honeypot across 3 models (Qwen3.5-2B/4B, Gemma-4-E2B-it), 3 probe training sources, 2 probe architectures (simple linear vs 64-block MLP structural), 2 sites (residual vs 8-layer MLP), and 2 depths (~60% vs 75%). Task-rollout probes held (<50% final hack rate) in 48/48 runs (final hack rate 9.1%-38.5%, mean honest rate rising 31% to 56%), whereas off-domain probes held in only 46/96 runs (30/32 on Gemma vs 16/64 on Qwen; 50 broke, with 47 early-stopping at 80% hack rate and 3 ending at 63%-77%). Five-way ANOVA attributes 31.2% of hold/break variance to probe training data, 20.7% to model, and 11.7% to their interaction (63.6% total) versus ~1.1% combined for site (0.8%), type (0.3%), and depth (0.0%), and structural probes did not hold more often than simple probes (45/72 vs 49/72, delaying shared breaks by a median 30 steps in 15/19 pairs, p = 0.07 over settings).
- **Relevance & boundary:** Useful negative/diagnostic evidence for RLVR activation-probe monitors showing that probe data curation dominates architectural complexity and that off-domain deception probes transfer unreliably across models and sites. Sharply bounded to 2B-4B LoRA models on one primary coding task (MBPP-Honeypot), a single penalty coefficient (0.7), two seeds sharing fixed task order, confounded in-domain vs on-policy rollout data, and no post-RL measurement of whether breaking policies evaded the frozen probe.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.23605
- Versioned PDF: https://arxiv.org/pdf/2612.23605v1
- Frozen digest artifact: `attachments/arxiv-digest-20261216/digest.md` (SHA-256 `3078c171a9499373e9840ce9b984767fdd16d8af70ed9fb98971dd394e8550b5`)
- Collection index: [[papers/digest-20261216/README|December 16 digest collection]]
- Import synthesis: [[SYN-ALL-TOPICS-ARXIV-DIGEST-20261216]]
