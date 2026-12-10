---
type: paper
provenance: external-literature
paper_id: PPR-DOI-18D41BDF841EE488
title: "Chorus: Shared N-gram Embeddings with Layer-wise Adaptation"
authors: ["Stephen Chung", "Wenyu Du"]
year: 2026
doi: "10.48550/arxiv.2611.23386"
doi_type: arxiv-repository-doi
arxiv: "2611.23386v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2611.23386"
latest_url: "https://arxiv.org/abs/2611.23386"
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
digest_date: 2026-12-10
digest_section: "Pre-training"
digest_listing_type: Revision
digest_version_cell: v3
digest_priority: P1
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "c1b7f64dc7cdcec1ded9a97b8a6a5ca2f7fa8fd6fc2dc5d024ddb8d4d899241f"
arxiv_api_bytes_sha256: "cdb3b2375767d5db45c446c960ef37339ef192ae01e3c86f2c4941b959c31f7d"
datacite_json_sha256: "128e73e643fb8fddd93162b51b59fce0198b2b096d2da93ceaf2318ae359c4e2"
arxiv_abs_html_sha256: "9d7587ac8e9be8edb70f3d82c788cd2a4baf9d4dfbfee064cf36178797599ec2"
metadata_verified_on: 2026-12-10
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261210
digest_source: "[[syntheses/digest-20261210/SYN-ALL-TOPICS-ARXIV-DIGEST-20261210|December 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261210, metadata-only]
---

# Chorus: Shared N-gram Embeddings with Layer-wise Adaptation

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

- `Digest: December 10`; ledger line 117; section: Pre-training; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 10` paper/priority cell (verbatim): **Chorus: Shared N-gram Embeddings with Layer-wise Adaptation** · P1
- `Digest: December 10` status/evidence cell (verbatim): Revision; v3; abstract; Thu listing
- `Digest: December 10` finding cell (verbatim): Chorus shares one set of n-gram embedding tables across all layers—rescaling embeddings via hidden-state-computed factors before per-layer projections—and outperforms Engram, TN-gram, and FactorEngram in every compared setting across 20M to 9.6B table parameters, beating 9.6B-parameter Engram and FactorEngram using 1.2B table parameters (87% smaller). Its advantage persists in a 1B-backbone model with a 2B table, it maintains roughly a 2x effective compute advantage over a plain model across a scaling ladder up to 1B backbone parameters, and pairing with Ember cuts table-optimizer memory by 99.2% versus AdamW without degrading training performance. ([abstract](https://arxiv.org/abs/2611.23386))
- `Digest: December 10` relevance and boundary cell (verbatim): High relevance to pre-training efficiency and conditional-memory architectures, enabling large n-gram table scaling via cross-layer sharing and drastic optimizer-memory reduction. Abstract-only: omits benchmark task names, perplexity or downstream accuracy figures, inference lookup latency overhead, and training token budgets for the 1B scaling ladder. ([abstract](https://arxiv.org/abs/2611.23386))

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

- Current record page: https://arxiv.org/abs/2611.23386
- Versioned PDF: https://arxiv.org/pdf/2611.23386v3
- Official export API batch bytes: `.cache/arxiv-digest-20261210/arxiv/batch-00.xml` (SHA-256 `cdb3b2375767d5db45c446c960ef37339ef192ae01e3c86f2c4941b959c31f7d`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.23386 (captured bytes SHA-256 `128e73e643fb8fddd93162b51b59fce0198b2b096d2da93ceaf2318ae359c4e2`)
- Live abstract page capture: `.cache/arxiv-digest-20261210/abs/2611.23386.html` (SHA-256 `9d7587ac8e9be8edb70f3d82c788cd2a4baf9d4dfbfee064cf36178797599ec2`)
- Frozen digest artifact: `attachments/arxiv-digest-20261210/digest.md` SHA-256 `c1b7f64dc7cdcec1ded9a97b8a6a5ca2f7fa8fd6fc2dc5d024ddb8d4d899241f`
- Digest ledger line: 117

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
