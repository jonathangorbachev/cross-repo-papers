---
type: paper
provenance: external-literature
paper_id: PPR-DOI-ACFFA7ECFA854CFD
title: "Good Sources or Good Matches: Disentangling Source Quality in Language Model Transfer"
authors: ["Yichen Xu", "Shan Dai", "Yuyang Liang", "Tsz Nam Chan", "Chenhao Ma"]
year: 2026
doi: "10.48550/arxiv.2612.21670"
doi_type: arxiv-repository-doi
arxiv: "2612.21670v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.21670"
latest_url: "https://arxiv.org/abs/2612.21670"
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
digest_date: 2026-12-15
digest_section: "Pre-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42"
arxiv_api_bytes_sha256: "c543c3955036f4db1494bf0e41aa2120ca19d3aaf97c9e1feeaa04d7ab81584c"
datacite_json_sha256: "8ab7dea303580c26a94ceac6592b50d759a771973f85f15fd58ab4d2b74f12cc"
arxiv_abs_html_sha256: "a73ca7ee44a862c1b4a22bd1f5ba0c95b71e9c96b6962c40ef47ed4895a89b6e"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261215
digest_source: "[[syntheses/digest-20261215/SYN-ALL-TOPICS-ARXIV-DIGEST-20261215|December 15 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261215, metadata-only]
---

# Good Sources or Good Matches: Disentangling Source Quality in Language Model Transfer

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

- `Digest: December 15`; ledger line 138; section: Pre-training; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 15` paper/priority cell (verbatim): **Good Sources or Good Matches: Disentangling Source Quality in Language Model Transfer** · P2
- `Digest: December 15` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: December 15` finding cell (verbatim): Fitting HodgeRank scores to cross-task transfer matrices across 15 text and 28 math datasets (four models each) to separate general value from matched value, past general-value records rank datasets for held-out tasks with weighted rank correlations of 0.38 on text and 0.56 on math (four-model means), versus at most 0.24 and 0.28 for any baseline including target-aware methods. When source share is low, falling back to label overlap gains 14.9 points over random across text models and significantly beats every baseline (p <= 0.024), while pilot models with a fifth of the parameters or runs stopped at a tenth of their length yield nearly the same general values. ([abstract](https://arxiv.org/abs/2612.21670))
- `Digest: December 15` relevance and boundary cell (verbatim): Provides a practical data valuation framework for distinguishing broadly transferable training datasets from target-specific matches and selecting two-dataset mixtures cheaply. Abstract-only: does not specify model architectures or sizes, baseline identities, source-share switching thresholds, or the compute cost of building the cross-task matrix. ([abstract](https://arxiv.org/abs/2612.21670))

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

- Current record page: https://arxiv.org/abs/2612.21670
- Versioned PDF: https://arxiv.org/pdf/2612.21670v1
- Official export API batch bytes: `.cache/arxiv-digest-20261215/arxiv/batch-06.xml` (SHA-256 `c543c3955036f4db1494bf0e41aa2120ca19d3aaf97c9e1feeaa04d7ab81584c`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.21670 (captured bytes SHA-256 `8ab7dea303580c26a94ceac6592b50d759a771973f85f15fd58ab4d2b74f12cc`)
- Live abstract page capture: `.cache/arxiv-digest-20261215/abs/2612.21670.html` (SHA-256 `a73ca7ee44a862c1b4a22bd1f5ba0c95b71e9c96b6962c40ef47ed4895a89b6e`)
- Frozen digest artifact: `attachments/arxiv-digest-20261215/digest.md` SHA-256 `a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42`
- Digest ledger line: 138

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
