---
type: paper
provenance: external-literature
paper_id: PPR-DOI-0F357682AF9A0AAC
title: "Cartridges at Scale: Training Modular KV Caches over Large Document Collections"
authors: ["Momchil Hardalov", "Gonzalo Iglesias", "Adrià de Gispert"]
year: 2026
doi: "10.48550/arxiv.2606.04557"
doi_type: arxiv-repository-doi
arxiv: "2606.04557v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2606.04557"
latest_url: "https://arxiv.org/abs/2606.04557"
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
categories: ["cs.CL", "cs.IR", "cs.LG"]
primary_category: "cs.CL"
digest_date: 2026-12-10
digest_section: "Post-training"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P2
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "c1b7f64dc7cdcec1ded9a97b8a6a5ca2f7fa8fd6fc2dc5d024ddb8d4d899241f"
arxiv_api_bytes_sha256: "cdb3b2375767d5db45c446c960ef37339ef192ae01e3c86f2c4941b959c31f7d"
datacite_json_sha256: "95af77f9846221d616b3950407016b4305fd3075ee0bb8791bf9226be1c047bf"
arxiv_abs_html_sha256: "833c4377cdfefc3fa92dfdc095e2ad8657a2c9bad9bd8c2d5f5390672baf14d1"
metadata_verified_on: 2026-12-10
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261210
digest_source: "[[syntheses/digest-20261210/SYN-ALL-TOPICS-ARXIV-DIGEST-20261210|December 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261210, metadata-only]
---

# Cartridges at Scale: Training Modular KV Caches over Large Document Collections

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

- `Digest: December 10`; ledger line 147; section: Post-training; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 10` paper/priority cell (verbatim): **Cartridges at Scale: Training Modular KV Caches over Large Document Collections** · P2
- `Digest: December 10` status/evidence cell (verbatim): Revision; v2; abstract; Thu listing
- `Digest: December 10` finding cell (verbatim): Cartridges at Scale (CAS) trains modular per-document KV caches with dynamic distractor mixing and a GPU/storage budget manager rotating hundreds of cartridges, scaling past a million tokens where monolithic encoding does not scale and naive mixing collapses near chance. CAS improves over a monolithic cartridge by 10-31 points at comparable token budgets, keeps oracle accuracy within 2-6 points of full in-context learning, transfers its recipe and self-study data across model sizes, and—when paired with retrieval for cartridge selection—matches or exceeds conventional RAG accuracy with 3-4x fewer prompt tokens. ([abstract](https://arxiv.org/abs/2606.04557))
- `Digest: December 10` relevance and boundary cell (verbatim): Matters for long-context inference efficiency and reusable KV-cache memory by making modular KV-cache distillation compositional and competitive with RAG at lower prompt token cost. Abstract-only: omits base model identities, evaluation benchmarks, training and self-study compute budgets, and retrieval or storage-rotation latency. ([abstract](https://arxiv.org/abs/2606.04557))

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

- Current record page: https://arxiv.org/abs/2606.04557
- Versioned PDF: https://arxiv.org/pdf/2606.04557v2
- Official export API batch bytes: `.cache/arxiv-digest-20261210/arxiv/batch-00.xml` (SHA-256 `cdb3b2375767d5db45c446c960ef37339ef192ae01e3c86f2c4941b959c31f7d`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2606.04557 (captured bytes SHA-256 `95af77f9846221d616b3950407016b4305fd3075ee0bb8791bf9226be1c047bf`)
- Live abstract page capture: `.cache/arxiv-digest-20261210/abs/2606.04557.html` (SHA-256 `833c4377cdfefc3fa92dfdc095e2ad8657a2c9bad9bd8c2d5f5390672baf14d1`)
- Frozen digest artifact: `attachments/arxiv-digest-20261210/digest.md` SHA-256 `c1b7f64dc7cdcec1ded9a97b8a6a5ca2f7fa8fd6fc2dc5d024ddb8d4d899241f`
- Digest ledger line: 147

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
