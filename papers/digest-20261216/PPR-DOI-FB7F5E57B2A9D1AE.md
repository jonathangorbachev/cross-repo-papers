---
type: paper
provenance: external-literature
paper_id: PPR-DOI-FB7F5E57B2A9D1AE
title: "Orthogonal Looped Transformer"
authors: ["Zijie Yu", "Teng Long", "Yue Song"]
year: 2026
doi: "10.48550/arxiv.2612.24410"
doi_type: arxiv-repository-doi
arxiv: "2612.24410v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.24410"
latest_url: "https://arxiv.org/abs/2612.24410"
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
digest_track: "Remaining"
digest_section: "Pre-training"
digest_subcluster: null
digest_primary_code: "T1.1"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_listing: Wed listing
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "3078c171a9499373e9840ce9b984767fdd16d8af70ed9fb98971dd394e8550b5"
arxiv_api_bytes_sha256: "4cee40fe6b89198ef204db279949194cdb440ffcedb35d09674e588c0bd157b9"
datacite_json_sha256: "bf3eabf47fad34ece03cb893151078ef0664c684914279b0240b8c03f6fe3e78"
arxiv_abs_html_sha256: "d109ea0842d54cfca8f8e8c4cca8bdad74a86e7e10b34878bdfb37c27ff13039"
metadata_verified_on: 2026-12-16
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261216
digest_source: "[[syntheses/digest-20261216/SYN-ALL-TOPICS-ARXIV-DIGEST-20261216|December 16 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261216, metadata-only]
---

# Orthogonal Looped Transformer

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page. This digest is **first-party** triage, not independently audited external evidence. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2612.24410v1` (published 2026-12-15, updated 2026-12-15; live abs label `v1`; primary category `cs.LG`).
- **Digest track / section:** Remaining — Pre-training (`T1.1`); priority `P2`; review depth `targeted-full-text`.
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Digest-reported triage (NOT independently vault-audited)

- **Finding:** Orthogonal Looped Transformer (OLT) projects each shared-stack attention and MLP residual update onto the subspace orthogonal to its pre-RMSNorm incoming state (<0.08% FLOP overhead; fused Triton kernel adds 3.1-8.3% prefill and 5.8-7.8% decode time/token at fixed depth), lowering validation perplexity across all eight 4- and 8-loop settings on four FineWeb-Edu backbones (81M-330M parameters, 955M-6.595B tokens) and raising 8-loop mean 5-shot accuracy across 11 tasks from 44.81% to 45.88% while beating Standard, Loo-P, and ARLoop on every backbone. At half the loops, 4-loop OLT stays within 0.04-0.07 PPL of the 8-loop baseline on 168M-330M (and beats it at 81M: 16.0552 vs. 16.2040) while delivering 1.61-1.72x prefill and 1.65-1.67x decode throughput on a single A100 (e.g., 68.45 vs. 40.91 tok/s at 81M). Controlled ablations explain why gains are loop-specific: orthogonal projection slightly hurts a depth-matched 20-layer non-looped Transformer (+0.014/+0.010 PPL vs. -0.322 looped) because shared-layer consecutive-loop updates have 0.8614 mean cosine similarity (vs. 0.0044 non-looped), and OLT reduces per-loop hidden-state rotation in 23/24 comparisons (e.g., 54.66 deg to 40.38 deg on the final loop of 8-loop s=1).
- **Relevance & boundary:** Informative for T1 (pre-training looped architectures) and T6 (model dynamics / residual-stream geometry), isolating directional reinforcement across shared loops as a distinct inefficiency from magnitude scaling. Scope is strictly bounded to small pretraining scales (81M-330M, <=6.6B tokens, 2,048 context) where 8-loop PPL gains narrow from -0.1815 (81M) to -0.0519 (330M), with no IsoFLOP scaling beyond 330M, no test-time loop extrapolation, and no downstream 5-shot scores reported for 4-loop OLT.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.24410
- Versioned PDF: https://arxiv.org/pdf/2612.24410v1
- Frozen digest artifact: `attachments/arxiv-digest-20261216/digest.md` (SHA-256 `3078c171a9499373e9840ce9b984767fdd16d8af70ed9fb98971dd394e8550b5`)
- Collection index: [[papers/digest-20261216/README|December 16 digest collection]]
- Import synthesis: [[SYN-ALL-TOPICS-ARXIV-DIGEST-20261216]]
