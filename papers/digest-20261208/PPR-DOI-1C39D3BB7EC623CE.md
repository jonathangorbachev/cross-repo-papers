---
type: paper
provenance: external-literature
paper_id: PPR-DOI-1C39D3BB7EC623CE
title: "SN-Bridge: Stabilizing Off-Policy LLM Reinforcement Learning via Joint Self-Normalization"
authors: ["Zehua Liu"]
year: 2026
doi: "10.48550/arxiv.2612.08480"
doi_type: arxiv-repository-doi
arxiv: "2612.08480v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.08480"
latest_url: "https://arxiv.org/abs/2612.08480"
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
digest_date: 2026-12-08
digest_section: "Post-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4"
arxiv_api_bytes_sha256: "c327a3e263ef3c0b103af086393cdd680834948a97714b896d33e9d1cda5cc58"
datacite_json_sha256: "5c1fce1fd47f66a11c7a7d15e6774f95d017dc8e8f1863813f50d63d0444241a"
arxiv_abs_html_sha256: "8081f346e4833b484597f721db7b514a01063df17f6ea05e4b5efbc43a842980"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261208
digest_source: "[[syntheses/digest-20261208/SYN-ALL-TOPICS-ARXIV-DIGEST-20261208|December 8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261208, metadata-only]
---

# SN-Bridge: Stabilizing Off-Policy LLM Reinforcement Learning via Joint Self-Normalization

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

- `Digest: December 8`; ledger line 216; section: Post-training; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 8` paper/priority cell (verbatim): **SN-Bridge: Stabilizing Off-Policy LLM Reinforcement Learning via Joint Self-Normalization** · P2
- `Digest: December 8` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: December 8` finding cell (verbatim): Proving that exact baseline-shift invariance in weighted-and-centered logit updates requires the multiplicative weight and additive baseline to share one nonnegative measure, SN-Bridge draws M i.i.d. shadow tokens per emitted token to jointly self-normalize bridge weights and the empirical baseline. For every finite M, SN-Bridge yields the exact logit gradient of a sampled-selection objective with zero baseline-shift drift, bounded per-token logit updates, and no full-vocabulary softmax or backward TP collectives. ([abstract](https://arxiv.org/abs/2612.08480))
- `Digest: December 8` relevance and boundary cell (verbatim): Relevant to post-training RL stability and distributed systems, targeting training-inference mismatch, quantization drift, and MoE routing divergence in decoupled asynchronous RL. Abstract-only: states theoretical properties only, with no empirical RL benchmarks, model scales, shadow-sample M settings, or throughput measurements. ([abstract](https://arxiv.org/abs/2612.08480))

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

- Current record page: https://arxiv.org/abs/2612.08480
- Versioned PDF: https://arxiv.org/pdf/2612.08480v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261208/arxiv/batch-04.xml` (SHA-256 `c327a3e263ef3c0b103af086393cdd680834948a97714b896d33e9d1cda5cc58`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.08480 (captured bytes SHA-256 `5c1fce1fd47f66a11c7a7d15e6774f95d017dc8e8f1863813f50d63d0444241a`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261208/abs/2612.08480.html` (SHA-256 `8081f346e4833b484597f721db7b514a01063df17f6ea05e4b5efbc43a842980`)
- Frozen digest artifact: `attachments/arxiv-digest-20261208/digest.md` SHA-256 `e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4`
- Digest ledger line: 216

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
