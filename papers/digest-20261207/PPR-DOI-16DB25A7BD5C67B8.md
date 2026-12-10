---
type: paper
provenance: external-literature
paper_id: PPR-DOI-16DB25A7BD5C67B8
title: "Stochastic learning flow: moment equations for stochastic gradient descent at finite step size"
authors: ["Christian Schmid", "James M Murray"]
year: 2026
doi: "10.48550/arxiv.2611.00473"
doi_type: arxiv-repository-doi
arxiv: "2611.00473v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2611.00473"
latest_url: "https://arxiv.org/abs/2611.00473"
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
categories: ["cs.LG", "cond-mat.dis-nn"]
primary_category: "cs.LG"
digest_date: 2026-12-07
digest_section: "Model dynamics and physics"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P2
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: true
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "eaa0c733b5d8db0b65d23463b783c5192748a33be5af6a833a2e3fb6e7181e02"
arxiv_api_bytes_sha256: "add37e2b04d6d5ccc0bd5033cd4920635c5ea637187924c2798bf838a99f29c8"
datacite_json_sha256: "2349c41f07a509dd054981a6d28d8abefb92546b590d06d7b29251b295ce5481"
arxiv_abs_html_sha256: "0831bd20b48df06108bedb50bf7042f8bb7e42dbe7c1fb3e6759279cb486d361"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261207
digest_source: "[[syntheses/digest-20261207/SYN-ALL-TOPICS-ARXIV-DIGEST-20261207|December 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261207, metadata-only]
---

# Stochastic learning flow: moment equations for stochastic gradient descent at finite step size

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

- `Digest: December 7`; ledger line 260; section: Model dynamics and physics; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 7` paper/priority cell (verbatim): **Stochastic learning flow: moment equations for stochastic gradient descent at finite step size** · P2
- `Digest: December 7` status/evidence cell (verbatim): Revision; v2; abstract; Mon listing; prior digest
- `Digest: December 7` finding cell (verbatim): Derives stochastic learning flow (SLF) continuous-time moment equations for the parameter mean and covariance under a Gaussian closure to first order in learning rate η, showing for SGD that the mean descends a covariance- and curvature-regularized effective loss while covariance destabilizes at curvature 2/η. Across SGD ensembles of linear and nonlinear networks, SLF predicts learning curves and mean trajectories better than gradient flow, captures the first two covariance-distribution moments, and recovers full-batch edge-of-stability self-stabilization and central flow as a stationary point lowered by batch-to-batch curvature fluctuations. ([abstract](https://arxiv.org/abs/2611.00473))
- `Digest: December 7` relevance and boundary cell (verbatim): Directly relevant to training dynamics and optimization physics, unifying finite-step SGD noise, covariance evolution, and edge-of-stability behavior in closed-form dynamical equations. Abstract-only: omits Gaussian-closure approximation bounds, network architectures and widths, batch sizes, and quantitative trajectory errors against empirical SGD runs. ([abstract](https://arxiv.org/abs/2611.00473))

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

- Current record page: https://arxiv.org/abs/2611.00473
- Versioned PDF: https://arxiv.org/pdf/2611.00473v2
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261207/arxiv/batch-01.xml` (SHA-256 `add37e2b04d6d5ccc0bd5033cd4920635c5ea637187924c2798bf838a99f29c8`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.00473 (captured bytes SHA-256 `2349c41f07a509dd054981a6d28d8abefb92546b590d06d7b29251b295ce5481`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261207/abs/2611.00473.html` (SHA-256 `0831bd20b48df06108bedb50bf7042f8bb7e42dbe7c1fb3e6759279cb486d361`)
- Frozen digest artifact: `attachments/arxiv-digest-20261207/digest.md` SHA-256 `eaa0c733b5d8db0b65d23463b783c5192748a33be5af6a833a2e3fb6e7181e02`
- Digest ledger line: 260

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
