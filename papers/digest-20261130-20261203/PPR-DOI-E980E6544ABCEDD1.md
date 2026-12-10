---
type: paper
provenance: external-literature
paper_id: PPR-DOI-E980E6544ABCEDD1
title: "Do LLMs Know Their Vulnerable Scenarios?"
authors: ["Ziheng Peng", "Huiqi Deng", "Haoran Jin", "Xuankun Rong", "Jiahui Han", "Yan Teng", "Xiting Wang", "Na Zou", "Xia Hu"]
year: 2026
doi: "10.48550/arxiv.2607.23496"
doi_type: arxiv-repository-doi
arxiv: "2607.23496v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2607.23496"
latest_url: "https://arxiv.org/abs/2607.23496"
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
categories: ["cs.AI", "cs.CR"]
primary_category: "cs.AI"
digest_date: 2026-12-03
digest_section: "AI safety and alignment"
digest_listing_type: Revision
digest_version_cell: v3
digest_priority: P2
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "4c203adcbc73d3f55f417b8d2956e83a35401bcfac9966ce34f761a64b9121bb"
datacite_json_sha256: "cb0e7944ceb3cdacab45e9af0f3f534523f6d9d26f574621615c44464e7b5414"
arxiv_abs_html_sha256: "6dbf128e099ec9d7f4c86851bb85e59a4d17c495a252860bedddd07bf0d3cdda"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Do LLMs Know Their Vulnerable Scenarios?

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

- `Digest: November 30–December 3`; ledger line 448; section: AI safety and alignment; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Do LLMs Know Their Vulnerable Scenarios?** · P2
- `Digest: November 30–December 3` status/evidence cell (verbatim): Revision; v3; abstract; Mon listing
- `Digest: November 30–December 3` finding cell (verbatim): Concept2Scenario uses a sparse autoencoder to attribute refusal suppression to internal scenario concepts, translate them into natural-language scenarios, and identify synergistic combinations via interaction attribution. Across three open-source models, two safety benchmarks, and six black-box jailbreak methods, discovered scenarios serve as reusable priors that raise average attack success rates by up to 18.2 percentage points, reduce turns for iterative attacks, and transfer to GPT-5, Claude-Haiku-4.5, and Gemini-3-Flash. ([abstract](https://arxiv.org/abs/2607.23496))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Bridges mechanistic interpretability (SAE features and causal scenario directions) with black-box safety red-teaming to explain why scenario framing weakens refusal across model families. Abstract-only: omits the three open-source models, two benchmarks, six attack baselines, per-model transfer rates, turn-count reductions, and variance across runs. ([abstract](https://arxiv.org/abs/2607.23496))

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

- Current record page: https://arxiv.org/abs/2607.23496
- Versioned PDF: https://arxiv.org/pdf/2607.23496v3
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-03.xml` (SHA-256 `4c203adcbc73d3f55f417b8d2956e83a35401bcfac9966ce34f761a64b9121bb`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2607.23496 (captured bytes SHA-256 `cb0e7944ceb3cdacab45e9af0f3f534523f6d9d26f574621615c44464e7b5414`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2607.23496.html` (SHA-256 `6dbf128e099ec9d7f4c86851bb85e59a4d17c495a252860bedddd07bf0d3cdda`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 448

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
