---
type: paper
provenance: external-literature
paper_id: PPR-DOI-FFA13A8D3EC09BEC
title: "Interleaving and Process-Supervising Logical Reasoning with Verifiable Reasoning Structure"
authors: ["Zhening Li", "Renfei Dang", "Shujian Huang"]
year: 2026
doi: "10.48550/arxiv.2612.10679"
doi_type: arxiv-repository-doi
arxiv: "2612.10679v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.10679"
latest_url: "https://arxiv.org/abs/2612.10679"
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
digest_date: 2026-12-08
digest_section: "Post-training"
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
datacite_json_sha256: "4e0e9b3a1cd40cc04a8536154924097378cccf9be6729fce2c5f22159f7a53f4"
arxiv_abs_html_sha256: "accb3f72c063738bbd33105287e3810190fbf538ce3f3d438062adc861f9ccec"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261208
digest_source: "[[syntheses/digest-20261208/SYN-ALL-TOPICS-ARXIV-DIGEST-20261208|December 8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261208, metadata-only]
---

# Interleaving and Process-Supervising Logical Reasoning with Verifiable Reasoning Structure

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

- `Digest: December 8`; ledger line 202; section: Post-training; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 8` paper/priority cell (verbatim): **Interleaving and Process-Supervising Logical Reasoning with Verifiable Reasoning Structure** · P1
- `Digest: December 8` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: December 8` finding cell (verbatim): VERST adds formal process supervision to RLVR by first SFT-training models to generate VERS—atomic facts and explicit inferences translatable to SMT-LIB—and then running RL with rewards from a symbolic solver's verification of those steps. On five logical reasoning benchmarks, VERST improves Qwen3-4B-Instruct-2507 from 75.2% to 86.5%, outperforming Qwen3-235B-A22B (84.2%) and competing with DeepSeek-V4-Pro-0813 (86.8%) and GPT-5.6-sol (87.8%). ([abstract](https://arxiv.org/abs/2612.10679))
- `Digest: December 8` relevance and boundary cell (verbatim): Standout post-training RLVR method demonstrating that solver-verified intermediate reasoning structures can elevate a 4B model past much larger outcome-trained baselines on logical reasoning. Abstract-only: omits the five benchmark names, SFT vs. RLVR stage ablations, rollout/compute budgets, solver latency overhead, and numeric transfer results on other domains. ([abstract](https://arxiv.org/abs/2612.10679))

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

- Current record page: https://arxiv.org/abs/2612.10679
- Versioned PDF: https://arxiv.org/pdf/2612.10679v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261208/arxiv/batch-07.xml` (SHA-256 `6a462142ece201ccd6d3b3d5472c661d9b8ad1614b7a93abf0e0a0acee1e9b59`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.10679 (captured bytes SHA-256 `4e0e9b3a1cd40cc04a8536154924097378cccf9be6729fce2c5f22159f7a53f4`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261208/abs/2612.10679.html` (SHA-256 `accb3f72c063738bbd33105287e3810190fbf538ce3f3d438062adc861f9ccec`)
- Frozen digest artifact: `attachments/arxiv-digest-20261208/digest.md` SHA-256 `e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4`
- Digest ledger line: 202

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
