---
type: paper
provenance: external-literature
paper_id: PPR-DOI-6F5BB05F5DEAB219
title: "Deep Latent State Propagation for Autoregressive Transformers"
authors: ["Tobias Kerner"]
year: 2026
doi: "10.48550/arxiv.2612.23076"
doi_type: arxiv-repository-doi
arxiv: "2612.23076v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.23076"
latest_url: "https://arxiv.org/abs/2612.23076"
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
digest_primary_code: "T1.2"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_listing: Wed listing
digest_role: annotated-ledger
review_depth: abstract-only-by-search-pipeline
digest_sha256: "3078c171a9499373e9840ce9b984767fdd16d8af70ed9fb98971dd394e8550b5"
arxiv_api_bytes_sha256: "7cb98110cf20d6058277e56ebeade8e96186b033db5000637e1f5dd704901eee"
datacite_json_sha256: "279eface7082d91dc8175c2aeb770d6e561bafddb633dfd3c9b1edd559bb7b7b"
arxiv_abs_html_sha256: "bcbd51b2b448ba26297a54001c069de4ecf57152f5fcce7d31842e5cbbf54f4c"
metadata_verified_on: 2026-12-16
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261216
digest_source: "[[syntheses/digest-20261216/SYN-ALL-TOPICS-ARXIV-DIGEST-20261216|December 16 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261216, metadata-only]
---

# Deep Latent State Propagation for Autoregressive Transformers

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page. This digest is **first-party** triage, not independently audited external evidence. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2612.23076v1` (published 2026-12-13, updated 2026-12-13; live abs label `v1`; primary category `cs.LG`).
- **Digest track / section:** Remaining — Pre-training (`T1.2`); priority `P1`; review depth `abstract-only`.
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Digest-reported triage (NOT independently vault-audited)

- **Finding:** Deep Latent State Propagation (DLSP) passes a continuous token-to-token latent state alongside causal attention (trained via Neumann-4 or Reverse-BPTT on 20B tokens), lowering pretraining perplexity 10.5%-12.4% and boosting 125M zero-shot accuracy up to +1.28 pp at zero extra decode compute.
- **Relevance & boundary:** Pre-training (T1.2) abstract-level triage; full text not audited in this run.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.23076
- Versioned PDF: https://arxiv.org/pdf/2612.23076v1
- Frozen digest artifact: `attachments/arxiv-digest-20261216/digest.md` (SHA-256 `3078c171a9499373e9840ce9b984767fdd16d8af70ed9fb98971dd394e8550b5`)
- Collection index: [[papers/digest-20261216/README|December 16 digest collection]]
- Import synthesis: [[SYN-ALL-TOPICS-ARXIV-DIGEST-20261216]]
