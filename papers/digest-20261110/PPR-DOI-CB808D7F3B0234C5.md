---
type: paper
provenance: external-literature
paper_id: PPR-DOI-CB808D7F3B0234C5
title: "A Cost That Practice Accuracy Hides: Worked Solutions in Self-Generated Training Data and the Compositional Use of New Rules"
authors: ["Jiantong Xu"]
year: 2026
doi: "10.48550/arxiv.2611.12225"
doi_type: arxiv-repository-doi
arxiv: "2611.12225v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.12225"
latest_url: "https://arxiv.org/abs/2611.12225"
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
categories: ["cs.SE", "cs.CL", "cs.LG"]
primary_category: "cs.SE"
digest_date: 2026-11-10
digest_section: "Robot datapoint value and model-relative learnability"
digest_listing_type: Cross-list
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "0538d580de7c9c51bb1893bc4c1fbb01e58e950eb6da80dbee7e615ab814ac3b"
datacite_json_sha256: "f0d8388ab490cb88f15d587084dde7239110e4c4b89c561ac83abc2d8bd183ef"
arxiv_abs_html_sha256: "72f9c86efc7769b9fd302205739e00a42fe82a829ba73c12721209ee35828b14"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# A Cost That Practice Accuracy Hides: Worked Solutions in Self-Generated Training Data and the Compositional Use of New Rules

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

- `Digest: November 10`; ledger line 296; section: Robot datapoint value and model-relative learnability; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **A Cost That Practice Accuracy Hides: Worked Solutions in Self-Generated Training Data and the Compositional Use of New Rules** · P1
- `Digest: November 10` status/evidence cell (verbatim): Cross-list; v1; abstract; Tue listing
- `Digest: November 10` finding cell (verbatim): In a 2B-parameter reasoning model learning two invented quantitative rules, sheet-only self-generated targets beat targets that include program-written worked solutions by 24.3 percentage points on compositional reuse in a prospective test, and on unseen argument values forward accuracy is identical at 87.5% while sheet-only composition is 58.3% versus 23.6%. Ten passes on the shorter worked-solution targets, approximately matching the domain tokens of six sheet-only passes while changing other training quantities, narrow the gap to 16.3 points in the first bank pair and 6.2 points in the second. ([abstract](https://arxiv.org/abs/2611.12225))
- `Digest: November 10` relevance and boundary cell (verbatim): Abstract-only: the result is one 2B base model and two target banks, and the ten-pass comparison changes several training quantities at once, so target format is not isolated from token budget. It is the sharpest warning in this batch for 9D data selection, because a proxy measured on the practiced operation can rank targets in the opposite order from the compositional capability the data are meant to install. ([abstract](https://arxiv.org/abs/2611.12225))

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

- Current record page: https://arxiv.org/abs/2611.12225
- Versioned PDF: https://arxiv.org/pdf/2611.12225v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-25.xml` (SHA-256 `0538d580de7c9c51bb1893bc4c1fbb01e58e950eb6da80dbee7e615ab814ac3b`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.12225 (captured bytes SHA-256 `f0d8388ab490cb88f15d587084dde7239110e4c4b89c561ac83abc2d8bd183ef`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 296

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

