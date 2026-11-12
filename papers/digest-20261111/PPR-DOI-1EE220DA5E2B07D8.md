---
type: paper
provenance: external-literature
paper_id: PPR-DOI-1EE220DA5E2B07D8
title: "Deletion Sensitivity Is a Property of the Model: A Three-Condition Measurement across Seven Open Reasoning Models"
authors: ["Hanzhang Jia", "Liheng Zeng", "Zhiyu Yang", "Yi Gao", "Bo Ma"]
year: 2026
doi: "10.48550/arxiv.2611.13223"
doi_type: arxiv-repository-doi
arxiv: "2611.13223v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.13223"
latest_url: "https://arxiv.org/abs/2611.13223"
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
categories: ["cs.CL", "cs.AI", "cs.SE"]
primary_category: "cs.CL"
digest_date: 2026-11-11
digest_section: "Persistent memory, embodied intelligence, and benchmarks"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P3
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d"
arxiv_api_bytes_sha256: "311fb009cce31de7e6d8ac77ef8d090be064c410b93cd2f703e6a8fd48dfa092"
datacite_json_sha256: "a568e8f32b1aa16b071c63a0e3e934eef63b9a63acef7b4522dd1acfafb5f2a8"
arxiv_abs_html_sha256: "860ed565ec71ac8244b4e1d05ca761f48a20fbae1c217f17987b4cd5bdd0c52b"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# Deletion Sensitivity Is a Property of the Model: A Three-Condition Measurement across Seven Open Reasoning Models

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

- `Digest: November 11`; ledger line 239; section: Persistent memory, embodied intelligence, and benchmarks; priority: P3; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **Deletion Sensitivity Is a Property of the Model: A Three-Condition Measurement across Seven Open Reasoning Models** · P3
- `Digest: November 11` status/evidence cell (verbatim): New; v1; abstract; Wed listing
- `Digest: November 11` finding cell (verbatim): Across 94k ShareGPT conversations, in which 73 percent of user interactions span multiple turns, the paper reports a first direct blind multi-seed measurement of full reasoning-history deletion in multi-turn tool calling over three rendering conditions, seven open-weight reasoning models, three seeds, 794 tasks and the official checker. The same deletion spans -4.4 to +51.3 points with both ends excluding zero, a model re-dosed from 0 to 100 percent deletion varies by at most 1.5 points, and the authors conclude that deletion sensitivity is a model-level property readable with one retention run and one deletion run. ([abstract](https://arxiv.org/abs/2611.13223))
- `Digest: November 11` relevance and boundary cell (verbatim): Adjacent only: it measures how a deployment choice, issuer-bound history stripping, moves task outcomes rather than how a learner internalizes data, and its claim that the reading is a fixed model-level property is exactly the stability question 9D would need before treating an internal measurement as a deployable prior. Abstract-only: no per-model values, task breakdown or mechanism for the cross-model spread appear, so the two-run screen cannot be shown to generalize to a new learner or a changed tool environment. ([abstract](https://arxiv.org/abs/2611.13223))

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

- Current record page: https://arxiv.org/abs/2611.13223
- Versioned PDF: https://arxiv.org/pdf/2611.13223v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-28.xml` (SHA-256 `311fb009cce31de7e6d8ac77ef8d090be064c410b93cd2f703e6a8fd48dfa092`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.13223 (captured bytes SHA-256 `a568e8f32b1aa16b071c63a0e3e934eef63b9a63acef7b4522dd1acfafb5f2a8`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 239

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

