---
type: paper
provenance: external-literature
paper_id: PPR-DOI-10D58FE5A79A0F20
title: "On Emergent Capabilities and Model Merging"
authors: ["Luca Zhou", "Emanuele Rodolà"]
year: 2026
doi: "10.48550/arxiv.2609.24504"
doi_type: arxiv-repository-doi
arxiv: "2609.24504v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2609.24504"
latest_url: "https://arxiv.org/abs/2609.24504"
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
categories: ["cs.LG", "cs.AI"]
primary_category: "cs.LG"
digest_date: 2026-11-10
digest_section: "Safety, alignment, and other standing foundations"
digest_listing_type: Revision
digest_version_cell: v3
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "87cf011cd66e43488e59e6c376c5bcbc56a84ec8feadf908467421a475dae19f"
datacite_json_sha256: "7a97565a772b8cd52edc939e716a481bafae83b50994b4e78cead564c3653183"
arxiv_abs_html_sha256: "f2bb5d21ddba54c15ba3988b2d058d509602960cb232705e09c0dcc15052559f"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# On Emergent Capabilities and Model Merging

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

- `Digest: November 10`; ledger line 459; section: Safety, alignment, and other standing foundations; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **On Emergent Capabilities and Model Merging** · P2
- `Digest: November 10` status/evidence cell (verbatim): Revision; v3; abstract; Tue listing
- `Digest: November 10` finding cell (verbatim): Across two independent testbeds (activation oracles and emergent-misaligned models) and three model families, merging two misaligned checkpoints retains most of their broad misalignment across the whole mixing range, but no weighted merge of two single-task oracles reaches the jointly-trained oracle's auditing ability. When only one parent carries a capability, merging dilutes it faster than the trained capability that accompanies it, and the authors report the gap as significant in most settings. ([abstract](https://arxiv.org/abs/2609.24504))
- `Digest: November 10` relevance and boundary cell (verbatim): This is direct evidence that weight arithmetic cannot substitute for joint training when a capability is superadditive in its parents, which constrains any 9D plan to compose separately trained components. Abstract-only: no effect sizes, seed counts, mixing-grid resolution or per-family results are given, so the dilution gap and the most-settings claim cannot be sized from the abstract. ([abstract](https://arxiv.org/abs/2609.24504))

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

- Current record page: https://arxiv.org/abs/2609.24504
- Versioned PDF: https://arxiv.org/pdf/2609.24504v3
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-08.xml` (SHA-256 `87cf011cd66e43488e59e6c376c5bcbc56a84ec8feadf908467421a475dae19f`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.24504 (captured bytes SHA-256 `7a97565a772b8cd52edc939e716a481bafae83b50994b4e78cead564c3653183`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 459

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

