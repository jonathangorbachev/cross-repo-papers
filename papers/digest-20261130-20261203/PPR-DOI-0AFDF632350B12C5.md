---
type: paper
provenance: external-literature
paper_id: PPR-DOI-0AFDF632350B12C5
title: "Training time and depth as a 1+1 field theory of learning"
authors: ["Nicolaus Linneu Holanda", "Ivan Eugenio Cunha"]
year: 2026
doi: "10.48550/arxiv.2611.40219"
doi_type: arxiv-repository-doi
arxiv: "2611.40219v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.40219"
latest_url: "https://arxiv.org/abs/2611.40219"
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
categories: ["cs.LG", "math-ph", "physics.class-ph", "physics.comp-ph"]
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
arxiv_api_bytes_sha256: "de93e5c8823518e8a6a0592a2f880574f4617481ad6d6a425821c9872b8e3ccb"
datacite_json_sha256: "3cd7abadde5dfed458d9d2d6b1c3b0b6761446ca2a287f19662a7d9a019c52ea"
arxiv_abs_html_sha256: "e4549598a2933e9da24c116c7e6dff4b7c4f756ccef6ceb89ef37f7f95aeee8b"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Training time and depth as a 1+1 field theory of learning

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

- `Digest: November 30–December 3`; ledger line 514; section: Model dynamics and physics; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Training time and depth as a 1+1 field theory of learning** · P2
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: November 30–December 3` finding cell (verbatim): Derives a 1+1 dimensional field theory (depth as space, training time as time) from the continuum limit of gradient descent and heavy-ball dynamics via a Bateman-Galley doubled action, recovering backpropagation through Dirac brackets and pipelined training as finite-speed transport equations. Near a minimum, training is stable when signal round-trip time is shorter than pi/2 times the fastest output relaxation time, with numerical tests on deep tanh networks and an autodiff-only Dirac flow confirming the continuum limit. ([abstract](https://arxiv.org/abs/2611.40219))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Unifies deep-network training dynamics, learning-rate depth scaling, and pipelined-training stability within a formal physics framework. Abstract-only: omits network depths, widths, approximation errors, and runtime or memory benchmarks for the Dirac flow experiments. ([abstract](https://arxiv.org/abs/2611.40219))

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

- Current record page: https://arxiv.org/abs/2611.40219
- Versioned PDF: https://arxiv.org/pdf/2611.40219v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-14.xml` (SHA-256 `de93e5c8823518e8a6a0592a2f880574f4617481ad6d6a425821c9872b8e3ccb`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.40219 (captured bytes SHA-256 `3cd7abadde5dfed458d9d2d6b1c3b0b6761446ca2a287f19662a7d9a019c52ea`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.40219.html` (SHA-256 `e4549598a2933e9da24c116c7e6dff4b7c4f756ccef6ceb89ef37f7f95aeee8b`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 514

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
