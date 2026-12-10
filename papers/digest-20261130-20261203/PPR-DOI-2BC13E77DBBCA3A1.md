---
type: paper
provenance: external-literature
paper_id: PPR-DOI-2BC13E77DBBCA3A1
title: "Interpolation and Separability Thresholds of Bradley-Terry Regression on Comparison Graphs"
authors: ["Yuxin Zhang"]
year: 2026
doi: "10.48550/arxiv.2612.03258"
doi_type: arxiv-repository-doi
arxiv: "2612.03258v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.03258"
latest_url: "https://arxiv.org/abs/2612.03258"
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
categories: ["cs.LG", "stat.ML"]
primary_category: "cs.LG"
digest_date: 2026-12-03
digest_section: "Model dynamics and physics"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "48d3c8fcd756f8d4ce7d000fb96584d1e94f3b849eea94363fc1fdf7bd5145e5"
datacite_json_sha256: "9541b76d566fad8fa0292e3b0ad01c8533d43af7ca454eadb32bcd8e7c41a7c0"
arxiv_abs_html_sha256: "76113ca963d65e2b7a2649b5cb5e5dc657102fec52ff122eb4672575724733f0"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Interpolation and Separability Thresholds of Bradley-Terry Regression on Comparison Graphs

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

- `Digest: November 30–December 3`; ledger line 525; section: Model dynamics and physics; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Interpolation and Separability Thresholds of Bradley-Terry Regression on Comparison Graphs** · P2
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; abstract; Thu listing
- `Digest: November 30–December 3` finding cell (verbatim): Models pairwise comparison datasets as graphs whose rank (number of independent score differences) governs Bradley-Terry regression on fixed features, proving that unregularized soft-label test loss diverges when parameter count equals graph rank and deriving exact separability phase-transition thresholds for single votes on repeated motifs extending Candès and Sur. On frozen language-model features across eight disjoint training sets, the graph rank locates the loss peak in all 72 test instances. ([abstract](https://arxiv.org/abs/2612.03258))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Relevant to post-training reward modeling and statistical theory, identifying comparison-graph rank rather than raw edge count as the effective sample size controlling Bradley-Terry double descent and MLE existence. Abstract-only: restricted to linear heads on frozen features without naming the eight datasets or language models, or testing end-to-end reward fine-tuning. ([abstract](https://arxiv.org/abs/2612.03258))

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

- Current record page: https://arxiv.org/abs/2612.03258
- Versioned PDF: https://arxiv.org/pdf/2612.03258v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-20.xml` (SHA-256 `48d3c8fcd756f8d4ce7d000fb96584d1e94f3b849eea94363fc1fdf7bd5145e5`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.03258 (captured bytes SHA-256 `9541b76d566fad8fa0292e3b0ad01c8533d43af7ca454eadb32bcd8e7c41a7c0`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2612.03258.html` (SHA-256 `76113ca963d65e2b7a2649b5cb5e5dc657102fec52ff122eb4672575724733f0`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 525

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
