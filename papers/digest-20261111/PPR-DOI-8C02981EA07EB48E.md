---
type: paper
provenance: external-literature
paper_id: PPR-DOI-8C02981EA07EB48E
title: "You Don't Need Feature Learning to Do In-Context Learning"
authors: ["Joseph Turnbull", "Jamie Simon"]
year: 2026
doi: "10.48550/arxiv.2611.13431"
doi_type: arxiv-repository-doi
arxiv: "2611.13431v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.13431"
latest_url: "https://arxiv.org/abs/2611.13431"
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
digest_date: 2026-11-11
digest_section: "Representation-space visualization and mechanistic interpretation"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P3
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d"
arxiv_api_bytes_sha256: "311fb009cce31de7e6d8ac77ef8d090be064c410b93cd2f703e6a8fd48dfa092"
datacite_json_sha256: "807f371f2528ebf8367e6a552924c35e5522955655f8ca1dfa223c1aa43cf5d2"
arxiv_abs_html_sha256: "51cf8cead9f682f279ec883c1a749a9858ea77d4800dbbca5fa7ad164aea465c"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# You Don't Need Feature Learning to Do In-Context Learning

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

- `Digest: November 11`; ledger line 326; section: Representation-space visualization and mechanistic interpretation; priority: P3; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **You Don't Need Feature Learning to Do In-Context Learning** · P3
- `Digest: November 11` status/evidence cell (verbatim): New; v1; abstract; Wed listing
- `Digest: November 11` finding cell (verbatim): Decomposing the in-context linear regression task in the kernel eigenbasis for rotation-invariant kernel machines, the paper shows that as sample size grows the machines learn successively higher-degree components of the memorizing solution, while the generalizing solution is approximately a low-degree truncation of it. The authors conclude that generalizing on this task is underfitting the memorizing solution, that feature learning is inessential to in-context learning, and that transformers trained on such tasks memorize through the higher-order statistics their kernel theory predicts. ([abstract](https://arxiv.org/abs/2611.13431))
- `Digest: November 11` relevance and boundary cell (verbatim): Adjacent only: it is a spectral account of when a model generalizes versus memorizes, which is background for how 9D should read a learner's progress, but it concerns kernel machines on a synthetic regression task rather than the value of a datapoint for a particular learner. Abstract-only: no experiment size, transformer scale or quantitative theory-to-model fit appears, so it cannot establish that the truncation picture holds for a trained 9D learner. ([abstract](https://arxiv.org/abs/2611.13431))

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

- Current record page: https://arxiv.org/abs/2611.13431
- Versioned PDF: https://arxiv.org/pdf/2611.13431v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-28.xml` (SHA-256 `311fb009cce31de7e6d8ac77ef8d090be064c410b93cd2f703e6a8fd48dfa092`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.13431 (captured bytes SHA-256 `807f371f2528ebf8367e6a552924c35e5522955655f8ca1dfa223c1aa43cf5d2`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 326

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

