---
type: paper
provenance: external-literature
paper_id: PPR-DOI-16CED8CD4350FA56
title: "Identifiable alignment of unpaired representations"
authors: ["Stas Syrota", "Albert Lopez I Serrano", "Johanne Franck", "Søren Hauberg"]
year: 2026
doi: "10.48550/arxiv.2611.11460"
doi_type: arxiv-repository-doi
arxiv: "2611.11460v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.11460"
latest_url: "https://arxiv.org/abs/2611.11460"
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
categories: ["stat.ML", "cs.AI", "cs.LG", "stat.ME"]
primary_category: "stat.ML"
digest_date: 2026-11-10
digest_section: "Safety, alignment, and other standing foundations"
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
datacite_json_sha256: "9ab9fa75d203ec6ab89d05faf27b822d67e8cba602af8244a45af37669ca8600"
arxiv_abs_html_sha256: "6d20dd587c1e9e80f88a0bbb48630f90435658e58084e77ef0cb9c261d486473"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# Identifiable alignment of unpaired representations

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

- `Digest: November 10`; ledger line 483; section: Safety, alignment, and other standing foundations; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **Identifiable alignment of unpaired representations** · P2
- `Digest: November 10` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: November 10` finding cell (verbatim): Under a stated form of the manifold hypothesis, the authors show that the pullback of the data metric gives a shared distance for any two models of one data-generating process, that the alignment map preserving this distance and the distribution of representations is identifiable exactly when the data distribution breaks every symmetry of the data manifold, and that this symmetry breaking holds generically. Their Neural Gromov-Monge Alignment uses no pairs or labels, recovers the coupling exactly from permuted samples and consistently from independent ones, and the authors report it outperforms every unpaired and label-informed baseline, including aligning image models with different priors and single-cell models trained on disjoint cells where Euclidean distances fail. ([abstract](https://arxiv.org/abs/2611.11460))
- `Digest: November 10` relevance and boundary cell (verbatim): It offers a principled distance for comparing two learners' representation spaces without paired data, the kind of instrument a checkpoint or learner comparison needs before it can claim two representations agree up to symmetry. Abstract-only: the guarantee is conditional on the manifold hypothesis and on symmetry breaking, and the abstract reports no quantitative margin over the baselines, no compute budget and no test that an alignment-derived measurement changes a training decision. ([abstract](https://arxiv.org/abs/2611.11460))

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

- Current record page: https://arxiv.org/abs/2611.11460
- Versioned PDF: https://arxiv.org/pdf/2611.11460v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-23.xml` (SHA-256 `ba2d30e8ab219e4164c38fbb2c159c61cdada4e672f6f747a21ade491e4afc45`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.11460 (captured bytes SHA-256 `9ab9fa75d203ec6ab89d05faf27b822d67e8cba602af8244a45af37669ca8600`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 483

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

