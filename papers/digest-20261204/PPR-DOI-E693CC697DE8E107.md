---
type: paper
provenance: external-literature
paper_id: PPR-DOI-E693CC697DE8E107
title: "Compatible Multimodal Continual Learning Across Model Upgrades"
authors: ["Marco Garosi", "Niccolò Biondi", "Tatiana Tommasi", "Massimiliano Mancini", "Elisa Ricci"]
year: 2026
doi: "10.48550/arxiv.2612.05233"
doi_type: arxiv-repository-doi
arxiv: "2612.05233v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.05233"
latest_url: "https://arxiv.org/abs/2612.05233"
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
categories: ["cs.CV"]
primary_category: "cs.CV"
digest_date: 2026-12-04
digest_section: "Mid-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "7eabfb69b61d8bc4c7a2817361a9d197f0fc53ccabcb6f8b134121540bdbb784"
arxiv_api_bytes_sha256: "d2ed026cfe8689cff32b2672da7f4c23d4997548cb1f57b2cb5a54e872846c04"
datacite_json_sha256: "196a60140b277309089614f7a99071ec2257a700e91583815a05791e5f5600b7"
arxiv_abs_html_sha256: "f8317c88481ab268c6dda41ecbace593753ffedecdd0f06e9f9805136898ae34"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261204
digest_source: "[[syntheses/digest-20261204/SYN-ALL-TOPICS-ARXIV-DIGEST-20261204|December 4 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261204, metadata-only]
---

# Compatible Multimodal Continual Learning Across Model Upgrades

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

- `Digest: December 4`; ledger line 183; section: Mid-training; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 4` paper/priority cell (verbatim): **Compatible Multimodal Continual Learning Across Model Upgrades** · P2
- `Digest: December 4` status/evidence cell (verbatim): New; v1; abstract; Fri listing
- `Digest: December 4` finding cell (verbatim): Introduces Compatible Multimodal Continual Learning across base-model upgrades without past task data, and proposes CoBe, which records a task bequest of web-retrieved images, generated questions, and model answers immediately after each task so replacement models can train without the retired model or matching architectures. Across 72 configurations (three benchmarks, eight model upgrades, three continual-learning methods), CoBe achieves 38 compatible replacements versus at most 10 for baselines and outperforms the old system in 61 cases. ([abstract](https://arxiv.org/abs/2612.05233))
- `Digest: December 4` relevance and boundary cell (verbatim): Practical post-training and continual-learning protocol for preserving specialized skills across MLLM upgrades without storing original task data. Abstract-only: omits the three benchmarks, eight model upgrades, identities of the three CL methods and baselines, bequest storage/compute budgets, and accuracy margins. ([abstract](https://arxiv.org/abs/2612.05233))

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

- Current record page: https://arxiv.org/abs/2612.05233
- Versioned PDF: https://arxiv.org/pdf/2612.05233v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261204/arxiv/batch-02.xml` (SHA-256 `d2ed026cfe8689cff32b2672da7f4c23d4997548cb1f57b2cb5a54e872846c04`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.05233 (captured bytes SHA-256 `196a60140b277309089614f7a99071ec2257a700e91583815a05791e5f5600b7`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261204/abs/2612.05233.html` (SHA-256 `f8317c88481ab268c6dda41ecbace593753ffedecdd0f06e9f9805136898ae34`)
- Frozen digest artifact: `attachments/arxiv-digest-20261204/digest.md` SHA-256 `7eabfb69b61d8bc4c7a2817361a9d197f0fc53ccabcb6f8b134121540bdbb784`
- Digest ledger line: 183

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
