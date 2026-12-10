---
type: paper
provenance: external-literature
paper_id: PPR-DOI-FD5CAFD28D4F459D
title: "Cacheable by Design? Training Mixture-of-Experts Routers for Locality Against the Edge Memory-Bandwidth Wall: A Pre-Registered Negative Result with a Systems Measurement Study"
authors: ["Shriniwas Ramesh Suram"]
year: 2026
doi: "10.48550/arxiv.2608.18261"
doi_type: arxiv-repository-doi
arxiv: "2608.18261v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2608.18261"
latest_url: "https://arxiv.org/abs/2608.18261"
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
categories: ["cs.AI", "cs.LG"]
primary_category: "cs.AI"
digest_date: 2026-12-08
digest_section: "Pre-training"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4"
arxiv_api_bytes_sha256: "0dbdeab5eb881d7a8a03f19d12a88f1aa064b34799ac262426ba33373164fd1d"
datacite_json_sha256: "9b0977d9f23a5632914c9cd5dbb9ef99bd1566ee746ceeacc2588d295871ad4b"
arxiv_abs_html_sha256: "a13271567e70a72f6087c9884f5f3c3500aae21b70411583c55e8e990a98a1a4"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261208
digest_source: "[[syntheses/digest-20261208/SYN-ALL-TOPICS-ARXIV-DIGEST-20261208|December 8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261208, metadata-only]
---

# Cacheable by Design? Training Mixture-of-Experts Routers for Locality Against the Edge Memory-Bandwidth Wall: A Pre-Registered Negative Result with a Systems Measurement Study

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

- `Digest: December 8`; ledger line 153; section: Pre-training; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 8` paper/priority cell (verbatim): **Cacheable by Design? Training Mixture-of-Experts Routers for Locality Against the Edge Memory-Bandwidth Wall: A Pre-Registered Negative Result with a Systems Measurement Study** · P1
- `Digest: December 8` status/evidence cell (verbatim): Revision; v2; abstract; Tue listing
- `Digest: December 8` finding cell (verbatim): Quantifies the edge memory-bandwidth wall on Qwen3-235B (Q4_K_M, 134 GB; 0.44 tok/s warm decode on an 8 GB GPU, with batch 32 collapsing from paging thrash) and instruments Qwen3-30B with llama-moe-trace (2.0x chance adjacent-token reuse; 95% of traffic on 52.5% of experts; 13.4% LRU cache serves 66% of requests). In a pre-registered negative result on multi-domain 137M and 340M MoEs, auxiliary locality and domain router losses cut misses up to 60% (99% static-pin hit rate) but fail the <=1% perplexity gate without shrinking with scale, whereas stacking trained locality with training-free cache-aware rerouting reaches ~80% miss reduction at <=3.4% perplexity. ([abstract](https://arxiv.org/abs/2608.18261))
- `Digest: December 8` relevance and boundary cell (verbatim): Standout pre-training and systems-architecture study showing that small single-domain MoE locality claims fail under pre-registered multi-domain quality gates. Abstract-only: omits training token budgets, auxiliary loss hyperparameters, end-to-end 8 GB decode throughput under rerouting, and trained-router tests above 340M. ([abstract](https://arxiv.org/abs/2608.18261))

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

- Current record page: https://arxiv.org/abs/2608.18261
- Versioned PDF: https://arxiv.org/pdf/2608.18261v2
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261208/arxiv/batch-01.xml` (SHA-256 `0dbdeab5eb881d7a8a03f19d12a88f1aa064b34799ac262426ba33373164fd1d`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2608.18261 (captured bytes SHA-256 `9b0977d9f23a5632914c9cd5dbb9ef99bd1566ee746ceeacc2588d295871ad4b`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261208/abs/2608.18261.html` (SHA-256 `a13271567e70a72f6087c9884f5f3c3500aae21b70411583c55e8e990a98a1a4`)
- Frozen digest artifact: `attachments/arxiv-digest-20261208/digest.md` SHA-256 `e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4`
- Digest ledger line: 153

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
