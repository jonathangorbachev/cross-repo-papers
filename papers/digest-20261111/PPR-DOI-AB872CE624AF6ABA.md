---
type: paper
provenance: external-literature
paper_id: PPR-DOI-AB872CE624AF6ABA
title: "Minority Reports: Balancing Cost and Quality in Ground Truth Data Annotation"
authors: ["Hsuan Wei Liao", "Christopher Klugmann", "Daniel Kondermann", "Rafid Mahmood"]
year: 2025
doi: "10.48550/arxiv.2504.09341"
doi_type: arxiv-repository-doi
arxiv: "2504.09341v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2504.09341"
latest_url: "https://arxiv.org/abs/2504.09341"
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
categories: ["cs.LG", "cs.CV", "cs.HC"]
primary_category: "cs.LG"
digest_date: 2026-11-11
digest_section: "Robot datapoint value and model-relative learnability"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P3
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d"
arxiv_api_bytes_sha256: "0938292880cdfb17990f15053c6adb7a4143c562ec73b016efbf2291436b7b03"
datacite_json_sha256: "29df2a149f8b7e3b330439af6df767afcf5ccec2b54a1d5896f1cc614b7c923a"
arxiv_abs_html_sha256: "b24b9a29a0d329b2107ba95e58f669285a06933388834291cc5275c680b75b3f"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# Minority Reports: Balancing Cost and Quality in Ground Truth Data Annotation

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

- `Digest: November 11`; ledger line 275; section: Robot datapoint value and model-relative learnability; priority: P3; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **Minority Reports: Balancing Cost and Quality in Ground Truth Data Annotation** · P3
- `Digest: November 11` status/evidence cell (verbatim): Revision; v2; abstract; Wed listing
- `Digest: November 11` finding cell (verbatim): The paper treats minority reports, worker responses that disagree with the reference majority-vote label, as evidence of unnecessary redundancy and develops a theoretical framework for choosing the number of repeated annotations and pruning policies at a target label quality. On two computer vision datasets re-annotated through a professional platform it estimates minority-report risk and evaluates a rolling pruning policy on the assignment stream, reporting that it prunes over 35% of repeats while preserving more than 99.9% of reference majority-vote labels. ([abstract](https://arxiv.org/abs/2504.09341))
- `Digest: November 11` relevance and boundary cell (verbatim): It bears on data curation by pricing label redundancy, the question closest to how much repeated annotation a dataset needs before its labels can be trusted for a learner-level decision. Abstract-only: the datasets and target label quality are unnamed and the retained share is measured against majority-vote references rather than true labels, so the 35% and 99.9% figures cannot be carried to a 9D annotation budget or to a different platform. ([abstract](https://arxiv.org/abs/2504.09341))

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

- Current record page: https://arxiv.org/abs/2504.09341
- Versioned PDF: https://arxiv.org/pdf/2504.09341v2
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-00.xml` (SHA-256 `0938292880cdfb17990f15053c6adb7a4143c562ec73b016efbf2291436b7b03`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2504.09341 (captured bytes SHA-256 `29df2a149f8b7e3b330439af6df767afcf5ccec2b54a1d5896f1cc614b7c923a`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 275

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

