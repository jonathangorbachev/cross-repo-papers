---
type: paper
provenance: external-literature
paper_id: PPR-DOI-E943FFBC4EE6E4ED
title: "QUILL: Query-Induced Readout Leverage for Long-Context Cache Eviction"
authors: ["Bao Nguyen", "Hieu Trung Nguyen", "Dimitris Tsaras", "Ruifeng She", "Wenao Ma", "Xiaojin Fu"]
year: 2026
doi: "10.48550/arxiv.2612.08713"
doi_type: arxiv-repository-doi
arxiv: "2612.08713v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.08713"
latest_url: "https://arxiv.org/abs/2612.08713"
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
digest_date: 2026-12-08
digest_section: "Mid-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4"
arxiv_api_bytes_sha256: "c327a3e263ef3c0b103af086393cdd680834948a97714b896d33e9d1cda5cc58"
datacite_json_sha256: "1f143aefafeabecf5e3d25e79b8af075adeab48a38f4c82a2d1dcfd075814006"
arxiv_abs_html_sha256: "35d6a1caede8d509378ef2044133d40084f03751507e3b9187e2c034004318b9"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261208
digest_source: "[[syntheses/digest-20261208/SYN-ALL-TOPICS-ARXIV-DIGEST-20261208|December 8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261208, metadata-only]
---

# QUILL: Query-Induced Readout Leverage for Long-Context Cache Eviction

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

- `Digest: December 8`; ledger line 179; section: Mid-training; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 8` paper/priority cell (verbatim): **QUILL: Query-Induced Readout Leverage for Long-Context Cache Eviction** · P2
- `Digest: December 8` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: December 8` finding cell (verbatim): Finding that key- versus value-channel atypicality importance varies across models, QUILL scores each KV pair for training-free cache eviction using query-induced readout atypicality formulated as a closed-form ridge leverage score coupling keys, values, and query covariance. A random-feature approximation reduces scoring cost from cubic to linear in cache size with a worst-case guarantee, outperforming eviction baselines on prefill-heavy and decoding-heavy tasks under tight cache budgets across models. ([abstract](https://arxiv.org/abs/2612.08713))
- `Digest: December 8` relevance and boundary cell (verbatim): Relevant to broad ML and long-context inference, explaining why key-only or value-only KV eviction heuristics fail to generalize across LLM families. Abstract-only: omits model names, benchmark scores, cache budget levels, random-feature dimensions, and wall-clock latency or memory measurements. ([abstract](https://arxiv.org/abs/2612.08713))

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

- Current record page: https://arxiv.org/abs/2612.08713
- Versioned PDF: https://arxiv.org/pdf/2612.08713v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261208/arxiv/batch-04.xml` (SHA-256 `c327a3e263ef3c0b103af086393cdd680834948a97714b896d33e9d1cda5cc58`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.08713 (captured bytes SHA-256 `1f143aefafeabecf5e3d25e79b8af075adeab48a38f4c82a2d1dcfd075814006`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261208/abs/2612.08713.html` (SHA-256 `35d6a1caede8d509378ef2044133d40084f03751507e3b9187e2c034004318b9`)
- Frozen digest artifact: `attachments/arxiv-digest-20261208/digest.md` SHA-256 `e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4`
- Digest ledger line: 179

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
