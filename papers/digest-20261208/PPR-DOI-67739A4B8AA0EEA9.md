---
type: paper
provenance: external-literature
paper_id: PPR-DOI-67739A4B8AA0EEA9
title: "Asymptotic stability properties and a priori bounds for Adam and other gradient descent optimization methods"
authors: ["Steffen Dereich", "Robin Graeber", "Arnulf Jentzen", "Adrian Riekert"]
year: 2025
doi: "10.48550/arxiv.2509.10476"
doi_type: arxiv-repository-doi
arxiv: "2509.10476v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2509.10476"
latest_url: "https://arxiv.org/abs/2509.10476"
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
categories: ["math.OC"]
primary_category: "math.OC"
digest_date: 2026-12-08
digest_section: "Pre-training"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4"
arxiv_api_bytes_sha256: "ac29554f3d05b8956b2d8bff220abad65e7fb61caac52366ac577dadf03853f5"
datacite_json_sha256: "73b0e74dcca32ab8e97e7835cd4c95e44e4a6aba3a36643c3d55265bb54f3d98"
arxiv_abs_html_sha256: "51b2fe2d9a1e34345bd22d674b40f3c4c8caaadece2d3a05091604ed86b5fb65"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261208
digest_source: "[[syntheses/digest-20261208/SYN-ALL-TOPICS-ARXIV-DIGEST-20261208|December 8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261208, metadata-only]
---

# Asymptotic stability properties and a priori bounds for Adam and other gradient descent optimization methods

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

- `Digest: December 8`; ledger line 163; section: Pre-training; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 8` paper/priority cell (verbatim): **Asymptotic stability properties and a priori bounds for Adam and other gradient descent optimization methods** · P2
- `Digest: December 8` status/evidence cell (verbatim): Revision; v2; abstract; Tue listing
- `Digest: December 8` finding cell (verbatim): Establishes a priori bounds for RMSprop, Adam, and (under suitable learning-rate conditions) momentum on quadratic strongly convex stochastic optimization problems, and introduces stability-region concepts for deep learning optimizers. Proves that stability regions strictly increase from Nesterov momentum to standard GD to momentum to RMSprop/Adam/MUON, making Adam the unique method among GD, momentum, RMSprop, and Adam that combines optimal higher-order convergence speed with the maximal stability region. ([abstract](https://arxiv.org/abs/2509.10476))
- `Digest: December 8` relevance and boundary cell (verbatim): Provides rigorous optimizer-dynamics comparisons across Adam, MUON, RMSprop, momentum, and GD relevant to pre-training stability theory. Abstract-only: results are proved only on a simple quadratic strongly convex stochastic class, with no non-convex neural network experiments or explicit learning-rate/hyperparameter constants. ([abstract](https://arxiv.org/abs/2509.10476))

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

- Current record page: https://arxiv.org/abs/2509.10476
- Versioned PDF: https://arxiv.org/pdf/2509.10476v2
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261208/arxiv/batch-00.xml` (SHA-256 `ac29554f3d05b8956b2d8bff220abad65e7fb61caac52366ac577dadf03853f5`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2509.10476 (captured bytes SHA-256 `73b0e74dcca32ab8e97e7835cd4c95e44e4a6aba3a36643c3d55265bb54f3d98`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261208/abs/2509.10476.html` (SHA-256 `51b2fe2d9a1e34345bd22d674b40f3c4c8caaadece2d3a05091604ed86b5fb65`)
- Frozen digest artifact: `attachments/arxiv-digest-20261208/digest.md` SHA-256 `e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4`
- Digest ledger line: 163

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
