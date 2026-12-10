---
type: paper
provenance: external-literature
paper_id: PPR-DOI-ED915C6138C058FE
title: "RubricSearch: Learning Multimodal Agentic Search from Rubric Rewards and Experience-Conditioned Self-Distillation"
authors: ["Ming Dai", "Zhihong Lu", "Jinjie Gu", "Jing Hao", "Kai Chen", "Jian Wang", "Lijun Wu", "Wankou Yang"]
year: 2026
doi: "10.48550/arxiv.2611.39664"
doi_type: arxiv-repository-doi
arxiv: "2611.39664v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.39664"
latest_url: "https://arxiv.org/abs/2611.39664"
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
categories: ["cs.CV"]
primary_category: "cs.CV"
digest_date: 2026-12-03
digest_section: "Post-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "bfb456cf8602a8504ee1a5d6a6faaeff6c90694cbaf96c9af86dadb0690481c5"
datacite_json_sha256: "5738703d7f82f1b2f2c46ead453908d19ca47c7170345ea3e7ea3f0908c689d8"
arxiv_abs_html_sha256: "d18e0d37193fc6521206015252a5ea467f365644f232191650bbe4ed959b8f65"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# RubricSearch: Learning Multimodal Agentic Search from Rubric Rewards and Experience-Conditioned Self-Distillation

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

- `Digest: November 30–December 3`; ledger line 256; section: Post-training; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **RubricSearch: Learning Multimodal Agentic Search from Rubric Rewards and Experience-Conditioned Self-Distillation** · P2
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: November 30–December 3` finding cell (verbatim): RubricSearch trains multimodal agentic search policies using synthetic source-backed rubric rewards for intermediate facts alongside experience-conditioned self-distillation, where a shared-weight teacher reads same-task action-observation traces to apply bounded log-probability advantage corrections without a learned critic. Rubric-supervised progressive tasks raise the fraction of sampled groups with nonzero reward variance from 36.5% to 57.7% over endpoint-only training, and the resulting 9B policy gains 14.6 percentage points in mean accuracy over tool-enabled Qwen3.5-9B across six public benchmarks. ([abstract](https://arxiv.org/abs/2611.39664))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Relevant to post-training RL and self-distillation for multi-turn tool-using agents, tackling both sparse terminal rewards and trajectory-level credit assignment without a critic. Abstract-only: does not name the six benchmarks, report rollout or training budgets, ablate rubric rewards vs self-distillation separately, or compare against external RL baselines. ([abstract](https://arxiv.org/abs/2611.39664))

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

- Current record page: https://arxiv.org/abs/2611.39664
- Versioned PDF: https://arxiv.org/pdf/2611.39664v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-13.xml` (SHA-256 `bfb456cf8602a8504ee1a5d6a6faaeff6c90694cbaf96c9af86dadb0690481c5`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.39664 (captured bytes SHA-256 `5738703d7f82f1b2f2c46ead453908d19ca47c7170345ea3e7ea3f0908c689d8`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.39664.html` (SHA-256 `d18e0d37193fc6521206015252a5ea467f365644f232191650bbe4ed959b8f65`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 256

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
