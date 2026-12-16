---
type: paper
provenance: external-literature
paper_id: PPR-DOI-838E23E7A80BDA8C
title: "Forgetting Is Affordable When Information Is Recoverable: Unbounded-Context Hybrid LLMs with $O(1)$ GPU Memory"
authors: ["Yingming Mao", "Siyuan Feng"]
year: 2026
doi: "10.48550/arxiv.2612.24831"
doi_type: arxiv-repository-doi
arxiv: "2612.24831v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.24831"
latest_url: "https://arxiv.org/abs/2612.24831"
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
categories: ["cs.LG", "cs.CL"]
primary_category: "cs.LG"
github_repos: []
digest_date: 2026-12-16
digest_track: "Remaining"
digest_section: "Mid-training"
digest_subcluster: null
digest_primary_code: "T2.1"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_listing: Wed listing
digest_role: annotated-ledger
review_depth: abstract-only-by-search-pipeline
digest_sha256: "3078c171a9499373e9840ce9b984767fdd16d8af70ed9fb98971dd394e8550b5"
arxiv_api_bytes_sha256: "d8919c2316c0015bd1e311db305fa40d03ff2bde231d0c805cc27c3a06d61de6"
datacite_json_sha256: "b8799a842cc72029fd18f83d5155049689c52798376d6211f4909791558e285e"
arxiv_abs_html_sha256: "ae7bfabf8d7eb7aed21c61d8ea9c3529905893dff1c48c74dd61a00781d23c6a"
metadata_verified_on: 2026-12-16
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261216
digest_source: "[[syntheses/digest-20261216/SYN-ALL-TOPICS-ARXIV-DIGEST-20261216|December 16 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261216, metadata-only]
---

# Forgetting Is Affordable When Information Is Recoverable: Unbounded-Context Hybrid LLMs with $O(1)$ GPU Memory

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page. This digest is **first-party** triage, not independently audited external evidence. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2612.24831v1` (published 2026-12-15, updated 2026-12-15; live abs label `v1`; primary category `cs.LG`).
- **Digest track / section:** Remaining — Mid-training (`T2.1`); priority `P1`; review depth `abstract-only`.
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Digest-reported triage (NOT independently vault-audited)

- **Finding:** SpillKV gives hybrid recurrent-attention LLMs (Qwen3.5-9B, Qwen3.6-35B-A3B) unbounded context in O(1) GPU memory via a four-tier cache and frozen-prefill RL over cache-status cues to decide when to answer directly versus search host text.
- **Relevance & boundary:** Mid-training (T2.1) abstract-level triage; full text not audited in this run.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.24831
- Versioned PDF: https://arxiv.org/pdf/2612.24831v1
- Frozen digest artifact: `attachments/arxiv-digest-20261216/digest.md` (SHA-256 `3078c171a9499373e9840ce9b984767fdd16d8af70ed9fb98971dd394e8550b5`)
- Collection index: [[papers/digest-20261216/README|December 16 digest collection]]
- Import synthesis: [[SYN-ALL-TOPICS-ARXIV-DIGEST-20261216]]
