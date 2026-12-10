---
type: paper
provenance: external-literature
paper_id: PPR-DOI-865D8B6492FAFA15
title: "The Balloon Effect: Subliminal Traits Always Slip Through the Channel Left Open"
authors: ["Keuntae Kim", "Yong Suk Choi"]
year: 2026
doi: "10.48550/arxiv.2611.02509"
doi_type: arxiv-repository-doi
arxiv: "2611.02509v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2611.02509"
latest_url: "https://arxiv.org/abs/2611.02509"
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
digest_date: 2026-12-07
digest_section: "Mechanistic interpretability"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P1
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: true
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "eaa0c733b5d8db0b65d23463b783c5192748a33be5af6a833a2e3fb6e7181e02"
arxiv_api_bytes_sha256: "add37e2b04d6d5ccc0bd5033cd4920635c5ea637187924c2798bf838a99f29c8"
datacite_json_sha256: "adb53eaed0b3d4375e0a65639f4e9bccf7d536b0e6c81e3a78c536db247557cc"
arxiv_abs_html_sha256: "37c90b47a4d32c5d871c6a81e434c2d5ded1718ce4ec3c2981a128c3bd320c1c"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261207
digest_source: "[[syntheses/digest-20261207/SYN-ALL-TOPICS-ARXIV-DIGEST-20261207|December 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261207, metadata-only]
---

# The Balloon Effect: Subliminal Traits Always Slip Through the Channel Left Open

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

- `Digest: December 7`; ledger line 206; section: Mechanistic interpretability; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 7` paper/priority cell (verbatim): **The Balloon Effect: Subliminal Traits Always Slip Through the Channel Left Open** · P1
- `Digest: December 7` status/evidence cell (verbatim): Revision; v2; abstract; Mon listing; prior digest
- `Digest: December 7` finding cell (verbatim): Across two models, six output formats, and 16 traits in preference-chain and name-chain stress tests, banning surface trait tokens fails to block subliminal transfer because the trait shifts into whatever allowed channels remain (the 'balloon effect'). Mechanistically decomposing transfer down to single heads and neurons shows that patching the output-writing circuit while the teacher generates numbers stops the chains, sharply reduces overt name leaks, and halves trait transfer to the student, whereas patching the same number of random heads gives no detectable reduction. ([abstract](https://arxiv.org/abs/2611.02509))
- `Digest: December 7` relevance and boundary cell (verbatim): Directly links mechanistic interpretability to AI safety by explaining why surface token bans fail against subliminal transfer and showing circuit-level patching can halve transmission. Abstract-only: omits model identities, exact head and neuron counts patched, per-trait transfer rates across the 16 traits, and any impact of patching on teacher task performance. ([abstract](https://arxiv.org/abs/2611.02509))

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

- Current record page: https://arxiv.org/abs/2611.02509
- Versioned PDF: https://arxiv.org/pdf/2611.02509v2
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261207/arxiv/batch-01.xml` (SHA-256 `add37e2b04d6d5ccc0bd5033cd4920635c5ea637187924c2798bf838a99f29c8`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.02509 (captured bytes SHA-256 `adb53eaed0b3d4375e0a65639f4e9bccf7d536b0e6c81e3a78c536db247557cc`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261207/abs/2611.02509.html` (SHA-256 `37c90b47a4d32c5d871c6a81e434c2d5ded1718ce4ec3c2981a128c3bd320c1c`)
- Frozen digest artifact: `attachments/arxiv-digest-20261207/digest.md` SHA-256 `eaa0c733b5d8db0b65d23463b783c5192748a33be5af6a833a2e3fb6e7181e02`
- Digest ledger line: 206

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
