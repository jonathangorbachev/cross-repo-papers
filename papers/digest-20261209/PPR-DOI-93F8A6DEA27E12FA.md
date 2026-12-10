---
type: paper
provenance: external-literature
paper_id: PPR-DOI-93F8A6DEA27E12FA
title: "The two clocks and the innovation window: When and how generative models learn rules"
authors: ["Binxu Wang", "Emma Lucia Byrnes Finn", "Bingbin Liu"]
year: 2026
doi: "10.48550/arxiv.2605.10019"
doi_type: arxiv-repository-doi
arxiv: "2605.10019v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2605.10019"
latest_url: "https://arxiv.org/abs/2605.10019"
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
categories: ["cs.LG", "cs.AI", "cs.CC", "stat.ML"]
primary_category: "cs.LG"
digest_date: 2026-12-09
digest_section: "Model dynamics and physics"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P1
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e"
arxiv_api_bytes_sha256: "2f56099e173e0b33c382e5e56c15dd4029f65cce57984d47bed83e2f477c0f45"
datacite_json_sha256: "2c1342ba22c727dc3a07afeef8800d4c5ba7a433db5e5e66db7f9d11309bf8fb"
arxiv_abs_html_sha256: "26a07959598bb1a31faaf0f14c58123931d17f8867f4a783316c324040ed8a2f"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261209
digest_source: "[[syntheses/digest-20261209/SYN-ALL-TOPICS-ARXIV-DIGEST-20261209|December 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261209, metadata-only]
---

# The two clocks and the innovation window: When and how generative models learn rules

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

- `Digest: December 9`; ledger line 230; section: Model dynamics and physics; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 9` paper/priority cell (verbatim): **The two clocks and the innovation window: When and how generative models learn rules** · P1
- `Digest: December 9` status/evidence cell (verbatim): Revision; v2; abstract; Wed listing
- `Digest: December 9` finding cell (verbatim): Traces rule learning and memorization across parity, binary rules, and combinatorial puzzles in DiT and GPT models, identifying an innovation window between rule acquisition and sample memorization where the rule clock grows with rule complexity and shrinks with capacity while the memorization clock scales nearly linearly with dataset size. Score-landscape dissection in DiT shows rule-valid attractors expand around rule acquisition before training-sample basins dominate at memorization. ([abstract](https://arxiv.org/abs/2605.10019))
- `Digest: December 9` relevance and boundary cell (verbatim): Unifies pre-training dynamics and model physics across diffusion and autoregressive architectures by predicting when genuine rule generalization appears and vanishes. Abstract-only: limited to synthetic rule tasks with no model parameter counts, dataset sizes, or quantitative clock-offset measurements. ([abstract](https://arxiv.org/abs/2605.10019))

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

- Current record page: https://arxiv.org/abs/2605.10019
- Versioned PDF: https://arxiv.org/pdf/2605.10019v2
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261209/arxiv/batch-00.xml` (SHA-256 `2f56099e173e0b33c382e5e56c15dd4029f65cce57984d47bed83e2f477c0f45`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2605.10019 (captured bytes SHA-256 `2c1342ba22c727dc3a07afeef8800d4c5ba7a433db5e5e66db7f9d11309bf8fb`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261209/abs/2605.10019.html` (SHA-256 `26a07959598bb1a31faaf0f14c58123931d17f8867f4a783316c324040ed8a2f`)
- Frozen digest artifact: `attachments/arxiv-digest-20261209/digest.md` SHA-256 `d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e`
- Digest ledger line: 230

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
