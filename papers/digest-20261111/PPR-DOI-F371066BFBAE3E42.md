---
type: paper
provenance: external-literature
paper_id: PPR-DOI-F371066BFBAE3E42
title: "Beyond Interaction Scores: Selecting Feature Interactions via Independent Replication"
authors: ["Jincheng Gao", "Shuo Sun"]
year: 2026
doi: "10.48550/arxiv.2611.13765"
doi_type: arxiv-repository-doi
arxiv: "2611.13765v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.13765"
latest_url: "https://arxiv.org/abs/2611.13765"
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
categories: ["cs.LG", "cs.DB", "stat.ML"]
primary_category: "cs.LG"
digest_date: 2026-11-11
digest_section: "Robot datapoint value and model-relative learnability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d"
arxiv_api_bytes_sha256: "ea11a7980c60835537f6e4809d037c2adbe697acc8db85b1f5a7ddb0b6de20af"
datacite_json_sha256: "98301310c206e0056eb3932d2e0eaf652ad4486f839fa26a370f6995dea7592d"
arxiv_abs_html_sha256: "995d8a7aa5bc4718fe4af2a4963af6b6bb0af4f7def3ab00831c6553fdd2fe85"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# Beyond Interaction Scores: Selecting Feature Interactions via Independent Replication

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

- `Digest: November 11`; ledger line 268; section: Robot datapoint value and model-relative learnability; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **Beyond Interaction Scores: Selecting Feature Interactions via Independent Replication** · P2
- `Digest: November 11` status/evidence cell (verbatim): New; v1; abstract; Wed listing
- `Digest: November 11` finding cell (verbatim): LENS trains two models with the same learning algorithm on disjoint data, removes main effects from the joint-effect surface to isolate an interaction pattern for each feature pair, ranks pairs by its strength and tests whether the second model reproduces it, using one multiple-testing correction and only two model fits regardless of the number of features. On 16 synthetic designs it matches leading model-specific ranking methods and recovers 91% of material interactions against 45% for the knockoff-based DIAMOND without selecting false pairs, and on large-scale French motor insurance data it recovers 90% of the deviance gain obtained using all pairs. ([abstract](https://arxiv.org/abs/2611.13765))
- `Digest: November 11` relevance and boundary cell (verbatim): It is methodologically close to coalition work: independent replication on a disjoint fit with a strength floor and one multiple-testing correction is a concrete answer to keeping weak shared patterns from being selected, which is the redundancy-versus-noise problem in datapoint groups. Abstract-only: the guarantees are for feature pairs in tabular models and no false-discovery counts are given for the insurance or credit data, so it cannot establish that the same replication test controls errors for training-example coalitions. ([abstract](https://arxiv.org/abs/2611.13765))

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

- Current record page: https://arxiv.org/abs/2611.13765
- Versioned PDF: https://arxiv.org/pdf/2611.13765v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-30.xml` (SHA-256 `ea11a7980c60835537f6e4809d037c2adbe697acc8db85b1f5a7ddb0b6de20af`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.13765 (captured bytes SHA-256 `98301310c206e0056eb3932d2e0eaf652ad4486f839fa26a370f6995dea7592d`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 268

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

