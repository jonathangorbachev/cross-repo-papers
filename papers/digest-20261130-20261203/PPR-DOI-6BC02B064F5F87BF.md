---
type: paper
provenance: external-literature
paper_id: PPR-DOI-6BC02B064F5F87BF
title: "Optimal higher order convergence rates for the MUON optimizer"
authors: ["Thomas Beretti", "Steffen Dereich", "Thang Do", "Arnulf Jentzen"]
year: 2026
doi: "10.48550/arxiv.2611.15825"
doi_type: arxiv-repository-doi
arxiv: "2611.15825v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2611.15825"
latest_url: "https://arxiv.org/abs/2611.15825"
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
categories: ["math.OC"]
primary_category: "math.OC"
digest_date: 2026-12-03
digest_section: "Pre-training"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P2
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "a79aa8252de225de09d73232c298068cf5f47196880581c6536902c2fb8656d6"
datacite_json_sha256: "5be4e886dbac4edaee4fa46528e148598be2ba0fce3f3f6567b079d78580e3e1"
arxiv_abs_html_sha256: "1257154ffe6d3452c482cad7ef777c7c02c6f136300196d1fca83b9bafb63abd"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Optimal higher order convergence rates for the MUON optimizer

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

- `Digest: November 30–December 3`; ledger line 130; section: Pre-training; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Optimal higher order convergence rates for the MUON optimizer** · P2
- `Digest: November 30–December 3` status/evidence cell (verbatim): Revision; v2; abstract; Mon listing
- `Digest: November 30–December 3` finding cell (verbatim): Proposing a formal convergence-speed measure for gradient-based optimizers in a neighborhood of a local minimizer with Hessian condition number χ ∈ (1,∞), the authors establish optimal convergence rates for standard gradient descent, momentum, RMSprop, Adam, and MUON. Specifically, they prove MUON attains the accelerated local rate (√χ+1)^{-1}(√χ-1) matching Polyak momentum and Adam—strictly faster than gradient descent's (χ+1)^{-1}(χ-1)—and establish optimality of the obtained rates. ([abstract](https://arxiv.org/abs/2611.15825))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Provides foundational optimization theory for model training dynamics, placing MUON on the same local optimal-rate footing as momentum and Adam. Abstract-only: restricts analysis to local neighborhoods of minimizers without specifying matrix/smoothness assumptions or validating against empirical pre-training trajectories. ([abstract](https://arxiv.org/abs/2611.15825))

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

- Current record page: https://arxiv.org/abs/2611.15825
- Versioned PDF: https://arxiv.org/pdf/2611.15825v2
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-05.xml` (SHA-256 `a79aa8252de225de09d73232c298068cf5f47196880581c6536902c2fb8656d6`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.15825 (captured bytes SHA-256 `5be4e886dbac4edaee4fa46528e148598be2ba0fce3f3f6567b079d78580e3e1`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.15825.html` (SHA-256 `1257154ffe6d3452c482cad7ef777c7c02c6f136300196d1fca83b9bafb63abd`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 130

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
