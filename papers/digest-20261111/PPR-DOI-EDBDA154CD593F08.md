---
type: paper
provenance: external-literature
paper_id: PPR-DOI-EDBDA154CD593F08
title: "PSL-RGHA: Parallel Split Learning with Reference Gradient Half-Space Alignment for Mitigating Gradient Divergence"
authors: ["Han Li", "Zheng Lin", "Miao Yang", "Zehang Lin", "Jing Yang", "Zihan Fang", "Qiyang Zhang", "Zhaolu Kang", "Jianmin Li", "Lin Li", "Mingwei Hong", "Shunzhi Zhu"]
year: 2026
doi: "10.48550/arxiv.2611.14312"
doi_type: arxiv-repository-doi
arxiv: "2611.14312v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.14312"
latest_url: "https://arxiv.org/abs/2611.14312"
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
categories: ["cs.LG", "cs.NI"]
primary_category: "cs.LG"
digest_date: 2026-11-11
digest_section: "FROST and recurring digest instructions"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P3
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d"
arxiv_api_bytes_sha256: "e67eaba2070d5af3a2dc406a23b0388a22c5227cdccbf70b938aa83cff4648c4"
datacite_json_sha256: "ba81ce7c31b29862d90789e4fb6656a110c953f0ce4c2d9308a864f7be985575"
arxiv_abs_html_sha256: "c49939b3d40d385df88c959f931ddceb3ce1e9c353ca00f747670b0bf3cdca2b"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# PSL-RGHA: Parallel Split Learning with Reference Gradient Half-Space Alignment for Mitigating Gradient Divergence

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

- `Digest: November 11`; ledger line 394; section: FROST and recurring digest instructions; priority: P3; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **PSL-RGHA: Parallel Split Learning with Reference Gradient Half-Space Alignment for Mitigating Gradient Divergence** · P3
- `Digest: November 11` status/evidence cell (verbatim): New; v1; abstract; Wed listing
- `Digest: November 11` finding cell (verbatim): Proposes PSL-RGHA, a gradient-aligned parallel split learning framework for heterogeneous clients that builds a reference gradient by progressively synthesising client gradients through Weiszfeld updates and then constrains each client's gradient within the half-space defined by that reference. Extensive experiments are reported to outperform existing baselines in various settings. ([abstract](https://arxiv.org/abs/2611.14312))
- `Digest: November 11` relevance and boundary cell (verbatim): The half-space construction is the same geometric object as a set-level gradient alignment target, which is why it is worth a row for 9D's gradient-herding comparisons. Abstract-only: no dataset, baseline, metric or number is named, so it cannot establish that the constraint improves a selection objective rather than only training stability. ([abstract](https://arxiv.org/abs/2611.14312))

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

- Current record page: https://arxiv.org/abs/2611.14312
- Versioned PDF: https://arxiv.org/pdf/2611.14312v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-31.xml` (SHA-256 `e67eaba2070d5af3a2dc406a23b0388a22c5227cdccbf70b938aa83cff4648c4`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.14312 (captured bytes SHA-256 `ba81ce7c31b29862d90789e4fb6656a110c953f0ce4c2d9308a864f7be985575`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 394

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

