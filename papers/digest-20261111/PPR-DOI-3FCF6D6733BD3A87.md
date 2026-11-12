---
type: paper
provenance: external-literature
paper_id: PPR-DOI-3FCF6D6733BD3A87
title: "A Theory of Cross-Validation Variance"
authors: ["Nathaniel S. O'Connell", "Jaime L. Speiser"]
year: 2026
doi: "10.48550/arxiv.2611.14463"
doi_type: arxiv-repository-doi
arxiv: "2611.14463v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.14463"
latest_url: "https://arxiv.org/abs/2611.14463"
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
categories: ["stat.ML", "cs.LG", "math.ST"]
primary_category: "stat.ML"
digest_date: 2026-11-11
digest_section: "Robot datapoint value and model-relative learnability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d"
arxiv_api_bytes_sha256: "94543dba32b6eb9e1d2582940bb8ea3d80521bd654aecf805e29228c631e4e9d"
datacite_json_sha256: "0a88d205d80fde34d1739ab12238a14e064fc430b3a86e96cc447cfaf47a9414"
arxiv_abs_html_sha256: "eb3fe98bca71c9f5ac76a6612481083709b510b607e565104709883d98ac49ff"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# A Theory of Cross-Validation Variance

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

- `Digest: November 11`; ledger line 273; section: Robot datapoint value and model-relative learnability; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **A Theory of Cross-Validation Variance** · P2
- `Digest: November 11` status/evidence cell (verbatim): New; v1; abstract; Wed listing
- `Digest: November 11` finding cell (verbatim): Proves an exact finite-sample identity for the variance of a cross-validated estimate by representing each observation's two roles, evaluation when held out and contribution to the fitted model when it trains, through the weights the random splits assign. The identity decomposes that variance into a sampling part that depends only on training size and a fold-splitting part, which makes K-fold variance optimal at first order at a common training size, shows the first-order variance of K-fold does not depend on K, gives leave-one-out the smallest variance under reasonable conditions, and gives leave-pair-out the analogous role for the AUC. ([abstract](https://arxiv.org/abs/2611.14463))
- `Digest: November 11` relevance and boundary cell (verbatim): Any 9D data-value or learnability estimate that resamples held-out data inherits this decomposition, and the point that K-fold weights are equal across observations by design is a control the selection work should state explicitly. Abstract-only: the result concerns the variance of the cross-validated estimate, not whether that estimate tracks the quantity a selection decision needs, and no empirical calibration is reported. ([abstract](https://arxiv.org/abs/2611.14463))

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

- Current record page: https://arxiv.org/abs/2611.14463
- Versioned PDF: https://arxiv.org/pdf/2611.14463v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-32.xml` (SHA-256 `94543dba32b6eb9e1d2582940bb8ea3d80521bd654aecf805e29228c631e4e9d`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.14463 (captured bytes SHA-256 `0a88d205d80fde34d1739ab12238a14e064fc430b3a86e96cc447cfaf47a9414`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 273

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

