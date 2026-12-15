---
type: paper
provenance: external-literature
paper_id: PPR-DOI-8CCC7B0E4D753D4E
title: "Whose Rule Is It Anyway? Shared Labels Mix and Names Separate Source-Specific Rules in In-Context Learning"
authors: ["Xiang Ding", "Tiancheng Xing"]
year: 2026
doi: "10.48550/arxiv.2612.19762"
doi_type: arxiv-repository-doi
arxiv: "2612.19762v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.19762"
latest_url: "https://arxiv.org/abs/2612.19762"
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
categories: ["cs.CL"]
primary_category: "cs.CL"
digest_date: 2026-12-15
digest_section: "Mechanistic interpretability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42"
arxiv_api_bytes_sha256: "86317e1c9a7788b050ccb4663605c9e05ed5777efce20865e0f45a432a50e882"
datacite_json_sha256: "68a07848137ca6d3932963211af2a7bd588c3f73932e4da94dd5ee33ac4294bd"
arxiv_abs_html_sha256: "192a3a128e35da49394af0afb83095f312df20fbcdc84d2f65bb67dacc52e544"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261215
digest_source: "[[syntheses/digest-20261215/SYN-ALL-TOPICS-ARXIV-DIGEST-20261215|December 15 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261215, metadata-only]
---

# Whose Rule Is It Anyway? Shared Labels Mix and Names Separate Source-Specific Rules in In-Context Learning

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

- `Digest: December 15`; ledger line 202; section: Mechanistic interpretability; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 15` paper/priority cell (verbatim): **Whose Rule Is It Anyway? Shared Labels Mix and Names Separate Source-Specific Rules in In-Context Learning** · P1
- `Digest: December 15` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: December 15` finding cell (verbatim): Across eight models from four families, multi-source in-context prompts with shared label words allow one source's label positions to attend to another source's earlier answers, shifting requested-source predictions by 0.14 to 1.50 nats even when the query cannot attend to the other source. Parameter-free key patching predicts how shared words change the requested source's label states, and blocking the answer-to-label path improves source-conditioned accuracy in every model while cross-source attention to source names restores most of the distinction under conflicting rules. ([abstract](https://arxiv.org/abs/2612.19762))
- `Digest: December 15` relevance and boundary cell (verbatim): Refines mechanistic accounts of in-context learning task vectors by showing cross-source rule mixing happens among demonstration label tokens before query readout. Abstract-only: omits the eight model identities, task/annotator datasets, absolute accuracy gains from edge blocking, and evaluation sample sizes. ([abstract](https://arxiv.org/abs/2612.19762))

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

- Current record page: https://arxiv.org/abs/2612.19762
- Versioned PDF: https://arxiv.org/pdf/2612.19762v1
- Official export API batch bytes: `.cache/arxiv-digest-20261215/arxiv/batch-03.xml` (SHA-256 `86317e1c9a7788b050ccb4663605c9e05ed5777efce20865e0f45a432a50e882`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.19762 (captured bytes SHA-256 `68a07848137ca6d3932963211af2a7bd588c3f73932e4da94dd5ee33ac4294bd`)
- Live abstract page capture: `.cache/arxiv-digest-20261215/abs/2612.19762.html` (SHA-256 `192a3a128e35da49394af0afb83095f312df20fbcdc84d2f65bb67dacc52e544`)
- Frozen digest artifact: `attachments/arxiv-digest-20261215/digest.md` SHA-256 `a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42`
- Digest ledger line: 202

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
