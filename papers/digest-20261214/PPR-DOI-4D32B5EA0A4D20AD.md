---
type: paper
provenance: external-literature
paper_id: PPR-DOI-4D32B5EA0A4D20AD
title: "DSALT: Sparse Attention with Adaptive Windows and Content-Selected Landmarks"
authors: ["Leonardo Cofone"]
year: 2026
doi: "10.48550/arxiv.2612.17467"
doi_type: arxiv-repository-doi
arxiv: "2612.17467v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.17467"
latest_url: "https://arxiv.org/abs/2612.17467"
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
categories: ["cs.CL", "cs.LG"]
primary_category: "cs.CL"
digest_date: 2026-12-14
digest_section: "Pre-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: true
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "a9f4f5f56ace7433e722353d52bb1497e1cff0d999b56c65f7bc7079aa40d14c"
arxiv_api_bytes_sha256: "4d33ea8610781c392bcadda6977a60edd60c8f2ac14b8d12c9042a42cb33058c"
datacite_json_sha256: "4974dee6c190d6f99b3d4a76a5ade271282d6875c7bdbad94cf60ee643bcd5cf"
arxiv_abs_html_sha256: "ecf68b4374f4afb55d559439c2306397407330f8fdbfe356e14c8c340e67c7d3"
metadata_verified_on: 2026-12-14
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261214
digest_source: "[[syntheses/digest-20261214/SYN-ALL-TOPICS-ARXIV-DIGEST-20261214|December 14 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261214, metadata-only]
---

# DSALT: Sparse Attention with Adaptive Windows and Content-Selected Landmarks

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

- `Digest: December 14`; ledger line 100; section: Pre-training; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: true
- `Digest: December 14` paper/priority cell (verbatim): **DSALT: Sparse Attention with Adaptive Windows and Content-Selected Landmarks** · P1 †
- `Digest: December 14` status/evidence cell (verbatim): New; v1; abstract; Mon listing
- `Digest: December 14` finding cell (verbatim): Measures dense-attention contraction via the Dobrushin coefficient rho (mean 0.766 +/- 0.004 over 48 layers) and proposes DSALT, combining a predicted-size local window with norm-selected distant landmarks at O((w+k)d) per-token cost to keep rho >= 0.955 in every layer while remaining sensitive to distant-context replacement. Compared with dense, sliding-window, and fixed-stride sparse baselines trained from scratch at 4096 tokens (up to 48 layers, three seeds on the deepest) and grafted into Qwen2.5-3B, DSALT costs 1 to 3% in perplexity at 4096 tokens and on the 48-layer model (with causal landmark selection, within 2.3% of the whole-sequence selection used for latencies) reaches 23.9 perplexity at 131,072 tokens vs. 79.6 for dense (24.3 vs. 25.8 sliding window, 30.0 sparse Transformer, 86.3 dense on the shared seed), running 3.6 to 7.3x faster than FlashAttention at 131,072 tokens and 1.1 to 2.5x slower at 4096 tokens. ([abstract](https://arxiv.org/abs/2612.17467))
- `Digest: December 14` relevance and boundary cell (verbatim): Strongly relevant to architecture/pre-training and model dynamics by pairing Dobrushin contraction analysis with controlled long-context extrapolation and FlashAttention speedups. Abstract-only: omits pre-training corpus details, Qwen2.5-3B grafting metrics, downstream task evaluations beyond perplexity, and absolute memory figures. ([abstract](https://arxiv.org/abs/2612.17467))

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

- Current record page: https://arxiv.org/abs/2612.17467
- Versioned PDF: https://arxiv.org/pdf/2612.17467v1
- Official export API batch bytes: `.cache/arxiv-digest-20261214/arxiv/batch-00.xml` (SHA-256 `4d33ea8610781c392bcadda6977a60edd60c8f2ac14b8d12c9042a42cb33058c`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.17467 (captured bytes SHA-256 `4974dee6c190d6f99b3d4a76a5ade271282d6875c7bdbad94cf60ee643bcd5cf`)
- Live abstract page capture: `.cache/arxiv-digest-20261214/abs/2612.17467.html` (SHA-256 `ecf68b4374f4afb55d559439c2306397407330f8fdbfe356e14c8c340e67c7d3`)
- Frozen digest artifact: `attachments/arxiv-digest-20261214/digest.md` SHA-256 `a9f4f5f56ace7433e722353d52bb1497e1cff0d999b56c65f7bc7079aa40d14c`
- Digest ledger line: 100

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
