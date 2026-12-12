---
type: paper
provenance: external-literature
paper_id: PPR-DOI-1A6E2FFDBC1C85B4
title: "Beyond Data Scaling: Representation-Centric Continued Pre-training for Vision-Language-Action Models"
authors: ["Senqiao Yang", "Chengyao Wang", "Yuxin Chen", "Zixuan Wang", "Longxiang Tang", "Haokun Gui", "Jinhui Ye", "Changsheng Lu", "Xiaoyang Wu", "Mingkang Zhu", "Pengguang Chen", "Shu Liu", "Zhuotao Tian", "Hengshuang Zhao", "Bei Yu", "Jiaya Jia"]
year: 2026
doi: "10.48550/arxiv.2608.27550"
doi_type: arxiv-repository-doi
arxiv: "2608.27550v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2608.27550"
latest_url: "https://arxiv.org/abs/2608.27550"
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
categories: ["cs.RO", "cs.CV"]
primary_category: "cs.RO"
digest_date: October 7
digest_section: "Persistent memory, embodied intelligence, and benchmarks"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P1
digest_dagger: true
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3"
arxiv_api_bytes_sha256: "5ab77234e4e6c886faa6e4fb1fd2d7f9de2434cc22b9d48e9eabe73cb666acd4"
datacite_json_sha256: "16d2645eb2ce1571be8f7cddf692ebe660054ed76dcfbc89b7f30f0f6112813e"
arxiv_abs_html_sha256: "bab4081f4d6d3a41002dac80676f0844c110506ba7923eda7a9c264b1bcf7b0b"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261007
digest_source: "[[syntheses/digest-20261007/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007|October 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261007, metadata-only]
---

# Beyond Data Scaling: Representation-Centric Continued Pre-training for Vision-Language-Action Models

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

- `Digest: October 7`; ledger line 363; section: Persistent memory, embodied intelligence, and benchmarks; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: true
- `Digest: October 7` paper/priority cell (verbatim): **Beyond Data Scaling: Representation-Centric Continued Pre-training for Vision-Language-Action Models** · P1 †
- `Digest: October 7` status/evidence cell (verbatim): Revision; v2; abstract
- `Digest: October 7` finding cell (verbatim): The authors introduce VLAct, a VLA-oriented VLM backbone continued-pre-trained on broad, heterogeneous, multi-embodiment robot data with VLM-prior preservation, multi-head continuous action co-supervision and a partially unified cross-embodiment action layout, and report 82.6% and 92.5% success on LIBERO-Plus and RoboTwin 2.0, ahead of ABot-M0 and LingBot-VLA, sixth place among all policies on RoboDojo while outperforming every designated world-action model entry, and success on unseen humanoid RoboCasa-GR1 with only 20% of downstream trajectories exceeding the full-data GR00T-N1.6 baseline, under a 16-GPU budget. ([abstract](https://arxiv.org/abs/2608.27550))
- `Digest: October 7` relevance and boundary cell (verbatim): It matters directly to the robot and data-value topics as a representation-centric alternative to data scaling: fixed robot-data budget, open-source data, and a 20%-trajectory result against a full-data GR00T-N1.6 baseline plus a comparison with LingBot-VLA. Abstract-only: finetuning protocol details, metric definitions, seeds and matched-compute conditions are unstated, so the data-efficiency claim cannot be separated from pretraining-data volume and compute differences. ([abstract](https://arxiv.org/abs/2608.27550))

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

- Current record page: https://arxiv.org/abs/2608.27550
- Versioned PDF: https://arxiv.org/pdf/2608.27550v2
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-01.xml` (SHA-256 `5ab77234e4e6c886faa6e4fb1fd2d7f9de2434cc22b9d48e9eabe73cb666acd4`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2608.27550 (captured bytes SHA-256 `16d2645eb2ce1571be8f7cddf692ebe660054ed76dcfbc89b7f30f0f6112813e`)
- Frozen digest artifact: `attachments/arxiv-digest-20261007/digest.md` SHA-256 `bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3`
- Digest ledger line: 363

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

