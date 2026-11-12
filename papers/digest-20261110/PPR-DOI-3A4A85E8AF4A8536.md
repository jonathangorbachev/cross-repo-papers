---
type: paper
provenance: external-literature
paper_id: PPR-DOI-3A4A85E8AF4A8536
title: "From Baselines to Transport Geodesics: Axiomatic Attribution via Optimal Generative Flows"
authors: ["Cenwei Zhang", "Lin Zhu", "Manxi Lin", "Lei You"]
year: 2026
doi: "10.48550/arxiv.2603.05093"
doi_type: arxiv-repository-doi
arxiv: "2603.05093v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2603.05093"
latest_url: "https://arxiv.org/abs/2603.05093"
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
categories: ["cs.LG", "cs.AI", "cs.CV"]
primary_category: "cs.LG"
digest_date: 2026-11-10
digest_section: "Robot datapoint value and model-relative learnability"
digest_listing_type: Revision
digest_version_cell: v3
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "bbd20738d7378498f450b60188bf6261bb3ef3e02c87aa225ae6a66b30c5ef1d"
datacite_json_sha256: "b3e341af4d57327a8a5a685bbf34a1fead5a31ef1b9fef302c28afc67b1028c2"
arxiv_abs_html_sha256: "478ed2d1c393a824053b337d16b7e77942e241c8911a8b53ed58828d2ddb9a5a"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# From Baselines to Transport Geodesics: Axiomatic Attribution via Optimal Generative Flows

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

- `Digest: November 10`; ledger line 301; section: Robot datapoint value and model-relative learnability; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **From Baselines to Transport Geodesics: Axiomatic Attribution via Optimal Generative Flows** · P2
- `Digest: November 10` status/evidence cell (verbatim): Revision; v3; abstract; Tue listing
- `Digest: November 10` finding cell (verbatim): The paper treats the reference-path choice in feature attribution as a modelling problem, proving that for a fixed path the Aumann-Shapley line integral is the unique rule under fixed-path axioms and coordinate-trace separability, and selecting the path instead by minimizing kinetic action over flows that transport a reference distribution to the data distribution. Instantiated with Rectified Flow it reports improved cross-seed attribution stability from Reflow and spatially coherent explanations with competitive deletion faithfulness among the evaluated path-based methods. ([abstract](https://arxiv.org/abs/2603.05093))
- `Digest: November 10` relevance and boundary cell (verbatim): Relevant to attribution methodology: it makes baseline and path choice an explicit, optimizable object and derives stability bounds for vector-field approximation error, which is the same checkpoint- and seed-dependence question the data-attribution program faces. Abstract-only: the experiments are on feature attributions rather than training-data influence, and no dataset, model or faithfulness margin is reported, so transfer of the stability argument to datapoint attribution is untested. ([abstract](https://arxiv.org/abs/2603.05093))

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

- Current record page: https://arxiv.org/abs/2603.05093
- Versioned PDF: https://arxiv.org/pdf/2603.05093v3
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-02.xml` (SHA-256 `bbd20738d7378498f450b60188bf6261bb3ef3e02c87aa225ae6a66b30c5ef1d`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2603.05093 (captured bytes SHA-256 `b3e341af4d57327a8a5a685bbf34a1fead5a31ef1b9fef302c28afc67b1028c2`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 301

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

