---
type: paper
provenance: external-literature
paper_id: PPR-DOI-F071EC0138AC5FD6
title: "Novelty geometry, plasticity locus, and interference in hierarchical neural networks"
authors: ["Jasmeet Singh Bindra", "Siddharth Panwar"]
year: 2026
doi: "10.48550/arxiv.2611.38623"
doi_type: arxiv-repository-doi
arxiv: "2611.38623v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.38623"
latest_url: "https://arxiv.org/abs/2611.38623"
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
categories: ["cs.LG", "cs.NE"]
primary_category: "cs.LG"
digest_date: 2026-12-03
digest_section: "Model dynamics and physics"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "74feb5231198c5d933eaeb6590ccd3996ed7b2061c91f59717c32e9efac7c555"
datacite_json_sha256: "85e59633177b649fc64de77e423a13ae4d1cba6066fa722d6491f6fa83e71b6d"
arxiv_abs_html_sha256: "246e6f76952114a751569d0368a2254689f9640a60e3cd0b2b2632afe99380c5"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Novelty geometry, plasticity locus, and interference in hierarchical neural networks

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

- `Digest: November 30–December 3`; ledger line 511; section: Model dynamics and physics; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Novelty geometry, plasticity locus, and interference in hierarchical neural networks** · P2
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: November 30–December 3` finding cell (verbatim): Analyzing hierarchical adaptation in deep linear networks, the authors classify pure novelty into four types relative to learned input and output subspaces, show $L\ge3$ doubly novel saddles escape interference-free flow in $Θ(\varepsilon^{-(L-2)})$, and bound upper-level interference and safe partial-replay conditions. Nonlinear experiments show precision-localised plasticity cuts median old-digit accuracy loss from 23.8 to 0.45 percentage points on unseen MNIST digits, while pre-learning layer tangent kernels forecast stage-wise interference in CIFAR-10 CNNs ($r=0.79$, $ρ=0.83$) and old-class KL divergence across ResNet-18 blocks ($r=0.942$, $ρ=0.90$; optimal stage in 52/60 familiar-output conditions). ([abstract](https://arxiv.org/abs/2611.38623))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Connects model dynamics/physics to continual post-training by tying subspace novelty geometry to predictive layerwise interference metrics and localized plasticity. Abstract-only: omits sample sizes, run/seed counts, new-task accuracy tradeoffs against continual-learning baselines, and validation beyond vision CNNs/ResNet-18. ([abstract](https://arxiv.org/abs/2611.38623))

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

- Current record page: https://arxiv.org/abs/2611.38623
- Versioned PDF: https://arxiv.org/pdf/2611.38623v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-11.xml` (SHA-256 `74feb5231198c5d933eaeb6590ccd3996ed7b2061c91f59717c32e9efac7c555`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.38623 (captured bytes SHA-256 `85e59633177b649fc64de77e423a13ae4d1cba6066fa722d6491f6fa83e71b6d`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.38623.html` (SHA-256 `246e6f76952114a751569d0368a2254689f9640a60e3cd0b2b2632afe99380c5`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 511

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
