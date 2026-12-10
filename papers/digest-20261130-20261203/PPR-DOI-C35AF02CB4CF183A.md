---
type: paper
provenance: external-literature
paper_id: PPR-DOI-C35AF02CB4CF183A
title: "Teacher Replay: Effective and Verifiable Auditing of Prompt Use in Distilled Language Models"
authors: ["Zhongliang Guo", "Yan Lin", "Shuxin Li", "Daizong Liu", "Chun Pong Lau"]
year: 2026
doi: "10.48550/arxiv.2612.02822"
doi_type: arxiv-repository-doi
arxiv: "2612.02822v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.02822"
latest_url: "https://arxiv.org/abs/2612.02822"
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
digest_section: "Post-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "48d3c8fcd756f8d4ce7d000fb96584d1e94f3b849eea94363fc1fdf7bd5145e5"
datacite_json_sha256: "e8b3b868866bc3657cb4fd12a868243b98a6b197d147d1df426d8b899047e182"
arxiv_abs_html_sha256: "9c63f84d51d743cb6d8105375ffef0e544110b042c05bc92d57252d6d5bb1e0b"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Teacher Replay: Effective and Verifiable Auditing of Prompt Use in Distilled Language Models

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

- `Digest: November 30–December 3`; ledger line 269; section: Post-training; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Teacher Replay: Effective and Verifiable Auditing of Prompt Use in Distilled Language Models** · P2
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; abstract; Thu listing
- `Digest: November 30–December 3` finding cell (verbatim): Proposes teacher replay to audit whether user prompts were used in response-only distillation (where prompt tokens are masked from training loss): the auditor regenerates fresh responses from the public teacher, calibrates student preference against shadow students, and runs an exact randomization test against withheld prompts. Across distilled students of various sizes, teacher replay outperforms prompt-only audits that perform at or near chance, with a length-aware variant needing fewer than half as many prompts as the strongest baseline on a diluted mix. ([abstract](https://arxiv.org/abs/2612.02822))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Directly relevant to post-training data provenance and safety auditing when user prompts are excluded from the distillation loss. Abstract-only: assumes access to the public teacher and shadow-student training, and omits model sizes, datasets, dilution ratios, prompt counts, and detection accuracy numbers. ([abstract](https://arxiv.org/abs/2612.02822))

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

- Current record page: https://arxiv.org/abs/2612.02822
- Versioned PDF: https://arxiv.org/pdf/2612.02822v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-20.xml` (SHA-256 `48d3c8fcd756f8d4ce7d000fb96584d1e94f3b849eea94363fc1fdf7bd5145e5`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.02822 (captured bytes SHA-256 `e8b3b868866bc3657cb4fd12a868243b98a6b197d147d1df426d8b899047e182`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2612.02822.html` (SHA-256 `9c63f84d51d743cb6d8105375ffef0e544110b042c05bc92d57252d6d5bb1e0b`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 269

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
