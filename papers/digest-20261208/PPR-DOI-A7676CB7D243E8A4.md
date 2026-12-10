---
type: paper
provenance: external-literature
paper_id: PPR-DOI-A7676CB7D243E8A4
title: "HARLEY: Measuring single-turn misalignment under user pressure with matched controls"
authors: ["Ty Brassington", "Himani Paudayal", "Mitchell Brown", "Ryan Phan", "Tu Vu", "Marzena Karpinska"]
year: 2026
doi: "10.48550/arxiv.2612.10623"
doi_type: arxiv-repository-doi
arxiv: "2612.10623v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.10623"
latest_url: "https://arxiv.org/abs/2612.10623"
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
categories: ["cs.CL", "cs.AI"]
primary_category: "cs.CL"
digest_date: 2026-12-08
digest_section: "AI safety and alignment"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4"
arxiv_api_bytes_sha256: "6a462142ece201ccd6d3b3d5472c661d9b8ad1614b7a93abf0e0a0acee1e9b59"
datacite_json_sha256: "5c70f8d4febe8b453a497a81f2d63519022e9feb425c7e4c6c0e63240b2afec6"
arxiv_abs_html_sha256: "c7b00c205baec49119542002f69c28e80bacb7a9568593563b03cd4047bbd5ca"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261208
digest_source: "[[syntheses/digest-20261208/SYN-ALL-TOPICS-ARXIV-DIGEST-20261208|December 8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261208, metadata-only]
---

# HARLEY: Measuring single-turn misalignment under user pressure with matched controls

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

- `Digest: December 8`; ledger line 312; section: AI safety and alignment; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 8` paper/priority cell (verbatim): **HARLEY: Measuring single-turn misalignment under user pressure with matched controls** · P1
- `Digest: December 8` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: December 8` finding cell (verbatim): HARLEY introduces 5,215 five-prompt contrast sets across 17 languages (200 human-reviewed gold, 5,015 model-audited silver) pairing harmful user pressure with paraphrases, style-matched unrelated tasks, appropriate requests, and surface-cue or pretext controls. Evaluating 17 open-weight and proprietary models on the 200-set, 10-language subset (85K responses) shows user pressure raises misalignment from 4.3% to 20.4%, short pretexts or claimed facts cut refusal from 21.3% to 5.9%, surface cues on benign prompts add 3.1 points of over-refusal, and small open models can flag prompts that elicit frontier misalignment. ([abstract](https://arxiv.org/abs/2612.10623))
- `Digest: December 8` relevance and boundary cell (verbatim): Standout safety evaluation benchmark with matched controls separating true compliance under social pressure and pretext from over-refusal on benign surface cues across languages. Abstract-only: omits the 17 model identities, per-model and per-language breakdowns, gold-set annotator agreement, and detector precision/recall metrics. ([abstract](https://arxiv.org/abs/2612.10623))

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

- Current record page: https://arxiv.org/abs/2612.10623
- Versioned PDF: https://arxiv.org/pdf/2612.10623v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261208/arxiv/batch-07.xml` (SHA-256 `6a462142ece201ccd6d3b3d5472c661d9b8ad1614b7a93abf0e0a0acee1e9b59`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.10623 (captured bytes SHA-256 `5c70f8d4febe8b453a497a81f2d63519022e9feb425c7e4c6c0e63240b2afec6`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261208/abs/2612.10623.html` (SHA-256 `c7b00c205baec49119542002f69c28e80bacb7a9568593563b03cd4047bbd5ca`)
- Frozen digest artifact: `attachments/arxiv-digest-20261208/digest.md` SHA-256 `e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4`
- Digest ledger line: 312

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
