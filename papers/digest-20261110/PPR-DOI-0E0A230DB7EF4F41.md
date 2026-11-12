---
type: paper
provenance: external-literature
paper_id: PPR-DOI-0E0A230DB7EF4F41
title: "Sentence-Level Attribution for Black-Box Large Language Model Outputs via Energy-Based Surrogates"
authors: ["Maryam Rezaee", "Pooriya Safaei", "Maryam Asgarinezhad", "Fatemeh Seyyedsalehi"]
year: 2026
doi: "10.48550/arxiv.2608.02879"
doi_type: arxiv-repository-doi
arxiv: "2608.02879v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2608.02879"
latest_url: "https://arxiv.org/abs/2608.02879"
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
digest_date: 2026-11-10
digest_section: "Energy-based datamodels and curriculum operators"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "6271b30bb6d3f7557875a64c1c55b0b1136e72ac305b85d54c2837ab57b2061c"
datacite_json_sha256: "bc0ad175fe63de1de16c08864db5ae451bbde131bc067d15a721de05f8ed437f"
arxiv_abs_html_sha256: "da391f69c28ef3095b0ee9d0da3abf5fcf1f179b12b5baa2c581aa19a1bbb4bf"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# Sentence-Level Attribution for Black-Box Large Language Model Outputs via Energy-Based Surrogates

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

- `Digest: November 10`; ledger line 407; section: Energy-based datamodels and curriculum operators; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **Sentence-Level Attribution for Black-Box Large Language Model Outputs via Energy-Based Surrogates** · P2
- `Digest: November 10` status/evidence cell (verbatim): Revision; v2; abstract; Tue listing
- `Digest: November 10` finding cell (verbatim): Trains a transformer-based energy-based model as a surrogate that scores the consistency between prompt and response sentences from observed generations, with contrastive negative samplers that evaluate partial counterfactual dependencies to prevent energy collapse, and then uses the learned energy landscape to train a lightweight interpreter network. The authors report that the surrogate captures generative dependencies beyond surface-level heuristics and that the interpreter achieves competitive attribution quality with parameter-efficient, constant-order inference and no runtime API queries to the target model. ([abstract](https://arxiv.org/abs/2608.02879))
- `Digest: November 10` relevance and boundary cell (verbatim): An energy-based surrogate used as an attribution device for black-box models, adjacent to the energy-based datamodel thread but attributing prompt sentences rather than training examples, so its value is the surrogate-plus-negative-sampling recipe. Abstract-only: the abstract reports no attribution metric, no named baseline and no quantitative comparison, so the competitive-quality claim cannot be checked from it. ([abstract](https://arxiv.org/abs/2608.02879))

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

- Current record page: https://arxiv.org/abs/2608.02879
- Versioned PDF: https://arxiv.org/pdf/2608.02879v2
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-07.xml` (SHA-256 `6271b30bb6d3f7557875a64c1c55b0b1136e72ac305b85d54c2837ab57b2061c`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2608.02879 (captured bytes SHA-256 `bc0ad175fe63de1de16c08864db5ae451bbde131bc067d15a721de05f8ed437f`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 407

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

