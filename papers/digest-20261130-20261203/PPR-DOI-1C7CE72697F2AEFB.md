---
type: paper
provenance: external-literature
paper_id: PPR-DOI-1C7CE72697F2AEFB
title: "Latent Assembly: Causal Discovery and Cross-Task Linking of Executable Operations in Language Models"
authors: ["Yuhan Chen", "Yang Zhang", "Matthew Feng"]
year: 2026
doi: "10.48550/arxiv.2611.39310"
doi_type: arxiv-repository-doi
arxiv: "2611.39310v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.39310"
latest_url: "https://arxiv.org/abs/2611.39310"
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
categories: ["cs.LG", "cs.AI", "cs.PL"]
primary_category: "cs.LG"
digest_date: 2026-12-03
digest_section: "Mechanistic interpretability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "58574fb130ca17e8560f3b6eaff47672acd92ea07d090e452e16fb39a65ef41b"
datacite_json_sha256: "1064367130c230b4a8afd141c4bdc71f92fcee1da5fcab77a1f5644e54fb628c"
arxiv_abs_html_sha256: "90f1d80851ef6c84698ca9a2606aa8cb6eb481b78b6ed3f63ffb8ac71bf1f3e4"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Latent Assembly: Causal Discovery and Cross-Task Linking of Executable Operations in Language Models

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

- `Digest: November 30–December 3`; ledger line 318; section: Mechanistic interpretability; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Latent Assembly: Causal Discovery and Cross-Task Linking of Executable Operations in Language Models** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: November 30–December 3` finding cell (verbatim): Introduces a causal framework that recovers typed program states, state-dependent operations, and neural calling interfaces from unlabeled activations, discovering SELECT and LOAD operations linked by a reusable record-reference interface in pretrained Qwen, Gemma, and Llama models. Three independently discovered operations compose without target-task fitting to execute semantically distinct tasks at 81% accuracy against a 90% model-native oracle, with counterfactual argument edits shifting downstream behavior as programmed. ([abstract](https://arxiv.org/abs/2611.39310))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Advances mechanistic interpretability from circuit localization to modular causal discovery and cross-task execution via reusable internal interfaces. Abstract-only: omits model sizes, task specifications, non-causal baselines, error breakdown against the oracle, and seed counts. ([abstract](https://arxiv.org/abs/2611.39310))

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

- Current record page: https://arxiv.org/abs/2611.39310
- Versioned PDF: https://arxiv.org/pdf/2611.39310v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-12.xml` (SHA-256 `58574fb130ca17e8560f3b6eaff47672acd92ea07d090e452e16fb39a65ef41b`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.39310 (captured bytes SHA-256 `1064367130c230b4a8afd141c4bdc71f92fcee1da5fcab77a1f5644e54fb628c`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.39310.html` (SHA-256 `90f1d80851ef6c84698ca9a2606aa8cb6eb481b78b6ed3f63ffb8ac71bf1f3e4`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 318

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
