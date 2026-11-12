---
type: paper
provenance: external-literature
paper_id: PPR-DOI-6B27406A22AFCD43
title: "KolTa: A Physics-Informed Active Learning Framework for Formulation Discovery with Limited Data"
authors: ["Boyong Tang", "Lei Yang", "Tao Wang"]
year: 2026
doi: "10.48550/arxiv.2611.06394"
doi_type: arxiv-repository-doi
arxiv: "2611.06394v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2611.06394"
latest_url: "https://arxiv.org/abs/2611.06394"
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
digest_date: 2026-11-09
digest_section: "Energy-based datamodels and curriculum operators"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P3
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c"
arxiv_api_bytes_sha256: "d541cf176e9f4e7c642b8c476b9a2a007b0bac21d2a8769bf2d17a5bc459ac8a"
datacite_json_sha256: "d76fda2ed550c0c2ace56445a45b6eb0d3ad3fd19ceac2df9cbb2cd2a3b80ac6"
arxiv_abs_html_sha256: "20d240899ae41191ece31dc89e2de6f17074c11c3976c297437a730fabe957b1"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261109
digest_source: "[[syntheses/digest-20261109/SYN-ALL-TOPICS-ARXIV-DIGEST-20261109|November 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261109, metadata-only]
---

# KolTa: A Physics-Informed Active Learning Framework for Formulation Discovery with Limited Data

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

- `Digest: November 9`; ledger line 377; section: Energy-based datamodels and curriculum operators; priority: P3; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 9` paper/priority cell (verbatim): **KolTa: A Physics-Informed Active Learning Framework for Formulation Discovery with Limited Data** · P3
- `Digest: November 9` status/evidence cell (verbatim): Revision; v2; abstract; Mon listing; prior search
- `Digest: November 9` finding cell (verbatim): KolTa is an active-learning framework that selects batches to find the top 5% of formulations under a fixed query budget, combining a three-stage predictor of component contributions, role-conditioned interactions and anchored temperature response with a physics-residual-calibrated upper confidence bound. Across three measured tasks and one simulated task it ranks first or second in mean area under the learning curve on every task, wins 75 of 78 paired comparisons against seven of eight comparators, and on the Drug task needs an estimated median of 348 additional queries to reach 80% recovery, about 18% fewer than the fastest comparator. ([abstract](https://arxiv.org/abs/2611.06394))
- `Digest: November 9` relevance and boundary cell (verbatim): Batch active learning with a calibrated acquisition rule is the same decision 9D makes when it chooses which examples to measure next, and the paired-comparison count is a useful template for reporting selector wins. Abstract-only: the formulation domain and its physics constraints are specific, and the abstract gives no per-task seed count, no cost for the predictor ensemble and no test of the rule without its physics residual. ([abstract](https://arxiv.org/abs/2611.06394))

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

- Current record page: https://arxiv.org/abs/2611.06394
- Versioned PDF: https://arxiv.org/pdf/2611.06394v2
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-12.xml` (SHA-256 `d541cf176e9f4e7c642b8c476b9a2a007b0bac21d2a8769bf2d17a5bc459ac8a`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.06394 (captured bytes SHA-256 `d76fda2ed550c0c2ace56445a45b6eb0d3ad3fd19ceac2df9cbb2cd2a3b80ac6`)
- Frozen digest artifact: `attachments/arxiv-digest-20261109/digest.md` SHA-256 `d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c`
- Digest ledger line: 377

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

