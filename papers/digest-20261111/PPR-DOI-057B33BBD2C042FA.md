---
type: paper
provenance: external-literature
paper_id: PPR-DOI-057B33BBD2C042FA
title: "FiLoRA: Focus-and-Ignore LoRA for Controllable Feature Reliance"
authors: ["Hyunsuk Chung", "Soyeon Caren Han", "Seungyeon Ji", "Jinwoo Kim", "Eun-Jung Holden", "Kyungreem Han"]
year: 2026
doi: "10.48550/arxiv.2602.02060"
doi_type: arxiv-repository-doi
arxiv: "2602.02060v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2602.02060"
latest_url: "https://arxiv.org/abs/2602.02060"
identity_status: verified-arxiv-api+datacite-doi-identity
doi_identity_verified: true
record_status: active
withdrawal_notice: null
positive_evidence_eligible: false
positive_evidence_eligibility: not-assessed-metadata-only
scientific_claim_eligibility: not-assessed
publication_status: "arxiv-preprint; journal-ref: NeurIPS 2026"
peer_review_status: not-established-by-repository-doi
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.LG", "cs.AI"]
primary_category: "cs.LG"
digest_date: 2026-11-11
digest_section: "Representation-space visualization and mechanistic interpretation"
digest_listing_type: Revision
digest_version_cell: v3
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d"
arxiv_api_bytes_sha256: "16b255fc341618c69c57556906aa302d5578d3750cdf9159b43aa425b3599bbe"
datacite_json_sha256: "fa48fa8c76b18151c5ae5e6285b2579d3fcd80669ba2ca0128e12909518e5f96"
arxiv_abs_html_sha256: "a5c3c21d982323a2b75b2378f6afa52c8916627186efe1827238d8d730af76f3"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# FiLoRA: Focus-and-Ignore LoRA for Controllable Feature Reliance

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

- `Digest: November 11`; ledger line 301; section: Representation-space visualization and mechanistic interpretation; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **FiLoRA: Focus-and-Ignore LoRA for Controllable Feature Reliance** · P2
- `Digest: November 11` status/evidence cell (verbatim): Revision; v3; abstract; Wed listing
- `Digest: November 11` finding cell (verbatim): The paper introduces FiLoRA, an instruction-conditioned parameter-efficient adaptation framework that decomposes adaptation into feature-aligned low-rank modules and applies instruction-conditioned gating so that natural language instructions act as computation-level control over internal representations while the task and predictive objective stay fixed. Across controlled classification settings and generative multimodal tasks, under natural and compositional instruction types, it reports consistent and interpretable shifts in feature reliance that amplify or suppress feature groups in accordance with the instruction without altering task semantics. ([abstract](https://arxiv.org/abs/2602.02060))
- `Digest: November 11` relevance and boundary cell (verbatim): It is a controllability result on the axis 9D cares about when asking whether an internal feature is causal, since the intervention is applied through adaptation rather than inferred post hoc from outputs. Abstract-only: no model names, feature-group definitions, effect sizes or baselines are reported, so the abstract cannot establish that the reliance shift is measured causally or that it survives beyond the reported instruction types. ([abstract](https://arxiv.org/abs/2602.02060))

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

- Current record page: https://arxiv.org/abs/2602.02060
- Versioned PDF: https://arxiv.org/pdf/2602.02060v3
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-01.xml` (SHA-256 `16b255fc341618c69c57556906aa302d5578d3750cdf9159b43aa425b3599bbe`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2602.02060 (captured bytes SHA-256 `fa48fa8c76b18151c5ae5e6285b2579d3fcd80669ba2ca0128e12909518e5f96`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 301

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

