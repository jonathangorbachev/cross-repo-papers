---
type: paper
provenance: external-literature
paper_id: PPR-DOI-B264EFF109EE110E
title: "Loop Corrections in Random Feature Models: Mixed Train-Test Covariances Beyond the Mean Kernel"
authors: ["Taeyoung Kim"]
year: 2026
doi: "10.48550/arxiv.2604.12827"
doi_type: arxiv-repository-doi
arxiv: "2604.12827v5"
arxiv_version: v5
url: "https://doi.org/10.48550/arxiv.2604.12827"
latest_url: "https://arxiv.org/abs/2604.12827"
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
categories: ["cs.LG", "cs.AI", "stat.ML"]
primary_category: "cs.LG"
digest_date: 2026-12-07
digest_section: "Model dynamics and physics"
digest_listing_type: Revision
digest_version_cell: v5
digest_priority: P2
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "eaa0c733b5d8db0b65d23463b783c5192748a33be5af6a833a2e3fb6e7181e02"
arxiv_api_bytes_sha256: "5416b02d807de986f2ce63f201eddf26dc248199cc5853dd2c306c0608888c7d"
datacite_json_sha256: "b89af206ba5193a508a94b65c4bb3cd249428c867c85926744cd248125e7b0b4"
arxiv_abs_html_sha256: "dba2b6885abe4eba777a5cb1f861dc0f6688257ff6d1f441d507bc65dc2dfd46"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261207
digest_source: "[[syntheses/digest-20261207/SYN-ALL-TOPICS-ARXIV-DIGEST-20261207|December 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261207, metadata-only]
---

# Loop Corrections in Random Feature Models: Mixed Train-Test Covariances Beyond the Mean Kernel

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

- `Digest: December 7`; ledger line 258; section: Model dynamics and physics; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 7` paper/priority cell (verbatim): **Loop Corrections in Random Feature Models: Mixed Train-Test Covariances Beyond the Mean Kernel** · P2
- `Digest: December 7` status/evidence cell (verbatim): Revision; v5; abstract; Mon listing
- `Digest: December 7` finding cell (verbatim): Derives a centered second-order resolvent expansion for fixed-design random feature ridge regression that predicts finite-width corrections beyond the mean kernel, including two bounded feature ensembles with identical mean kernels, training-kernel laws, and mean test objects whose leading test corrections have opposite signs. On ten training designs with Gaussian and quadratic features (including distribution shift), the correction outperforms the mean-kernel baseline, while frozen network experiments show the validity boundary depends on resolvent-amplified fluctuation rather than width alone. ([abstract](https://arxiv.org/abs/2604.12827))
- `Digest: December 7` relevance and boundary cell (verbatim): Advances statistical-physics theory of finite-width generalization and out-of-distribution risk, showing mean-kernel asymptotics miss sign-reversing train-test covariance fluctuations. Abstract-only: lacks exact error magnitudes, width/ridge parameter regimes, network architecture details, and comparisons to non-frozen feature theory. ([abstract](https://arxiv.org/abs/2604.12827))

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

- Current record page: https://arxiv.org/abs/2604.12827
- Versioned PDF: https://arxiv.org/pdf/2604.12827v5
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261207/arxiv/batch-00.xml` (SHA-256 `5416b02d807de986f2ce63f201eddf26dc248199cc5853dd2c306c0608888c7d`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2604.12827 (captured bytes SHA-256 `b89af206ba5193a508a94b65c4bb3cd249428c867c85926744cd248125e7b0b4`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261207/abs/2604.12827.html` (SHA-256 `dba2b6885abe4eba777a5cb1f861dc0f6688257ff6d1f441d507bc65dc2dfd46`)
- Frozen digest artifact: `attachments/arxiv-digest-20261207/digest.md` SHA-256 `eaa0c733b5d8db0b65d23463b783c5192748a33be5af6a833a2e3fb6e7181e02`
- Digest ledger line: 258

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
