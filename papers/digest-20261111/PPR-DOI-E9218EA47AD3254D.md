---
type: paper
provenance: external-literature
paper_id: PPR-DOI-E9218EA47AD3254D
title: "The Unused Input: The Initial State as a Conditioning Interface for Recurrent TSFMs"
authors: ["Bernhard Voggenberger", "Christian Ganhör", "Levente Zólyomi", "Sebastian Böck", "Sepp Hochreiter"]
year: 2026
doi: "10.48550/arxiv.2611.14357"
doi_type: arxiv-repository-doi
arxiv: "2611.14357v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.14357"
latest_url: "https://arxiv.org/abs/2611.14357"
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
categories: ["cs.LG"]
primary_category: "cs.LG"
digest_date: 2026-11-11
digest_section: "CELL and 9D memory architecture"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d"
arxiv_api_bytes_sha256: "e67eaba2070d5af3a2dc406a23b0388a22c5227cdccbf70b938aa83cff4648c4"
datacite_json_sha256: "9ea49c9ef1b28d0fa591a2c2b01289b12acfccf521ec6e1db6fe0335b124a435"
arxiv_abs_html_sha256: "6c72374460f5430f7ac7df5b79f316212757c2926143aab5f6d28faab08167f8"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# The Unused Input: The Initial State as a Conditioning Interface for Recurrent TSFMs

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

- `Digest: November 11`; ledger line 187; section: CELL and 9D memory architecture; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **The Unused Input: The Initial State as a Conditioning Interface for Recurrent TSFMs** · P2
- `Digest: November 11` status/evidence cell (verbatim): New; v1; abstract; Wed listing
- `Digest: November 11` finding cell (verbatim): Freezes the xLSTM-based zero-shot forecaster TiRex and trains only a small head that writes a context vector into the recurrent initial state, so that any change in accuracy is attributable to the injected state rather than to adapted weights. A spectral summary of the input window, learned once and applied unchanged to every series, lowers mean GiftEval MASE by 0.175% with every seed improving, which neither a parameter-matched LoRA adapter nor a learnable static state reproduces, and an embedding of text attached to each series lowers it by a further 0.15-0.41% of the zero-shot baseline on four of six MoTime datasets. ([abstract](https://arxiv.org/abs/2611.14357))
- `Digest: November 11` relevance and boundary cell (verbatim): A frozen-backbone write into an initial state isolates what a memory state can carry, which is the question 9D's memory design faces when it separates the write from the weights. Abstract-only: the gains are fractions of a percent on forecasting error and the authors call the results preliminary, and nothing here tests whether the written state supports retrieval of specific past evidence. ([abstract](https://arxiv.org/abs/2611.14357))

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

- Current record page: https://arxiv.org/abs/2611.14357
- Versioned PDF: https://arxiv.org/pdf/2611.14357v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-31.xml` (SHA-256 `e67eaba2070d5af3a2dc406a23b0388a22c5227cdccbf70b938aa83cff4648c4`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.14357 (captured bytes SHA-256 `9ea49c9ef1b28d0fa591a2c2b01289b12acfccf521ec6e1db6fe0335b124a435`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 187

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

