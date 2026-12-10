---
type: paper
provenance: external-literature
paper_id: PPR-DOI-AF44C05F8E566A40
title: "FOGO: Forgetting-aware Orthogonalization Optimizer"
authors: ["Toan Nguyen", "Yang Liu", "Trung Le", "Celso de Melo", "Flora D. Salim"]
year: 2026
doi: "10.48550/arxiv.2606.10406"
doi_type: arxiv-repository-doi
arxiv: "2606.10406v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2606.10406"
latest_url: "https://arxiv.org/abs/2606.10406"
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
categories: ["cs.LG", "cs.AI"]
primary_category: "cs.LG"
digest_date: 2026-12-03
digest_section: "Pre-training"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P3
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "4c203adcbc73d3f55f417b8d2956e83a35401bcfac9966ce34f761a64b9121bb"
datacite_json_sha256: "19969066f19e28ff4d1e9db1e1a068112c8e11abb5d324e0f4e1821f2d32dbb4"
arxiv_abs_html_sha256: "2a1106b4ce2e8d7faf67634385b34e1ee0a24971bc171de5522a1866502ca883"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# FOGO: Forgetting-aware Orthogonalization Optimizer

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

- `Digest: November 30–December 3`; ledger line 150; section: Pre-training; priority: P3; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **FOGO: Forgetting-aware Orthogonalization Optimizer** · P3
- `Digest: November 30–December 3` status/evidence cell (verbatim): Revision; v2; abstract; Mon listing
- `Digest: November 30–December 3` finding cell (verbatim): Frames dominant mini-batch gradient interference as short-term forgetting and introduces FOGO, an optimizer that spectrally orthogonalizes momentum updates and applies lightweight orthogonal corrections against a random-projection codebook of past directions without storing raw data (plus a second-order variant for replay-free task sequences). Across class-imbalanced classification, continual vision shifts, continual LLaVA-7B fine-tuning, and GPT-2 pretraining, FOGO is reported to improve convergence and knowledge retention over Adam and Muon. ([abstract](https://arxiv.org/abs/2606.10406))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Targets pre-training and continual post-training optimization dynamics by unifying mini-batch gradient interference and continual forgetting against Adam and Muon. Abstract-only: provides no quantitative loss, accuracy, or forgetting numbers, memory/runtime overhead figures, or hyperparameter and seed controls. ([abstract](https://arxiv.org/abs/2606.10406))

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

- Current record page: https://arxiv.org/abs/2606.10406
- Versioned PDF: https://arxiv.org/pdf/2606.10406v2
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-03.xml` (SHA-256 `4c203adcbc73d3f55f417b8d2956e83a35401bcfac9966ce34f761a64b9121bb`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2606.10406 (captured bytes SHA-256 `19969066f19e28ff4d1e9db1e1a068112c8e11abb5d324e0f4e1821f2d32dbb4`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2606.10406.html` (SHA-256 `2a1106b4ce2e8d7faf67634385b34e1ee0a24971bc171de5522a1866502ca883`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 150

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
