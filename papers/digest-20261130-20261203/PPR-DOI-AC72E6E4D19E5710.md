---
type: paper
provenance: external-literature
paper_id: PPR-DOI-AC72E6E4D19E5710
title: "Language Models Can Manufacture and Scale Looped Transformers via Weight Rewriting"
authors: ["Jiajun Fan", "Ziwen Wang", "Neil He", "Changyi Yang", "Qinglong Zheng", "Andy Mao", "Xi Zhu", "Zetian Li", "Tong Wei", "Xianrui Zhong", "Xizheng Yu", "Kaiqu Liang", "Ruihan Guo", "Chaoran Cheng", "Yanchuan Tang", "Zhenyu Zhang", "Xu Huang", "Ge Liu"]
year: 2026
doi: "10.48550/arxiv.2611.38273"
doi_type: arxiv-repository-doi
arxiv: "2611.38273v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.38273"
latest_url: "https://arxiv.org/abs/2611.38273"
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
categories: ["cs.AI"]
primary_category: "cs.AI"
digest_date: 2026-12-03
digest_section: "Mechanistic interpretability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "74feb5231198c5d933eaeb6590ccd3996ed7b2061c91f59717c32e9efac7c555"
datacite_json_sha256: "f4b5334a103583f37b3a129ef39e268a681a120725cb098912d7738d9f357834"
arxiv_abs_html_sha256: "5190c8db65207f2eb65b1e5fa79d1cea4876c172cb7773c04c3b0d1217f3cb10"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Language Models Can Manufacture and Scale Looped Transformers via Weight Rewriting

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

- `Digest: November 30–December 3`; ledger line 365; section: Mechanistic interpretability; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Language Models Can Manufacture and Scale Looped Transformers via Weight Rewriting** · P2
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: November 30–December 3` finding cell (verbatim): In Altum, a language model agent inspects a looped Ouro transformer's weights under a forward-pass budget on practice problems and pairs uniform gain scaling with a small readout edit on five hesitation tokens ('Wait', 'Hmm') without retraining or extra compute per token. On held-out grade-school and competition math, the modified model beats the original at every reported loop count and practice-tuned gain scaling up to twelve loops, with relative gains scaling from 6% at three loops to 72% at sixteen. ([abstract](https://arxiv.org/abs/2611.38273))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Demonstrates training-free weight-space editing unlocking deeper test-time recurrence in looped Transformers by suppressing hesitation loops. Abstract-only: omits Ouro model scale, forward-pass budget, absolute baseline accuracies, and whether simple decoding-only or logit-bias controls reproduce the gain. ([abstract](https://arxiv.org/abs/2611.38273))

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

- Current record page: https://arxiv.org/abs/2611.38273
- Versioned PDF: https://arxiv.org/pdf/2611.38273v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-11.xml` (SHA-256 `74feb5231198c5d933eaeb6590ccd3996ed7b2061c91f59717c32e9efac7c555`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.38273 (captured bytes SHA-256 `f4b5334a103583f37b3a129ef39e268a681a120725cb098912d7738d9f357834`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.38273.html` (SHA-256 `5190c8db65207f2eb65b1e5fa79d1cea4876c172cb7773c04c3b0d1217f3cb10`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 365

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
