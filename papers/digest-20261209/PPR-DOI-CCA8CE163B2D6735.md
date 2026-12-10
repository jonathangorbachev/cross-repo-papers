---
type: paper
provenance: external-literature
paper_id: PPR-DOI-CCA8CE163B2D6735
title: "The Scratchpad Complexity of Autoregressive Multiplication with Hard Attention"
authors: ["Kundan Baliga", "Ryan Kim"]
year: 2026
doi: "10.48550/arxiv.2611.35367"
doi_type: arxiv-repository-doi
arxiv: "2611.35367v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2611.35367"
latest_url: "https://arxiv.org/abs/2611.35367"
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
categories: ["cs.CC", "cs.LG"]
primary_category: "cs.CC"
digest_date: 2026-12-09
digest_section: "Broader very interesting machine learning"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e"
arxiv_api_bytes_sha256: "58abd8041fd375941b9030999fa87603a8fc4dfd94ee764bd46f294d42b3ed1a"
datacite_json_sha256: "b7154d98c8bd7174a8c240f12617ed6d54f357ff629769f827b2c2ffce939cc4"
arxiv_abs_html_sha256: "cb59457efaaa54d3e1b4e9ec58e0f7f538db7d73842bd798f7ddbc58e6731f6a"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261209
digest_source: "[[syntheses/digest-20261209/SYN-ALL-TOPICS-ARXIV-DIGEST-20261209|December 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261209, metadata-only]
---

# The Scratchpad Complexity of Autoregressive Multiplication with Hard Attention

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

- `Digest: December 9`; ledger line 255; section: Broader very interesting machine learning; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 9` paper/priority cell (verbatim): **The Scratchpad Complexity of Autoregressive Multiplication with Hard Attention** · P2
- `Digest: December 9` status/evidence cell (verbatim): Revision; v2; abstract; Wed listing
- `Digest: December 9` finding cell (verbatim): Proves that fixed-depth, fixed-head causal decoders with top-k hard attention require linear scratchpad length to multiply two uniform N-bit integers with non-negligible probability—holding for full 2N-bit generation in either digit order, any finite per-length vocabulary, and a small linear edit budget—while a one-layer, one-head packed FFT achieves linear scratchpad with O(N) vocabulary and constant hidden dimension. Resolves the true-prefix conjecture by showing that for N >= 2 and T <= N, the T-th most-significant product bit has correlation at most 2^{-Ω(T)} with any parity of earlier product bits times bounded separate operand functions. ([abstract](https://arxiv.org/abs/2611.35367))
- `Digest: December 9` relevance and boundary cell (verbatim): Provides a sharp theoretical separation for autoregressive scratchpad expressivity, resolving a named conjecture with a minimal one-layer, one-head constructive upper bound. Abstract-only: purely asymptotic hard-attention bounds, leaving hidden constants, softmax attention behavior, and empirical trainability unestablished. ([abstract](https://arxiv.org/abs/2611.35367))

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

- Current record page: https://arxiv.org/abs/2611.35367
- Versioned PDF: https://arxiv.org/pdf/2611.35367v2
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261209/arxiv/batch-01.xml` (SHA-256 `58abd8041fd375941b9030999fa87603a8fc4dfd94ee764bd46f294d42b3ed1a`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.35367 (captured bytes SHA-256 `b7154d98c8bd7174a8c240f12617ed6d54f357ff629769f827b2c2ffce939cc4`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261209/abs/2611.35367.html` (SHA-256 `cb59457efaaa54d3e1b4e9ec58e0f7f538db7d73842bd798f7ddbc58e6731f6a`)
- Frozen digest artifact: `attachments/arxiv-digest-20261209/digest.md` SHA-256 `d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e`
- Digest ledger line: 255

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
