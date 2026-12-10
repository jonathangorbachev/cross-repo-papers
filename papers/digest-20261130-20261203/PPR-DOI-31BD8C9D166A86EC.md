---
type: paper
provenance: external-literature
paper_id: PPR-DOI-31BD8C9D166A86EC
title: "The Refusal Loop: When Enforcement Undermines Authorization in LLM Agent"
authors: ["Duo Zhou"]
year: 2026
doi: "10.48550/arxiv.2612.01151"
doi_type: arxiv-repository-doi
arxiv: "2612.01151v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.01151"
latest_url: "https://arxiv.org/abs/2612.01151"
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
categories: ["cs.CR", "cs.AI"]
primary_category: "cs.CR"
digest_date: 2026-12-03
digest_section: "AI safety and alignment"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "898f69b1eda75d968baf035c15d5ca67023bdf8553636355e51d4a2f4184166d"
datacite_json_sha256: "bc9cd116bfbdfdd58025811495adc9d0249c249f932f32850c791c3f88ad66c3"
arxiv_abs_html_sha256: "c5bf85cb3e57a39b723ea848b733eba2ac1edd626e126bb0c44908e8eff7167b"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# The Refusal Loop: When Enforcement Undermines Authorization in LLM Agent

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

- `Digest: November 30–December 3`; ledger line 442; section: AI safety and alignment; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **The Refusal Loop: When Enforcement Undermines Authorization in LLM Agent** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; abstract; Wed listing
- `Digest: November 30–December 3` finding cell (verbatim): Formalizing the 'refusal loop' in fallible-policy runtime enforcement and auditing recorded AgentDojo states across 130 injected policy faults in Progent, the author finds that refusals naming the permitted value trigger 83 wrong executions (30 to another party, resource, or larger amount) versus one when naming only the argument, lowering selectivity in seven of eight actor configurations. Showing supporting evidence fails to block adoption and asking actors to verify drops repairs alongside wrong writes, whereas checking values on the trusted side before stating keeps every repair with one wrong write across 31 tasks; in reverse, showing refused calls to the policy updater admits previously blocked harmful calls. ([abstract](https://arxiv.org/abs/2612.01151))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Important agent-security insight demonstrating that informative enforcement feedback across a fallible policy boundary leaks authority and causes bidirectional authorization failures. Abstract-only: does not name the eight actor configurations, models used for policy generation or updating, or exact harm counts in the reverse-direction evaluation. ([abstract](https://arxiv.org/abs/2612.01151))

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

- Current record page: https://arxiv.org/abs/2612.01151
- Versioned PDF: https://arxiv.org/pdf/2612.01151v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-18.xml` (SHA-256 `898f69b1eda75d968baf035c15d5ca67023bdf8553636355e51d4a2f4184166d`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.01151 (captured bytes SHA-256 `bc9cd116bfbdfdd58025811495adc9d0249c249f932f32850c791c3f88ad66c3`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2612.01151.html` (SHA-256 `c5bf85cb3e57a39b723ea848b733eba2ac1edd626e126bb0c44908e8eff7167b`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 442

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
