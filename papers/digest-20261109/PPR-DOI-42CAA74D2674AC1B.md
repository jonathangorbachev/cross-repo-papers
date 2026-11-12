---
type: paper
provenance: external-literature
paper_id: PPR-DOI-42CAA74D2674AC1B
title: "Reweighting for Transfer Classification: Exact Risk Conversion and Minimax Adaptation"
authors: ["Aoran Chen", "Yang Feng"]
year: 2026
doi: "10.48550/arxiv.2611.08876"
doi_type: arxiv-repository-doi
arxiv: "2611.08876v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.08876"
latest_url: "https://arxiv.org/abs/2611.08876"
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
categories: ["math.ST", "cs.LG", "stat.ML"]
primary_category: "math.ST"
digest_date: 2026-11-09
digest_section: "Robot datapoint value and model-relative learnability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c"
arxiv_api_bytes_sha256: "571bfa509cc399c5b457a03003676a0ad4dc697274d449ed435230f37670cf6b"
datacite_json_sha256: "9afa035dbc433ccc19778b95b78e5db2362aa6eade7588439e8b4a6e560cf154"
arxiv_abs_html_sha256: "cc6b7dc6e04278636d8d49ed3d3d295d31f81f828510d10a56140997b1c6da87"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261109
digest_source: "[[syntheses/digest-20261109/SYN-ALL-TOPICS-ARXIV-DIGEST-20261109|November 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261109, metadata-only]
---

# Reweighting for Transfer Classification: Exact Risk Conversion and Minimax Adaptation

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

- `Digest: November 9`; ledger line 299; section: Robot datapoint value and model-relative learnability; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 9` paper/priority cell (verbatim): **Reweighting for Transfer Classification: Exact Risk Conversion and Minimax Adaptation** · P1
- `Digest: November 9` status/evidence cell (verbatim): New; v1; abstract; Mon listing
- `Digest: November 9` finding cell (verbatim): For binary classification, the paper derives the sharpest target excess hinge-risk bound implied by mixture excess alone for each pair of laws and each positive target weight, uniformly over clipped predictors, with the conversion curve determined by density-weighted local votes. On a tilted-boundary class it establishes an all-procedure minimax classification rate separating source sampling uncertainty from relation uncertainty, and shows that on a smooth opposition class exact Gaussian SVMs with nonnegative weights suffer exponentially larger minimax risk than unrestricted procedures whenever the target sample is at most half the source sample. ([abstract](https://arxiv.org/abs/2611.08876))
- `Digest: November 9` relevance and boundary cell (verbatim): It formalizes why the value of a source is not a property of the source alone: the training problem it creates and the target's notion of error jointly determine the guarantee, which is the objective-mismatch structure a 9D learnability estimate must respect. Abstract-only: the results are for binary hinge risk under stated target models and exact Gaussian SVMs, so they cannot establish that reweighting by a finite-sample estimate improves closed-loop robot or LLM training. ([abstract](https://arxiv.org/abs/2611.08876))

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

- Current record page: https://arxiv.org/abs/2611.08876
- Versioned PDF: https://arxiv.org/pdf/2611.08876v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-14.xml` (SHA-256 `571bfa509cc399c5b457a03003676a0ad4dc697274d449ed435230f37670cf6b`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.08876 (captured bytes SHA-256 `9afa035dbc433ccc19778b95b78e5db2362aa6eade7588439e8b4a6e560cf154`)
- Frozen digest artifact: `attachments/arxiv-digest-20261109/digest.md` SHA-256 `d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c`
- Digest ledger line: 299

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

