---
type: paper
provenance: external-literature
paper_id: PPR-DOI-AE2071ABB381C371
title: "STEAM: Self-Supervised Temporal Ensemble Advantage Modeling for Real-World Robot Learning"
authors: ["Zhihao Liu", "Qiuyi Gu", "Yitao Wang", "Dongming Qiao", "Yixian Zhang", "Shuaihang Chen", "Liangzhi Shi", "Tianxing Zhou", "Zefang Huang", "Kang Chen", "Zhen Guo", "Quanlu Zhang", "Jincheng Yu", "Xiaodan Liang", "Guoliang Fan", "Yu Wang", "Feng Gao", "Xinlei Chen", "Chao Yu"]
year: 2026
doi: "10.48550/arxiv.2606.29834"
doi_type: arxiv-repository-doi
arxiv: "2606.29834v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2606.29834"
latest_url: "https://arxiv.org/abs/2606.29834"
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
categories: ["cs.RO"]
primary_category: "cs.RO"
digest_date: October 7–8
digest_section: "Persistent memory, embodied intelligence, and benchmarks"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P2
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147"
arxiv_api_bytes_sha256: "956b177031592817cb7784254e43c565b773d973a5a3a0f81f84b4229a1eacd3"
datacite_json_sha256: "8cecc43bdebc68c18e7f2c21409ff6cb2d436f90404605f14ccda775fd147a97"
arxiv_abs_html_sha256: "fcfa37123709e9b2b87a82d0ed45a1028af666ff9fac42ea0c76089e4377ed09"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261008
digest_source: "[[syntheses/digest-20261008/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007-20261008|October 7–8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261008, metadata-only]
---

# STEAM: Self-Supervised Temporal Ensemble Advantage Modeling for Real-World Robot Learning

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

- `Digest: October 7–8`; ledger line 337; section: Persistent memory, embodied intelligence, and benchmarks; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: October 7–8` paper/priority cell (verbatim): **STEAM: Self-Supervised Temporal Ensemble Advantage Modeling for Real-World Robot Learning** · P2
- `Digest: October 7–8` status/evidence cell (verbatim): Revision; v2; abstract; Fri listing
- `Digest: October 7–8` finding cell (verbatim): STEAM trains an ensemble of temporal-offset predictors on frame pairs within expert trajectories, using the normalized temporal offset as a self-supervised signal, and converts each predictor's distribution over offsets into a scalar advantage, taking the minimum across the ensemble to score mixed-quality rollout data conservatively. Across real-world bimanual towel folding, chip checkout, table clearing, and cola restocking, combining STEAM with CFGRL achieves the highest policy success rate on all four tasks, averaging 83.5% against 58.8% for the best baseline. ([abstract](https://arxiv.org/abs/2606.29834))
- `Digest: October 7–8` relevance and boundary cell (verbatim): A label-free, self-supervised scorer for mixed-quality robot rollout data is a direct comparator for 9D's robot demonstration/rollout curation. Abstract-only: it reports no size-matched random-subset control, seed counts, or evidence that its advantage predicts per-frame learning gain rather than filtering. ([abstract](https://arxiv.org/abs/2606.29834))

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

- Current record page: https://arxiv.org/abs/2606.29834
- Versioned PDF: https://arxiv.org/pdf/2606.29834v2
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-10.xml` (SHA-256 `956b177031592817cb7784254e43c565b773d973a5a3a0f81f84b4229a1eacd3`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2606.29834 (captured bytes SHA-256 `8cecc43bdebc68c18e7f2c21409ff6cb2d436f90404605f14ccda775fd147a97`)
- Frozen digest artifact: `attachments/arxiv-digest-20261008/digest.md` SHA-256 `0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147`
- Digest ledger line: 337

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

