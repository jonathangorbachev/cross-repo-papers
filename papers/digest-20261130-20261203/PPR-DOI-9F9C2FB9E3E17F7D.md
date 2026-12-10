---
type: paper
provenance: external-literature
paper_id: PPR-DOI-9F9C2FB9E3E17F7D
title: "Does Representation Matching Make Refusal Harder to Ablate? A Controlled Study of Iterated Linear Attacks"
authors: ["Jonathan Merchan", "Deepanshu Mody", "Acey Vogelstein"]
year: 2026
doi: "10.48550/arxiv.2611.38228"
doi_type: arxiv-repository-doi
arxiv: "2611.38228v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.38228"
latest_url: "https://arxiv.org/abs/2611.38228"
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
categories: ["cs.AI", "cs.CL"]
primary_category: "cs.AI"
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
arxiv_api_bytes_sha256: "2c5e9de4a4bb287ab02c0b846177753b16f45e0f3229dc228b698b3896454b03"
datacite_json_sha256: "e56b49665dbb2057092b867f71e0062c3d8133017d3106b1f34267bd8da7d09e"
arxiv_abs_html_sha256: "269b343b3ecd63c33836e36b843912a11024fcb470dca9b857b3fa6dfbdbc3fc"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Does Representation Matching Make Refusal Harder to Ablate? A Controlled Study of Iterated Linear Attacks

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

- `Digest: November 30–December 3`; ledger line 416; section: AI safety and alignment; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Does Representation Matching Make Refusal Harder to Ablate? A Controlled Study of Iterated Linear Attacks** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: November 30–December 3` finding cell (verbatim): Under an iterated linear ablation protocol excluding the final 20% of source layers, Mean + KD delays the rank where the 95% Wilson upper bound on harmful refusal falls below 30% from K=4 to K=11 on Llama, but reverses when all layers are included (K=3 vs. no crossing through K=20) or on Qwen2.5-1.5B (K=1 vs. K=2). In a factorial comparison of RFA and KD, no cell met all behavioral and capability criteria under either GSM8K scoring rule, and RFA+KD lost 3.68 MMLU points (interaction -3.59). ([abstract](https://arxiv.org/abs/2611.38228))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Controlled falsification showing representation-matching defenses against linear refusal ablation are brittle to source-layer selection, adaptive rank-4 attacks, and model family. Abstract-only: evaluates one checkpoint per condition, leaves the Llama model size unspecified, and omits ReFAT comparison numbers. ([abstract](https://arxiv.org/abs/2611.38228))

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

- Current record page: https://arxiv.org/abs/2611.38228
- Versioned PDF: https://arxiv.org/pdf/2611.38228v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-10.xml` (SHA-256 `2c5e9de4a4bb287ab02c0b846177753b16f45e0f3229dc228b698b3896454b03`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.38228 (captured bytes SHA-256 `e56b49665dbb2057092b867f71e0062c3d8133017d3106b1f34267bd8da7d09e`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.38228.html` (SHA-256 `269b343b3ecd63c33836e36b843912a11024fcb470dca9b857b3fa6dfbdbc3fc`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 416

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
