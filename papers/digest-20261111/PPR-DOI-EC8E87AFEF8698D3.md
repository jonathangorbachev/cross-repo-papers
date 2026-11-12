---
type: paper
provenance: external-literature
paper_id: PPR-DOI-EC8E87AFEF8698D3
title: "Base Models Can Detect Hidden Intentions that Prompted Classifiers Miss"
authors: ["Oz Amram"]
year: 2026
doi: "10.48550/arxiv.2610.36202"
doi_type: arxiv-repository-doi
arxiv: "2610.36202v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2610.36202"
latest_url: "https://arxiv.org/abs/2610.36202"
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
categories: ["cs.LG", "cs.AI", "cs.CL"]
primary_category: "cs.LG"
digest_date: 2026-11-11
digest_section: "Safety, alignment, and other standing foundations"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P1
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: true
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d"
arxiv_api_bytes_sha256: "f2fdaca68c5c1ff01639e01b3ea7d3ea21bf88d879ac98f9ac1c7fc060897892"
datacite_json_sha256: "21319494a37b327e60cdd401a7467ec03b826af5c9ecae4990da26e0b451630a"
arxiv_abs_html_sha256: "f9573066d8cd4de264732cd610047edbee898e2eec87a153904b69609654f538"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# Base Models Can Detect Hidden Intentions that Prompted Classifiers Miss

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

- `Digest: November 11`; ledger line 351; section: Safety, alignment, and other standing foundations; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **Base Models Can Detect Hidden Intentions that Prompted Classifiers Miss** · P1
- `Digest: November 11` status/evidence cell (verbatim): Revision; v2; abstract; Wed listing; prior digest; prior search
- `Digest: November 11` finding cell (verbatim): Evaluating the likelihood of an output sequence under the base pretrained model with an appropriate header, a method the author calls persona-header likelihood evaluation, decodes subliminal signals and separates them better than prompted classifiers, including the generating model itself. It distinguishes number sequences from a model prompted to love owls from those of a model prompted to love trains, and separates a filtered model with a secret desire to harm the user from a model with no system prompt, with partial cross-family transfer between Qwen and Olmo. ([abstract](https://arxiv.org/abs/2610.36202))
- `Digest: November 11` relevance and boundary cell (verbatim): It is one of the sharper safety comparators in this batch: a base-model internal measurement detects a hidden objective that output-level classifiers miss, which is the monitoring question the safety emphasis raises. Abstract-only: the abstract gives no accuracy numbers, no calibration or false-positive analysis, and no test of whether an auditor using this signal would make a different intervention decision. ([abstract](https://arxiv.org/abs/2610.36202))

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

- Current record page: https://arxiv.org/abs/2610.36202
- Versioned PDF: https://arxiv.org/pdf/2610.36202v2
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-11.xml` (SHA-256 `f2fdaca68c5c1ff01639e01b3ea7d3ea21bf88d879ac98f9ac1c7fc060897892`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.36202 (captured bytes SHA-256 `21319494a37b327e60cdd401a7467ec03b826af5c9ecae4990da26e0b451630a`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 351

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

