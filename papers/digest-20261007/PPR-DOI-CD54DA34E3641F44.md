---
type: paper
provenance: external-literature
paper_id: PPR-DOI-CD54DA34E3641F44
title: "Exact Unlearning via Quantized Sufficient Statistics"
authors: ["Ami Tavory", "Shripad Gade", "Tal Sarig", "Noam Touitou", "Ido Guy"]
year: 2026
doi: "10.48550/arxiv.2610.07197"
doi_type: arxiv-repository-doi
arxiv: "2610.07197v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.07197"
latest_url: "https://arxiv.org/abs/2610.07197"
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
arxiv_api_bytes_sha256: "04219a26898a116b77bcb00ece8f0627e4822c31577a3c5f99ba0f59d167e938"
datacite_json_sha256: "8668a79156490715234b43e6c41975831fcfd927367343cea23394de5bf1ce4f"
arxiv_abs_html_sha256: "1dcf1d848d15f5d3626d561de49f9560e6ad4c8f7b7b1262f1046e8c1a9fd669"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261007
digest_source: "[[syntheses/digest-20261007/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007|October 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261007, metadata-only]
---

# Exact Unlearning via Quantized Sufficient Statistics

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

- `Digest: October 7`; ledger line 411; section: Robot datapoint value and model-relative learnability; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: true
- `Digest: October 7` paper/priority cell (verbatim): **Exact Unlearning via Quantized Sufficient Statistics** · P2 †
- `Digest: October 7` status/evidence cell (verbatim): New; v1; abstract
- `Digest: October 7` finding cell (verbatim): QSS separates a small frozen schema from mutable, sum-decomposable content so that deleting an example is exact subtraction rather than optimization, with QSS-L removing a label while retaining the unlabelled input and QSS-E removing both input and label, and reported expected deletion latencies include both the arithmetic fast path (probability 1 minus rho) and full rebuild (probability rho) events. Across 15 vision, text, and tabular datasets at rho = 0.5%, QSS-L is reported within 2 percentage points of SISA on 11 tasks with 4 to 483 times lower expected deletion latency on the low-class-count tasks where a compact schema is effective. ([abstract](https://arxiv.org/abs/2610.07197))
- `Digest: October 7` relevance and boundary cell (verbatim): Exact deletion is the ground truth that 9D's influence and attribution methods approximate, so it is a useful design comparator for leave-one-out-style analyses. Abstract-only: no comparison against influence-function estimates and no matched-compute accounting beyond the reported latencies, and the accuracy bounds hold only where a compact schema is effective. ([abstract](https://arxiv.org/abs/2610.07197))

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

- Current record page: https://arxiv.org/abs/2610.07197
- Versioned PDF: https://arxiv.org/pdf/2610.07197v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-04.xml` (SHA-256 `04219a26898a116b77bcb00ece8f0627e4822c31577a3c5f99ba0f59d167e938`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.07197 (captured bytes SHA-256 `8668a79156490715234b43e6c41975831fcfd927367343cea23394de5bf1ce4f`)
- Frozen digest artifact: `attachments/arxiv-digest-20261007/digest.md` SHA-256 `bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3`
- Digest ledger line: 411

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

