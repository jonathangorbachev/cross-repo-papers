---
type: paper
provenance: external-literature
paper_id: PPR-DOI-EE8DDEF85C42B194
title: "Tool Calling is Linearly Readable and Steerable in Language Models"
authors: ["Zekun Wu", "Ze Wang", "Seonglae Cho", "Yufei Yang", "Adriano Koshiyama", "Sahan Bulathwela", "Maria Perez-Ortiz"]
year: 2026
doi: "10.48550/arxiv.2605.07990"
doi_type: arxiv-repository-doi
arxiv: "2605.07990v4"
arxiv_version: v4
url: "https://doi.org/10.48550/arxiv.2605.07990"
latest_url: "https://arxiv.org/abs/2605.07990"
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
categories: ["cs.CL", "cs.AI", "cs.LG", "cs.SE"]
primary_category: "cs.CL"
digest_date: 2026-12-03
digest_section: "Mechanistic interpretability"
digest_listing_type: Revision
digest_version_cell: v4
digest_priority: P1
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "efb9113d975924bdb58a4cb4c0639393d868226779a36a62bd9bccf8a00ff709"
datacite_json_sha256: "c636886d14549bc5ac74bd420299891295ccd3fd7168381d559bf3fd067b69d7"
arxiv_abs_html_sha256: "ad41d51d17eef3f865d2027ba689c0549d974c182aabf917c9d4f6d94a19cf25"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Tool Calling is Linearly Readable and Steerable in Language Models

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

- `Digest: November 30–December 3`; ledger line 289; section: Mechanistic interpretability; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Tool Calling is Linearly Readable and Steerable in Language Models** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): Revision; v4; abstract; Thu listing
- `Digest: November 30–December 3` finding cell (verbatim): Averaging hidden states over example requests yields linear tool vectors whose differences steer tool selection without retraining, changing generated calls to a target tool in 56-78% of held-out tool pairs across eight instruction-tuned models (4B to 27B) and outperforming target-logit-boosting directions in middle layers on three models. Proximity ties between two tool vectors also predict tool-selection errors before generation with 0.74-0.79 AUROC on BFCL across three models, with less reliable steering on real APIs from τ-bench and ToolBench. ([abstract](https://arxiv.org/abs/2605.07990))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Bridges mechanistic interpretability and agentic safety, showing tool selection is linearly readable, steerable, and error-checkable prior to token generation. Abstract-only: omits per-model breakdowns, real-API steering rates on τ-bench and ToolBench, and side-effect checks on argument generation. ([abstract](https://arxiv.org/abs/2605.07990))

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

- Current record page: https://arxiv.org/abs/2605.07990
- Versioned PDF: https://arxiv.org/pdf/2605.07990v4
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-01.xml` (SHA-256 `efb9113d975924bdb58a4cb4c0639393d868226779a36a62bd9bccf8a00ff709`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2605.07990 (captured bytes SHA-256 `c636886d14549bc5ac74bd420299891295ccd3fd7168381d559bf3fd067b69d7`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2605.07990.html` (SHA-256 `ad41d51d17eef3f865d2027ba689c0549d974c182aabf917c9d4f6d94a19cf25`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 289

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
