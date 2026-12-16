---
type: paper
provenance: external-literature
paper_id: PPR-DOI-1CF9F27C117D13AF
title: "Coupled Weight Decay Inflates Forgetting in Continual Learning"
authors: ["Motaz Sabri"]
year: 2026
doi: "10.48550/arxiv.2612.24452"
doi_type: arxiv-repository-doi
arxiv: "2612.24452v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.24452"
latest_url: "https://arxiv.org/abs/2612.24452"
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
categories: ["cs.LG", "cs.NE"]
primary_category: "cs.LG"
github_repos: []
digest_date: 2026-12-16
digest_track: "Remaining"
digest_section: "Model dynamics and physics"
digest_subcluster: null
digest_primary_code: "T6.2"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_listing: Wed listing
digest_role: annotated-ledger
review_depth: abstract-only-by-search-pipeline
digest_sha256: "3078c171a9499373e9840ce9b984767fdd16d8af70ed9fb98971dd394e8550b5"
arxiv_api_bytes_sha256: "4cee40fe6b89198ef204db279949194cdb440ffcedb35d09674e588c0bd157b9"
datacite_json_sha256: "6963e7354cd0f5af7843837a10b02bc933d1e0e6b9a8f1d61c324eed89c081f1"
arxiv_abs_html_sha256: "2942c990b96f3ffbe2b9aee780643df3fd614f7350257d3e2b097eff7c6f7bd4"
metadata_verified_on: 2026-12-16
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261216
digest_source: "[[syntheses/digest-20261216/SYN-ALL-TOPICS-ARXIV-DIGEST-20261216|December 16 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261216, metadata-only]
---

# Coupled Weight Decay Inflates Forgetting in Continual Learning

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page. This digest is **first-party** triage, not independently audited external evidence. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2612.24452v1` (published 2026-12-15, updated 2026-12-15; live abs label `v1`; primary category `cs.LG`).
- **Digest track / section:** Remaining — Model dynamics and physics (`T6.2`); priority `P1`; review depth `abstract-only`.
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Digest-reported triage (NOT independently vault-audited)

- **Finding:** Demonstrates that PyTorch coupled weight decay in Adam versus AdamW inflates continual-learning forgetting by -4.2 points (ER) and -15.9 points (LwF) on 20-task Split CIFAR-100 because zero-gradient parameters decay at a rate controlled by the learning rate rather than lambda.
- **Relevance & boundary:** Model dynamics and physics (T6.2) abstract-level triage; full text not audited in this run.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.24452
- Versioned PDF: https://arxiv.org/pdf/2612.24452v1
- Frozen digest artifact: `attachments/arxiv-digest-20261216/digest.md` (SHA-256 `3078c171a9499373e9840ce9b984767fdd16d8af70ed9fb98971dd394e8550b5`)
- Collection index: [[papers/digest-20261216/README|December 16 digest collection]]
- Import synthesis: [[SYN-ALL-TOPICS-ARXIV-DIGEST-20261216]]
