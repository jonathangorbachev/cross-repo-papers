---
type: paper
provenance: external-literature
paper_id: PPR-DOI-733D8B1AD645F8DD
title: "Revisiting Machine Learning for Koopman Operator Methods"
authors: ["João Böger", "Oskar Bohn Lassen", "Niccolò Zagli", "Simon Driscoll", "Francisco Camara Pereira"]
year: 2026
doi: "10.48550/arxiv.2612.06148"
doi_type: arxiv-repository-doi
arxiv: "2612.06148v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.06148"
latest_url: "https://arxiv.org/abs/2612.06148"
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
categories: ["nlin.CD", "cs.LG", "math.DS"]
primary_category: "nlin.CD"
digest_date: 2026-12-04
digest_section: "Model dynamics and physics"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "7eabfb69b61d8bc4c7a2817361a9d197f0fc53ccabcb6f8b134121540bdbb784"
arxiv_api_bytes_sha256: "39958dc30ceb1b9d9beaaa64a554883dc617a23579c897c3915df4638cf56ea4"
datacite_json_sha256: "5df87c2cfde34d2ee59b45e55a60ff15282511659d5f8d42e645dfcf6e595cbc"
arxiv_abs_html_sha256: "6674aa4aa82403c9baf46f375bbb4961735ee5ee84737031f7407681b03def5f"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261204
digest_source: "[[syntheses/digest-20261204/SYN-ALL-TOPICS-ARXIV-DIGEST-20261204|December 4 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261204, metadata-only]
---

# Revisiting Machine Learning for Koopman Operator Methods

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

- `Digest: December 4`; ledger line 260; section: Model dynamics and physics; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 4` paper/priority cell (verbatim): **Revisiting Machine Learning for Koopman Operator Methods** · P2
- `Digest: December 4` status/evidence cell (verbatim): New; v1; abstract; Fri listing
- `Digest: December 4` finding cell (verbatim): Formalizing how Koopman matrix-power propagation diverges from state-reprojection prediction, the authors show that accurate reprojected forecasts need not yield an approximately invariant observable space or faithful operator spectra. Across seven dynamical systems at matched dimensions, best learned dictionaries (MLP and mixed-function) and fixed dictionaries (polynomial and radial-basis) differ in error by less than a factor of two under matrix-power prediction with no consistent winner, while under reprojection a tensor-product polynomial up to coordinate degree two matches the best learned models on Lorenz and Rössler and no family consistently improves independent Koopman eigenvalue recovery. ([abstract](https://arxiv.org/abs/2612.06148))
- `Digest: December 4` relevance and boundary cell (verbatim): Sharp methodological control for physics and dynamical-systems representation learning, separating rollout prediction accuracy from genuine linear operator closure and spectral fidelity. Abstract-only: omits exact error values, matched dictionary dimensions, the identities of the other five dynamical systems, and training or hyperparameter search budgets. ([abstract](https://arxiv.org/abs/2612.06148))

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

- Current record page: https://arxiv.org/abs/2612.06148
- Versioned PDF: https://arxiv.org/pdf/2612.06148v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261204/arxiv/batch-03.xml` (SHA-256 `39958dc30ceb1b9d9beaaa64a554883dc617a23579c897c3915df4638cf56ea4`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.06148 (captured bytes SHA-256 `5df87c2cfde34d2ee59b45e55a60ff15282511659d5f8d42e645dfcf6e595cbc`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261204/abs/2612.06148.html` (SHA-256 `6674aa4aa82403c9baf46f375bbb4961735ee5ee84737031f7407681b03def5f`)
- Frozen digest artifact: `attachments/arxiv-digest-20261204/digest.md` SHA-256 `7eabfb69b61d8bc4c7a2817361a9d197f0fc53ccabcb6f8b134121540bdbb784`
- Digest ledger line: 260

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
