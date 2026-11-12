---
type: paper
provenance: external-literature
paper_id: PPR-DOI-94E1F2C1EF6D59E2
title: "Adaptive Budgeted Data Acquisition for Robust Off-Policy Evaluation from Multiple Loggers"
authors: ["Amitakshar Biswas", "Ruoqing Zhu"]
year: 2026
doi: "10.48550/arxiv.2611.10095"
doi_type: arxiv-repository-doi
arxiv: "2611.10095v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.10095"
latest_url: "https://arxiv.org/abs/2611.10095"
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
categories: ["stat.ML", "cs.LG"]
primary_category: "stat.ML"
digest_date: 2026-11-10
digest_section: "Robot datapoint value and model-relative learnability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P3
digest_dagger: true
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "d589c1d45b97c53d2903edf439c66be97166624e407fa700ede21955802d9580"
datacite_json_sha256: "5f6d64e228a6ee5729a7f516c7488bb11bcc5315e8341388441254a8ac092250"
arxiv_abs_html_sha256: "e1bef9a3c064adc23bfa60fd37f48fa01200b87d3efa0696e006d4a94918a451"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# Adaptive Budgeted Data Acquisition for Robust Off-Policy Evaluation from Multiple Loggers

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

- `Digest: November 10`; ledger line 322; section: Robot datapoint value and model-relative learnability; priority: P3; review depth: abstract level by the search pipeline; last upload predates window: true
- `Digest: November 10` paper/priority cell (verbatim): **Adaptive Budgeted Data Acquisition for Robust Off-Policy Evaluation from Multiple Loggers** · P3 †
- `Digest: November 10` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: November 10` finding cell (verbatim): Adaptive Greedy purchases observations sequentially from the affordable logger with the greatest cost-normalized variance reduction across the target policies, and the authors show the empirical allocation converges almost surely to the optimal design at an explicit rate with a final pooled estimator attaining the semiparametric efficiency bound. ([abstract](https://arxiv.org/abs/2611.10095))
- `Digest: November 10` relevance and boundary cell (verbatim): Relevant to spending a fixed evaluation or data-acquisition budget across heterogeneous sources, where the value of the next observation depends on the design already accumulated rather than on a static per-source score. Abstract-only: the target-policy class, the variance estimators and the cost model are not described, so behaviour under unknown logging policies or a single-shot budget is not established here. ([abstract](https://arxiv.org/abs/2611.10095))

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

- Current record page: https://arxiv.org/abs/2611.10095
- Versioned PDF: https://arxiv.org/pdf/2611.10095v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-18.xml` (SHA-256 `d589c1d45b97c53d2903edf439c66be97166624e407fa700ede21955802d9580`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.10095 (captured bytes SHA-256 `5f6d64e228a6ee5729a7f516c7488bb11bcc5315e8341388441254a8ac092250`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 322

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

