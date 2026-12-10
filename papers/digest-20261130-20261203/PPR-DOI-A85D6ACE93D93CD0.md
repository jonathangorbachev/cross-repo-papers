---
type: paper
provenance: external-literature
paper_id: PPR-DOI-A85D6ACE93D93CD0
title: "Neural Scaling Laws and Feature Learning in Quadratic Neural Networks"
authors: ["Miaowen Dong", "Longde Huang", "Max Guillen"]
year: 2026
doi: "10.48550/arxiv.2612.03672"
doi_type: arxiv-repository-doi
arxiv: "2612.03672v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2612.03672"
latest_url: "https://arxiv.org/abs/2612.03672"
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
categories: ["cs.LG"]
primary_category: "cs.LG"
digest_date: 2026-12-03
digest_section: "Pre-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "70721e81485d8bd10e86b0bd38d1835213071bd53e171d7573c0b453a1045b69"
datacite_json_sha256: "a168b1a5369e34b8be45dba9973fffcf99cb5c81e9656ce10fc849e6a651309b"
arxiv_abs_html_sha256: "dd7085464d2943fcf9830fcd6d1c11278cee7662b8877839461410af5533b34c"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Neural Scaling Laws and Feature Learning in Quadratic Neural Networks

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

- `Digest: November 30–December 3`; ledger line 149; section: Pre-training; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Neural Scaling Laws in Quadratic Neural Networks** · P2
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; abstract; Thu listing
- `Digest: November 30–December 3` finding cell (verbatim): Using a diagrammatic framework for random-matrix averages on a quadratic random-feature model, the authors derive the leading closed-form feature-learning correction to test-loss scaling with model size $N$ and dataset size $T$, showing that for clean labels it alters the scaling-law prefactor rather than exponents and breaks parameter-data interchangeability depending on $T/N$, spectral decay, and meta-feature choice. Numerical experiments on MNIST and CIFAR-10 confirm that the correction matches Gaussian inputs with the same covariance. ([abstract](https://arxiv.org/abs/2612.03672))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Advances theoretical model dynamics and neural scaling laws by analytically isolating how minimal feature learning reshapes scaling prefactors and parameter-data symmetry. Abstract-only: covers only the leading perturbative correction in a quadratic random-feature model, leaving noisy labels, deep networks, and non-perturbative regimes unexamined. ([abstract](https://arxiv.org/abs/2612.03672))

Also listed in the December 4 digest (same identity; the note lives in the November 30–December 3 collection):

- `Digest: December 4`; ledger line 174; section: Pre-training; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 4` paper/priority cell (verbatim): **Neural Scaling Laws and Feature Learning in Quadratic Neural Networks** · P2
- `Digest: December 4` status/evidence cell (verbatim): Revision; v2; abstract; Fri listing; prior digest
- `Digest: December 4` finding cell (verbatim): Introduces a diagrammatic random-matrix framework for a solvable quadratic random-feature model with model size N and dataset size T, deriving the leading feature-learning correction to test-loss scaling in closed form. For clean labels, feature learning changes the scaling-law prefactor rather than its exponents—helping or hurting depending on T/N, data spectral decay, and meta-feature choice while breaking parameter-data interchangeability—and matches Gaussian-covariance predictions on MNIST and CIFAR-10. ([abstract](https://arxiv.org/abs/2612.03672))
- `Digest: December 4` relevance and boundary cell (verbatim): Clean theoretical bridge between random-feature scaling laws and feature-learning dynamics in pre-training theory. Abstract-only: leaves out explicit scaling exponents, asymptotic regime assumptions, noisy-label behavior, and quantitative fit residuals on MNIST and CIFAR-10. ([abstract](https://arxiv.org/abs/2612.03672))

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

- Current record page: https://arxiv.org/abs/2612.03672
- Versioned PDF: https://arxiv.org/pdf/2612.03672v2
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/shared/arxiv/overlap-batch-01.xml` (SHA-256 `70721e81485d8bd10e86b0bd38d1835213071bd53e171d7573c0b453a1045b69`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.03672 (captured bytes SHA-256 `a168b1a5369e34b8be45dba9973fffcf99cb5c81e9656ce10fc849e6a651309b`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/shared/abs/2612.03672.html` (SHA-256 `dd7085464d2943fcf9830fcd6d1c11278cee7662b8877839461410af5533b34c`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 149 (and 174 in the December 4 digest)

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
