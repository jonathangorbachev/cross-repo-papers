---
type: paper
provenance: external-literature
paper_id: PPR-DOI-4F102F4E5F79A1B2
title: "Being-M0.7: A Latent World-Action Model for Humanoid Robots"
authors: ["Junpeng Yue", "Boyuan Li", "Yuxuan Wang", "Zepeng Wang", "Yuhui Fu", "Feiyang Xie", "Yu Zhang", "Jing Zhang", "Xianqi Zhang", "Weibo Li", "Xiaofei Zheng", "Yuming Fang", "Jiangxing Wang", "Zongqing Lu"]
year: 2026
doi: "10.48550/arxiv.2610.11283"
doi_type: arxiv-repository-doi
arxiv: "2610.11283v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.11283"
latest_url: "https://arxiv.org/abs/2610.11283"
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
categories: ["cs.RO", "cs.CV", "cs.LG"]
primary_category: "cs.RO"
digest_date: October 7–8
digest_section: "Persistent memory, embodied intelligence, and benchmarks"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147"
arxiv_api_bytes_sha256: "6b3627afd1d7a87b711f5be37e9193d9a5723fdeec657498c25c04a364b3bae7"
datacite_json_sha256: "69e90c48a627620c27f0f8c0803ab2a624253573f33f20d6363ff8d05a0ed933"
arxiv_abs_html_sha256: "6e34448a24c5fc0f0d351008aa57c768d914aa63cdf7c9960e046efdae6a9b02"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261008
digest_source: "[[syntheses/digest-20261008/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007-20261008|October 7–8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261008, metadata-only]
---

# Being-M0.7: A Latent World-Action Model for Humanoid Robots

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

- `Digest: October 7–8`; ledger line 363; section: Persistent memory, embodied intelligence, and benchmarks; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: October 7–8` paper/priority cell (verbatim): **Being-M0.7: A Latent World-Action Model for Humanoid Robots** · P2
- `Digest: October 7–8` status/evidence cell (verbatim): New; v1; abstract; Fri listing
- `Digest: October 7–8` finding cell (verbatim): Abstract-only: Being-M0.7 is a latent world-action model that transfers visual-motion priors from mixed-modality human data to humanoid control through pre-training, robot mid-training and action post-training, curating a corpus from more than 10,000 hours of raw human-centric data (video-only, motion-only and paired video-motion streams). Joint prediction of future latent visual states and motion is reported to encode future kinematics, and during action post-training an action expert combines visual predictive representations from the frozen, adapted prior with current images and proprioception via gated cross-attention; the model achieves the highest aggregate success rate among the compared baselines on SIMPLE and matches the strongest baseline on real-world Unitree G1 loco-manipulation tasks. ([abstract](https://arxiv.org/abs/2610.11283))
- `Digest: October 7–8` relevance and boundary cell (verbatim): Relevant to world-action models and to whether large-scale human video/motion data can supply missing robot demonstrations for humanoid control. Abstract-only: no success numbers, baseline list or compute matching are given, and the predictive-context pathway is not ablated, so the source of the reported advantage is unestablished. ([abstract](https://arxiv.org/abs/2610.11283))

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

- Current record page: https://arxiv.org/abs/2610.11283
- Versioned PDF: https://arxiv.org/pdf/2610.11283v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-19.xml` (SHA-256 `6b3627afd1d7a87b711f5be37e9193d9a5723fdeec657498c25c04a364b3bae7`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.11283 (captured bytes SHA-256 `69e90c48a627620c27f0f8c0803ab2a624253573f33f20d6363ff8d05a0ed933`)
- Frozen digest artifact: `attachments/arxiv-digest-20261008/digest.md` SHA-256 `0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147`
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

