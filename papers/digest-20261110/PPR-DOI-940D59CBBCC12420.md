---
type: paper
provenance: external-literature
paper_id: PPR-DOI-940D59CBBCC12420
title: "Retrofitting Unbounded Context onto Stock Language Models"
authors: ["Mark Oskin"]
year: 2026
doi: "10.48550/arxiv.2611.10141"
doi_type: arxiv-repository-doi
arxiv: "2611.10141v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.10141"
latest_url: "https://arxiv.org/abs/2611.10141"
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
categories: ["cs.CL", "cs.LG"]
primary_category: "cs.CL"
digest_date: 2026-11-10
digest_section: "CELL and 9D memory architecture"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "b2592d1ab3d63cd5b134412390337c8912526faa891a603df0c2f7574445a10a"
datacite_json_sha256: "dbdaa56a8cf9d9caa3fb73837ebbd3bfa2a6abc3f7e452864127dd9a090c622b"
arxiv_abs_html_sha256: "ae9538e904d7333b43e72a1cdc1ee5cd1e586fd682d3339d1f7bc940a8b54d11"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# Retrofitting Unbounded Context onto Stock Language Models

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

- `Digest: November 10`; ledger line 170; section: CELL and 9D memory architecture; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **Retrofitting Unbounded Context onto Stock Language Models** · P2
- `Digest: November 10` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: November 10` finding cell (verbatim): The design keeps a near window of 8K tokens at true positions, installs far keys and values through a word index and a far window of slots, and on Mistral-7B and Llama-3.1-8B reads planted single needles at 99 to 100 of 100 and three-key discrimination at 88 to 100 of 100 from 32K to one million tokens. ([abstract](https://arxiv.org/abs/2611.10141))
- `Digest: November 10` relevance and boundary cell (verbatim): Relevant to read/write geometry: what attention retrieves at distance depends on whether the query matches a word-level address, and the authors report that reads through a description fail at distance in every model measured. Abstract-only: the implementation, the needle construction and the RULER subsets are not described, so the loss on Mistral at 32K and the speed figures cannot be treated as general. ([abstract](https://arxiv.org/abs/2611.10141))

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

- Current record page: https://arxiv.org/abs/2611.10141
- Versioned PDF: https://arxiv.org/pdf/2611.10141v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-19.xml` (SHA-256 `b2592d1ab3d63cd5b134412390337c8912526faa891a603df0c2f7574445a10a`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.10141 (captured bytes SHA-256 `dbdaa56a8cf9d9caa3fb73837ebbd3bfa2a6abc3f7e452864127dd9a090c622b`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 170

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

