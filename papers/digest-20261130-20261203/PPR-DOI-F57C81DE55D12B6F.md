---
type: paper
provenance: external-literature
paper_id: PPR-DOI-F57C81DE55D12B6F
title: "Open-sci-ref-0.02: open reference baselines for reproducible language model and dataset comparison"
authors: ["Marianna Nezhurina", "Harsh Raj", "Victor May", "Jörg Franke", "Taishi Nakamura", "Timur Carstensen", "Niccolò Ajroldi", "Ville Komulainen", "David Salinas", "Jenia Jitsev"]
year: 2025
doi: "10.48550/arxiv.2509.09009"
doi_type: arxiv-repository-doi
arxiv: "2509.09009v5"
arxiv_version: v5
url: "https://doi.org/10.48550/arxiv.2509.09009"
latest_url: "https://arxiv.org/abs/2509.09009"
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
categories: ["cs.LG", "cs.AI", "cs.CL"]
primary_category: "cs.LG"
digest_date: 2026-12-03
digest_section: "Pre-training"
digest_listing_type: Revision
digest_version_cell: v5
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "5a6123a0be2f63d4da50b46e0604d2fcecf3d88fa4097152d287084c60dd7f62"
datacite_json_sha256: "e7654fbe16ae9d2d55aa5b5ba439fe0ed27be92a96b787b00da67d1f842c92b8"
arxiv_abs_html_sha256: "68cde3577c30a95eab57bbdbd7a12ed3c9efe3578729446a04b8dbc3e16ced6b"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Open-sci-ref-0.02: open reference baselines for reproducible language model and dataset comparison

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

- `Digest: November 30–December 3`; ledger line 96; section: Pre-training; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Open-sci-ref-0.02: open reference baselines for reproducible language model and dataset comparison** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): Revision; v5; abstract; Tue listing
- `Digest: November 30–December 3` finding cell (verbatim): Releases open-sci-ref, dense transformer baselines across four scales (0.13B-1.7B parameters) and nine reference datasets up to 1T tokens under one documented recipe, with weights, checkpoints, logs, and evaluations. On a common compute axis, a 1.7B model on 1T Nemotron-CC-HQ tokens matches SmolLM2-1.7B using roughly 11x less compute, whereas EuroLLM-1.7B trails a 300B-token FineWeb-Edu baseline despite 13x more compute and MixtureVitae's rank shifts with scale. ([abstract](https://arxiv.org/abs/2509.09009))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Essential pretraining reference infrastructure proving single-scale proxy runs and weak small-scale anchors distort dataset and scaling-law comparisons. Abstract-only: leaves out the nine dataset names, exact benchmark scores, hyperparameter recipe, and multi-seed variance. ([abstract](https://arxiv.org/abs/2509.09009))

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

- Current record page: https://arxiv.org/abs/2509.09009
- Versioned PDF: https://arxiv.org/pdf/2509.09009v5
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-00.xml` (SHA-256 `5a6123a0be2f63d4da50b46e0604d2fcecf3d88fa4097152d287084c60dd7f62`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2509.09009 (captured bytes SHA-256 `e7654fbe16ae9d2d55aa5b5ba439fe0ed27be92a96b787b00da67d1f842c92b8`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2509.09009.html` (SHA-256 `68cde3577c30a95eab57bbdbd7a12ed3c9efe3578729446a04b8dbc3e16ced6b`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 96

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
