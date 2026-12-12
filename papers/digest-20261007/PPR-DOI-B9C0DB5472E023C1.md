---
type: paper
provenance: external-literature
paper_id: PPR-DOI-B9C0DB5472E023C1
title: "When Old Facts Return: Re-Reads, Reverts, and the Limits of Temporal Memory"
authors: ["Neeraj Yadav"]
year: 2026
doi: "10.48550/arxiv.2610.07715"
doi_type: arxiv-repository-doi
arxiv: "2610.07715v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.07715"
latest_url: "https://arxiv.org/abs/2610.07715"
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
categories: ["cs.SE", "cs.CL"]
primary_category: "cs.SE"
digest_date: October 7
digest_section: "CELL and 9D memory architecture"
digest_listing_type: Cross-list
digest_version_cell: v1
digest_priority: P2
digest_dagger: true
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3"
arxiv_api_bytes_sha256: "834b4cf963d0a7f5538d1cd5dc2dab63b4b5ba569ed1a0cfc0d2fe806ae6d18a"
datacite_json_sha256: "86e8b6d5a49740f325d21058caa9a1f4de1524e6d8f40ffc4f9931fc809a2771"
arxiv_abs_html_sha256: "007d590189ce00765189fcaed9b2636275180fc715a71f37e5e2e2d613add7f2"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261007
digest_source: "[[syntheses/digest-20261007/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007|October 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261007, metadata-only]
---

# When Old Facts Return: Re-Reads, Reverts, and the Limits of Temporal Memory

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

- `Digest: October 7`; ledger line 312; section: CELL and 9D memory architecture; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: true
- `Digest: October 7` paper/priority cell (verbatim): **When Old Facts Return: Re-Reads, Reverts, and the Limits of Temporal Memory** · P2 †
- `Digest: October 7` status/evidence cell (verbatim): Cross-list; v1; abstract
- `Digest: October 7` finding cell (verbatim): Studies temporal memory ambiguity on 130 extractor-selected atomic transitions derived from software fixes: identity-based temporal memory reaches 98.5% model-judged accuracy with zero observed errors under a literal stale-value proxy in the ordinary transition condition, but appending a verbatim re-read of the old statement reduces accuracy to 10.8% and raises the stale-value rate to 88.5%. A guard that refuses to reactivate a previously retired value restores 97.7% accuracy and a 0.8% stale-value rate in this constructed re-read condition but cannot recognize a legitimate revert without additional change provenance. ([abstract](https://arxiv.org/abs/2610.07715))
- `Digest: October 7` relevance and boundary cell (verbatim): Relevant to 9D memory semantics: a re-read and a genuine revert can produce the same observed sequence of values with opposite correct answers, so write and reactivation policies need change provenance — directly comparable to retirement and reactivation concerns in CELL-style memory and World-3-style state tracking. Abstract-only: results are limited to selected inputs, aggregate-only answer records, and related-family judges per the authors, so robustness beyond these constructed transitions is not established. ([abstract](https://arxiv.org/abs/2610.07715))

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

- Current record page: https://arxiv.org/abs/2610.07715
- Versioned PDF: https://arxiv.org/pdf/2610.07715v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-05.xml` (SHA-256 `834b4cf963d0a7f5538d1cd5dc2dab63b4b5ba569ed1a0cfc0d2fe806ae6d18a`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.07715 (captured bytes SHA-256 `86e8b6d5a49740f325d21058caa9a1f4de1524e6d8f40ffc4f9931fc809a2771`)
- Frozen digest artifact: `attachments/arxiv-digest-20261007/digest.md` SHA-256 `bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3`
- Digest ledger line: 312

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

