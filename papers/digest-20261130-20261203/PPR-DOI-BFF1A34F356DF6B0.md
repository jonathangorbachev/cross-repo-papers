---
type: paper
provenance: external-literature
paper_id: PPR-DOI-BFF1A34F356DF6B0
title: "Outputs Converge Faster than Hidden States in Trained Deep ResNets"
authors: ["William Gibson", "Christoph Reisinger"]
year: 2026
doi: "10.48550/arxiv.2611.36345"
doi_type: arxiv-repository-doi
arxiv: "2611.36345v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.36345"
latest_url: "https://arxiv.org/abs/2611.36345"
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
categories: ["stat.ML", "cs.LG", "math.PR"]
primary_category: "stat.ML"
digest_date: 2026-12-03
digest_section: "Model dynamics and physics"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "00122b4580e8bac519b140c9ea8e62c8dcaedbc4c7b46c6f1312f2d0c3c22e36"
datacite_json_sha256: "a8fed9f38c437226ae54358a0fb4b70b83219b4f9b160c5190d1583f8fc27db1"
arxiv_abs_html_sha256: "09506180feb7c5afe9bfc3aefdc6b9e0156ea17b434325aacdfb5cee9c6dcade"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Outputs Converge Faster than Hidden States in Trained Deep ResNets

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

- `Digest: November 30–December 3`; ledger line 505; section: Model dynamics and physics; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Outputs Converge Faster than Hidden States in Trained Deep ResNets** · P2
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; abstract; Mon listing
- `Digest: November 30–December 3` finding cell (verbatim): For MLU-parameterized ResNets of depth $L$, two-layer MLP width $M$, and embedding dimension $D$ trained by clipped gradient descent on convex losses, model outputs converge to the infinite-width-and-depth limit in the Hessian-induced pseudometric at high-probability rate $\frac1L+\frac1{\sqrt{LM}}+\frac D{LM}$ (up to logs in steps $K$ and failure probability) for Gaussian initialization, plus $\mathcal O\big(\sqrt{\log D/(LM)}\big)$ for Stein-kernel non-Gaussian initializations. The bound holds under $D=\mathcal O\big(M\wedge (LM^{2/3})\big)$, admitting practical $D\asymp M\asymp L^2$ scaling. ([abstract](https://arxiv.org/abs/2611.36345))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Advances model dynamics and scaling theory for deep residual networks in the MLU regime, proving sharp depth-width-embedding convergence rates for outputs. Abstract-only: restricted to convex losses, two-layer perceptron blocks, and clipped gradient descent without empirical experiments or non-convex validation. ([abstract](https://arxiv.org/abs/2611.36345))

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

- Current record page: https://arxiv.org/abs/2611.36345
- Versioned PDF: https://arxiv.org/pdf/2611.36345v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-08.xml` (SHA-256 `00122b4580e8bac519b140c9ea8e62c8dcaedbc4c7b46c6f1312f2d0c3c22e36`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.36345 (captured bytes SHA-256 `a8fed9f38c437226ae54358a0fb4b70b83219b4f9b160c5190d1583f8fc27db1`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.36345.html` (SHA-256 `09506180feb7c5afe9bfc3aefdc6b9e0156ea17b434325aacdfb5cee9c6dcade`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 505

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
