---
type: paper
provenance: external-literature
paper_id: PPR-DOI-B7B7AC7FAF736C92
title: "The Bicameral Model: Bidirectional Hidden-State Coupling Between Parallel Language Models"
authors: ["Cedric Flamant", "Udaya Ghai", "Kanna Shimizu"]
year: 2026
doi: "10.48550/arxiv.2605.11167"
doi_type: arxiv-repository-doi
arxiv: "2605.11167v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2605.11167"
latest_url: "https://arxiv.org/abs/2605.11167"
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
categories: ["cs.CL", "cs.AI", "cs.LG"]
primary_category: "cs.CL"
digest_date: 2026-12-04
digest_section: "Pre-training"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P2
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "7eabfb69b61d8bc4c7a2817361a9d197f0fc53ccabcb6f8b134121540bdbb784"
arxiv_api_bytes_sha256: "505c54c8d4f1f9f761ff61bac28b48b7e3270d2f972b75203b881612ab82f98d"
datacite_json_sha256: "52074be93910e38ac15b4ffa6701e57b32a860ad45f796c8fe7efeaf3f0b2a3f"
arxiv_abs_html_sha256: "951fd139069a68f2b172ae70785ec92d50d627eeaee1b6da234e75e9c4c9ceae"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261204
digest_source: "[[syntheses/digest-20261204/SYN-ALL-TOPICS-ARXIV-DIGEST-20261204|December 4 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261204, metadata-only]
---

# The Bicameral Model: Bidirectional Hidden-State Coupling Between Parallel Language Models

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

- `Digest: December 4`; ledger line 173; section: Pre-training; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 4` paper/priority cell (verbatim): **The Bicameral Model: Bidirectional Hidden-State Coupling Between Parallel Language Models** · P2
- `Digest: December 4` status/evidence cell (verbatim): Revision; v2; abstract; Fri listing
- `Digest: December 4` finding cell (verbatim): Couples two frozen language models via an intermediate hidden-state translation network and learned suppression gate (~1% of combined parameters) trained from task loss alone without a prescribed protocol. On arithmetic, coupling two 0.5B models with a calculator lifts accuracy from 38% to 96%, and on ZebraLogic, coupling two 0.6B models with a Z3 solver reaches 1.7x the unaugmented baseline and beats a parameter- and data-matched two-agent text delegation baseline, while enabling a Python-sandbox auxiliary to emit problem-specific code without seeing problem text. ([abstract](https://arxiv.org/abs/2605.11167))
- `Digest: December 4` relevance and boundary cell (verbatim): Relevant to multi-model architectures and continuous hidden-state communication, comparing latent coordination directly against discrete token delegation. Abstract-only: omits base model names, training budgets, math-reasoning benchmark scores, latency overhead, and safety properties of opaque latent channels. ([abstract](https://arxiv.org/abs/2605.11167))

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

- Current record page: https://arxiv.org/abs/2605.11167
- Versioned PDF: https://arxiv.org/pdf/2605.11167v2
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261204/arxiv/batch-00.xml` (SHA-256 `505c54c8d4f1f9f761ff61bac28b48b7e3270d2f972b75203b881612ab82f98d`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2605.11167 (captured bytes SHA-256 `52074be93910e38ac15b4ffa6701e57b32a860ad45f796c8fe7efeaf3f0b2a3f`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261204/abs/2605.11167.html` (SHA-256 `951fd139069a68f2b172ae70785ec92d50d627eeaee1b6da234e75e9c4c9ceae`)
- Frozen digest artifact: `attachments/arxiv-digest-20261204/digest.md` SHA-256 `7eabfb69b61d8bc4c7a2817361a9d197f0fc53ccabcb6f8b134121540bdbb784`
- Digest ledger line: 173

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
