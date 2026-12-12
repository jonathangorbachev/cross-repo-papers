---
type: paper
provenance: external-literature
paper_id: PPR-DOI-FDEF5E160C46B444
title: "Do Higher-Order Models Win for Higher-Order Reasons? Rethinking Performance Gains in Hypergraph Learning"
authors: ["Fanchen Bu", "Fan Li", "Geon Lee", "Sunwoo Kim", "Xiaoyang Wang", "Renaud Lambiotte", "Kijung Shin"]
year: 2026
doi: "10.48550/arxiv.2610.07981"
doi_type: arxiv-repository-doi
arxiv: "2610.07981v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.07981"
latest_url: "https://arxiv.org/abs/2610.07981"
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
categories: ["cs.LG", "cs.SI"]
primary_category: "cs.LG"
digest_date: October 7
digest_section: "Representation-space visualization and mechanistic interpretation"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P3
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3"
arxiv_api_bytes_sha256: "90653c813ebd67e39bfbdcfa0d94a02ba6007371faf7067007e9981a852ab42b"
datacite_json_sha256: "ff45af211fcadf4628bc3d15703452b70401327891d3ceba16cea1c8c1485446"
arxiv_abs_html_sha256: "60e396074407c5562ad9393791a8a50025b6caa355b246cb847294779949c828"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261007
digest_source: "[[syntheses/digest-20261007/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007|October 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261007, metadata-only]
---

# Do Higher-Order Models Win for Higher-Order Reasons? Rethinking Performance Gains in Hypergraph Learning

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

- `Digest: October 7`; ledger line 458; section: Representation-space visualization and mechanistic interpretation; priority: P3; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: October 7` paper/priority cell (verbatim): **Do Higher-Order Models Win for Higher-Order Reasons? Rethinking Performance Gains in Hypergraph Learning** · P3
- `Digest: October 7` status/evidence cell (verbatim): New; v1; abstract
- `Digest: October 7` finding cell (verbatim): Introduces a controlled performance-attribution framework that perturbs higher-order information while preserving the lower-order, pairwise information, and reports that across 25 commonly used hypergraph learning benchmarks spanning three tasks, higher-order models originally outperform lower-order baselines yet retain most of their advantage after perturbation, suggesting much of the observed advantage remains achievable without the higher-order information. Simple additions to a lower-order baseline — richer pairwise weighting, more steps of pairwise feature propagation, and normalization — are found to reduce the remaining performance gaps. ([abstract](https://arxiv.org/abs/2610.07981))
- `Digest: October 7` relevance and boundary cell (verbatim): A methodology lesson for 9D's attribution and audit culture: claimed mechanism-driven gains should be probed by perturbing the mechanism and strengthening baselines, the same pattern used to audit selection-method claims. Abstract-only: effect sizes, whether the perturbation fully removes higher-order information, and benchmark-selection effects are not established. ([abstract](https://arxiv.org/abs/2610.07981))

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

- Current record page: https://arxiv.org/abs/2610.07981
- Versioned PDF: https://arxiv.org/pdf/2610.07981v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-06.xml` (SHA-256 `90653c813ebd67e39bfbdcfa0d94a02ba6007371faf7067007e9981a852ab42b`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.07981 (captured bytes SHA-256 `ff45af211fcadf4628bc3d15703452b70401327891d3ceba16cea1c8c1485446`)
- Frozen digest artifact: `attachments/arxiv-digest-20261007/digest.md` SHA-256 `bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3`
- Digest ledger line: 458

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

