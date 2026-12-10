---
type: paper
provenance: external-literature
paper_id: PPR-DOI-2FD9FBB48FEDF3DE
title: "Learning interpretable Schur forms of recurrent weight matrices"
authors: ["Alexander Lanine", "Liana Akobian", "N Alex Cayco-Gajic"]
year: 2026
doi: "10.48550/arxiv.2612.02840"
doi_type: arxiv-repository-doi
arxiv: "2612.02840v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.02840"
latest_url: "https://arxiv.org/abs/2612.02840"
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
categories: ["cs.LG", "q-bio.NC"]
primary_category: "cs.LG"
digest_date: 2026-12-03
digest_section: "Model dynamics and physics"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P3
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "48d3c8fcd756f8d4ce7d000fb96584d1e94f3b849eea94363fc1fdf7bd5145e5"
datacite_json_sha256: "dc82f0712c5c9cec9082eab6ae38c3168116df620481b0baf66e0279e99f7f90"
arxiv_abs_html_sha256: "56b085dded15b2325355c43c2a7fbfc1632135c57a305f75c1800c040a0918c6"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Learning interpretable Schur forms of recurrent weight matrices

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

- `Digest: November 30–December 3`; ledger line 537; section: Model dynamics and physics; priority: P3; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Learning interpretable Schur forms of recurrent weight matrices** · P3
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; abstract; Thu listing
- `Digest: November 30–December 3` finding cell (verbatim): Introduces SchurMO, a Riemannian optimization method over orthogonal similarity transformations that recovers interpretable structured Schur forms (chain, banded, and modular motifs) of recurrent weight matrices despite the Schur decomposition's combinatorial non-uniqueness. SchurMO outperforms a greedy baseline in reliability and efficiency on noisy weight matrices and uncovers latent chain-like structure linking connectivity to sequence-production dynamics in nonlinear recurrent networks. ([abstract](https://arxiv.org/abs/2612.02840))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Adjacent mech-interp and dynamical-systems tool for exposing latent feedforward circuit motifs inside dense recurrent weight matrices. Abstract-only: provides no quantitative recovery metrics, network sizes, noise levels, runtime numbers, or evaluations on large modern recurrent/state-space architectures. ([abstract](https://arxiv.org/abs/2612.02840))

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

- Current record page: https://arxiv.org/abs/2612.02840
- Versioned PDF: https://arxiv.org/pdf/2612.02840v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-20.xml` (SHA-256 `48d3c8fcd756f8d4ce7d000fb96584d1e94f3b849eea94363fc1fdf7bd5145e5`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.02840 (captured bytes SHA-256 `dc82f0712c5c9cec9082eab6ae38c3168116df620481b0baf66e0279e99f7f90`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2612.02840.html` (SHA-256 `56b085dded15b2325355c43c2a7fbfc1632135c57a305f75c1800c040a0918c6`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 537

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
