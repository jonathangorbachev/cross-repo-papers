---
type: paper
provenance: external-literature
paper_id: PPR-DOI-A30D23F899B4B19D
title: "On the Theoretical Foundations of Data Exchange Economies"
authors: ["Hannaneh Akrami", "Bhaskar Ray Chaudhury", "Jugal Garg", "Aniket Murhekar"]
year: 2024
doi: "10.48550/arxiv.2412.01968"
doi_type: arxiv-repository-doi
arxiv: "2412.01968v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2412.01968"
latest_url: "https://arxiv.org/abs/2412.01968"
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
categories: ["cs.GT"]
primary_category: "cs.GT"
digest_date: 2026-11-11
digest_section: "Robot datapoint value and model-relative learnability"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P3
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d"
arxiv_api_bytes_sha256: "0938292880cdfb17990f15053c6adb7a4143c562ec73b016efbf2291436b7b03"
datacite_json_sha256: "71b16c3c18020e9058b62647cccd4064a9edec6fb14dd176216010661d8bc8c5"
arxiv_abs_html_sha256: "608e01dd0ceb2545d597e210d4677cc9bbb8d1c7963fb4b8052f7dcff3b37487"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# On the Theoretical Foundations of Data Exchange Economies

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

- `Digest: November 11`; ledger line 274; section: Robot datapoint value and model-relative learnability; priority: P3; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **On the Theoretical Foundations of Data Exchange Economies** · P3
- `Digest: November 11` status/evidence cell (verbatim): Revision; v2; abstract; Wed listing
- `Digest: November 11` finding cell (verbatim): The paper proposes a payment-free data-exchange framework with reciprocal fairness, in which each agent's utility is proportional to its contribution as measured by credit-sharing functions such as Shapley share and proportional share, and core-stability, which requires that no coalition prefer an exchange among itself, and proves that fair and stable exchanges exist for all monotone continuous utility functions. For monotone submodular utilities and cross-monotone credit-sharing functions it presents a local search algorithm for approximate fair and stable exchanges and proves the problem lies in CLS, the intersection of PPAD and PLS, under mild assumptions. ([abstract](https://arxiv.org/abs/2412.01968))
- `Digest: November 11` relevance and boundary cell (verbatim): This bears on the data program's question of what a contribution is worth, because Shapley share supplies an axiomatic per-datapoint credit that the same accounting could apply when a 9D data-selection decision needs a group-fair split of value. Abstract-only: the existence and complexity claims come with no dataset, model or empirical exchange, so nothing in the abstract shows that Shapley-share reciprocity tracks realized model improvement or that core-stability is achievable under realistic utility noise. ([abstract](https://arxiv.org/abs/2412.01968))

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

- Current record page: https://arxiv.org/abs/2412.01968
- Versioned PDF: https://arxiv.org/pdf/2412.01968v2
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-00.xml` (SHA-256 `0938292880cdfb17990f15053c6adb7a4143c562ec73b016efbf2291436b7b03`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2412.01968 (captured bytes SHA-256 `71b16c3c18020e9058b62647cccd4064a9edec6fb14dd176216010661d8bc8c5`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 274

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

