---
type: paper
provenance: external-literature
paper_id: PPR-DOI-ECC2322A6E9A21B9
title: "Coreset-Induced Conditional Velocity Flow Matching"
authors: ["Zihua She", "Jianxi Su", "Xiao Wang"]
year: 2026
doi: "10.48550/arxiv.2605.12951"
doi_type: arxiv-repository-doi
arxiv: "2605.12951v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2605.12951"
latest_url: "https://arxiv.org/abs/2605.12951"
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
categories: ["stat.ML", "cs.LG"]
primary_category: "stat.ML"
digest_date: 2026-11-09
digest_section: "Robot datapoint value and model-relative learnability"
digest_listing_type: Revision
digest_version_cell: v3
digest_priority: P3
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c"
arxiv_api_bytes_sha256: "267902b2127040df2b60c04a4519feafe7d846ddbd5a29f16b385e7dc7dcb5a4"
datacite_json_sha256: "39500e09aaa76ae0608c2c264c0c4b896abb659bf1d7553b76480079a35d27e0"
arxiv_abs_html_sha256: "0e020736c0b01b7af17fe7111bec4d83a38d555254b3ce9c5f178962bf7d2e01"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261109
digest_source: "[[syntheses/digest-20261109/SYN-ALL-TOPICS-ARXIV-DIGEST-20261109|November 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261109, metadata-only]
---

# Coreset-Induced Conditional Velocity Flow Matching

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

- `Digest: November 9`; ledger line 316; section: Robot datapoint value and model-relative learnability; priority: P3; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 9` paper/priority cell (verbatim): **Coreset-Induced Conditional Velocity Flow Matching** · P3
- `Digest: November 9` status/evidence cell (verbatim): Revision; v3; abstract; Mon listing
- `Digest: November 9` finding cell (verbatim): CCVFM replaces the inner Gaussian source of hierarchical flow matching with a closed-form Gaussian mixture built from an entropic Sinkhorn coreset of the target, so the conditional velocity law can be sampled without a learned inner sampler, and a lightweight correction flow then learns only the surrogate-to-target residual. It proves that the surrogate transport cost equals the target-surrogate Wasserstein gap under an explicit compression assumption whereas the noise-source analogue has a dimension-scale lower bound, and reports competitive few-step generation on MNIST, CIFAR-10, ImageNet-32 and CelebA-HQ under matched architectures. ([abstract](https://arxiv.org/abs/2605.12951))
- `Digest: November 9` relevance and boundary cell (verbatim): Replacing a learned sampler with a coreset-derived source is a data-selection decision inside a generative model, so the Wasserstein-gap argument is a rare case where a coreset's effect on the target objective is bounded rather than only measured. Abstract-only: the bound holds under a stated compression assumption, the image experiments match architecture but not training cost, and nothing here addresses a learner-conditioned selection of training examples. ([abstract](https://arxiv.org/abs/2605.12951))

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

- Current record page: https://arxiv.org/abs/2605.12951
- Versioned PDF: https://arxiv.org/pdf/2605.12951v3
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-03.xml` (SHA-256 `267902b2127040df2b60c04a4519feafe7d846ddbd5a29f16b385e7dc7dcb5a4`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2605.12951 (captured bytes SHA-256 `39500e09aaa76ae0608c2c264c0c4b896abb659bf1d7553b76480079a35d27e0`)
- Frozen digest artifact: `attachments/arxiv-digest-20261109/digest.md` SHA-256 `d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c`
- Digest ledger line: 316

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

