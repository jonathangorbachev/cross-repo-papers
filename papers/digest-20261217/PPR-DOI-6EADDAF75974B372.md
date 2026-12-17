---
type: paper
provenance: external-literature
paper_id: PPR-DOI-6EADDAF75974B372
title: "How Inefficient Is Natural Gradient Descent? From Exact Optimality to $Θ(\\sqrt{\\log d})$ Divergence"
authors: ["Guni Sharon", "Alan Kuhnle"]
year: 2026
doi: "10.48550/arxiv.2610.07228"
doi_type: arxiv-repository-doi
arxiv: "2610.07228v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2610.07228"
latest_url: "https://arxiv.org/abs/2610.07228"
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
digest_date: 2026-12-17
digest_section: "Model dynamics and physics"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P2
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "5a51b1e1f3aedb70abf5a46d61faca63ee51d57f65ce19abde667888ead1ba10"
arxiv_api_bytes_sha256: "cf6222c2c5f0fbc7c0942535987fafa01824b49015d6fbabcf8caafa241f40ea"
datacite_json_sha256: "5416deeebdb5f46b136f6a669c94bbed1afb6e462fa47e2b3fd772ab8acd258c"
arxiv_abs_html_sha256: "c84aa431ed36d2dfa2ae7355394d76828494b73a1ce834167eccf13097bc8016"
metadata_verified_on: 2026-12-17
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261217
digest_source: "[[syntheses/digest-20261217/SYN-ALL-TOPICS-ARXIV-DIGEST-20261217|December 17 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261217, metadata-only]
---

# How Inefficient Is Natural Gradient Descent? From Exact Optimality to $Θ(\sqrt{\log d})$ Divergence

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

- `Digest: December 17`; ledger line 190; section: Model dynamics and physics; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 17` paper/priority cell (verbatim): **How Inefficient Is Natural Gradient Descent? From Exact Optimality to $Θ(\sqrt{\log d})$ Divergence** · P2
- `Digest: December 17` status/evidence cell (verbatim): Revision; v2; abstract; Thu listing
- `Digest: December 17` finding cell (verbatim): For dually flat families under idealized forward-KL natural gradient descent (NGD), the authors bound the geodesic inefficiency ratio R (mixture-geodesic length over Fisher-Rao distance) and prove it gives an asymptotic iteration-count lower bound under per-step Fisher-chord caps. They characterize three regimes: R=1 iff dimension one or quadratic potential (under convex expectation image); dimension-free bounds under bounded third-order skewness and finite Fisher-Rao diameter (with sharp R*=pi/(2*sqrt(2)) for categoricals k>=3 despite unbounded skewness); and Theta(sqrt(log d)) growth for identical scale-family products and zero-mean Gaussian covariances, with sampled scale-product pairs reaching R~1.5 for long moves. ([abstract](https://arxiv.org/abs/2610.07228))
- `Digest: December 17` relevance and boundary cell (verbatim): Exact optimization-geometry result quantifying how far idealized NGD paths diverge from Fisher-Rao shortest paths in dually flat families. Abstract-only: covers idealized (geodesic and discrete-step) NGD on dually flat families rather than noisy stochastic natural-gradient approximations used in deep learning. ([abstract](https://arxiv.org/abs/2610.07228))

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

- Current record page: https://arxiv.org/abs/2610.07228
- Versioned PDF: https://arxiv.org/pdf/2610.07228v2
- Official export API batch bytes: `.cache/arxiv-digest-20261217/arxiv/batch-00.xml` (SHA-256 `cf6222c2c5f0fbc7c0942535987fafa01824b49015d6fbabcf8caafa241f40ea`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.07228 (captured bytes SHA-256 `5416deeebdb5f46b136f6a669c94bbed1afb6e462fa47e2b3fd772ab8acd258c`)
- Live abstract page capture: `.cache/arxiv-digest-20261217/abs/2610.07228.html` (SHA-256 `c84aa431ed36d2dfa2ae7355394d76828494b73a1ce834167eccf13097bc8016`)
- Frozen digest artifact: `attachments/arxiv-digest-20261217/digest.md` SHA-256 `5a51b1e1f3aedb70abf5a46d61faca63ee51d57f65ce19abde667888ead1ba10`
- Digest ledger line: 190

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
