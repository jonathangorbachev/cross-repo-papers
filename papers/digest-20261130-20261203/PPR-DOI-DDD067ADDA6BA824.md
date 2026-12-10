---
type: paper
provenance: external-literature
paper_id: PPR-DOI-DDD067ADDA6BA824
title: "Layerwise LQR for Geometry-Aware Optimization of Deep Networks"
authors: ["Simon Dufort-Labbé", "Pierre-Luc Bacon", "Razvan Pascanu", "Simon Lacoste-Julien", "Aristide Baratin"]
year: 2026
doi: "10.48550/arxiv.2605.04230"
doi_type: arxiv-repository-doi
arxiv: "2605.04230v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2605.04230"
latest_url: "https://arxiv.org/abs/2605.04230"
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
digest_date: 2026-12-03
digest_section: "Pre-training"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P2
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "efb9113d975924bdb58a4cb4c0639393d868226779a36a62bd9bccf8a00ff709"
datacite_json_sha256: "560091db3cc7be5bc2a2285dd02eb782e5f88df433e843b8905f7763c989ef62"
arxiv_abs_html_sha256: "5b6f3fc3c820ebe2307f1cb63cfbae1f4d5245ed8a5437b93715523d4a63dc0d"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Layerwise LQR for Geometry-Aware Optimization of Deep Networks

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

- `Digest: November 30–December 3`; ledger line 124; section: Pre-training; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Layerwise LQR for Geometry-Aware Optimization of Deep Networks** · P2
- `Digest: November 30–December 3` status/evidence cell (verbatim): Revision; v2; abstract; Mon listing
- `Digest: November 30–December 3` finding cell (verbatim): Establishes an exact equivalence between steepest descent under divergence-induced quadratic models (including Newton, Gauss-Newton, Fisher/natural-gradient, and intermediate-layer metrics) and a finite-horizon Linear Quadratic Regulator (LQR) problem, then derives Layerwise LQR (LLQR) to learn and reuse structured inverse preconditioners without forming the global curvature matrix. On ResNets and Transformers, LLQR improves optimization dynamics and often final test performance at modest wall-clock overhead. ([abstract](https://arxiv.org/abs/2605.04230))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Connects pre-training optimization and model dynamics via an optimal-control formulation for second-order preconditioning that preserves cross-layer interactions dropped by K-FAC or Shampoo. Abstract-only: provides no model scales, datasets, quantitative convergence or test-accuracy gains, exact overhead numbers, or head-to-head baselines. ([abstract](https://arxiv.org/abs/2605.04230))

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

- Current record page: https://arxiv.org/abs/2605.04230
- Versioned PDF: https://arxiv.org/pdf/2605.04230v2
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-01.xml` (SHA-256 `efb9113d975924bdb58a4cb4c0639393d868226779a36a62bd9bccf8a00ff709`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2605.04230 (captured bytes SHA-256 `560091db3cc7be5bc2a2285dd02eb782e5f88df433e843b8905f7763c989ef62`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2605.04230.html` (SHA-256 `5b6f3fc3c820ebe2307f1cb63cfbae1f4d5245ed8a5437b93715523d4a63dc0d`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 124

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
