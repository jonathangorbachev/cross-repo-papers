---
type: paper
provenance: external-literature
paper_id: PPR-DOI-9A2F41A4B7CA89EE
title: "Finite-Sample Feature Recovery and Gradient-Aligned Activation Steering of Personas"
authors: ["Prajjwal Bhattarai", "Tuka Alhanai"]
year: 2026
doi: "10.48550/arxiv.2612.10211"
doi_type: arxiv-repository-doi
arxiv: "2612.10211v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.10211"
latest_url: "https://arxiv.org/abs/2612.10211"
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
arxiv_api_bytes_sha256: "6a462142ece201ccd6d3b3d5472c661d9b8ad1614b7a93abf0e0a0acee1e9b59"
datacite_json_sha256: "13650d3d658dfdcdfa90c67fa8c82cf3daf07a5ee3ee01ad6f41dc15ea8c868d"
arxiv_abs_html_sha256: "bd9b56f9859f4c40adc0b24f648507c8bcae2b71ce4760b192c9a1fde3a0ee28"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261208
digest_source: "[[syntheses/digest-20261208/SYN-ALL-TOPICS-ARXIV-DIGEST-20261208|December 8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261208, metadata-only]
---

# Finite-Sample Feature Recovery and Gradient-Aligned Activation Steering of Personas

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

- `Digest: December 8`; ledger line 284; section: Mechanistic interpretability; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 8` paper/priority cell (verbatim): **Finite-Sample Feature Recovery and Gradient-Aligned Activation Steering of Personas** · P2
- `Digest: December 8` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: December 8` finding cell (verbatim): Under a linear feature-superposition model, the authors characterize finite-sample recovery conditions for difference-of-means steering vectors and show across 26 persona datasets that alignment between empirical steering vectors and multiple-choice logit gradients predicts steerability. Projecting the mean logit gradient onto the top-principal subspaces of centered contrastive activation differences produces a rank-1 steering vector that outperforms standard difference-in-means. ([abstract](https://arxiv.org/abs/2612.10211))
- `Digest: December 8` relevance and boundary cell (verbatim): Relevant to mechanistic interpretability and activation steering, tying the reliability of persona interventions to finite-sample signal recovery and gradient-aligned subspace projection. Abstract-only: does not report model families, correlation values across the 26 datasets, subspace rank choices, or quantitative steerability margins over difference-in-means. ([abstract](https://arxiv.org/abs/2612.10211))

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

- Current record page: https://arxiv.org/abs/2612.10211
- Versioned PDF: https://arxiv.org/pdf/2612.10211v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261208/arxiv/batch-07.xml` (SHA-256 `6a462142ece201ccd6d3b3d5472c661d9b8ad1614b7a93abf0e0a0acee1e9b59`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.10211 (captured bytes SHA-256 `13650d3d658dfdcdfa90c67fa8c82cf3daf07a5ee3ee01ad6f41dc15ea8c868d`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261208/abs/2612.10211.html` (SHA-256 `bd9b56f9859f4c40adc0b24f648507c8bcae2b71ce4760b192c9a1fde3a0ee28`)
- Frozen digest artifact: `attachments/arxiv-digest-20261208/digest.md` SHA-256 `e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4`
- Digest ledger line: 284

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
