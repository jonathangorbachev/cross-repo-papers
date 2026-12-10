---
type: paper
provenance: external-literature
paper_id: PPR-DOI-CB4D4F6A4169D0D7
title: "The Relational Geometry of Attention"
authors: ["Federico Chinello", "Francesco Gentile", "Lorenzo Vaquero", "Elisa Ricci"]
year: 2026
doi: "10.48550/arxiv.2612.08331"
doi_type: arxiv-repository-doi
arxiv: "2612.08331v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.08331"
latest_url: "https://arxiv.org/abs/2612.08331"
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
categories: ["cs.CV"]
primary_category: "cs.CV"
digest_date: 2026-12-08
digest_section: "Mechanistic interpretability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4"
arxiv_api_bytes_sha256: "7c24452eaf77977836e9e38825cf1727887d6bf84ee015957e90ff47a5c8657f"
datacite_json_sha256: "8565a30fff6f15b986d6066b3dea72b053b45984b513a4f12df7e69bc694c03c"
arxiv_abs_html_sha256: "e749bd843dd8308aa21bcb683a799744ac16509f3d3389734e5fd7e49eebed30"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261208
digest_source: "[[syntheses/digest-20261208/SYN-ALL-TOPICS-ARXIV-DIGEST-20261208|December 8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261208, metadata-only]
---

# The Relational Geometry of Attention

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

- `Digest: December 8`; ledger line 276; section: Mechanistic interpretability; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 8` paper/priority cell (verbatim): **The Relational Geometry of Attention** · P2
- `Digest: December 8` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: December 8` finding cell (verbatim): ELPO is a training-free, data-free exact decomposition of query-key weight matrices into Elementary Line and Plane Operations that separates symmetric (line) and directional (oriented plane) token-pair interactions by construction while preserving original attention scores. Across 14 frozen vision backbones, individual ELPO operation scores predict inter-object relations without classifier training—outperforming singular modes especially on directional relations—while yielding more coherent natural-language attention-head topics and subspaces for parameter-efficient adaptation. ([abstract](https://arxiv.org/abs/2612.08331))
- `Digest: December 8` relevance and boundary cell (verbatim): Clean weight-space decomposition for mechanistic interpretability of attention QK circuits that enforces exact role-swap symmetry and antisymmetry. Abstract-only: omits backbone identities, relation-prediction benchmarks, quantitative accuracy margins over singular modes, and adaptation budgets. ([abstract](https://arxiv.org/abs/2612.08331))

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

- Current record page: https://arxiv.org/abs/2612.08331
- Versioned PDF: https://arxiv.org/pdf/2612.08331v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261208/arxiv/batch-03.xml` (SHA-256 `7c24452eaf77977836e9e38825cf1727887d6bf84ee015957e90ff47a5c8657f`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.08331 (captured bytes SHA-256 `8565a30fff6f15b986d6066b3dea72b053b45984b513a4f12df7e69bc694c03c`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261208/abs/2612.08331.html` (SHA-256 `e749bd843dd8308aa21bcb683a799744ac16509f3d3389734e5fd7e49eebed30`)
- Frozen digest artifact: `attachments/arxiv-digest-20261208/digest.md` SHA-256 `e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4`
- Digest ledger line: 276

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
