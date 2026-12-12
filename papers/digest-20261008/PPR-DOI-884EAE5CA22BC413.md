---
type: paper
provenance: external-literature
paper_id: PPR-DOI-884EAE5CA22BC413
title: "LM-X: Explainable Vision--Language--Action Modeling via Progress, Event, and Uncertainty Prediction"
authors: ["Jin Lou", "Zhiyuan Jing", "Xupeng Wang", "Andong Chen", "Xingdong Zhu", "Yuexuan Li", "Yuan Xu", "Zhijie Zhu", "Yingwei Ji", "Wenpeng Nie", "Renxing Feng", "Liangliang Chen", "Ying Chu", "Jingyi Li", "Jinyan Liu", "Zhiqi Song", "Jingxuan Zhu", "Jidong Zhang", "Yufei Liu", "Boyang Xing", "Lei Jiang", "Yan Cui", "Hongming Li", "Yuchen Zhu"]
year: 2026
doi: "10.48550/arxiv.2608.25757"
doi_type: arxiv-repository-doi
arxiv: "2608.25757v5"
arxiv_version: v5
url: "https://doi.org/10.48550/arxiv.2608.25757"
latest_url: "https://arxiv.org/abs/2608.25757"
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
categories: ["cs.RO", "cs.LG"]
primary_category: "cs.RO"
digest_date: October 7–8
digest_section: "Persistent memory, embodied intelligence, and benchmarks"
digest_listing_type: Revision
digest_version_cell: v5
digest_priority: P1
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147"
arxiv_api_bytes_sha256: "956b177031592817cb7784254e43c565b773d973a5a3a0f81f84b4229a1eacd3"
datacite_json_sha256: "9cf6971807b7aee9aa48ee2ab0190ad78aa659cfd4b15c2940f8dbc5787b4fd8"
arxiv_abs_html_sha256: "160b8a57dd425aaa557fe87af76f2cbfa89b9a03fcad5c5a6a376bdb6f630656"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261008
digest_source: "[[syntheses/digest-20261008/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007-20261008|October 7–8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261008, metadata-only]
---

# LM-X: Explainable Vision--Language--Action Modeling via Progress, Event, and Uncertainty Prediction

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

- `Digest: October 7–8`; ledger line 319; section: Persistent memory, embodied intelligence, and benchmarks; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: October 7–8` paper/priority cell (verbatim): **LM-X: Explainable Vision--Language--Action Modeling via Progress, Event, and Uncertainty Prediction** · P1
- `Digest: October 7–8` status/evidence cell (verbatim): Revision; v5; abstract; Fri listing
- `Digest: October 7–8` finding cell (verbatim): LM-X jointly pretrains three directly supervised online signals (return-to-go, event-to-go, and heteroscedastic action-flow variance) alongside control, pretrained on more than 20,000 hours of heterogeneous real-robot trajectories including over 1,000 hours of failed rollouts. It achieves 74.1% success on 50 randomized-hard RoboTwin2.0 tasks and 73.5% on seven real-robot tasks, compared with 55.4% and 50.7% for GR00T N1.7. ([abstract](https://arxiv.org/abs/2608.25757))
- `Digest: October 7–8` relevance and boundary cell (verbatim): A direct comparator to GR00T N1.7 with jointly pretrained progress, event and uncertainty signals and a large failed-rollout corpus is relevant to 9D's VLA and failure-aware learning programs. Abstract-only: no seed counts or matched-compute statement, and the failure-warning claim is not quantified. ([abstract](https://arxiv.org/abs/2608.25757))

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

- Current record page: https://arxiv.org/abs/2608.25757
- Versioned PDF: https://arxiv.org/pdf/2608.25757v5
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-10.xml` (SHA-256 `956b177031592817cb7784254e43c565b773d973a5a3a0f81f84b4229a1eacd3`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2608.25757 (captured bytes SHA-256 `9cf6971807b7aee9aa48ee2ab0190ad78aa659cfd4b15c2940f8dbc5787b4fd8`)
- Frozen digest artifact: `attachments/arxiv-digest-20261008/digest.md` SHA-256 `0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147`
- Digest ledger line: 319

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

