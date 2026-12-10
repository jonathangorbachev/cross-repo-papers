---
type: paper
provenance: external-literature
paper_id: PPR-DOI-0DCEBD953E41A152
title: "Rewirable Circuits in Transformers with Loom Attention"
authors: ["Da Xiao", "Qingye Meng", "Shengping Li", "Xingyuan Yuan"]
year: 2026
doi: "10.48550/arxiv.2611.30634"
doi_type: arxiv-repository-doi
arxiv: "2611.30634v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2611.30634"
latest_url: "https://arxiv.org/abs/2611.30634"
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
digest_date: 2026-12-08
digest_section: "Pre-training"
digest_listing_type: Revision
digest_version_cell: v3
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: true
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4"
arxiv_api_bytes_sha256: "3d7e73d491927dc93cdd5005f492da3324e7bb7146c4d86bc2796d4b1b119cee"
datacite_json_sha256: "896c7cd1d5589cbce6258a8fafe556cf5d6a0816307e7bef3a8381588f9c25d8"
arxiv_abs_html_sha256: "f4e94bcb2d59b33ac9e25bc54e2638d77504a0c586b6dd2af8d236e6baca4f66"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261208
digest_source: "[[syntheses/digest-20261208/SYN-ALL-TOPICS-ARXIV-DIGEST-20261208|December 8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261208, metadata-only]
---

# Rewirable Circuits in Transformers with Loom Attention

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

- `Digest: December 8`; ledger line 156; section: Pre-training; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 8` paper/priority cell (verbatim): **Rewirable Circuits in Transformers with Loom Attention** · P1
- `Digest: December 8` status/evidence cell (verbatim): Revision; v3; abstract; Tue listing; prior digest
- `Digest: December 8` finding cell (verbatim): LoomFormer introduces loom attention, interweaving normalized gated linear vertical attention over earlier heads' outputs in a per-token matrix memory stream with horizontal token attention to dynamically rewire circuits at every token. Across sizes and budgets it matches Transformers trained with over 3x compute and recent residual-stream baselines (HC/mHC, MUDDFormer, AttnRes) trained with ~1.7-2.8x; on 300B tokens with 2% extra FLOPs, LoomPythia-2.8B delivers ~1.6x the downstream gain of mHC-Pythia-2.8B over Pythia-2.8B and matches (0-shot) or surpasses (5-shot) Pythia-12B. ([abstract](https://arxiv.org/abs/2611.30634))
- `Digest: December 8` relevance and boundary cell (verbatim): Demonstrates substantial pre-training compute efficiency from dynamic per-token circuit rewiring via a dual vector/matrix residual stream. Abstract-only: omits absolute benchmark scores, wall-clock throughput and matrix-memory overhead, and evaluations beyond 2.8B scale. ([abstract](https://arxiv.org/abs/2611.30634))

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

- Current record page: https://arxiv.org/abs/2611.30634
- Versioned PDF: https://arxiv.org/pdf/2611.30634v3
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261208/arxiv/batch-02.xml` (SHA-256 `3d7e73d491927dc93cdd5005f492da3324e7bb7146c4d86bc2796d4b1b119cee`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.30634 (captured bytes SHA-256 `896c7cd1d5589cbce6258a8fafe556cf5d6a0816307e7bef3a8381588f9c25d8`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261208/abs/2611.30634.html` (SHA-256 `f4e94bcb2d59b33ac9e25bc54e2638d77504a0c586b6dd2af8d236e6baca4f66`)
- Frozen digest artifact: `attachments/arxiv-digest-20261208/digest.md` SHA-256 `e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4`
- Digest ledger line: 156

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
