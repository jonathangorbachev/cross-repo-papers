---
type: paper
provenance: external-literature
paper_id: PPR-DOI-8AF4DF40BD64B100
title: "WARP-JEPA: World-Model-in-the-Loop Amortized Rollout Planning for Frozen Hierarchical Joint-Embedding Predictive Architectures"
authors: ["Junjie Li", "Zhaojiacheng Zhou", "Kaixiang Wang", "Zihan Wang", "QingSong Zhao", "Jiong Lou", "Jie Li"]
year: 2026
doi: "10.48550/arxiv.2611.10806"
doi_type: arxiv-repository-doi
arxiv: "2611.10806v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.10806"
latest_url: "https://arxiv.org/abs/2611.10806"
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
categories: ["cs.AI"]
primary_category: "cs.AI"
digest_date: 2026-11-10
digest_section: "HFN, Helmholtz/Hodge reasoning, and latent world models"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "36d94f4f8a188930a6af6d5566b7105cdd40d5096f59c20990232a60dccd08ed"
datacite_json_sha256: "7cffd92a68abaf105cf1803d787a61c15ca05a9dc6d294711355432b46de422e"
arxiv_abs_html_sha256: "d8f47a2dd9921396b85509662ca016c65906403ed7df1a8bc950ef749c4814ee"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# WARP-JEPA: World-Model-in-the-Loop Amortized Rollout Planning for Frozen Hierarchical Joint-Embedding Predictive Architectures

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

- `Digest: November 10`; ledger line 213; section: HFN, Helmholtz/Hodge reasoning, and latent world models; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **WARP-JEPA: World-Model-in-the-Loop Amortized Rollout Planning for Frozen Hierarchical Joint-Embedding Predictive Architectures** · P2
- `Digest: November 10` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: November 10` finding cell (verbatim): The authors report that test-time iterative optimization consumes up to 97.7% of episode runtime in hierarchical JEPA control and that low predicted rollout costs do not necessarily translate into successful control, and they replace that optimization with learned multi-candidate trajectory proposers trained on model-based rollout costs and best-of-K behaviour cloning while the world models stay frozen. Across 30 frozen H-JEPA models on four benchmarks WARP-JEPA reports 9.6-18.8x faster episode inference on long-horizon tasks, 2.9-3.0x on Cube, and task-success gains of up to 33.3 percentage points. ([abstract](https://arxiv.org/abs/2611.10806))
- `Digest: November 10` relevance and boundary cell (verbatim): This bears on both inference cost and the failure mode where a low predicted cost does not mean a successful rollout, which is the gap a consequence memory's cost read would inherit if it were optimised against its own predictions. Abstract-only: the benchmarks and frozen model suite are unnamed, the proposers' own training cost is not reported, and success on these control tasks does not show that the amortized proposer preserves the world model's semantics outside them. ([abstract](https://arxiv.org/abs/2611.10806))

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

- Current record page: https://arxiv.org/abs/2611.10806
- Versioned PDF: https://arxiv.org/pdf/2611.10806v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-21.xml` (SHA-256 `36d94f4f8a188930a6af6d5566b7105cdd40d5096f59c20990232a60dccd08ed`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.10806 (captured bytes SHA-256 `7cffd92a68abaf105cf1803d787a61c15ca05a9dc6d294711355432b46de422e`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 213

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

