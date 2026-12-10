---
type: paper
provenance: external-literature
paper_id: PPR-DOI-05706D3BCBE5AA17
title: "AROMA: Adaptive Representation-Oriented Multimodal Actuation for Vision-Language Model Control"
authors: ["Zhaoning Zhang"]
year: 2026
doi: "10.48550/arxiv.2611.15041"
doi_type: arxiv-repository-doi
arxiv: "2611.15041v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2611.15041"
latest_url: "https://arxiv.org/abs/2611.15041"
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
categories: ["cs.LG", "cs.CL", "cs.CV"]
primary_category: "cs.LG"
digest_date: 2026-12-03
digest_section: "Mechanistic interpretability"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P1
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: true
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "a79aa8252de225de09d73232c298068cf5f47196880581c6536902c2fb8656d6"
datacite_json_sha256: "59c90398edc633cb62f8238b8f89cc530c3861945808a667e1c62fd7691a9e00"
arxiv_abs_html_sha256: "9b74a82bc388e67ed4844c089fd5768514b186fa506cdd651002ae3a806dae81"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# AROMA: Adaptive Representation-Oriented Multimodal Actuation for Vision-Language Model Control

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

- `Digest: November 30–December 3`; ledger line 298; section: Mechanistic interpretability; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **AROMA: Adaptive Representation-Oriented Multimodal Actuation for Vision-Language Model Control** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): Revision; v2; abstract; Thu listing; prior digest
- `Digest: November 30–December 3` finding cell (verbatim): AROMA converts causally localized VLM components into inference-time controllers via closed-form equal-norm calibration and Minimal-Effort Actuation (MEA), which re-linearizes the target margin at every step. On Llama-3.2-11B-Vision-Instruct visual counting, four of 128 head dimensions hold 89.8% of cardinality sensitivity but 9.5% of energy; equal-norm calibration adds +8.0 pp, MEA reaches 81% of ground-truth targets versus 15% for a fixed direction (fixing 80 of 112 errors), and a selective gate yields +4.3 pp on a 630-question Stage-2 branch of 7,992 natural questions while editing 0.8% of inputs. ([abstract](https://arxiv.org/abs/2611.15041))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Important mechanistic interpretability advance detailing why localization fails to yield reliable steering—sensitivity-energy mismatch and local-to-finite non-linearity—and fixing both with strong control gains. Abstract-only: does not name the second replicated architecture, report overall accuracy across all 7,992 questions, or test capabilities beyond visual counting. ([abstract](https://arxiv.org/abs/2611.15041))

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

- Current record page: https://arxiv.org/abs/2611.15041
- Versioned PDF: https://arxiv.org/pdf/2611.15041v2
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-05.xml` (SHA-256 `a79aa8252de225de09d73232c298068cf5f47196880581c6536902c2fb8656d6`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.15041 (captured bytes SHA-256 `59c90398edc633cb62f8238b8f89cc530c3861945808a667e1c62fd7691a9e00`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.15041.html` (SHA-256 `9b74a82bc388e67ed4844c089fd5768514b186fa506cdd651002ae3a806dae81`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 298

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
