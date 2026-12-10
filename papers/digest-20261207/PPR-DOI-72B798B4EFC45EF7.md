---
type: paper
provenance: external-literature
paper_id: PPR-DOI-72B798B4EFC45EF7
title: "Rethinking Text-First Pretraining for Audio Language Models"
authors: ["Joosung Lee", "Shukjae Choi", "Cheonbok Park", "Shinyoung Joo", "Hwiyeol Jo", "Soyoon Kim", "Joonsuk Park", "Jeonghoon Kim"]
year: 2026
doi: "10.48550/arxiv.2612.06721"
doi_type: arxiv-repository-doi
arxiv: "2612.06721v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.06721"
latest_url: "https://arxiv.org/abs/2612.06721"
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
categories: ["cs.SD", "cs.AI", "cs.CL"]
primary_category: "cs.SD"
digest_date: 2026-12-07
digest_section: "Mid-training"
digest_listing_type: Cross-list
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "eaa0c733b5d8db0b65d23463b783c5192748a33be5af6a833a2e3fb6e7181e02"
arxiv_api_bytes_sha256: "6e219904dda2722509bb23ef280299e01b41485126a3d23ae4a8497a2ae100df"
datacite_json_sha256: "9198967de81cb4feee57b2e750a2065d22d306027368fdac79e61335a122a417"
arxiv_abs_html_sha256: "e3a3d7483541fad0b9b61cbdeee25432772717d27710ca8dcafeb84f87553f48"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261207
digest_source: "[[syntheses/digest-20261207/SYN-ALL-TOPICS-ARXIV-DIGEST-20261207|December 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261207, metadata-only]
---

# Rethinking Text-First Pretraining for Audio Language Models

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

- `Digest: December 7`; ledger line 180; section: Mid-training; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 7` paper/priority cell (verbatim): **Rethinking Text-First Pretraining for Audio Language Models** · P2
- `Digest: December 7` status/evidence cell (verbatim): Cross-list; v1; abstract; Mon listing
- `Digest: December 7` finding cell (verbatim): Under matched end-to-end training budgets, cumulative text-audio allocations, data sources, and decoder-only architectures, joint text-audio pretraining from scratch (SPT) generally achieves a better text-audio capability balance than text-first continued pretraining (CPT). The advantage extends to a Mixture-of-Experts architecture and a speech-generation objective and persists after supervised fine-tuning on speech question answering, implicating objective timing rather than text replay alone despite cross-modal interference. ([abstract](https://arxiv.org/abs/2612.06721))
- `Digest: December 7` relevance and boundary cell (verbatim): Directly informs multimodal pretraining and mid-training curriculum design by challenging the standard text-first continued-pretraining recipe under controlled budget parity. Abstract-only: reports no model parameter counts, token budgets, mixture ratios, dataset names, or quantitative text and audio benchmark deltas. ([abstract](https://arxiv.org/abs/2612.06721))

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

- Current record page: https://arxiv.org/abs/2612.06721
- Versioned PDF: https://arxiv.org/pdf/2612.06721v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261207/arxiv/batch-02.xml` (SHA-256 `6e219904dda2722509bb23ef280299e01b41485126a3d23ae4a8497a2ae100df`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.06721 (captured bytes SHA-256 `9198967de81cb4feee57b2e750a2065d22d306027368fdac79e61335a122a417`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261207/abs/2612.06721.html` (SHA-256 `e3a3d7483541fad0b9b61cbdeee25432772717d27710ca8dcafeb84f87553f48`)
- Frozen digest artifact: `attachments/arxiv-digest-20261207/digest.md` SHA-256 `eaa0c733b5d8db0b65d23463b783c5192748a33be5af6a833a2e3fb6e7181e02`
- Digest ledger line: 180

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
