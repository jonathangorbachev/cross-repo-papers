---
type: paper
provenance: external-literature
paper_id: PPR-DOI-957FB6BDA41826E8
title: "Locating Visual Information in Hybrid Linear-Attention Vision-Language Models: Training-Free Interventions on the KV Cache, Recurrent State and Convolution Cache"
authors: ["Minseok Shin"]
year: 2026
doi: "10.48550/arxiv.2612.08134"
doi_type: arxiv-repository-doi
arxiv: "2612.08134v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.08134"
latest_url: "https://arxiv.org/abs/2612.08134"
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
categories: ["cs.CV", "cs.CL", "cs.LG"]
primary_category: "cs.CV"
digest_date: 2026-12-08
digest_section: "Mechanistic interpretability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: true
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4"
arxiv_api_bytes_sha256: "7c24452eaf77977836e9e38825cf1727887d6bf84ee015957e90ff47a5c8657f"
datacite_json_sha256: "17b78a683cf05e58aef88848db13f5a5e9d7f8c2a2f7977ef4da871969d58a48"
arxiv_abs_html_sha256: "214493fdf695eb40690016270379782fc709908fad6f396c4abe6e54eac841da"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261208
digest_source: "[[syntheses/digest-20261208/SYN-ALL-TOPICS-ARXIV-DIGEST-20261208|December 8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261208, metadata-only]
---

# Locating Visual Information in Hybrid Linear-Attention Vision-Language Models: Training-Free Interventions on the KV Cache, Recurrent State and Convolution Cache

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

- `Digest: December 8`; ledger line 245; section: Mechanistic interpretability; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: true
- `Digest: December 8` paper/priority cell (verbatim): **Locating Visual Information in Hybrid Linear-Attention Vision-Language Models: Training-Free Interventions on the KV Cache, Recurrent State and Convolution Cache** · P1 †
- `Digest: December 8` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: December 8` finding cell (verbatim): On Qwen3.5-0.8B across DocVQA, ChartQA, TextVQA, and POPE, removing visual KV-cache rows leaves at most 7% of the image's accuracy gain on the three reading tasks and 53% on POPE, whereas zeroing the recurrent state leaves 66-97% (33-69% if the convolution cache is also cleared), and 4-bit KV plus 6-bit recurrent quantization retains 96-101% of the gain at a 4.6-5.0x smaller simulated cache (versus 31-48% for keeping a quarter of tokens at 16 bits). A 100-sample check on Qwen3.5-4B replicates the KV dominance on reading tasks (at most 6% gain retained without visual KV rows). ([abstract](https://arxiv.org/abs/2612.08134))
- `Digest: December 8` relevance and boundary cell (verbatim): Directly informs mechanistic localization and KV-compression design for hybrid linear/softmax-attention VLMs, showing visual content lives primarily in softmax KV rows rather than recurrent state while highlighting an answer-formatting side effect of zeroing recurrent state. Abstract-only: tests only two model sizes (with Qwen3.5-4B limited to 100 samples) and simulated rather than wall-clock cache compression. ([abstract](https://arxiv.org/abs/2612.08134))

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

- Current record page: https://arxiv.org/abs/2612.08134
- Versioned PDF: https://arxiv.org/pdf/2612.08134v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261208/arxiv/batch-03.xml` (SHA-256 `7c24452eaf77977836e9e38825cf1727887d6bf84ee015957e90ff47a5c8657f`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.08134 (captured bytes SHA-256 `17b78a683cf05e58aef88848db13f5a5e9d7f8c2a2f7977ef4da871969d58a48`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261208/abs/2612.08134.html` (SHA-256 `214493fdf695eb40690016270379782fc709908fad6f396c4abe6e54eac841da`)
- Frozen digest artifact: `attachments/arxiv-digest-20261208/digest.md` SHA-256 `e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4`
- Digest ledger line: 245

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
