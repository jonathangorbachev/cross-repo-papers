---
type: paper
provenance: external-literature
paper_id: PPR-DOI-E5BA5ECE4A41B8ED
title: "The KL Divergence Is Never Negative, Except in PyTorch"
authors: ["Zhen Yang", "Wei Tang", "Chu Chen", "Rui Qian", "Jeonseong Kim", "Yixuan Chen", "Jean-Michel Morel", "Fan Yang", "Kangning Cui"]
year: 2026
doi: "10.48550/arxiv.2611.30835"
doi_type: arxiv-repository-doi
arxiv: "2611.30835v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2611.30835"
latest_url: "https://arxiv.org/abs/2611.30835"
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
digest_section: "Broader very interesting machine learning"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: true
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4"
arxiv_api_bytes_sha256: "7c24452eaf77977836e9e38825cf1727887d6bf84ee015957e90ff47a5c8657f"
datacite_json_sha256: "934d316ab51918537ec1e29ae3a0b7f8d1366ac5d0d858f698dfca6bfce37ad0"
arxiv_abs_html_sha256: "642e9c67c3ae019999abff65c454818f8c500dfe85f609e5b4d3be2546605b51"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261208
digest_source: "[[syntheses/digest-20261208/SYN-ALL-TOPICS-ARXIV-DIGEST-20261208|December 8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261208, metadata-only]
---

# The KL Divergence Is Never Negative, Except in PyTorch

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

- `Digest: December 8`; ledger line 369; section: Broader very interesting machine learning; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 8` paper/priority cell (verbatim): **The KL Divergence Is Never Negative, Except in PyTorch** · P1
- `Digest: December 8` status/evidence cell (verbatim): Revision; v2; abstract; Tue listing; prior digest
- `Digest: December 8` finding cell (verbatim): Auditing 8.5 million inputs across 18 closed-form KL families and F.kl_div reveals over 85% of FP32 scalar outputs suffer at least 1% relative error near KL 10^(-7) (FP16: 10^(-3)) with about 30% turning negative, and higher-precision formula evaluation still leaves 7-51% of FP32 values wrong in 22 of 23 configurations. Stable closed-form decompositions, compensated arithmetic, and analytic gradients eliminate over 97% of significant errors (covering 7.2 million closed-form samples and 567 million F.kl_div components), fixing identical-start distillation disagreements (up to 97% top-1) and 19-59% of GPT-2 circuit edge-score errors. ([abstract](https://arxiv.org/abs/2611.30835))
- `Digest: December 8` relevance and boundary cell (verbatim): Directly impacts KL-based RL/distillation, quantized layer diagnostics, and mechanistic interpretability circuit scoring that compare nearby distributions in PyTorch. Abstract-only: omits runtime and memory overhead of compensated arithmetic and experimental details of the quantized-LLM and GPT-2 setups. ([abstract](https://arxiv.org/abs/2611.30835))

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

- Current record page: https://arxiv.org/abs/2611.30835
- Versioned PDF: https://arxiv.org/pdf/2611.30835v2
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261208/arxiv/batch-03.xml` (SHA-256 `7c24452eaf77977836e9e38825cf1727887d6bf84ee015957e90ff47a5c8657f`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.30835 (captured bytes SHA-256 `934d316ab51918537ec1e29ae3a0b7f8d1366ac5d0d858f698dfca6bfce37ad0`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261208/abs/2611.30835.html` (SHA-256 `642e9c67c3ae019999abff65c454818f8c500dfe85f609e5b4d3be2546605b51`)
- Frozen digest artifact: `attachments/arxiv-digest-20261208/digest.md` SHA-256 `e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4`
- Digest ledger line: 369

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
