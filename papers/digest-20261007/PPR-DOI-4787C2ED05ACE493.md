---
type: paper
provenance: external-literature
paper_id: PPR-DOI-4787C2ED05ACE493
title: "Exact Calibration and Sharp Risk Geometry for Volume-Sampled Ridge Regression"
authors: ["Kihun Rhee"]
year: 2026
doi: "10.48550/arxiv.2610.07721"
doi_type: arxiv-repository-doi
arxiv: "2610.07721v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.07721"
latest_url: "https://arxiv.org/abs/2610.07721"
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
categories: ["math.ST", "cs.LG", "stat.ML"]
primary_category: "math.ST"
digest_date: October 7
digest_section: "Robot datapoint value and model-relative learnability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: true
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3"
arxiv_api_bytes_sha256: "834b4cf963d0a7f5538d1cd5dc2dab63b4b5ba569ed1a0cfc0d2fe806ae6d18a"
datacite_json_sha256: "3336905fdaa2da1206b7369798ee83ce0614ce91fcf3928dfac5e8f61ca8a80f"
arxiv_abs_html_sha256: "5eba8aec5207e5b2b3be2d66eb6238a95e91a94a7883e2dc4bad3f7058dcc47a"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261007
digest_source: "[[syntheses/digest-20261007/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007|October 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261007, metadata-only]
---

# Exact Calibration and Sharp Risk Geometry for Volume-Sampled Ridge Regression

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

- `Digest: October 7`; ledger line 415; section: Robot datapoint value and model-relative learnability; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: true
- `Digest: October 7` paper/priority cell (verbatim): **Exact Calibration and Sharp Risk Geometry for Volume-Sampled Ridge Regression** · P2 †
- `Digest: October 7` status/evidence cell (verbatim): New; v1; abstract
- `Digest: October 7` finding cell (verbatim): Derives exact calibration and sharp risk geometry for ridge regression fitted from exactly s distinct rows of a fixed design with random subset selection: the determinant law and the selected ridge fit share one positive definite penalty, and the unique penalty that matches a prescribed full-data ridge fit in expectation exists exactly when s exceeds the target's effective dimension. For balanced signed coordinate replicas a strict sector inequality gives the sharp risk and all maximizing responses at every budget from the dimension to one below the row count, and a same-sample unbiased ridge–Horvitz–Thompson mixture is shown to have lower sharp risk with an exact mean-share improvement boundary. ([abstract](https://arxiv.org/abs/2610.07721))
- `Digest: October 7` relevance and boundary cell (verbatim): Theory entry point for 9D's subset-selection work: budget-indexed sharp risk and worst-case response geometry for volume sampling are candidate machinery for reasoning about size-matched subsets and estimator mixtures. Abstract-only: whether these guarantees translate into empirical selection behavior and how they bear on non-ridge learners are not established. ([abstract](https://arxiv.org/abs/2610.07721))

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

- Current record page: https://arxiv.org/abs/2610.07721
- Versioned PDF: https://arxiv.org/pdf/2610.07721v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-05.xml` (SHA-256 `834b4cf963d0a7f5538d1cd5dc2dab63b4b5ba569ed1a0cfc0d2fe806ae6d18a`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.07721 (captured bytes SHA-256 `3336905fdaa2da1206b7369798ee83ce0614ce91fcf3928dfac5e8f61ca8a80f`)
- Frozen digest artifact: `attachments/arxiv-digest-20261007/digest.md` SHA-256 `bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3`
- Digest ledger line: 415

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

