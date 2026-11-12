---
type: paper
provenance: external-literature
paper_id: PPR-DOI-C023B8338FD5CAD7
title: "Instance-Optimal Estimation with Multiple LLM Judges on a Budget"
authors: ["Junghyun Lee", "Sanghwa Kim", "Yassir Jedra", "Alexandre Proutière", "Se-Young Yun"]
year: 2026
doi: "10.48550/arxiv.2605.23362"
doi_type: arxiv-repository-doi
arxiv: "2605.23362v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2605.23362"
latest_url: "https://arxiv.org/abs/2605.23362"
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
categories: ["cs.LG", "cs.IT", "math.ST", "stat.ML"]
primary_category: "cs.LG"
digest_date: 2026-11-09
digest_section: "Robot datapoint value and model-relative learnability"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P3
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c"
arxiv_api_bytes_sha256: "262da4dbe4243774c3b803a276bd66b8c02410b7c23a8146cc5a01f9d16c59a3"
datacite_json_sha256: "bb44e42a3bcafc47525bc4452d8ef681ec2a9b1d0d07e6db7e0c3b806f014fb5"
arxiv_abs_html_sha256: "7cae29f57d051adc7d5a6853650316e07dd187a2cbf7925bce3e9be65e29a5d4"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261109
digest_source: "[[syntheses/digest-20261109/SYN-ALL-TOPICS-ARXIV-DIGEST-20261109|November 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261109, metadata-only]
---

# Instance-Optimal Estimation with Multiple LLM Judges on a Budget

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

- `Digest: November 9`; ledger line 317; section: Robot datapoint value and model-relative learnability; priority: P3; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 9` paper/priority cell (verbatim): **Instance-Optimal Estimation with Multiple LLM Judges on a Budget** · P3
- `Digest: November 9` status/evidence cell (verbatim): Revision; v2; abstract; Mon listing
- `Digest: November 9` finding cell (verbatim): The paper formalizes budgeted heteroskedastic multi-judge evaluation as estimating a bounded score vector given prompt-response pairs and judges with known costs but unknown query-judge variances, and analyzes the inverse-variance weighted estimator to derive the oracle allocation minimizing its leading error bound. It proposes EST-IVWE, which uses optimistic variance estimates to stabilize the empirical allocation, proves it matches the oracle rate up to lower-order terms, and adds a local minimax lower bound matching the leading allocation-dependent rate, establishing asymptotic instance-optimality up to logarithmic factors, with numerical validation on synthetic data and resampled HelpSteer2 evaluations against naïve uniform allocation. ([abstract](https://arxiv.org/abs/2605.23362))
- `Digest: November 9` relevance and boundary cell (verbatim): Bears on how 9D should spend a fixed measurement budget across items and raters when per-item estimates carry unequal variance, the choice the resolution-and-detectability work must make before it treats a measured value as decisive. Abstract-only: it studies estimation of fixed score vectors from independent unbiased observations with known costs, so it does not show that such allocations improve a learner's training or that judge variances behave as modelled. ([abstract](https://arxiv.org/abs/2605.23362))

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

- Current record page: https://arxiv.org/abs/2605.23362
- Versioned PDF: https://arxiv.org/pdf/2605.23362v2
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-04.xml` (SHA-256 `262da4dbe4243774c3b803a276bd66b8c02410b7c23a8146cc5a01f9d16c59a3`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2605.23362 (captured bytes SHA-256 `bb44e42a3bcafc47525bc4452d8ef681ec2a9b1d0d07e6db7e0c3b806f014fb5`)
- Frozen digest artifact: `attachments/arxiv-digest-20261109/digest.md` SHA-256 `d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c`
- Digest ledger line: 317

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

