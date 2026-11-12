---
type: paper
provenance: external-literature
paper_id: PPR-DOI-9A3B2EA63EBD2AAD
title: "Certify, Report, or Refuse: Harm-Constrained Conformal Prediction for Clinical Actions"
authors: ["Zhiyuan Li", "Lequan Yu"]
year: 2026
doi: "10.48550/arxiv.2611.12662"
doi_type: arxiv-repository-doi
arxiv: "2611.12662v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.12662"
latest_url: "https://arxiv.org/abs/2611.12662"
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
categories: ["cs.LG", "cs.AI"]
primary_category: "cs.LG"
digest_date: 2026-11-10
digest_section: "Robot datapoint value and model-relative learnability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "de3a418adb5f5956a3c4e5953ef22e1bc83cfa4066fd6ac3170ffe305815c771"
datacite_json_sha256: "629a7a8901d7b93d65272243c00327d0f31327903b17473dc9d48c71b3f20d13"
arxiv_abs_html_sha256: "f914f37194edcae390f7b756dbb7a8edd4cada70439d681b4512c0ba3c00e3d2"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# Certify, Report, or Refuse: Harm-Constrained Conformal Prediction for Clinical Actions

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

- `Digest: November 10`; ledger line 317; section: Robot datapoint value and model-relative learnability; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **Certify, Report, or Refuse: Harm-Constrained Conformal Prediction for Clinical Actions** · P2
- `Digest: November 10` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: November 10` finding cell (verbatim): HC-ROCP is a training-free framework that uses frozen classifier probabilities and adds a harm penalty when choosing prediction sets and actions, certifying supported claims, reporting descriptive fallback policies and refusing unsupported subgroup claims on disjoint calibration splits. Across ten calibration seeds it reduces COVID-19 severe-action errors from the exact risk-optimal baseline's 4.68% to 0.54%, and at a 5% budget global claims are certified for COVID-19 and ISIC while the rare squamous-cell-carcinoma claim is refused. ([abstract](https://arxiv.org/abs/2611.12662))
- `Digest: November 10` relevance and boundary cell (verbatim): Abstract-only: the evaluation is retrospective on three medical imaging datasets and the abstract gives no prospective deployment or clinical outcome, so the harm reduction is measured against a baseline's errors rather than against real decisions. It is the clearest abstention template in this batch for 9D, because certify, report or refuse is the three-way output that a value estimate with insufficient evidence should be allowed to produce. ([abstract](https://arxiv.org/abs/2611.12662))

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

- Current record page: https://arxiv.org/abs/2611.12662
- Versioned PDF: https://arxiv.org/pdf/2611.12662v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-26.xml` (SHA-256 `de3a418adb5f5956a3c4e5953ef22e1bc83cfa4066fd6ac3170ffe305815c771`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.12662 (captured bytes SHA-256 `629a7a8901d7b93d65272243c00327d0f31327903b17473dc9d48c71b3f20d13`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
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

