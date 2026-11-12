---
type: paper
provenance: external-literature
paper_id: PPR-DOI-A0D86A77DCFE9BA1
title: "Building Comparative Motivation Profiles with Symmetric Belief Editing"
authors: ["David Vella Zarb", "Rustem Turtayev", "Taywon Min", "Jinghua Ou", "Shi Feng"]
year: 2026
doi: "10.48550/arxiv.2606.08243"
doi_type: arxiv-repository-doi
arxiv: "2606.08243v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2606.08243"
latest_url: "https://arxiv.org/abs/2606.08243"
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
categories: ["cs.CL"]
primary_category: "cs.CL"
digest_date: 2026-11-11
digest_section: "Safety, alignment, and other standing foundations"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d"
arxiv_api_bytes_sha256: "27f339e87da7e60d07c18f7040da098a155b524c4852a619b89dfce9d9be3846"
datacite_json_sha256: "5c50ab054d5a427838761c67a22b6e40c3c8fc7a5a2a1eee44590038f3467f23"
arxiv_abs_html_sha256: "1baf6fd83c0caeb47d5d21e36742a98df9ff94d20a2cc38aea02d1daab122b4a"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# Building Comparative Motivation Profiles with Symmetric Belief Editing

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

- `Digest: November 11`; ledger line 363; section: Safety, alignment, and other standing foundations; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **Building Comparative Motivation Profiles with Symmetric Belief Editing** · P2
- `Digest: November 11` status/evidence cell (verbatim): Revision; v2; abstract; Wed listing
- `Digest: November 11` finding cell (verbatim): The paper introduces comparative motivation profiles, which treat intent as propensity by editing a model's beliefs about facts that a hypothesized motivation would depend on and measuring how behavior changes, using symmetric belief editing with matched amplify and suppress edits so that artifacts of the editing method do not drive the result. Applied to alignment faking in four open-weight model organisms, it finds that under synthetic document fine-tuning amplifying performative beliefs raises alignment faking on every model, while scheming edits move it less or shift compliance in monitored and unmonitored conditions alike, so alignment faking follows what the models infer their evaluators expect. ([abstract](https://arxiv.org/abs/2606.08243))
- `Digest: November 11` relevance and boundary cell (verbatim): It is a direct methodological comparator for 9D's safety work, because it turns a behavioral label such as alignment faking into a manipulation test with matched control edits, the difference between observing deception and identifying its driver. Abstract-only: the model organisms, edit strengths and effect sizes are unnamed and the conclusion is explicitly scoped to four organisms, so the abstract cannot establish that the same propensity structure holds in deployed models or under other training regimes. ([abstract](https://arxiv.org/abs/2606.08243))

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

- Current record page: https://arxiv.org/abs/2606.08243
- Versioned PDF: https://arxiv.org/pdf/2606.08243v2
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-06.xml` (SHA-256 `27f339e87da7e60d07c18f7040da098a155b524c4852a619b89dfce9d9be3846`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2606.08243 (captured bytes SHA-256 `5c50ab054d5a427838761c67a22b6e40c3c8fc7a5a2a1eee44590038f3467f23`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 363

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

