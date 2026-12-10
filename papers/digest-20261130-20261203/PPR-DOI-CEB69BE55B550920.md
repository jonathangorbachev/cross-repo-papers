---
type: paper
provenance: external-literature
paper_id: PPR-DOI-CEB69BE55B550920
title: "A Masked Future Is Not a Hidden Future: Keeping MXFP8 Attention Causal"
authors: ["Pushkar Patel", "Romit Jain", "Tejesh Bhalla"]
year: 2026
doi: "10.48550/arxiv.2611.36044"
doi_type: arxiv-repository-doi
arxiv: "2611.36044v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.36044"
latest_url: "https://arxiv.org/abs/2611.36044"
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
digest_date: 2026-12-03
digest_section: "Pre-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "00122b4580e8bac519b140c9ea8e62c8dcaedbc4c7b46c6f1312f2d0c3c22e36"
datacite_json_sha256: "e6c727025667cb0ffcd3bec8a0665bd4914a84f83bd8845986dea882b6bd69cd"
arxiv_abs_html_sha256: "b256f731d7a8e6a5b8c14bec6496038b42c1d63b62614fb0442ca7832b9c232a"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# A Masked Future Is Not a Hidden Future: Keeping MXFP8 Attention Causal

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

- `Digest: November 30–December 3`; ledger line 103; section: Pre-training; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **A Masked Future Is Not a Hidden Future: Keeping MXFP8 Attention Causal** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; abstract; Mon listing
- `Digest: November 30–December 3` finding cell (verbatim): Stock Transformer Engine MXFP8 attention leaks masked future tokens through shared value-block quantization scales, which the authors eliminate via token-local scales folded into attention weights while preserving native MXFP8 forward GEMMs—reducing 32K full-vs-prefix next-token disagreement on Qwen3-4B-Base from 0.416% to 0.021% (near the 0.015% BF16 reference). End-to-end Qwen3-4B 32K training improves throughput by 4.9% and cuts peak memory by 5.2% over BF16, while single-request decode throughput at 4K-32K beats vLLM FP8 attention/KV cache by 3.8-9.9% on Qwen3-4B and matches it broadly on Qwen3-14B. ([abstract](https://arxiv.org/abs/2611.36044))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): High-impact pre-training and inference systems contribution, diagnosing a silent causality violation in Blackwell MXFP8 attention and providing a faster drop-in kernel. Abstract-only: omits downstream training loss/benchmark curves, batched inference scaling, and whether the 0.021% residual disagreement compounds over long rollouts. ([abstract](https://arxiv.org/abs/2611.36044))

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

- Current record page: https://arxiv.org/abs/2611.36044
- Versioned PDF: https://arxiv.org/pdf/2611.36044v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-08.xml` (SHA-256 `00122b4580e8bac519b140c9ea8e62c8dcaedbc4c7b46c6f1312f2d0c3c22e36`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.36044 (captured bytes SHA-256 `e6c727025667cb0ffcd3bec8a0665bd4914a84f83bd8845986dea882b6bd69cd`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.36044.html` (SHA-256 `b256f731d7a8e6a5b8c14bec6496038b42c1d63b62614fb0442ca7832b9c232a`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 103

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
