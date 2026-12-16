---
type: paper
provenance: external-literature
paper_id: PPR-DOI-D5E0DAA26273D5E0
title: "SoloSpec: Turning Any LLM into Its Own Diffusion Drafter"
authors: ["Pavlo Molchanov", "Ali Taghibakhshi", "Gongfan Fang", "Yonggan Fu", "Shih-Yang Liu", "Jindong Jiang", "Lexington Whalen", "Ruisi Cai", "Marianne Arriola", "Pin-Jui Ku", "Hao Guo", "Chenhan Yu", "Nicolai Oswald", "Andrii Skliar", "Jan Kautz"]
year: 2026
doi: "10.48550/arxiv.2612.23239"
doi_type: arxiv-repository-doi
arxiv: "2612.23239v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.23239"
latest_url: "https://arxiv.org/abs/2612.23239"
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
digest_track: "Remaining"
digest_section: "Pre-training"
digest_subcluster: null
digest_primary_code: "T1.4"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_listing: Wed listing
digest_role: annotated-ledger
review_depth: abstract-only-by-search-pipeline
digest_sha256: "3078c171a9499373e9840ce9b984767fdd16d8af70ed9fb98971dd394e8550b5"
arxiv_api_bytes_sha256: "7cb98110cf20d6058277e56ebeade8e96186b033db5000637e1f5dd704901eee"
datacite_json_sha256: "1709e7e31cc6760a53da54de6d9e465950279f603d1a991bea6580ac155a431f"
arxiv_abs_html_sha256: "a9dc681a178df2b4e230b5f7f68820e6b9387bfc6f67c3a884f3b0dca2d8f8e6"
metadata_verified_on: 2026-12-16
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261216
digest_source: "[[syntheses/digest-20261216/SYN-ALL-TOPICS-ARXIV-DIGEST-20261216|December 16 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261216, metadata-only]
---

# SoloSpec: Turning Any LLM into Its Own Diffusion Drafter

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page. This digest is **first-party** triage, not independently audited external evidence. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2612.23239v1` (published 2026-12-14, updated 2026-12-14; live abs label `v1`; primary category `cs.LG`).
- **Digest track / section:** Remaining — Pre-training (`T1.4`); priority `P1`; review depth `abstract-only`.
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Digest-reported triage (NOT independently vault-audited)

- **Finding:** SoloSpec trains only an attention LoRA (up to 19x fewer params than external drafters) so a frozen AR LLM drafts blocks bidirectionally as a diffusion model and verifies them causally on the shared KV cache with exact distribution preservation.
- **Relevance & boundary:** Pre-training (T1.4) abstract-level triage; full text not audited in this run.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.23239
- Versioned PDF: https://arxiv.org/pdf/2612.23239v1
- Frozen digest artifact: `attachments/arxiv-digest-20261216/digest.md` (SHA-256 `3078c171a9499373e9840ce9b984767fdd16d8af70ed9fb98971dd394e8550b5`)
- Collection index: [[papers/digest-20261216/README|December 16 digest collection]]
- Import synthesis: [[SYN-ALL-TOPICS-ARXIV-DIGEST-20261216]]
