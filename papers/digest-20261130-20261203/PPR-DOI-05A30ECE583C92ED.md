---
type: paper
provenance: external-literature
paper_id: PPR-DOI-05A30ECE583C92ED
title: "A Boltzmann Kernel for Discrete Diffusion: How Locality and Equivariance Explain Creativity"
authors: ["Alberto Bechara", "Navonil Neogi", "Nabil Iqbal", "Erik J. Bekkers", "Maria Esteban-Casadevall"]
year: 2026
doi: "10.48550/arxiv.2611.37573"
doi_type: arxiv-repository-doi
arxiv: "2611.37573v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.37573"
latest_url: "https://arxiv.org/abs/2611.37573"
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
arxiv_api_bytes_sha256: "2c5e9de4a4bb287ab02c0b846177753b16f45e0f3229dc228b698b3896454b03"
datacite_json_sha256: "f173775831946dd6f663f9cc774e1261118fb6d495b57b549d262d4544d0d3aa"
arxiv_abs_html_sha256: "801ba758c2c1f1eb639076ce2d7317ee739b7816efbfb6c084f3a187824c9e41"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# A Boltzmann Kernel for Discrete Diffusion: How Locality and Equivariance Explain Creativity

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

- `Digest: November 30–December 3`; ledger line 507; section: Model dynamics and physics; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **A Boltzmann Kernel for Discrete Diffusion: How Locality and Equivariance Explain Creativity** · P2
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; abstract; Mon listing
- `Digest: November 30–December 3` finding cell (verbatim): Under locality and translation-equivariance constraints, the optimal Uniform Discrete Diffusion Model (UDM) denoiser reduces analytically to a Boltzmann-like kernel weighting training patches exponentially by Hamming distance, closely matching trained denoisers on MNIST and CIFAR-10 except where larger receptive fields or vocabularies thin local patch coverage. An extended relaxed kernel formulation likewise captures empirical generalization in Masked Diffusion Models (MDMs). ([abstract](https://arxiv.org/abs/2611.37573))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Extends statistical-physics kernel explanations of diffusion generalization and memorization-creativity transitions from continuous to discrete and masked diffusion architectures. Abstract-only: model sizes, training protocols, quantitative agreement metrics, and applicability to text-scale discrete diffusion are omitted. ([abstract](https://arxiv.org/abs/2611.37573))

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

- Current record page: https://arxiv.org/abs/2611.37573
- Versioned PDF: https://arxiv.org/pdf/2611.37573v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-10.xml` (SHA-256 `2c5e9de4a4bb287ab02c0b846177753b16f45e0f3229dc228b698b3896454b03`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.37573 (captured bytes SHA-256 `f173775831946dd6f663f9cc774e1261118fb6d495b57b549d262d4544d0d3aa`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.37573.html` (SHA-256 `801ba758c2c1f1eb639076ce2d7317ee739b7816efbfb6c084f3a187824c9e41`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 507

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
