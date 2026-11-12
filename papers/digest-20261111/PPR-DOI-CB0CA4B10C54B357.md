---
type: paper
provenance: external-literature
paper_id: PPR-DOI-CB0CA4B10C54B357
title: "Train on prefill, monitor at decode: Using sparse autoencoders for topic monitoring"
authors: ["Rishikesh Mallagundla", "Pranav Patel"]
year: 2026
doi: "10.48550/arxiv.2611.12935"
doi_type: arxiv-repository-doi
arxiv: "2611.12935v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.12935"
latest_url: "https://arxiv.org/abs/2611.12935"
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
categories: ["cs.AI", "cs.LG"]
primary_category: "cs.AI"
digest_date: 2026-11-11
digest_section: "Representation-space visualization and mechanistic interpretation"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: true
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d"
arxiv_api_bytes_sha256: "de8990fb7e8a05a118f44fc5b949f31d4225ff23610227945747b21f4a37dab8"
datacite_json_sha256: "ea8f51a2685b05a0db3f47edd7849eee77de34423fd75d5eebd906c6933cdf1b"
arxiv_abs_html_sha256: "ed5db7c4c010a0fc4d2823798326014957d58b45621a759a8475b024ccc24664"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# Train on prefill, monitor at decode: Using sparse autoencoders for topic monitoring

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

- `Digest: November 11`; ledger line 289; section: Representation-space visualization and mechanistic interpretation; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: true
- `Digest: November 11` paper/priority cell (verbatim): **Train on prefill, monitor at decode: Using sparse autoencoders for topic monitoring** · P1 †
- `Digest: November 11` status/evidence cell (verbatim): New; v1; abstract; Wed listing
- `Digest: November 11` finding cell (verbatim): TopicScope trains causal topic classifiers on sparse-autoencoder features that assign a topic to every token, and across Gemma-3 1B and 4B monitors trained on features from prefill hidden states generalize to decoding. The classifiers lose at most 5 macro-F1 points when off-topic asides are inserted, topics are removed or sections are reordered, and ablations show that classifiers reaching baseline performance without the autoencoder were several times larger. ([abstract](https://arxiv.org/abs/2611.12935))
- `Digest: November 11` relevance and boundary cell (verbatim): It is a direct comparator for the interpretability emphasis, because it puts a sparse-autoencoder monitor against a size-matched dense alternative instead of assuming the feature dictionary is the efficient representation. Abstract-only: the abstract gives no absolute F1 values, no harmful-content evaluation, and no test of whether a topic change detected at decode would trigger a different intervention. ([abstract](https://arxiv.org/abs/2611.12935))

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

- Current record page: https://arxiv.org/abs/2611.12935
- Versioned PDF: https://arxiv.org/pdf/2611.12935v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-27.xml` (SHA-256 `de8990fb7e8a05a118f44fc5b949f31d4225ff23610227945747b21f4a37dab8`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.12935 (captured bytes SHA-256 `ea8f51a2685b05a0db3f47edd7849eee77de34423fd75d5eebd906c6933cdf1b`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 289

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

