---
type: paper
provenance: external-literature
paper_id: PPR-DOI-A90F6A096C6C8F1A
title: "DeltaTTT: Layerwise Optimization for Nonlinear Recurrent Memory"
authors: ["Yining Li", "Dongchen Han", "Jie Fu", "Gao Huang"]
year: 2026
doi: "10.48550/arxiv.2610.08553"
doi_type: arxiv-repository-doi
arxiv: "2610.08553v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.08553"
latest_url: "https://arxiv.org/abs/2610.08553"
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
digest_date: October 7
digest_section: "CELL and 9D memory architecture"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3"
arxiv_api_bytes_sha256: "eabed87f673deb654fcd50dc75759cbcddef1a448587d8e70a6d424f820120f8"
datacite_json_sha256: "9d0ed45ae339ca8e6aca507842826218ea0431f9a514622a7eed4bad20863471"
arxiv_abs_html_sha256: "90949928db8b7535da886ed7a597c703cc3b2273426b677ead8731abdba5cf15"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261007
digest_source: "[[syntheses/digest-20261007/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007|October 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261007, metadata-only]
---

# DeltaTTT: Layerwise Optimization for Nonlinear Recurrent Memory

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

- `Digest: October 7`; ledger line 315; section: CELL and 9D memory architecture; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: October 7` paper/priority cell (verbatim): **DeltaTTT: Layerwise Optimization for Nonlinear Recurrent Memory** · P2
- `Digest: October 7` status/evidence cell (verbatim): New; v1; abstract
- `Digest: October 7` finding cell (verbatim): Finds that the expected advantage of state-dependent sequential test-time training does not consistently materialize in nonlinear memories - a fixed-base parallel TTT baseline outperforms its serial counterpart - with exploratory experiments pointing to single-pass optimization difficulty of nonlinear memories. DeltaTTT replaces joint inner-loop optimization of a two-layer memory network with layerwise learning (a local prediction target per layer, state-dependent delta rule) enabling chunkwise parallel computation, and reports improvements in language modeling and retrieval over recurrent baselines on DeltaNet and LaCT backbones. ([abstract](https://arxiv.org/abs/2610.08553))
- `Digest: October 7` relevance and boundary cell (verbatim): Prior art for the 9D memory program's write and optimization questions: whether sequential state-dependent memory updates pay off, and how to structure nonlinear memory updates. Abstract-only: no benchmarks, scales, or per-backbone numbers are reported, so the size of the reported improvements is unknown. ([abstract](https://arxiv.org/abs/2610.08553))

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

- Current record page: https://arxiv.org/abs/2610.08553
- Versioned PDF: https://arxiv.org/pdf/2610.08553v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-08.xml` (SHA-256 `eabed87f673deb654fcd50dc75759cbcddef1a448587d8e70a6d424f820120f8`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.08553 (captured bytes SHA-256 `9d0ed45ae339ca8e6aca507842826218ea0431f9a514622a7eed4bad20863471`)
- Frozen digest artifact: `attachments/arxiv-digest-20261007/digest.md` SHA-256 `bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3`
- Digest ledger line: 315

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

