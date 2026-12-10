---
type: paper
provenance: external-literature
paper_id: PPR-DOI-2AE9FE21D77CFD02
title: "The Surface You Test Is Not the Surface That Breaks"
authors: ["Syed Nazmus Sakib", "Nafiul Haque", "Shahrear Bin Amin", "Shifat E. Arman"]
year: 2026
doi: "10.48550/arxiv.2605.30454"
doi_type: arxiv-repository-doi
arxiv: "2605.30454v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2605.30454"
latest_url: "https://arxiv.org/abs/2605.30454"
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
digest_listing_type: Revision
digest_version_cell: v3
digest_priority: P1
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "5805dc584e4e5d782c5819c330c8408422673d43ce71f7a0d3f9690b369c4609"
datacite_json_sha256: "aed471be072d4600d25a8c5cf5be4d6ee1e5ee221e5309ed4274e404bb40804c"
arxiv_abs_html_sha256: "d9ee84fc6dc0f6007b3a04bd8dea6b1f462b9ba7b2dc5df3ae2763f1925e79ff"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# The Surface You Test Is Not the Surface That Breaks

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

- `Digest: November 30–December 3`; ledger line 400; section: AI safety and alignment; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **The Surface You Test Is Not the Surface That Breaks** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): Revision; v3; abstract; Wed listing
- `Digest: November 30–December 3` finding cell (verbatim): Evaluates 13 LLMs across four AgentDojo task suites using byte-identical prompt-injection payloads placed in either tool outputs or tool descriptions, finding that 44.9% of model pairs reverse their relative robustness rankings across the two surfaces. Surface vulnerability transfers across tasks—identifying a model's riskier surface on three suites predicts the more vulnerable surface on a held-out suite with 76.9% accuracy—and defenses effective against tool-output attacks leave substantial tool-description exposure. ([abstract](https://arxiv.org/abs/2605.30454))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Critical safety-evaluation warning showing that single-surface agent benchmarks misrank model robustness and overestimate defense coverage across attack interfaces. Abstract-only: omits the 13 model identities, absolute attack success rates, specific defense methods tested, and per-suite breakdowns. ([abstract](https://arxiv.org/abs/2605.30454))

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

- Current record page: https://arxiv.org/abs/2605.30454
- Versioned PDF: https://arxiv.org/pdf/2605.30454v3
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-02.xml` (SHA-256 `5805dc584e4e5d782c5819c330c8408422673d43ce71f7a0d3f9690b369c4609`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2605.30454 (captured bytes SHA-256 `aed471be072d4600d25a8c5cf5be4d6ee1e5ee221e5309ed4274e404bb40804c`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2605.30454.html` (SHA-256 `d9ee84fc6dc0f6007b3a04bd8dea6b1f462b9ba7b2dc5df3ae2763f1925e79ff`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 400

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
