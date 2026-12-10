---
type: paper
provenance: external-literature
paper_id: PPR-DOI-F0AB411DD18E2E34
title: "The Illusion of Test-Time Reasoning in Multimodal Retrieval"
authors: ["Jianrui Zhang", "Anirudh Sundara Rajan", "Brandon Han", "Soochahn Lee", "Sukanta Ganguly", "Yong Jae Lee"]
year: 2026
doi: "10.48550/arxiv.2612.04601"
doi_type: arxiv-repository-doi
arxiv: "2612.04601v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.04601"
latest_url: "https://arxiv.org/abs/2612.04601"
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
categories: ["cs.IR", "cs.AI", "cs.CV", "cs.LG"]
primary_category: "cs.IR"
digest_date: 2026-12-04
digest_section: "Broader very interesting machine learning"
digest_listing_type: Cross-list
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "7eabfb69b61d8bc4c7a2817361a9d197f0fc53ccabcb6f8b134121540bdbb784"
arxiv_api_bytes_sha256: "d79984e879ecb638c9d99b0e61d82234601faa06dcc32737f0534e6b7b6265b1"
datacite_json_sha256: "3e9c46b69708b4135fe6e8ac9cc00d838fac7f3ee8e5f86f314e99743e4c9510"
arxiv_abs_html_sha256: "4bbd4687999c4b1f16dce80d2816f82a967dca133f09acd0132ab87bdbe7301f"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261204
digest_source: "[[syntheses/digest-20261204/SYN-ALL-TOPICS-ARXIV-DIGEST-20261204|December 4 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261204, metadata-only]
---

# The Illusion of Test-Time Reasoning in Multimodal Retrieval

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

- `Digest: December 4`; ledger line 273; section: Broader very interesting machine learning; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 4` paper/priority cell (verbatim): **The Illusion of Test-Time Reasoning in Multimodal Retrieval** · P1
- `Digest: December 4` status/evidence cell (verbatim): Cross-list; v1; abstract; Fri listing
- `Digest: December 4` finding cell (verbatim): Evaluating five open reasoning embedders across all MMEB-V2 tasks shows that test-time chain-of-thought gains are small, concentrated in Video and Moment Retrieval, and largely removed by training-free mean-centering of embeddings—remaining statistically significant for only three of five models before centering and two after. Removing reasoning traces costs little, whereas feeding short text in place of reasoning consistently outperforms the models' own reasoning at a fraction of inference cost, indicating gains stem from training rather than test-time reasoning traces. ([abstract](https://arxiv.org/abs/2612.04601))
- `Digest: December 4` relevance and boundary cell (verbatim): Sharp negative evaluation control on test-time CoT scaling for multimodal retrieval, exposing embedding-offset artifacts and unnecessary inference cost. Abstract-only: omits the five model identities, exact MMEB-V2 and RMIR retrieval scores, short-text construction details, and significance p-values. ([abstract](https://arxiv.org/abs/2612.04601))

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

- Current record page: https://arxiv.org/abs/2612.04601
- Versioned PDF: https://arxiv.org/pdf/2612.04601v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261204/arxiv/batch-01.xml` (SHA-256 `d79984e879ecb638c9d99b0e61d82234601faa06dcc32737f0534e6b7b6265b1`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.04601 (captured bytes SHA-256 `3e9c46b69708b4135fe6e8ac9cc00d838fac7f3ee8e5f86f314e99743e4c9510`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261204/abs/2612.04601.html` (SHA-256 `4bbd4687999c4b1f16dce80d2816f82a967dca133f09acd0132ab87bdbe7301f`)
- Frozen digest artifact: `attachments/arxiv-digest-20261204/digest.md` SHA-256 `7eabfb69b61d8bc4c7a2817361a9d197f0fc53ccabcb6f8b134121540bdbb784`
- Digest ledger line: 273

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
