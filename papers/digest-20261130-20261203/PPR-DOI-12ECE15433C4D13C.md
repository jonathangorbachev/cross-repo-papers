---
type: paper
provenance: external-literature
paper_id: PPR-DOI-12ECE15433C4D13C
title: "Paintscope: Every Layer Holds a Picture"
authors: ["Gong Cheng", "Minfeng Qi", "ZhengHao Fang", "Congcong Zhu", "Tianqing Zhu", "Wanlei Zhou"]
year: 2026
doi: "10.48550/arxiv.2612.01558"
doi_type: arxiv-repository-doi
arxiv: "2612.01558v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.01558"
latest_url: "https://arxiv.org/abs/2612.01558"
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
categories: ["cs.CV", "cs.AI"]
primary_category: "cs.CV"
digest_date: 2026-12-03
digest_section: "Mechanistic interpretability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "d1889fadef9820ef19a89ecfce0c1d08673c0236db8c83dfd0d4a2e6cdaf3335"
datacite_json_sha256: "8b914f64ec1242c16b445d1baae85fd24739453febad031720c85dc468769411"
arxiv_abs_html_sha256: "f5a3edcca59449218d69fecbb7bc24b4a8a56c66d9324840cf0f4c6dce90afdc"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Paintscope: Every Layer Holds a Picture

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

- `Digest: November 30–December 3`; ledger line 379; section: Mechanistic interpretability; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Paintscope: Every Layer Holds a Picture** · P2
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; abstract; Wed listing
- `Digest: November 30–December 3` finding cell (verbatim): Paintscope inspects sub-verbal VLM representations without training by restricting source attention to the first l layers while running remaining layers on the final-layer manifold of a weight-sharing image generator, revealing a coarse-to-fine progression from scene gist and objects to colour and text across eight VLMs and abrupt subject flips once visual evidence overtakes the l=0 prior. Drawing and naming co-emerge at middle depths—86% of painted source objects are named in complete descriptions—while recovering unmentioned objects and supporting region- and word-level causal localization. ([abstract](https://arxiv.org/abs/2612.01558))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Novel training-free mechanistic interpretability lens exposing how visual concepts emerge and compete with generator priors across VLM depth. Abstract-only: omits the names and scales of the eight VLMs, dataset identity, caption baseline details for the 86% figure, and quantitative localization scores. ([abstract](https://arxiv.org/abs/2612.01558))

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

- Current record page: https://arxiv.org/abs/2612.01558
- Versioned PDF: https://arxiv.org/pdf/2612.01558v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-19.xml` (SHA-256 `d1889fadef9820ef19a89ecfce0c1d08673c0236db8c83dfd0d4a2e6cdaf3335`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.01558 (captured bytes SHA-256 `8b914f64ec1242c16b445d1baae85fd24739453febad031720c85dc468769411`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2612.01558.html` (SHA-256 `f5a3edcca59449218d69fecbb7bc24b4a8a56c66d9324840cf0f4c6dce90afdc`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 379

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
