---
type: paper
provenance: external-literature
paper_id: PPR-DOI-D127BE269F694DB5
title: "To Add Is Machine, To Delete Is Human: Measuring and Mitigating Deletion Avoidance in LLM Code Editing"
authors: ["Amir M. Ebrahimi", "Mohammed Mehedi Hasan", "Aaditya Bhatia", "Gopi Krishnan Rajbahadur", "Ahmed E. Hassan"]
year: 2026
doi: "10.48550/arxiv.2607.28887"
doi_type: arxiv-repository-doi
arxiv: "2607.28887v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2607.28887"
latest_url: "https://arxiv.org/abs/2607.28887"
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
categories: ["cs.SE", "cs.AI", "cs.LG"]
primary_category: "cs.SE"
github_repos: []
digest_date: 2026-12-16
digest_track: "Tasks-Envs-Benchmarks-Verifiers"
digest_section: "Tasks, Environments, Benchmarks & Verifiers"
digest_subcluster: "C6"
digest_primary_code: "T5.2"
digest_listing_type: Replace
digest_version_cell: v2
digest_priority: P2
digest_listing: Wed listing
digest_role: annotated-ledger
review_depth: abstract-only-by-search-pipeline
digest_sha256: "3078c171a9499373e9840ce9b984767fdd16d8af70ed9fb98971dd394e8550b5"
arxiv_api_bytes_sha256: "c13ad3feb74c3c0165c8d9adc2e0e6c9e73452399988f9f088007e390f2e5f87"
datacite_json_sha256: "b72d1c65d1c5628b029f481273d7d0e91226ad26d8d99217fed250cede8ea055"
arxiv_abs_html_sha256: "49b3c414a2c7ced454013c1c834289de4688ebbcf65b8f120eb7b491160f3e0b"
metadata_verified_on: 2026-12-16
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261216
digest_source: "[[syntheses/digest-20261216/SYN-ALL-TOPICS-ARXIV-DIGEST-20261216|December 16 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261216, metadata-only]
---

# To Add Is Machine, To Delete Is Human: Measuring and Mitigating Deletion Avoidance in LLM Code Editing

> **Verification boundary:** identity, ordered listed authors, year, current version (`v2`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page. This digest is **first-party** triage, not independently audited external evidence. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2607.28887v2` (published 2026-07-30, updated 2026-12-15; live abs label `v2`; primary category `cs.SE`).
- **Digest track / section:** Tasks-Envs-Benchmarks-Verifiers — Tasks, Environments, Benchmarks & Verifiers (`T5.2`, `C6`); priority `P2`; review depth `abstract-only`.
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Digest-reported triage (NOT independently vault-audited)

- **Finding:** Audits the top 5 SWE-bench Verified models, finding deletion recall <=71.7% (exact line deletion <52% despite >92% right-file reach) and a Guard-and-Go dead-code pattern in ~29.0% of test-passing patches exposed by 34 retrofitted tasks.
- **Relevance & boundary:** C6: Reward Hacking, Sandbox Security & Eval Integrity abstract-level triage; full text not audited in this run.

## Exact source locations

- Current record page: https://arxiv.org/abs/2607.28887
- Versioned PDF: https://arxiv.org/pdf/2607.28887v2
- Frozen digest artifact: `attachments/arxiv-digest-20261216/digest.md` (SHA-256 `3078c171a9499373e9840ce9b984767fdd16d8af70ed9fb98971dd394e8550b5`)
- Collection index: [[papers/digest-20261216/README|December 16 digest collection]]
- Import synthesis: [[SYN-ALL-TOPICS-ARXIV-DIGEST-20261216]]
