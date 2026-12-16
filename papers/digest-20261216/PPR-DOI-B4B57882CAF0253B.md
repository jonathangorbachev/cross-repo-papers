---
type: paper
provenance: external-literature
paper_id: PPR-DOI-B4B57882CAF0253B
title: "Investigating How Post-Training Divides Work Across Model Layers"
authors: ["Yifan Zhou"]
year: 2026
doi: "10.48550/arxiv.2605.07284"
doi_type: arxiv-repository-doi
arxiv: "2605.07284v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2605.07284"
latest_url: "https://arxiv.org/abs/2605.07284"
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
github_repos: ["https://github.com/yifan1207/first-divergence-crosspatching"]
digest_date: 2026-12-16
digest_track: "Remaining"
digest_section: "Mechanistic interpretability"
digest_subcluster: null
digest_primary_code: "T4.1"
digest_listing_type: Replace
digest_version_cell: v3
digest_priority: P2
digest_listing: Wed listing
digest_role: annotated-ledger
review_depth: abstract-only-by-search-pipeline
digest_sha256: "3078c171a9499373e9840ce9b984767fdd16d8af70ed9fb98971dd394e8550b5"
arxiv_api_bytes_sha256: "c13ad3feb74c3c0165c8d9adc2e0e6c9e73452399988f9f088007e390f2e5f87"
datacite_json_sha256: "a1cda5e5aa72c9338417a65e933b7b31890852750cc5bf7017bae5ddfebbc1fc"
arxiv_abs_html_sha256: "73eab21176c21e6b533cc578e8312e2e4de23dd49f0d8fc68d198ad83731447c"
metadata_verified_on: 2026-12-16
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261216
digest_source: "[[syntheses/digest-20261216/SYN-ALL-TOPICS-ARXIV-DIGEST-20261216|December 16 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261216, metadata-only]
---

# Investigating How Post-Training Divides Work Across Model Layers

> **Verification boundary:** identity, ordered listed authors, year, current version (`v3`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page. This digest is **first-party** triage, not independently audited external evidence. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2605.07284v3` (published 2026-05-08, updated 2026-12-15; live abs label `v3`; primary category `cs.LG`).
- **Digest track / section:** Remaining — Mechanistic interpretability (`T4.1`); priority `P2`; review depth `abstract-only`.
- **Official GitHub repo (HTTP 200 verified 2026-12-16):** [https://github.com/yifan1207/first-divergence-crosspatching](https://github.com/yifan1207/first-divergence-crosspatching)
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Digest-reported triage (NOT independently vault-audited)

- **Finding:** Uses a four-cell upstream/late-stack grafting diagnostic across Llama-3.1-8B descendants to show post-training late-layer changes vary sharply in upstream dependence (OpenMath2 +3.43 vs +3.28 logits, near-zero interaction; seven descendants span -0.54 to +2.20 logits).
- **Relevance & boundary:** Mechanistic interpretability (T4.1) abstract-level triage; full text not audited in this run.

## Exact source locations

- Current record page: https://arxiv.org/abs/2605.07284
- Versioned PDF: https://arxiv.org/pdf/2605.07284v3
- Frozen digest artifact: `attachments/arxiv-digest-20261216/digest.md` (SHA-256 `3078c171a9499373e9840ce9b984767fdd16d8af70ed9fb98971dd394e8550b5`)
- Collection index: [[papers/digest-20261216/README|December 16 digest collection]]
- Import synthesis: [[SYN-ALL-TOPICS-ARXIV-DIGEST-20261216]]
