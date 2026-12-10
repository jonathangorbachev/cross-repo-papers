---
type: paper
provenance: external-literature
paper_id: PPR-DOI-91B60C6F117FB15A
title: "One Offset, Many Models: A Weight-Space Audit of Decision Models"
authors: ["Quy-Anh Dang", "Chris Ngo"]
year: 2026
doi: "10.48550/arxiv.2611.39674"
doi_type: arxiv-repository-doi
arxiv: "2611.39674v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.39674"
latest_url: "https://arxiv.org/abs/2611.39674"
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
categories: ["cs.CL"]
primary_category: "cs.CL"
digest_date: 2026-12-03
digest_section: "Mechanistic interpretability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "bfb456cf8602a8504ee1a5d6a6faaeff6c90694cbaf96c9af86dadb0690481c5"
datacite_json_sha256: "349da50b92b8a25f145361530e67112fd75a4fba67b043a297de81e1b688570e"
arxiv_abs_html_sha256: "852342e5f9f4aacade719bea565be768aaae25d2102e97e4d492e740189c5a8c"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# One Offset, Many Models: A Weight-Space Audit of Decision Models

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

- `Digest: November 30–December 3`; ledger line 320; section: Mechanistic interpretability; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **One Offset, Many Models: A Weight-Space Audit of Decision Models** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: November 30–December 3` finding cell (verbatim): Using Offset Split to separate each fine-tune's per-matrix mean weight update from its input-dependent remainder across 31 decision-model releases from 26 groups on Qwen3.5-4B, Qwen3.5-2B, and Gemma-4-E4B, the constant offset alone reaches a +4.5 to +10.7 point plateau on the Decision Index in 20 of the 22 releases that gain 8 to 25 points, yet removing the offset still preserves a median 94% of each release's gain. Averaging offsets across groups produces a Shared Offset that adds +8.8 to +10.5 points to an untouched base with no training (versus at most +1.2 from a fitted label-logit bias), whereas general-purpose fine-tunes lack this component. ([abstract](https://arxiv.org/abs/2611.39674))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Standout weight-space mechanistic audit of post-training updates showing that a large share of cross-release gains in narrow classification fine-tunes comes from a transferable constant weight offset rather than input-specific conditioning. Abstract-only: leaves the Decision Index composition, per-base breakdowns, layer-wise localization, and calibration or seed effects unspecified. ([abstract](https://arxiv.org/abs/2611.39674))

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

- Current record page: https://arxiv.org/abs/2611.39674
- Versioned PDF: https://arxiv.org/pdf/2611.39674v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-13.xml` (SHA-256 `bfb456cf8602a8504ee1a5d6a6faaeff6c90694cbaf96c9af86dadb0690481c5`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.39674 (captured bytes SHA-256 `349da50b92b8a25f145361530e67112fd75a4fba67b043a297de81e1b688570e`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.39674.html` (SHA-256 `852342e5f9f4aacade719bea565be768aaae25d2102e97e4d492e740189c5a8c`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 320

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
