---
type: paper
provenance: external-literature
paper_id: PPR-DOI-9BB293B3C30E4C01
title: "Which data samples matter when training a quantum model?"
authors: ["M. Emre Sahin", "Cenk Tüysüz", "David Galvin", "Oscar Wallis", "Alex Gregory", "Paul Edwards", "Christa Zoufal"]
year: 2026
doi: "10.48550/arxiv.2611.13103"
doi_type: arxiv-repository-doi
arxiv: "2611.13103v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.13103"
latest_url: "https://arxiv.org/abs/2611.13103"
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
categories: ["quant-ph"]
primary_category: "quant-ph"
digest_date: 2026-11-11
digest_section: "Robot datapoint value and model-relative learnability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d"
arxiv_api_bytes_sha256: "de8990fb7e8a05a118f44fc5b949f31d4225ff23610227945747b21f4a37dab8"
datacite_json_sha256: "3ff575e5e7d7fe1255d5378bdd8c36218775fca86bf4fcc3e5f4f0acbeedb58c"
arxiv_abs_html_sha256: "496b34d5e3285a6695868f07b49bae1dbc56bb5eeb77bef61a99c08c5a090997"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# Which data samples matter when training a quantum model?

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

- `Digest: November 11`; ledger line 259; section: Robot datapoint value and model-relative learnability; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **Which data samples matter when training a quantum model?** · P2
- `Digest: November 11` status/evidence cell (verbatim): New; v1; abstract; Wed listing
- `Digest: November 11` finding cell (verbatim): The paper defines a quantum-compatible form of V-usable information that quantifies how much information a given model can extract from a dataset, letting models be compared from the data side rather than the model side. It uses the metric to identify which data points contribute most to a model's learning and to preselect subsets that improve the data efficiency of the training pipeline. ([abstract](https://arxiv.org/abs/2611.13103))
- `Digest: November 11` relevance and boundary cell (verbatim): It is adjacent for 9D's data-value program as another instance of a model-relative, learner-specific value measure, in a setting where the metric must be made compatible with the model class. Abstract-only: the abstract reports no dataset, no model sizes, no subset sizes and no measured efficiency gain, so nothing here establishes that the preselection beats a size-matched random subset. ([abstract](https://arxiv.org/abs/2611.13103))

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

- Current record page: https://arxiv.org/abs/2611.13103
- Versioned PDF: https://arxiv.org/pdf/2611.13103v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-27.xml` (SHA-256 `de8990fb7e8a05a118f44fc5b949f31d4225ff23610227945747b21f4a37dab8`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.13103 (captured bytes SHA-256 `3ff575e5e7d7fe1255d5378bdd8c36218775fca86bf4fcc3e5f4f0acbeedb58c`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 259

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

