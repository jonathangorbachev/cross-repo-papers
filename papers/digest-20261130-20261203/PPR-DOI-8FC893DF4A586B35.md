---
type: paper
provenance: external-literature
paper_id: PPR-DOI-8FC893DF4A586B35
title: "SimCT: Recovering Lost Supervision for Cross-Tokenizer On-Policy Distillation"
authors: ["Jie Sun", "Mao Zheng", "Mingyang Song", "Qiyong Zhong", "Yilin Cheng", "Bichuan Feng", "Pengfei Liu", "Junfeng Fang", "Xiang Wang"]
year: 2026
doi: "10.48550/arxiv.2605.07711"
doi_type: arxiv-repository-doi
arxiv: "2605.07711v5"
arxiv_version: v5
url: "https://doi.org/10.48550/arxiv.2605.07711"
latest_url: "https://arxiv.org/abs/2605.07711"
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
digest_section: "Post-training"
digest_listing_type: Revision
digest_version_cell: v5
digest_priority: P2
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "efb9113d975924bdb58a4cb4c0639393d868226779a36a62bd9bccf8a00ff709"
datacite_json_sha256: "06099dad499eff0620a615a210f053b1772439ae734f4cdcf33e69635402be2f"
arxiv_abs_html_sha256: "c65e17bf7e812e06da63e684e711262d5ed4b143e31c28746dfa15682bae2205"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# SimCT: Recovering Lost Supervision for Cross-Tokenizer On-Policy Distillation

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

- `Digest: November 30–December 3`; ledger line 233; section: Post-training; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **SimCT: Recovering Lost Supervision for Cross-Tokenizer On-Policy Distillation** · P2
- `Digest: November 30–December 3` status/evidence cell (verbatim): Revision; v5; abstract; Mon listing
- `Digest: November 30–December 3` finding cell (verbatim): SimCT extends cross-tokenizer on-policy distillation without altering the OPD loss form by comparing teacher and student over short jointly tokenizable multi-token continuations alongside shared tokens. Across three heterogeneous teacher-student pairs on mathematical reasoning and code-generation benchmarks, it consistently improves over shared-vocabulary OPD and representative cross-tokenizer baselines. ([abstract](https://arxiv.org/abs/2605.07711))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Addresses supervision loss in post-training distillation across distinct model families and tokenizers. Abstract-only: reports no quantitative effect sizes, specific model pairs, benchmark names, or compute overhead from multi-token continuation scoring. ([abstract](https://arxiv.org/abs/2605.07711))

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

- Current record page: https://arxiv.org/abs/2605.07711
- Versioned PDF: https://arxiv.org/pdf/2605.07711v5
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-01.xml` (SHA-256 `efb9113d975924bdb58a4cb4c0639393d868226779a36a62bd9bccf8a00ff709`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2605.07711 (captured bytes SHA-256 `06099dad499eff0620a615a210f053b1772439ae734f4cdcf33e69635402be2f`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2605.07711.html` (SHA-256 `c65e17bf7e812e06da63e684e711262d5ed4b143e31c28746dfa15682bae2205`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 233

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
