---
type: paper
provenance: external-literature
paper_id: PPR-DOI-3EC59F2DE65AA346
title: "Asymmetric Activations Keep Sinking Preactivations: A Mechanism of Plasticity Loss in MLPs and CNNs, with the kunekune Activation"
authors: ["Issa Nakatsuka", "Masayoshi Kubo"]
year: 2026
doi: "10.48550/arxiv.2611.40882"
doi_type: arxiv-repository-doi
arxiv: "2611.40882v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.40882"
latest_url: "https://arxiv.org/abs/2611.40882"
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
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "e7276a82f0103653aa35f2b19c10664239947f90c6f47b693ff0f79467e0f4f8"
datacite_json_sha256: "adced267219d236c8455b2a2e97a2d7cc91e360933579667f1f33eca12af97df"
arxiv_abs_html_sha256: "9b4ee438a0eb441a7557f63d1131f88305287ef7f694112fd3ea7008e3dbec4d"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Asymmetric Activations Keep Sinking Preactivations: A Mechanism of Plasticity Loss in MLPs and CNNs, with the kunekune Activation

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

- `Digest: November 30–December 3`; ledger line 517; section: Model dynamics and physics; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Asymmetric Activations Keep Sinking Preactivations: A Mechanism of Plasticity Loss in MLPs and CNNs, with the kunekune Activation** · P2
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: November 30–December 3` finding cell (verbatim): The authors trace continual-learning plasticity loss to task-switch readout gradients that push asymmetric-activation preactivations negative and shrink their derivatives, showing in normalization-free MLPs and CNNs that blocking those gradient paths, capping scale, or swapping only the activation derivative bidirectionally controls adaptation. On Continual ImageNet, path-blocking and the scale-matched kunekune activation remove plasticity loss (and cut it by 70-80% on Permuted MNIST), while in a Transformer and a small language model working interventions act on the shared output or embedding layers. ([abstract](https://arxiv.org/abs/2611.40882))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Offers a causal mechanism and targeted activation fix for model training dynamics and continual post-training, with an explicit scope boundary between normalization-free MLPs/CNNs and shared-head Transformers. Abstract-only: lacks exact accuracy numbers, comparisons against the seven existing methods, normalization-layer ablations, and quantitative Transformer or language-model results. ([abstract](https://arxiv.org/abs/2611.40882))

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

- Current record page: https://arxiv.org/abs/2611.40882
- Versioned PDF: https://arxiv.org/pdf/2611.40882v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-15.xml` (SHA-256 `e7276a82f0103653aa35f2b19c10664239947f90c6f47b693ff0f79467e0f4f8`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.40882 (captured bytes SHA-256 `adced267219d236c8455b2a2e97a2d7cc91e360933579667f1f33eca12af97df`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.40882.html` (SHA-256 `9b4ee438a0eb441a7557f63d1131f88305287ef7f694112fd3ea7008e3dbec4d`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 517

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
