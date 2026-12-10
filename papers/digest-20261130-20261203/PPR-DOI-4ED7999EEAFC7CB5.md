---
type: paper
provenance: external-literature
paper_id: PPR-DOI-4ED7999EEAFC7CB5
title: "TASK Memory: Beyond Text-Only Memory with Activation Steering and Knowledge Editing against Memory Hallucination"
authors: ["Jinkun Zhao", "Yanjun Pu", "Junle Wang", "Wenjun Wu"]
year: 2026
doi: "10.48550/arxiv.2611.34762"
doi_type: arxiv-repository-doi
arxiv: "2611.34762v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2611.34762"
latest_url: "https://arxiv.org/abs/2611.34762"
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
digest_section: "Mechanistic interpretability"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: true
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "ea502c601d5d133afd53226dd802f446d0e0286de8f8ab9378596f8ee89a1d8e"
datacite_json_sha256: "4403569d8a3b8e24b3c044863a9ab07d6429741977cd551b2a0997ba1572be92"
arxiv_abs_html_sha256: "d9dd8bba869f619c60c254e2cdd1d4c5cc7530e88017fd83f7f7b71ec3ea8330"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# TASK Memory: Beyond Text-Only Memory with Activation Steering and Knowledge Editing against Memory Hallucination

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

- `Digest: November 30–December 3`; ledger line 302; section: Mechanistic interpretability; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **TASK Memory: Beyond Text-Only Memory with Activation Steering and Knowledge Editing against Memory Hallucination** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): Revision; v2; abstract; Tue listing; prior digest
- `Digest: November 30–December 3` finding cell (verbatim): Across five open models (8B-27B, four families), TASK memory pairs a text note with a removable knowledge edit as an in-model address and a pair of steering vectors to resolve use-time memory hallucinations—memory-ignoring (up to 46%), memory-misapplying (up to 24%, and 49% with weight editing), and version confusion (53%). Under a pre-registered, test-once protocol on frozen models, TASK cuts memory-ignoring to at most 1.5% across ten model-dataset cells, lowers neighbour misuse from 39.2% to 7.5% (+10.8 pp composite on CounterFact), beats BM25 RAG by 16.4 pp at 300 memories (holding at 3,000), adds 7.5 pp on MQuAKE, reaches significance in 21 of 23 cross-model comparisons, and outperforms three context-steering methods in 9 of 10 cells. ([abstract](https://arxiv.org/abs/2611.34762))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Directly bridges mechanistic interpretability and post-deployment memory reliability by using localized knowledge edits and activation steering to resolve parametric-vs-contextual conflicts on frozen models. Abstract-only: omits the exact model names, full dataset list beyond CounterFact and MQuAKE, per-memory edit runtime/overhead, and details on the 2 non-significant comparisons. ([abstract](https://arxiv.org/abs/2611.34762))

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

- Current record page: https://arxiv.org/abs/2611.34762
- Versioned PDF: https://arxiv.org/pdf/2611.34762v2
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-07.xml` (SHA-256 `ea502c601d5d133afd53226dd802f446d0e0286de8f8ab9378596f8ee89a1d8e`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.34762 (captured bytes SHA-256 `4403569d8a3b8e24b3c044863a9ab07d6429741977cd551b2a0997ba1572be92`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.34762.html` (SHA-256 `d9dd8bba869f619c60c254e2cdd1d4c5cc7530e88017fd83f7f7b71ec3ea8330`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 302

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
