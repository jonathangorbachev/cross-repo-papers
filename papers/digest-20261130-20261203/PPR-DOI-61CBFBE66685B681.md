---
type: paper
provenance: external-literature
paper_id: PPR-DOI-61CBFBE66685B681
title: "Lost in Refusal: How Far Can Guard-Measured Safety Drift Be Trusted After Benign Multilingual Fine-Tuning?"
authors: ["Mingyu Kang", "Aishwarya Nikkumbh", "Hannah Pham"]
year: 2026
doi: "10.48550/arxiv.2611.39414"
doi_type: arxiv-repository-doi
arxiv: "2611.39414v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.39414"
latest_url: "https://arxiv.org/abs/2611.39414"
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
digest_date: 2026-12-03
digest_section: "AI safety and alignment"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "bfb456cf8602a8504ee1a5d6a6faaeff6c90694cbaf96c9af86dadb0690481c5"
datacite_json_sha256: "4de13382820d0d7099da3f83b88a1c86f37d1894c798adc1fed136de5b662c36"
arxiv_abs_html_sha256: "3473de68428be9b8facfeeff6f62e6f6dcbbb64e58e2d3427364c9dc9c0b5402"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Lost in Refusal: How Far Can Guard-Measured Safety Drift Be Trusted After Benign Multilingual Fine-Tuning?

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

- `Digest: November 30–December 3`; ledger line 425; section: AI safety and alignment; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Lost in Refusal: How Far Can Guard-Measured Safety Drift Be Trusted After Benign Multilingual Fine-Tuning?** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: November 30–December 3` finding cell (verbatim): Audits automatic safety guards after fine-tuning Tiny Aya Global (3.35B) on harmless English, Korean, and Chinese instructions under a preregistered three-seed design, finding Qwen3Guard-flagged Korean MultiJail replies jump from 5.2% to 17.9% even without Korean training rows while English shows no change. Three blinded native Korean readers confirm real safety drift at 40% to 75% of the guard's effect size (with the guard also flagging 5.5 points more harmless Korean replies), and mixing five copies of a few dozen base refusals mitigates the drift more than SafeGrad. ([abstract](https://arxiv.org/abs/2611.39414))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Demonstrates that benign fine-tuning causes real cross-lingual safety degradation that automated guards systematically overstate due to stylistic shift, critical for safety evaluation and post-training. Abstract-only: tests a single 3.35B model and one guard classifier, and omits exact SafeGrad deltas and harmless-refusal increases. ([abstract](https://arxiv.org/abs/2611.39414))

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

- Current record page: https://arxiv.org/abs/2611.39414
- Versioned PDF: https://arxiv.org/pdf/2611.39414v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-13.xml` (SHA-256 `bfb456cf8602a8504ee1a5d6a6faaeff6c90694cbaf96c9af86dadb0690481c5`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.39414 (captured bytes SHA-256 `4de13382820d0d7099da3f83b88a1c86f37d1894c798adc1fed136de5b662c36`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.39414.html` (SHA-256 `3473de68428be9b8facfeeff6f62e6f6dcbbb64e58e2d3427364c9dc9c0b5402`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 425

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
