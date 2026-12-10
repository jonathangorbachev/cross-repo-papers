---
type: paper
provenance: external-literature
paper_id: PPR-DOI-0F32F8DED138113B
title: "R-OPSD: Realizable On-Policy Self-Distillation for Diffusion Models"
authors: ["Cheng Wan", "Xiaoyan Cong", "Zhiqi Li", "Zhexiao Xiong", "Yiyang Fan", "Ajinkya Kale", "Qingyu Zhao", "Huijuan Huang"]
year: 2026
doi: "10.48550/arxiv.2612.09044"
doi_type: arxiv-repository-doi
arxiv: "2612.09044v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.09044"
latest_url: "https://arxiv.org/abs/2612.09044"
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
categories: ["cs.CV", "cs.LG"]
primary_category: "cs.CV"
digest_date: 2026-12-08
digest_section: "AI safety and alignment"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4"
arxiv_api_bytes_sha256: "cd55f06b78e7af9c2f30bc757a690d16588a8d5f4b782a89fa2861942684743f"
datacite_json_sha256: "beeb9b3f78de0403adb4384f82a975d71637037a13d96afa1a5ce87594f2ffe2"
arxiv_abs_html_sha256: "37966f4d1bbfbd1bb04ceb8e15a25551fecd1df17618986c99a92f0b6f281630"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261208
digest_source: "[[syntheses/digest-20261208/SYN-ALL-TOPICS-ARXIV-DIGEST-20261208|December 8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261208, metadata-only]
---

# R-OPSD: Realizable On-Policy Self-Distillation for Diffusion Models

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

- `Digest: December 8`; ledger line 329; section: AI safety and alignment; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 8` paper/priority cell (verbatim): **R-OPSD: Realizable On-Policy Self-Distillation for Diffusion Models** · P2
- `Digest: December 8` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: December 8` finding cell (verbatim): Diagnoses reward hacking in DiffusionOPSD—where 37-93% of final SD3.5-M images gain on the trained reward while losing on a held-out evaluator alongside a 16-pixel lattice—as taking Euclidean-ball latent steps rather than scaling the reward gradient by the frozen base model's posterior covariance. Across two backbones and six rewards, R-OPSD and R-OPSD+ hack fewer images than DiffusionOPSD at the same trained reward in 8 and 7 of 10 settings (a third fewer and half as many on PickScore with SD3.5-M), while keeping DiffusionOPSD's trained reward at 16% more time per update and scoring higher on held-out DeQA in nearly every setting. ([abstract](https://arxiv.org/abs/2612.09044))
- `Digest: December 8` relevance and boundary cell (verbatim): Directly addresses reward hacking and optimization geometry in post-training diffusion self-distillation with a tractable posterior-covariance estimator that avoids backpropagating through the base model. Abstract-only: omits the second backbone name, exact reward-model list, DeQA gain magnitudes, and sample or seed counts. ([abstract](https://arxiv.org/abs/2612.09044))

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

- Current record page: https://arxiv.org/abs/2612.09044
- Versioned PDF: https://arxiv.org/pdf/2612.09044v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261208/arxiv/batch-05.xml` (SHA-256 `cd55f06b78e7af9c2f30bc757a690d16588a8d5f4b782a89fa2861942684743f`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.09044 (captured bytes SHA-256 `beeb9b3f78de0403adb4384f82a975d71637037a13d96afa1a5ce87594f2ffe2`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261208/abs/2612.09044.html` (SHA-256 `37966f4d1bbfbd1bb04ceb8e15a25551fecd1df17618986c99a92f0b6f281630`)
- Frozen digest artifact: `attachments/arxiv-digest-20261208/digest.md` SHA-256 `e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4`
- Digest ledger line: 329

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
