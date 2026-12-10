---
type: paper
provenance: external-literature
paper_id: PPR-DOI-9916A30B9B5ACBAB
title: "Within-task hazards of AI agents: what time-horizon curves, repeated runs and step-level outcomes can identify"
authors: ["Ruiqi Zhao"]
year: 2026
doi: "10.48550/arxiv.2611.32415"
doi_type: arxiv-repository-doi
arxiv: "2611.32415v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2611.32415"
latest_url: "https://arxiv.org/abs/2611.32415"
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
categories: ["stat.ME", "cs.AI"]
primary_category: "stat.ME"
digest_date: 2026-12-03
digest_section: "Broader very interesting machine learning"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P1
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "ea502c601d5d133afd53226dd802f446d0e0286de8f8ab9378596f8ee89a1d8e"
datacite_json_sha256: "f1c58efdcd8b43024674aeb31265d7d8836b74031509f0c4f95287bcb34c5673"
arxiv_abs_html_sha256: "759a6ef3b500af5a6095df9cce1a39dff4998b25e2c95fa96b33801fa15cfb37"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Within-task hazards of AI agents: what time-horizon curves, repeated runs and step-level outcomes can identify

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

- `Digest: November 30–December 3`; ledger line 546; section: Broader very interesting machine learning; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Within-task hazards of AI agents: what time-horizon curves, repeated runs and step-level outcomes can identify** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): Revision; v2; abstract; Wed listing
- `Digest: November 30–December 3` finding cell (verbatim): The authors prove that time-horizon survival curves cannot identify within-task agent failure hazards—log-logistic curves with slope beta <= 1 are mixtures of constant-hazard curves and proportional-hazards frailty models remain unidentifiable without conditionally independent repeated runs—and that identifying within-task hazard requires step-level prefix checks rather than end-of-task outcomes. Across four preregistered experiments on two open reasoning models, asking for twice as many steps lowered paired first-step accuracy each time, driven primarily by longer prompt lists (144 more input tokens on the first model and about half on the second), alongside a re-analysis of METR run-level data. ([abstract](https://arxiv.org/abs/2611.32415))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Important evaluation-methodology correction for agentic safety and forecasting, showing standard time-horizon fits confound within-task hazard with task heterogeneity and prompt-length sensitivity. Abstract-only: omits model identities, exact accuracy deltas, frailty-interval bounds, and quantitative outcomes of the METR re-analysis. ([abstract](https://arxiv.org/abs/2611.32415))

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

- Current record page: https://arxiv.org/abs/2611.32415
- Versioned PDF: https://arxiv.org/pdf/2611.32415v2
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-07.xml` (SHA-256 `ea502c601d5d133afd53226dd802f446d0e0286de8f8ab9378596f8ee89a1d8e`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.32415 (captured bytes SHA-256 `f1c58efdcd8b43024674aeb31265d7d8836b74031509f0c4f95287bcb34c5673`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.32415.html` (SHA-256 `759a6ef3b500af5a6095df9cce1a39dff4998b25e2c95fa96b33801fa15cfb37`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 546

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
