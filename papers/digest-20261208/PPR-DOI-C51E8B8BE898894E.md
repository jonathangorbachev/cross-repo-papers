---
type: paper
provenance: external-literature
paper_id: PPR-DOI-C51E8B8BE898894E
title: "Different Students, Different Physics: Teacher-Student Comparisons on Physics-IQ Verified"
authors: ["Raghav Kachroo"]
year: 2026
doi: "10.48550/arxiv.2612.09119"
doi_type: arxiv-repository-doi
arxiv: "2612.09119v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.09119"
latest_url: "https://arxiv.org/abs/2612.09119"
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
categories: ["physics.ed-ph", "cs.CV", "cs.LG"]
primary_category: "physics.ed-ph"
digest_date: 2026-12-08
digest_section: "Post-training"
digest_listing_type: Cross-list
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4"
arxiv_api_bytes_sha256: "cd55f06b78e7af9c2f30bc757a690d16588a8d5f4b782a89fa2861942684743f"
datacite_json_sha256: "4fc4788955f3403f200157ff2da543cafe15b942e96191e82a5f94ecf629144c"
arxiv_abs_html_sha256: "5cb53f2febd348328e677235aecd37c6e6d8c048eb64fc73c7a09fd11c1ea94d"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261208
digest_source: "[[syntheses/digest-20261208/SYN-ALL-TOPICS-ARXIV-DIGEST-20261208|December 8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261208, metadata-only]
---

# Different Students, Different Physics: Teacher-Student Comparisons on Physics-IQ Verified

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

- `Digest: December 8`; ledger line 219; section: Post-training; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 8` paper/priority cell (verbatim): **Different Students, Different Physics: Teacher-Student Comparisons on Physics-IQ Verified** · P2
- `Digest: December 8` status/evidence cell (verbatim): Cross-list; v1; abstract; Tue listing
- `Digest: December 8` finding cell (verbatim): Evaluates two generations of Wan image-to-video teacher and distilled student models on Physics-IQ Verified across 66 physical setups with four runs each: Wan2.2-I2V-A14B's four-step student is inconclusive at 0.65 points above its 40-step teacher (95% CI -1.04 to +2.28), while the full Wan2.1-I2V-14B student scores 3.29 points below its teacher (-6.30 to -0.20; 3.81 under official teacher sampling), though an exploratory rank-64 LoRA in the repo scores 4.63 points higher (+3.42 to +5.98) and matches the Wan 2.2 low-noise-expert LoRA with 290 unused tensors. Shows Physics-IQ Verified's three camera views have design effects of 2.53-2.80 (effective sample size about 73 of 198 clips) and a median paired 95% CI half-width of 3.27 points, larger than many leaderboard gaps. ([abstract](https://arxiv.org/abs/2612.09119))
- `Digest: December 8` relevance and boundary cell (verbatim): Important distillation and evaluation-rigor audit showing both checkpoint-provenance confounds behind prior physical-reasoning gains and underpowered leaderboard margins on multi-view video benchmarks. Abstract-only: the rank-64 LoRA result rests on an exploratory single-run evaluation, and absolute Physics-IQ Verified teacher and student scores are omitted. ([abstract](https://arxiv.org/abs/2612.09119))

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

- Current record page: https://arxiv.org/abs/2612.09119
- Versioned PDF: https://arxiv.org/pdf/2612.09119v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261208/arxiv/batch-05.xml` (SHA-256 `cd55f06b78e7af9c2f30bc757a690d16588a8d5f4b782a89fa2861942684743f`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.09119 (captured bytes SHA-256 `4fc4788955f3403f200157ff2da543cafe15b942e96191e82a5f94ecf629144c`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261208/abs/2612.09119.html` (SHA-256 `5cb53f2febd348328e677235aecd37c6e6d8c048eb64fc73c7a09fd11c1ea94d`)
- Frozen digest artifact: `attachments/arxiv-digest-20261208/digest.md` SHA-256 `e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4`
- Digest ledger line: 219

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
