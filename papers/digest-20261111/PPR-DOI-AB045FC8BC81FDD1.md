---
type: paper
provenance: external-literature
paper_id: PPR-DOI-AB045FC8BC81FDD1
title: "Parameterized Complexity and Geometric Approximation of Riesz Energy Subset Selection"
authors: ["Michael Emmerich", "Soumen Atta"]
year: 2026
doi: "10.48550/arxiv.2611.13600"
doi_type: arxiv-repository-doi
arxiv: "2611.13600v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.13600"
latest_url: "https://arxiv.org/abs/2611.13600"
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
categories: ["cs.CG", "cs.CC", "cs.DS"]
primary_category: "cs.CG"
digest_date: 2026-11-11
digest_section: "Robot datapoint value and model-relative learnability"
digest_listing_type: Cross-list
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d"
arxiv_api_bytes_sha256: "15c1e7283d3796dc78e22b297f2ca7bd56d8b71c21afb9423de663e4b9ff60b5"
datacite_json_sha256: "5b6879d8b528137cdd2315586c582d8338ef8ebb08ab2d1541431dfcfedac0d8"
arxiv_abs_html_sha256: "61a7845b142936b52b89c4e83883ec6f20808e93c4271b251e61f092f6d0779a"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# Parameterized Complexity and Geometric Approximation of Riesz Energy Subset Selection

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

- `Digest: November 11`; ledger line 266; section: Robot datapoint value and model-relative learnability; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **Parameterized Complexity and Geometric Approximation of Riesz Energy Subset Selection** · P2
- `Digest: November 11` status/evidence cell (verbatim): Cross-list; v1; abstract; Wed listing
- `Digest: November 11` finding cell (verbatim): The paper studies selecting k of n sites to minimize Riesz s-energy, notes that for s=2 exact selection is polynomial on a line but NP-hard in the plane, and gives an efficient parameterized approximation scheme for fixed Euclidean dimension and fixed positive s. A discrete exchange bound sharpens the planar s=2 representative bound from O(k^2 log(2k)/eps^2) to O(k log(2k)/eps^2) independently of n, and with one million sites, k=5 and eps=1/2 the exchange grid left 252 subsets on clustered inputs and about 9.3 times 10^26 on uniform ones. ([abstract](https://arxiv.org/abs/2611.13600))
- `Digest: November 11` relevance and boundary cell (verbatim): It is the closest theory-side comparator for set-level subset selection: Riesz energy is an explicit diversity objective over a chosen subset, the packing argument is the farthest-first structure herding work uses, and the W[1]-completeness result bounds what a deterministic guarantee on unrestricted metrics can promise. Abstract-only: the results concern geometric point sets and approximation ratios with no learner, gradient information or downstream task, so they cannot establish that an energy-geometric subset improves a particular model. ([abstract](https://arxiv.org/abs/2611.13600))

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

- Current record page: https://arxiv.org/abs/2611.13600
- Versioned PDF: https://arxiv.org/pdf/2611.13600v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-29.xml` (SHA-256 `15c1e7283d3796dc78e22b297f2ca7bd56d8b71c21afb9423de663e4b9ff60b5`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.13600 (captured bytes SHA-256 `5b6879d8b528137cdd2315586c582d8338ef8ebb08ab2d1541431dfcfedac0d8`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 266

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

