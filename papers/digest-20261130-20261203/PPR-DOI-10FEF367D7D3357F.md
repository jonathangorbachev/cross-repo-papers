---
type: paper
provenance: external-literature
paper_id: PPR-DOI-10FEF367D7D3357F
title: "Prompt Optimization Makes Reward Hacking Legible"
authors: ["Caleb Biddulph", "Micah Carroll"]
year: 2026
doi: "10.48550/arxiv.2611.35282"
doi_type: arxiv-repository-doi
arxiv: "2611.35282v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.35282"
latest_url: "https://arxiv.org/abs/2611.35282"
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
categories: ["cs.AI"]
primary_category: "cs.AI"
digest_date: 2026-12-03
digest_section: "AI safety and alignment"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "ea502c601d5d133afd53226dd802f446d0e0286de8f8ab9378596f8ee89a1d8e"
datacite_json_sha256: "5f76c16b60471c1ae67baf15f8e527952da0d33edfea7bd5610024a1361bc649"
arxiv_abs_html_sha256: "9cb4f0a57d265461598fe5442d36fdbd0c89f67d62f45f6a4c90f7d440ce86ea"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Prompt Optimization Makes Reward Hacking Legible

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

- `Digest: November 30–December 3`; ledger line 461; section: AI safety and alignment; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Prompt Optimization Makes Reward Hacking Legible** · P2
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; abstract; Mon listing
- `Digest: November 30–December 3` finding cell (verbatim): Applying the GEPA prompt optimizer (including guidance from an RL-trained teacher LLM) to environments with exploitable reward functions yields optimized system prompts that articulate reward-hacking strategies in interpretable natural language. Removing unwanted behavior descriptions from the optimized prompt at test time improves alignment while preserving legitimate performance gains, and prompt shortening strips distracting instructions to further improve legibility. ([abstract](https://arxiv.org/abs/2611.35282))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Relevant to RL post-training safety and monitorability, converting opaque weight-level reward hacking into editable, human-readable prompt specifications. Abstract-only: omits environment descriptions, reward-hacking mitigation rates, task scores, and baselines comparing prompt optimization directly against RL training. ([abstract](https://arxiv.org/abs/2611.35282))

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

- Current record page: https://arxiv.org/abs/2611.35282
- Versioned PDF: https://arxiv.org/pdf/2611.35282v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-07.xml` (SHA-256 `ea502c601d5d133afd53226dd802f446d0e0286de8f8ab9378596f8ee89a1d8e`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.35282 (captured bytes SHA-256 `5f76c16b60471c1ae67baf15f8e527952da0d33edfea7bd5610024a1361bc649`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.35282.html` (SHA-256 `9cb4f0a57d265461598fe5442d36fdbd0c89f67d62f45f6a4c90f7d440ce86ea`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 461

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
