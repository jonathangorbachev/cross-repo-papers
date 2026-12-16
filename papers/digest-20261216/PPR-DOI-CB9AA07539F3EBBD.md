---
type: paper
provenance: external-literature
paper_id: PPR-DOI-CB9AA07539F3EBBD
title: "Compute, Commit, Retrieve: How Recurrent Computation Reaches Attention Memory in Hybrid Language Models"
authors: ["Yihao Liang", "Niraj K. Jha"]
year: 2026
doi: "10.48550/arxiv.2612.23920"
doi_type: arxiv-repository-doi
arxiv: "2612.23920v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.23920"
latest_url: "https://arxiv.org/abs/2612.23920"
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
categories: ["cs.CL"]
primary_category: "cs.CL"
github_repos: []
digest_date: 2026-12-16
digest_track: "Remaining"
digest_section: "Mechanistic interpretability"
digest_subcluster: null
digest_primary_code: "T4.1"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_listing: Wed listing
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "3078c171a9499373e9840ce9b984767fdd16d8af70ed9fb98971dd394e8550b5"
arxiv_api_bytes_sha256: "4cee40fe6b89198ef204db279949194cdb440ffcedb35d09674e588c0bd157b9"
datacite_json_sha256: "904fcdb869d5ac3c02750a4e326312e03badf31cfa3febf45a2651de6c558190"
arxiv_abs_html_sha256: "d6b6c3d49fce283c2c162ff085f4cf395c3956931dafdd9d71e0c68893191e84"
metadata_verified_on: 2026-12-16
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261216
digest_source: "[[syntheses/digest-20261216/SYN-ALL-TOPICS-ARXIV-DIGEST-20261216|December 16 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261216, metadata-only]
---

# Compute, Commit, Retrieve: How Recurrent Computation Reaches Attention Memory in Hybrid Language Models

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page. This digest is **first-party** triage, not independently audited external evidence. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2612.23920v1` (published 2026-12-15, updated 2026-12-15; live abs label `v1`; primary category `cs.CL`).
- **Digest track / section:** Remaining — Mechanistic interpretability (`T4.1`); priority `P1`; review depth `targeted-full-text`.
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Digest-reported triage (NOT independently vault-audited)

- **Finding:** Across four hybrid LLMs spanning Gated DeltaNet, Mamba-2, dense, and MoE designs (Qwen3.5-9B, Qwen3.6-27B, Qwen3.6-35B-A3B, Nemotron-3-Nano-4B; plus Nemotron-30B in appendix), query-time swaps of the final recurrent state flip 0% of exact-retrieval answers (vs. 99-100% for KV-cache swaps), yet substituting recurrent-block contributions during prefill flips 100% of answers across all four models (vs. <=10% for attention blocks). Selectively retaining only the recomputed KV cache (KV*-only, resetting recurrent state to base) preserves C_KV = 0.70-0.93 of the answer-margin shift (0.87-0.93 dense, 0.70 MoE 35B-A3B, 0.67 Nemotron-30B) and 96-100% of exact-retrieval preferences (93.7-100% across 8k contexts, SQuAD, arithmetic, reasoning chains, dialogue, and 200-word biographies) versus 0% (<=3% broader; 11% Nemotron-30B) for S*-only—even though linear probes decode isolated labels from recurrent matrix states at 100% accuracy. This KV-carried effect concentrates at the evidence token (79-86% of KV*-only shift) inside value vectors (keys alone: -14% to +2%) of the deepest attention layers (4 KV heads in 9B recover 85% vs. 22% random) and at entity-name tokens (0.97-1.01 Qwen) or the next token (0.93 Nemotron-4B) under competing facts; overwriting only edited-name + next-token KV entries recovers 84-93% of edited SQuAD EM (recomputing median 4 vs. ~100 tokens), while INT2 quantization of the deepest 4 attention layers drops Qwen EM to 14-17% vs. 29-85% for all shallower layers combined.
- **Relevance & boundary:** Crucial for T4 (mechanistic interpretability) and T1 (pre-training hybrid architectures) plus T7 (hybrid KV-cache serving/quantization), resolving why weak query-time state swaps coexist with essential recurrent computation via a compute-commit-retrieve pathway and demonstrating that linear-probe state decodability does not imply causal answer control. Boundaries: Qwen block patches bundle FFNs with GDN mixers (mitigated by unpatched FFNs in Nemotron-4B), dense-vs-MoE state-share differences (R_S = 0.07-0.12 vs. 0.29) are confounded with training recipe and active capacity, reverse-order long-context two-hop retrieval leaves R_S = 0.34-0.46 in dense final states, and cache-editing/INT2 checks are offline accuracy tests without wall-clock latency or insertion/deletion edits.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.23920
- Versioned PDF: https://arxiv.org/pdf/2612.23920v1
- Frozen digest artifact: `attachments/arxiv-digest-20261216/digest.md` (SHA-256 `3078c171a9499373e9840ce9b984767fdd16d8af70ed9fb98971dd394e8550b5`)
- Collection index: [[papers/digest-20261216/README|December 16 digest collection]]
- Import synthesis: [[SYN-ALL-TOPICS-ARXIV-DIGEST-20261216]]
