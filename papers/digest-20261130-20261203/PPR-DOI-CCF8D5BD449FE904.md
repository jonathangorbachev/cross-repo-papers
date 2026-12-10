---
type: paper
provenance: external-literature
paper_id: PPR-DOI-CCF8D5BD449FE904
title: "Frontier models need only one text to unmask its human or AI author"
authors: ["Atrey Desai", "Deniz Bölöni-Turgut", "Ty Brassington", "Minjoon Choi", "Jenna Russell", "Rishanth Rajendhran", "Bradley Emi", "Hila Gonen", "Hal Daumé", "John Wieting", "Marzena Karpinska", "Mohit Iyyer"]
year: 2026
doi: "10.48550/arxiv.2611.26216"
doi_type: arxiv-repository-doi
arxiv: "2611.26216v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2611.26216"
latest_url: "https://arxiv.org/abs/2611.26216"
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
categories: ["cs.CL"]
primary_category: "cs.CL"
digest_date: 2026-12-03
digest_section: "AI safety and alignment"
digest_listing_type: Revision
digest_version_cell: v3
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "5d45863dda7853efd95f7aed103f096dffa48e11133fc86e9b8cdbf907f70c6b"
datacite_json_sha256: "74e8ff87a982181d6cbf57cbc916e148519f7917585fdf5fa4b696b085f6f250"
arxiv_abs_html_sha256: "32de98b7cfad88869e702878d9d4f284a439efbb64aef3db3bfa76063ddca26d"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Frontier models need only one text to unmask its human or AI author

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

- `Digest: November 30–December 3`; ledger line 405; section: AI safety and alignment; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Frontier models need only one text to unmask its human or AI author** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): Revision; v3; abstract; Tue listing
- `Digest: November 30–December 3` finding cell (verbatim): Given a single text and a simple zero-shot prompt without web access, tools, candidate lists, or reference samples, frontier models (Claude Fable 5.2, GPT-6.1 Sol, Gemini 4 Carbon) match trained detectors like Pangram at AI-vs-human detection while Opus 5.5 names the correct AI lab for 98% of texts across Anthropic, OpenAI, and Google models. Fable 5.2 also identifies the exact author of 55% of 15K non-public anonymous ICML 2020 reviews and 69% of comments from active Redditors with >500 posts over the past year, with accuracy driven by pretraining exposure and reasoning effort. ([abstract](https://arxiv.org/abs/2611.26216))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Critical safety and pretraining-memorization finding demonstrating that frontier models pose a substantial single-text deanonymization risk via parametric stylistic attribution. Abstract-only: lacks a full model-by-task comparison matrix, precision/false-positive breakdowns, stylometry baselines, and quantitative evaluations of anonymization defenses. ([abstract](https://arxiv.org/abs/2611.26216))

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

- Current record page: https://arxiv.org/abs/2611.26216
- Versioned PDF: https://arxiv.org/pdf/2611.26216v3
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-06.xml` (SHA-256 `5d45863dda7853efd95f7aed103f096dffa48e11133fc86e9b8cdbf907f70c6b`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.26216 (captured bytes SHA-256 `74e8ff87a982181d6cbf57cbc916e148519f7917585fdf5fa4b696b085f6f250`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.26216.html` (SHA-256 `32de98b7cfad88869e702878d9d4f284a439efbb64aef3db3bfa76063ddca26d`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 405

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
