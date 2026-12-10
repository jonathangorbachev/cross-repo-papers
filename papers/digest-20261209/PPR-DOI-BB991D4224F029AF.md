---
type: paper
provenance: external-literature
paper_id: PPR-DOI-BB991D4224F029AF
title: "Discourse Boundaries Shape Context Retrieval in Language Models"
authors: ["Matthew DosSantos DiSorbo", "Kieran Murphy", "Harang Ju"]
year: 2026
doi: "10.48550/arxiv.2612.12193"
doi_type: arxiv-repository-doi
arxiv: "2612.12193v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.12193"
latest_url: "https://arxiv.org/abs/2612.12193"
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
categories: ["cs.CL", "cs.AI", "cs.IR"]
primary_category: "cs.CL"
digest_date: 2026-12-09
digest_section: "Mechanistic interpretability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e"
arxiv_api_bytes_sha256: "58abd8041fd375941b9030999fa87603a8fc4dfd94ee764bd46f294d42b3ed1a"
datacite_json_sha256: "aa0ce28194bd2ec1e65d182fd42a09fadb12e2a41809576c8e9a3933968db6d0"
arxiv_abs_html_sha256: "1b43e86f2391e1ca6e28fe8af9b2902dd446d4c3b63ac491fcd25fc2ef4f2064"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261209
digest_source: "[[syntheses/digest-20261209/SYN-ALL-TOPICS-ARXIV-DIGEST-20261209|December 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261209, metadata-only]
---

# Discourse Boundaries Shape Context Retrieval in Language Models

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

- `Digest: December 9`; ledger line 199; section: Mechanistic interpretability; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 9` paper/priority cell (verbatim): **Discourse Boundaries Shape Context Retrieval in Language Models** · P2
- `Digest: December 9` status/evidence cell (verbatim): New; v1; abstract; Wed listing
- `Digest: December 9` finding cell (verbatim): Shows across Pythia 2.8B, Qwen 2.5 (1.5B, 3B, 7B base and instruct), Gemma 4 (E2B, E2B-it, E4B, E4B-it), SmolLM2, Falcon 3, and OLMo 2 that punctuation and chat-template boundaries placed before a cue or earlier target strengthen induction and shift competing context associations, with chat-template boundaries in natural-language tasks sometimes increasing post-boundary weighting by an order of magnitude. Mechanistic analysis in GPT-2 small localizes most forward salience to the contextualized representation after the first occurrence of a repeated cue, carried by a small set of attention-head key/value pathways with short-range positional decay. ([abstract](https://arxiv.org/abs/2612.12193))
- `Digest: December 9` relevance and boundary cell (verbatim): Relevant to mechanistic interpretability and prompt/chat-template design, showing delimiter placement alters context retrieval across model families while localizing attention-head key/value pathways in GPT-2 small. Abstract-only: omits quantitative induction accuracies, exact head counts, decay lengths, and natural-language benchmark descriptions. ([abstract](https://arxiv.org/abs/2612.12193))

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

- Current record page: https://arxiv.org/abs/2612.12193
- Versioned PDF: https://arxiv.org/pdf/2612.12193v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261209/arxiv/batch-01.xml` (SHA-256 `58abd8041fd375941b9030999fa87603a8fc4dfd94ee764bd46f294d42b3ed1a`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.12193 (captured bytes SHA-256 `aa0ce28194bd2ec1e65d182fd42a09fadb12e2a41809576c8e9a3933968db6d0`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261209/abs/2612.12193.html` (SHA-256 `1b43e86f2391e1ca6e28fe8af9b2902dd446d4c3b63ac491fcd25fc2ef4f2064`)
- Frozen digest artifact: `attachments/arxiv-digest-20261209/digest.md` SHA-256 `d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e`
- Digest ledger line: 199

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
