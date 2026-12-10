---
type: paper
provenance: external-literature
paper_id: PPR-DOI-C2AB08F2E2C3DF64
title: "Do multimodal models imagine electric sheep?"
authors: ["Santhosh Kumar Ramakrishnan", "Carl Vondrick", "Raja Giryes", "Philipp Krähenbühl", "Vladlen Koltun"]
year: 2026
doi: "10.48550/arxiv.2605.09693"
doi_type: arxiv-repository-doi
arxiv: "2605.09693v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2605.09693"
latest_url: "https://arxiv.org/abs/2605.09693"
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
categories: ["cs.CV", "cs.AI", "cs.LG"]
primary_category: "cs.CV"
digest_date: 2026-12-08
digest_section: "Mechanistic interpretability"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4"
arxiv_api_bytes_sha256: "ac29554f3d05b8956b2d8bff220abad65e7fb61caac52366ac577dadf03853f5"
datacite_json_sha256: "73ab1886e79d7a86236adc3f9dc4e91bf39d3cb628c0a12e61f08597a66c5e14"
arxiv_abs_html_sha256: "77a46bf0b2522be47761d0d0107be6a044c28d7f42e0825eedbe3156e30eae17"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261208
digest_source: "[[syntheses/digest-20261208/SYN-ALL-TOPICS-ARXIV-DIGEST-20261208|December 8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261208, metadata-only]
---

# Do multimodal models imagine electric sheep?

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

- `Digest: December 8`; ledger line 236; section: Mechanistic interpretability; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 8` paper/priority cell (verbatim): **Do multimodal models imagine electric sheep?** · P1
- `Digest: December 8` status/evidence cell (verbatim): Revision; v2; abstract; Tue listing
- `Digest: December 8` finding cell (verbatim): Fine-tunes a Qwen3.5 VLM for open-loop action prediction on twelve spatial puzzles (including tangram, jigsaw, sokoban, 3D mental rotation, and rush hour), finding that intermediate activations encode meaningful visual state information without explicit visual supervision. Integrating as few as sixteen visual tokens per step into the chain of thought sharpens this emergent world model and raises the average solve rate from 83% to 89%, with particularly strong gains on jigsaw and 3D mental rotation. ([abstract](https://arxiv.org/abs/2605.09693))
- `Digest: December 8` relevance and boundary cell (verbatim): Connects mechanistic interpretability (emergent implicit visual world models in VLMs) with post-training and chain-of-thought reasoning via visual tokens. Abstract-only: omits Qwen3.5 parameter size, fine-tuning budgets, per-puzzle accuracies across the twelve tasks, probing methodology, and baselines with explicit image generation. ([abstract](https://arxiv.org/abs/2605.09693))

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

- Current record page: https://arxiv.org/abs/2605.09693
- Versioned PDF: https://arxiv.org/pdf/2605.09693v2
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261208/arxiv/batch-00.xml` (SHA-256 `ac29554f3d05b8956b2d8bff220abad65e7fb61caac52366ac577dadf03853f5`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2605.09693 (captured bytes SHA-256 `73ab1886e79d7a86236adc3f9dc4e91bf39d3cb628c0a12e61f08597a66c5e14`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261208/abs/2605.09693.html` (SHA-256 `77a46bf0b2522be47761d0d0107be6a044c28d7f42e0825eedbe3156e30eae17`)
- Frozen digest artifact: `attachments/arxiv-digest-20261208/digest.md` SHA-256 `e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4`
- Digest ledger line: 236

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
