---
type: paper
provenance: external-literature
paper_id: PPR-DOI-2CB956A140F89D6D
title: "SeqFold: Timestamp-Addressable Compressed States for User Action Sequence Backbones"
authors: ["Mianwei Zhou", "Duo Zhang", "Henry Tsai", "Yuqi Zheng", "Jian Li", "Juexin Lin", "Sujay Khandagale", "Vijay Rajaram", "Dong Jiao", "Tao Cheng"]
year: 2026
doi: "10.48550/arxiv.2611.13704"
doi_type: arxiv-repository-doi
arxiv: "2611.13704v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.13704"
latest_url: "https://arxiv.org/abs/2611.13704"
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
categories: ["cs.AI", "cs.SI"]
primary_category: "cs.AI"
digest_date: 2026-11-11
digest_section: "CELL and 9D memory architecture"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P3
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d"
arxiv_api_bytes_sha256: "15c1e7283d3796dc78e22b297f2ca7bd56d8b71c21afb9423de663e4b9ff60b5"
datacite_json_sha256: "cef9b5ea711e04b485d368fa7f36079d061f7f1c37bd3c3fb0da333b5bc27882"
arxiv_abs_html_sha256: "0008fcd37ad273c7e2f1653c59eeaaf2ec577e10e9e7297517cd81215066418e"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# SeqFold: Timestamp-Addressable Compressed States for User Action Sequence Backbones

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

- `Digest: November 11`; ledger line 189; section: CELL and 9D memory architecture; priority: P3; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **SeqFold: Timestamp-Addressable Compressed States for User Action Sequence Backbones** · P3
- `Digest: November 11` status/evidence cell (verbatim): New; v1; abstract; Wed listing
- `Digest: November 11` finding cell (verbatim): SeqFold exports the multi-layer user states of a frozen long-history backbone as compact, timestamp-addressable representations, combining learned multi-channel fusion, channel-specific temporal decay and Lookup-Free Quantization, with task-specific decoders mapping the shared codes into downstream embedding spaces. On large-scale proprietary datasets it reduces per-state representation storage by a factor of three thousand four hundred while preserving most of the downstream ranking performance of the uncompressed model. ([abstract](https://arxiv.org/abs/2611.13704))
- `Digest: November 11` relevance and boundary cell (verbatim): Peripheral: a compressed, timestamp-addressable export of a frozen backbone's states is the serving-side analogue of the state-at-a-time question 9D's memory work asks, but the states summarize clickstream actions rather than an agent's experience. Abstract-only: the ratio and the ranking retention are reported without per-task numbers and the datasets are proprietary, so no claim about a memory system's read or write fidelity follows. ([abstract](https://arxiv.org/abs/2611.13704))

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

- Current record page: https://arxiv.org/abs/2611.13704
- Versioned PDF: https://arxiv.org/pdf/2611.13704v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-29.xml` (SHA-256 `15c1e7283d3796dc78e22b297f2ca7bd56d8b71c21afb9423de663e4b9ff60b5`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.13704 (captured bytes SHA-256 `cef9b5ea711e04b485d368fa7f36079d061f7f1c37bd3c3fb0da333b5bc27882`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 189

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

