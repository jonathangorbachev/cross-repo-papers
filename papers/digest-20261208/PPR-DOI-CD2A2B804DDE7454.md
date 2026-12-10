---
type: paper
provenance: external-literature
paper_id: PPR-DOI-CD2A2B804DDE7454
title: "Finite-Horizon Observability and Streaming Complexity of Softmax Attention"
authors: ["Jun He", "Deying Yu"]
year: 2026
doi: "10.48550/arxiv.2612.10650"
doi_type: arxiv-repository-doi
arxiv: "2612.10650v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.10650"
latest_url: "https://arxiv.org/abs/2612.10650"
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
categories: ["cs.DS", "cs.CC", "cs.IT", "cs.LG"]
primary_category: "cs.DS"
digest_date: 2026-12-08
digest_section: "Broader very interesting machine learning"
digest_listing_type: Cross-list
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4"
arxiv_api_bytes_sha256: "6a462142ece201ccd6d3b3d5472c661d9b8ad1614b7a93abf0e0a0acee1e9b59"
datacite_json_sha256: "fdd87c1a5ba56b05bb69648af8bd3eb47dd3828807dab05fcdb93494e275b6a1"
arxiv_abs_html_sha256: "6f2478341499eb0117fef96b1b19034848afb21e563fc9b05a98411ac913013d"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261208
digest_source: "[[syntheses/digest-20261208/SYN-ALL-TOPICS-ARXIV-DIGEST-20261208|December 8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261208, metadata-only]
---

# Finite-Horizon Observability and Streaming Complexity of Softmax Attention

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

- `Digest: December 8`; ledger line 386; section: Broader very interesting machine learning; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 8` paper/priority cell (verbatim): **Finite-Horizon Observability and Streaming Complexity of Softmax Attention** · P2
- `Digest: December 8` status/evidence cell (verbatim): Cross-list; v1; abstract; Tue listing
- `Digest: December 8` finding cell (verbatim): Analyzing when softmax attention histories with identical outputs remain distinguishable under suffix lengths up to H, the authors prove that over an m-key orthogonal dictionary plus zero key across L cyclic rounds, worst-case all-prefix streaming memory grows logarithmically in min{L,H} deterministically but triple-logarithmically with randomization (extending up to m proportional to sqrt(log log min{L,H})). By contrast, terminal-only accuracy permits zero retained bits for sufficiently short suffix budgets and horizon-independent randomized memory once H >= L. ([abstract](https://arxiv.org/abs/2612.10650))
- `Digest: December 8` relevance and boundary cell (verbatim): Strong model dynamics and theoretical ML analysis identifying hidden partition-mass observability as the driver separating all-prefix from terminal-state streaming complexity in softmax attention. Abstract-only: relies on an idealized orthogonal dictionary and free-clock setup without empirical measurements on trained transformer attention heads or non-orthogonal keys. ([abstract](https://arxiv.org/abs/2612.10650))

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

- Current record page: https://arxiv.org/abs/2612.10650
- Versioned PDF: https://arxiv.org/pdf/2612.10650v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261208/arxiv/batch-07.xml` (SHA-256 `6a462142ece201ccd6d3b3d5472c661d9b8ad1614b7a93abf0e0a0acee1e9b59`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.10650 (captured bytes SHA-256 `fdd87c1a5ba56b05bb69648af8bd3eb47dd3828807dab05fcdb93494e275b6a1`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261208/abs/2612.10650.html` (SHA-256 `6f2478341499eb0117fef96b1b19034848afb21e563fc9b05a98411ac913013d`)
- Frozen digest artifact: `attachments/arxiv-digest-20261208/digest.md` SHA-256 `e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4`
- Digest ledger line: 386

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
