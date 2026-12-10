---
type: paper
provenance: external-literature
paper_id: PPR-DOI-6D33A6C04CCF86E5
title: "A Controlled Study of Decoding-Time Truthfulness Methods on Instruction-Tuned LLMs"
authors: ["Ao Sun"]
year: 2026
doi: "10.48550/arxiv.2606.12160"
doi_type: arxiv-repository-doi
arxiv: "2606.12160v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2606.12160"
latest_url: "https://arxiv.org/abs/2606.12160"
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
categories: ["cs.CL"]
primary_category: "cs.CL"
digest_date: 2026-12-03
digest_section: "Mechanistic interpretability"
digest_listing_type: Revision
digest_version_cell: v3
digest_priority: P1
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "4c203adcbc73d3f55f417b8d2956e83a35401bcfac9966ce34f761a64b9121bb"
datacite_json_sha256: "53c26e8e732fa617b5546e7948de4843b7757641a5ac9f7ffdc502f192863733"
arxiv_abs_html_sha256: "41f2c0c154a9ac59ddf00bf0d194dcc3f5facc155dcaa1e9635bf6df66e8980b"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# A Controlled Study of Decoding-Time Truthfulness Methods on Instruction-Tuned LLMs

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

- `Digest: November 30–December 3`; ledger line 292; section: Mechanistic interpretability; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **A Controlled Study of Decoding-Time Truthfulness Methods on Instruction-Tuned LLMs** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): Revision; v3; abstract; Wed listing
- `Digest: November 30–December 3` finding cell (verbatim): Audits 15 decoding-time truthfulness methods across 5 instruction-tuned models (1B-70B, baseline 61-76%) and 3 benchmarks under a six-control framework, showing that on full TruthfulQA (N=817) no token-level method yields statistically significant improvement and the best learned adapter scores -2.0 points below greedy (p=.23). Cross-benchmark checks on HaluEval QA and TriviaQA attribute prior inflated gains to five evaluation sensitivities, whereas single-pass chain-of-thought achieves +5.6-19pp. ([abstract](https://arxiv.org/abs/2606.12160))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Standout methodological audit for mechanistic steering, safety, and truthfulness post-training, demonstrating that base-model decoding gains disappear on instruction-tuned models under strict controls. Abstract-only: does not name the 5 models or 15 methods, per-method scores, or token/latency costs of chain-of-thought versus greedy decoding. ([abstract](https://arxiv.org/abs/2606.12160))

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

- Current record page: https://arxiv.org/abs/2606.12160
- Versioned PDF: https://arxiv.org/pdf/2606.12160v3
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-03.xml` (SHA-256 `4c203adcbc73d3f55f417b8d2956e83a35401bcfac9966ce34f761a64b9121bb`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2606.12160 (captured bytes SHA-256 `53c26e8e732fa617b5546e7948de4843b7757641a5ac9f7ffdc502f192863733`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2606.12160.html` (SHA-256 `41f2c0c154a9ac59ddf00bf0d194dcc3f5facc155dcaa1e9635bf6df66e8980b`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 292

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
