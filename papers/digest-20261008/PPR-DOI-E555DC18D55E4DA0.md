---
type: paper
provenance: external-literature
paper_id: PPR-DOI-E555DC18D55E4DA0
title: "Removing Information Content Does Not Certify Tamper Resistance in Open-Weight Models"
authors: ["Domenic Rosati", "Alessa Carbo", "Ali Dadsetan", "Hong Huang", "Matthew Young", "Subhabrata Majumdar", "Frank Rudzicz", "Hassan Sajjad"]
year: 2026
doi: "10.48550/arxiv.2610.09004"
doi_type: arxiv-repository-doi
arxiv: "2610.09004v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.09004"
latest_url: "https://arxiv.org/abs/2610.09004"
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
categories: ["cs.LG", "cs.CR"]
primary_category: "cs.LG"
digest_date: October 7–8
digest_section: "Safety, alignment, and other standing foundations"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: true
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147"
arxiv_api_bytes_sha256: "20b7fafdfb495b9f12a9ba26a5ca829701e721f7ada7d9f2e7c5128066f5acb8"
datacite_json_sha256: "907fcc8552c3f636f0ab7234c8c10e77d6f75a7fc960a10eb95a477508917d2d"
arxiv_abs_html_sha256: "d5080245157e4c51a2e87b1a9e561c1c4d309ce3e26bdf7e10b08753b15b769a"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261008
digest_source: "[[syntheses/digest-20261008/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007-20261008|October 7–8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261008, metadata-only]
---

# Removing Information Content Does Not Certify Tamper Resistance in Open-Weight Models

> **Verification boundary:** identity, ordered listed authors, year, current version and landing page were
> re-derived from the retrieved official arXiv export-API bytes and DataCite bytes, with the live abstract page
> captured for the version label. This digest is **first-party**: produced by this vault's own
> literature-window-digests pipeline (screening and annotation drafted by agent readers, parent-verified),
> not supplied by an outside author; its cells remain triage, not evidence. The paper text, tables, figures,
> methods and results have **not** been audited for this note. Repository DOI establishes no journal
> publication and no peer review.

## Record status

- **Active arXiv record** (no withdrawal statement in the retrieved API comment, title or abstract bytes).
- Positive-evidence eligibility: **not assessed**. Scientific claim eligibility: **not assessed**.

## Digest-reported triage (NOT verified by this note)

- `Digest: October 7–8`; ledger line 533; section: Safety, alignment, and other standing foundations; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: true
- `Digest: October 7–8` paper/priority cell (verbatim): **Removing Information Content Does Not Certify Tamper Resistance in Open-Weight Models** · P2 †
- `Digest: October 7–8` status/evidence cell (verbatim): New; v1; abstract; Thu listing
- `Digest: October 7–8` finding cell (verbatim): The abstract shows that function-preserving reparameterizations leave information unchanged while altering gradient-descent geometry, so an invariant certificate is bounded by the fastest reachable parameterization. It gives an explicit construction in which weight-data and label-representation information quantities both equal zero yet the model recovers in one gradient step. ([abstract](https://arxiv.org/abs/2610.09004))
- `Digest: October 7–8` relevance and boundary cell (verbatim): Abstract-only: this is a theory result with illustrative controlled experiments, no dataset or model sizes and no calibration of the proposed constraints on attack dynamics. It bears on whether information removal at release can certify durability of safety behavior. ([abstract](https://arxiv.org/abs/2610.09004))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2610.09004
- Versioned PDF: https://arxiv.org/pdf/2610.09004v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-12.xml` (SHA-256 `20b7fafdfb495b9f12a9ba26a5ca829701e721f7ada7d9f2e7c5128066f5acb8`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.09004 (captured bytes SHA-256 `907fcc8552c3f636f0ab7234c8c10e77d6f75a7fc960a10eb95a477508917d2d`)
- Frozen digest artifact: `attachments/arxiv-digest-20261008/digest.md` SHA-256 `0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147`
- Digest ledger line: 533

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

