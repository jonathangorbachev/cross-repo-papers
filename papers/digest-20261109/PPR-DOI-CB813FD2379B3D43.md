---
type: paper
provenance: external-literature
paper_id: PPR-DOI-CB813FD2379B3D43
title: "Predictive Representation Learning for Manipulation via Streaming Egocentric 3D Hand Forecasting"
authors: ["Ruicong Liu", "Yifei Huang", "Liangyang Ouyang", "Caixin Kang", "Yoichi Sato"]
year: 2025
doi: "10.48550/arxiv.2511.18127"
doi_type: arxiv-repository-doi
arxiv: "2511.18127v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2511.18127"
latest_url: "https://arxiv.org/abs/2511.18127"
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
categories: ["cs.CV"]
primary_category: "cs.CV"
digest_date: 2026-11-09
digest_section: "Persistent memory, embodied intelligence, and benchmarks"
digest_listing_type: Revision
digest_version_cell: v3
digest_priority: P1
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c"
arxiv_api_bytes_sha256: "0938292880cdfb17990f15053c6adb7a4143c562ec73b016efbf2291436b7b03"
datacite_json_sha256: "5d41a1435d36f36913a1a9c20284149fcf9081803a2063df88b8d6b257d96c7a"
arxiv_abs_html_sha256: "a9920488dba9b69d640f01b3522c9c2d7a7042ef499f4810af2fc4f7ff863ea2"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261109
digest_source: "[[syntheses/digest-20261109/SYN-ALL-TOPICS-ARXIV-DIGEST-20261109|November 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261109, metadata-only]
---

# Predictive Representation Learning for Manipulation via Streaming Egocentric 3D Hand Forecasting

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

- `Digest: November 9`; ledger line 260; section: Persistent memory, embodied intelligence, and benchmarks; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 9` paper/priority cell (verbatim): **Predictive Representation Learning for Manipulation via Streaming Egocentric 3D Hand Forecasting** · P1
- `Digest: November 9` status/evidence cell (verbatim): Revision; v3; abstract; Mon listing
- `Digest: November 9` finding cell (verbatim): SFHand pretrains an embodied representation by autoregressively forecasting streaming egocentric 3D hand states, namely hand type, 2D bounding box, 3D pose and trajectory, from video and language instructions with an ROI-enhanced memory layer, and releases a dataset of 247K clips and 3.95M frames pairing synchronized 3D hand poses with fine-grained instructions. Transferred to manipulation control it reports state-of-the-art performance on simulation and real-world benchmarks with success-rate gains of up to 13.4%, and 35.8% lower ADE than baseline methods on 3D hand forecasting. ([abstract](https://arxiv.org/abs/2511.18127))
- `Digest: November 9` relevance and boundary cell (verbatim): This is a direct competitor to 9D's premise that the pretraining objective, not only the data volume, decides whether egocentric human video yields a usable manipulation representation, and it reports the downstream transfer that most representation papers omit. Abstract-only: it gives no size-matched comparison against perceptual or action-prediction pretraining, no per-benchmark breakdown, and no evidence that the gains survive a different robot embodiment or a smaller demonstration budget. ([abstract](https://arxiv.org/abs/2511.18127))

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

- Current record page: https://arxiv.org/abs/2511.18127
- Versioned PDF: https://arxiv.org/pdf/2511.18127v3
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-00.xml` (SHA-256 `0938292880cdfb17990f15053c6adb7a4143c562ec73b016efbf2291436b7b03`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2511.18127 (captured bytes SHA-256 `5d41a1435d36f36913a1a9c20284149fcf9081803a2063df88b8d6b257d96c7a`)
- Frozen digest artifact: `attachments/arxiv-digest-20261109/digest.md` SHA-256 `d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c`
- Digest ledger line: 260

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

