---
type: paper
provenance: external-literature
paper_id: PPR-DOI-09B59C4EA1F19F0E
title: "Residual Modeling Closes the Regression and Generative Policy Gap in Robot Learning"
authors: ["Yuchen Zhou", "Jiacheng You", "Weikang Wan", "Weijun Dong", "Yang Gao", "Jiayuan Mao"]
year: 2026
doi: "10.48550/arxiv.2610.12231"
doi_type: arxiv-repository-doi
arxiv: "2610.12231v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.12231"
latest_url: "https://arxiv.org/abs/2610.12231"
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
categories: ["cs.RO"]
primary_category: "cs.RO"
digest_date: October 7–8
digest_section: "Persistent memory, embodied intelligence, and benchmarks"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147"
arxiv_api_bytes_sha256: "23e64b1a6f8b58f4e09595d624f5c08fe819424b63f74724935d4b7eb99c48c9"
datacite_json_sha256: "8c7975e9c7bcdfd92f54ae8fac3fdb91e54500670db3a513dc0da79951c81b13"
arxiv_abs_html_sha256: "0823d9444bf9a0345e54bfbd0a10cef94c81517a893267829c484ed1b9868072"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261008
digest_source: "[[syntheses/digest-20261008/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007-20261008|October 7–8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261008, metadata-only]
---

# Residual Modeling Closes the Regression and Generative Policy Gap in Robot Learning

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

- `Digest: October 7–8`; ledger line 375; section: Persistent memory, embodied intelligence, and benchmarks; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: October 7–8` paper/priority cell (verbatim): **Residual Modeling Closes the Regression and Generative Policy Gap in Robot Learning** · P2
- `Digest: October 7–8` status/evidence cell (verbatim): New; v1; abstract; Fri listing
- `Digest: October 7–8` finding cell (verbatim): Analyzes real-world robot demonstration residuals, reporting substantial state-dependent variation in residual scale and heavier-than-Gaussian tails, and argues that MSE-trained policies over-weight large-residual observations in the training gradient. ([abstract](https://arxiv.org/abs/2610.12231))
- `Digest: October 7–8` relevance and boundary cell (verbatim): Introduces heteroscedastic Student-t action regression (HT-Policies), a single feed-forward action-chunk predictor that reuses flow-matching backbones and reports success rates competitive with generative policy baselines across four simulation benchmarks and real-robot evaluations. ([abstract](https://arxiv.org/abs/2610.12231))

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

- Current record page: https://arxiv.org/abs/2610.12231
- Versioned PDF: https://arxiv.org/pdf/2610.12231v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-21.xml` (SHA-256 `23e64b1a6f8b58f4e09595d624f5c08fe819424b63f74724935d4b7eb99c48c9`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.12231 (captured bytes SHA-256 `8c7975e9c7bcdfd92f54ae8fac3fdb91e54500670db3a513dc0da79951c81b13`)
- Frozen digest artifact: `attachments/arxiv-digest-20261008/digest.md` SHA-256 `0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147`
- Digest ledger line: 375

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

