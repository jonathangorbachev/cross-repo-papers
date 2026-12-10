---
type: paper
provenance: external-literature
paper_id: PPR-DOI-FFFC444384B2080B
title: "Where Knowledge Collides: A Mechanistic Study of Intra-Memory Knowledge Conflict in Language Models"
authors: ["Minh Vu Pham", "Hsuvas Borkakoty", "Yufang Hou"]
year: 2026
doi: "10.48550/arxiv.2601.09445"
doi_type: arxiv-repository-doi
arxiv: "2601.09445v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2601.09445"
latest_url: "https://arxiv.org/abs/2601.09445"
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
digest_section: "Mechanistic interpretability"
digest_listing_type: Revision
digest_version_cell: v3
digest_priority: P1
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "5a6123a0be2f63d4da50b46e0604d2fcecf3d88fa4097152d287084c60dd7f62"
datacite_json_sha256: "0a0c789ece9681a72b306799e7704c8c51aab094105a11fcb3db91628210bf45"
arxiv_abs_html_sha256: "4bb8b38bfd5b450021ee0fe52f1f0cd06edbe1861276925caee587636bd1d0b3"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Where Knowledge Collides: A Mechanistic Study of Intra-Memory Knowledge Conflict in Language Models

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

- `Digest: November 30–December 3`; ledger line 287; section: Mechanistic interpretability; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Where Knowledge Collides: A Mechanistic Study of Intra-Memory Knowledge Conflict in Language Models** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): Revision; v3; abstract; Thu listing
- `Digest: November 30–December 3` finding cell (verbatim): Develops a localization framework for intra-memory knowledge conflict and evaluates four LMs on synthetic and real-world conflicts, finding that conflicts arise and resolve in final layers with no single universal conflict-handling circuit—instead, distinct circuits encode competing facts. Targeted attention-head interventions outperform layer-wise edits, yet interventions work markedly worse on real-world than synthetic conflicts because single-fact-specialized heads are far rarer in real-world data. ([abstract](https://arxiv.org/abs/2601.09445))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Important mechanistic interpretability caution against extrapolating synthetic knowledge-editing findings to natural parametric contradictions. Abstract-only: omits the four model names, dataset sizes, layer and head counts, and intervention success rates. ([abstract](https://arxiv.org/abs/2601.09445))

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

- Current record page: https://arxiv.org/abs/2601.09445
- Versioned PDF: https://arxiv.org/pdf/2601.09445v3
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-00.xml` (SHA-256 `5a6123a0be2f63d4da50b46e0604d2fcecf3d88fa4097152d287084c60dd7f62`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2601.09445 (captured bytes SHA-256 `0a0c789ece9681a72b306799e7704c8c51aab094105a11fcb3db91628210bf45`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2601.09445.html` (SHA-256 `4bb8b38bfd5b450021ee0fe52f1f0cd06edbe1861276925caee587636bd1d0b3`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 287

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
