---
type: paper
provenance: external-literature
paper_id: PPR-DOI-6F6EF4D7BC229E3E
title: "ForeAct: Geometry-Guided Action Learning from World Representations"
authors: ["Wei Lu", "Jiaxi Zhang", "Yunheng Wang", "Taowen Wang", "Yuetong Fang", "Zhenhui Zhang", "Shuning Zhang", "Zizhao Yuan", "Yixiao Feng", "Zecui Zeng", "Renjing Xu"]
year: 2026
doi: "10.48550/arxiv.2611.11500"
doi_type: arxiv-repository-doi
arxiv: "2611.11500v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.11500"
latest_url: "https://arxiv.org/abs/2611.11500"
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
categories: ["cs.CV", "cs.RO"]
primary_category: "cs.CV"
digest_date: 2026-11-10
digest_section: "Persistent memory, embodied intelligence, and benchmarks"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "ba2d30e8ab219e4164c38fbb2c159c61cdada4e672f6f747a21ade491e4afc45"
datacite_json_sha256: "1afc4a52370fa32a02d89aa16b3d44ccc07c478c0485770b7e2d98e8ed76fe49"
arxiv_abs_html_sha256: "1e967c2b8b4e485a5960efcc859b4f4e252609e666b3187cd4d110b99c15840f"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# ForeAct: Geometry-Guided Action Learning from World Representations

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

- `Digest: November 10`; ledger line 264; section: Persistent memory, embodied intelligence, and benchmarks; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **ForeAct: Geometry-Guided Action Learning from World Representations** · P2
- `Digest: November 10` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: November 10` finding cell (verbatim): ForeAct reuses a pretrained video world model as a single-pass representation backbone, processing the clean latent of the current observation once instead of synthesizing future frames, and shapes that shared representation with learnable tokens supervised by next-frame relative depth whose geometry readout is removed at deployment. Without additional large-scale pretraining the authors report 96.6% average success on LIBERO, 63.5% on SimplerEnv-Bridge and 74.4% success across 90 real-world rollouts. ([abstract](https://arxiv.org/abs/2611.11500))
- `Digest: November 10` relevance and boundary cell (verbatim): It is a useful comparator for the claim that a video world model's latent already carries the spatial structure a policy needs, and its training-only depth readout is a clean case of an auxiliary signal shaping a representation without changing the deployment interface. Abstract-only: the abstract names no baseline and gives no variance, the real-world figure is an average over 90 rollouts with no stated success protocol, and nothing tests whether the future-aware representation is causally necessary rather than correlated with the backbone's pretraining. ([abstract](https://arxiv.org/abs/2611.11500))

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

- Current record page: https://arxiv.org/abs/2611.11500
- Versioned PDF: https://arxiv.org/pdf/2611.11500v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-23.xml` (SHA-256 `ba2d30e8ab219e4164c38fbb2c159c61cdada4e672f6f747a21ade491e4afc45`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.11500 (captured bytes SHA-256 `1afc4a52370fa32a02d89aa16b3d44ccc07c478c0485770b7e2d98e8ed76fe49`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 264

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

