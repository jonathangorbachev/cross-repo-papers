---
type: paper
provenance: external-literature
paper_id: PPR-DOI-C83CCD2F3505D6B8
title: "Law of Large Numbers and Central Limit Theorem for Trained Compositional Networks"
authors: ["Ye Feng", "Jianfeng Lu"]
year: 2026
doi: "10.48550/arxiv.2612.13817"
doi_type: arxiv-repository-doi
arxiv: "2612.13817v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.13817"
latest_url: "https://arxiv.org/abs/2612.13817"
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
categories: ["stat.ML", "cs.LG", "math.PR"]
primary_category: "stat.ML"
digest_date: 2026-12-10
digest_section: "Model dynamics and physics"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P3
digest_dagger: true
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "c1b7f64dc7cdcec1ded9a97b8a6a5ca2f7fa8fd6fc2dc5d024ddb8d4d899241f"
arxiv_api_bytes_sha256: "ed841335a5cc5576ae0b6019f6445fe7c881feeb2f46c626bbf71257b4b20689"
datacite_json_sha256: "9f0ab23b2623ce0ef18d8febd18537b8b30e884bd7bb2cb808c1af885a2fff1b"
arxiv_abs_html_sha256: "8a4db2b07ef2bcce33e8c137f62ca239952dd78feb89e6f310440578e37c8bac"
metadata_verified_on: 2026-12-10
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261210
digest_source: "[[syntheses/digest-20261210/SYN-ALL-TOPICS-ARXIV-DIGEST-20261210|December 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261210, metadata-only]
---

# Law of Large Numbers and Central Limit Theorem for Trained Compositional Networks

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

- `Digest: December 10`; ledger line 207; section: Model dynamics and physics; priority: P3; review depth: abstract level by the search pipeline; last upload predates window: true
- `Digest: December 10` paper/priority cell (verbatim): **Law of Large Numbers and Central Limit Theorem for Trained Compositional Networks** · P3 †
- `Digest: December 10` status/evidence cell (verbatim): New; v1; abstract; Thu listing
- `Digest: December 10` finding cell (verbatim): For randomly initialized residual networks of fixed width and parameter dimension trained by gradient flow under inverse-depth scaling, the authors prove a quantitative law of large numbers showing O(L^{-1}) mean-square error between finite-depth forward/adjoint states and a continuum dynamics over finite training time. They further derive a functional central limit theorem at scale L^{-1/2} jointly in depth and training time via a coupled linear forward-adjoint-parameter system driven by a centered Gaussian field, characterizing output and training-loss fluctuations. ([abstract](https://arxiv.org/abs/2612.13817))
- `Digest: December 10` relevance and boundary cell (verbatim): Contributes rigorous large-depth training dynamics quantifying finite-depth variability around continuum limits in residual networks. Abstract-only: stated for fixed block state/parameter dimensions and gradient flow over finite training-time intervals, while explicit constants, any numerical experiments, and extensions to attention layers or other optimizers are not reported in the abstract. ([abstract](https://arxiv.org/abs/2612.13817))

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

- Current record page: https://arxiv.org/abs/2612.13817
- Versioned PDF: https://arxiv.org/pdf/2612.13817v1
- Official export API batch bytes: `.cache/arxiv-digest-20261210/arxiv/batch-02.xml` (SHA-256 `ed841335a5cc5576ae0b6019f6445fe7c881feeb2f46c626bbf71257b4b20689`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.13817 (captured bytes SHA-256 `9f0ab23b2623ce0ef18d8febd18537b8b30e884bd7bb2cb808c1af885a2fff1b`)
- Live abstract page capture: `.cache/arxiv-digest-20261210/abs/2612.13817.html` (SHA-256 `8a4db2b07ef2bcce33e8c137f62ca239952dd78feb89e6f310440578e37c8bac`)
- Frozen digest artifact: `attachments/arxiv-digest-20261210/digest.md` SHA-256 `c1b7f64dc7cdcec1ded9a97b8a6a5ca2f7fa8fd6fc2dc5d024ddb8d4d899241f`
- Digest ledger line: 207

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
