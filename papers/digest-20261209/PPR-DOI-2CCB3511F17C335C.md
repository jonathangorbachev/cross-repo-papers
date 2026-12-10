---
type: paper
provenance: external-literature
paper_id: PPR-DOI-2CCB3511F17C335C
title: "High-dimensional learning dynamics of multi-pass Stochastic Gradient Descent in multi-index models"
authors: ["Zhou Fan", "Leda Wang"]
year: 2026
doi: "10.48550/arxiv.2601.21093"
doi_type: arxiv-repository-doi
arxiv: "2601.21093v4"
arxiv_version: v4
url: "https://doi.org/10.48550/arxiv.2601.21093"
latest_url: "https://arxiv.org/abs/2601.21093"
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
categories: ["stat.ML", "cs.LG", "math.OC", "math.PR", "math.ST"]
primary_category: "stat.ML"
digest_date: 2026-12-09
digest_section: "Model dynamics and physics"
digest_listing_type: Revision
digest_version_cell: v4
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e"
arxiv_api_bytes_sha256: "2f56099e173e0b33c382e5e56c15dd4029f65cce57984d47bed83e2f477c0f45"
datacite_json_sha256: "35b88ebc883aab6089f6cc66fe0ddca46b9b109910cf3bbf1e2f1c40d16c5711"
arxiv_abs_html_sha256: "feeaea5538dd0146c95190415ace26713f848bde10abc7d76cfb4bbfa6fcf0ea"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261209
digest_source: "[[syntheses/digest-20261209/SYN-ALL-TOPICS-ARXIV-DIGEST-20261209|December 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261209, metadata-only]
---

# High-dimensional learning dynamics of multi-pass Stochastic Gradient Descent in multi-index models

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

- `Digest: December 9`; ledger line 233; section: Model dynamics and physics; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 9` paper/priority cell (verbatim): **High-dimensional learning dynamics of multi-pass Stochastic Gradient Descent in multi-index models** · P2
- `Digest: December 9` status/evidence cell (verbatim): Revision; v4; abstract; Wed listing
- `Digest: December 9` finding cell (verbatim): Derives an asymptotically exact continuous-time scaling limit for multi-pass SGD on non-convex multi-index models under proportional high-dimensional scaling, sub-linear batch sizes, and critical learning rates as dynamical mean-field equations driven by a scalar Poisson jump process. Shows this limit unifies empirical-risk gradient flow, online SGD overlap ODEs, and least-squares diffusion approximations while diverging from diffusion and gradient flow outside those regimes. ([abstract](https://arxiv.org/abs/2601.21093))
- `Digest: December 9` relevance and boundary cell (verbatim): Advances theoretical model dynamics by characterizing multi-pass SGD sampling noise as Poisson jumps distinct from standard diffusion approximations. Abstract-only: purely asymptotic theory with no finite-sample convergence rates or empirical checks. ([abstract](https://arxiv.org/abs/2601.21093))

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

- Current record page: https://arxiv.org/abs/2601.21093
- Versioned PDF: https://arxiv.org/pdf/2601.21093v4
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261209/arxiv/batch-00.xml` (SHA-256 `2f56099e173e0b33c382e5e56c15dd4029f65cce57984d47bed83e2f477c0f45`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2601.21093 (captured bytes SHA-256 `35b88ebc883aab6089f6cc66fe0ddca46b9b109910cf3bbf1e2f1c40d16c5711`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261209/abs/2601.21093.html` (SHA-256 `feeaea5538dd0146c95190415ace26713f848bde10abc7d76cfb4bbfa6fcf0ea`)
- Frozen digest artifact: `attachments/arxiv-digest-20261209/digest.md` SHA-256 `d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e`
- Digest ledger line: 233

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
