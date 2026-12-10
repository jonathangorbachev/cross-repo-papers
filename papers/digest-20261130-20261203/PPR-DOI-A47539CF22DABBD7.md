---
type: paper
provenance: external-literature
paper_id: PPR-DOI-A47539CF22DABBD7
title: "Dense Local Dependencies Induce Attention-Logit Explosion and Training Instability During Long-Sequence Transformer Training"
authors: ["Suvadeep Hajra"]
year: 2025
doi: "10.48550/arxiv.2505.15548"
doi_type: arxiv-repository-doi
arxiv: "2505.15548v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2505.15548"
latest_url: "https://arxiv.org/abs/2505.15548"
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
digest_date: 2026-12-03
digest_section: "Pre-training"
digest_listing_type: Revision
digest_version_cell: v3
digest_priority: P1
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "5a6123a0be2f63d4da50b46e0604d2fcecf3d88fa4097152d287084c60dd7f62"
datacite_json_sha256: "837b9314155272a7255b350793e19b236985c88a176d7a92cfc0e59b72ab2b4b"
arxiv_abs_html_sha256: "4811b7877cd1e054294e3729fd143b24f21d99c074c902b5c8591ce2a2a05f6d"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Dense Local Dependencies Induce Attention-Logit Explosion and Training Instability During Long-Sequence Transformer Training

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

- `Digest: November 30–December 3`; ledger line 94; section: Pre-training; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Dense Local Dependencies Induce Attention-Logit Explosion and Training Instability During Long-Sequence Transformer Training** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): Revision; v3; abstract; Thu listing
- `Digest: November 30–December 3` finding cell (verbatim): Shows analytically and empirically on synthetic and language-modeling tasks that dense local dependencies create an effectively high-rank attention structure that low-rank self-attention approximates via attention-logit inflation as sequence length grows, driving low-precision training instability. Demonstrates that attention-logit growth increases with sequence length, is mitigated by larger attention dimensions, and drops substantially when dense local dependencies are modeled explicitly, implicating local density rather than locality alone. ([abstract](https://arxiv.org/abs/2505.15548))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Directly explains a major long-context pretraining failure mode and points to architectural fixes for low-precision stability. Abstract-only: specifies no model scales, sequence lengths, numerical precisions, logit magnitudes, or perplexity and loss comparisons. ([abstract](https://arxiv.org/abs/2505.15548))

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

- Current record page: https://arxiv.org/abs/2505.15548
- Versioned PDF: https://arxiv.org/pdf/2505.15548v3
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-00.xml` (SHA-256 `5a6123a0be2f63d4da50b46e0604d2fcecf3d88fa4097152d287084c60dd7f62`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2505.15548 (captured bytes SHA-256 `837b9314155272a7255b350793e19b236985c88a176d7a92cfc0e59b72ab2b4b`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2505.15548.html` (SHA-256 `4811b7877cd1e054294e3729fd143b24f21d99c074c902b5c8591ce2a2a05f6d`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 94

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
