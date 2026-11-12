---
type: paper
provenance: external-literature
paper_id: PPR-DOI-7D75C0FDBCF8C04C
title: "Circe: Training-Free LLM Self-Evaluation via Component Interaction Consistency"
authors: ["Shuyi Miao", "Zheng Li", "Xu Xie", "Linrui Xu", "Fei Shen", "Xiaoyu Du", "Tat-Seng Chua"]
year: 2026
doi: "10.48550/arxiv.2611.07948"
doi_type: arxiv-repository-doi
arxiv: "2611.07948v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2611.07948"
latest_url: "https://arxiv.org/abs/2611.07948"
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
digest_date: 2026-11-11
digest_section: "Representation-space visualization and mechanistic interpretation"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d"
arxiv_api_bytes_sha256: "d541cf176e9f4e7c642b8c476b9a2a007b0bac21d2a8769bf2d17a5bc459ac8a"
datacite_json_sha256: "8ee78c310e9e0885539d69d87c5b527e37e419f6d8afc8f2f4da3565a78c2d6a"
arxiv_abs_html_sha256: "f4f8eacaa8ac3acaccd93a7831204847d07d42a52e8ebba63f35d5d510ad9a0f"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# Circe: Training-Free LLM Self-Evaluation via Component Interaction Consistency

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

- `Digest: November 11`; ledger line 308; section: Representation-space visualization and mechanistic interpretation; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **Circe: Training-Free LLM Self-Evaluation via Component Interaction Consistency** · P2
- `Digest: November 11` status/evidence cell (verbatim): Revision; v2; abstract; Wed listing; prior search
- `Digest: November 11` finding cell (verbatim): Circe is a training-free self-evaluation method that fuses a component-interaction consistency signal, measuring directional alignment between earlier-layer attention updates and later attention-induced feed-forward changes, with representation-geometry and likelihood-confidence signals. Experiments on five LLMs and six benchmarks across four domains report that it distinguishes correct from incorrect responses more effectively than existing baselines and generalizes to multilingual, multimodal and open-world settings. ([abstract](https://arxiv.org/abs/2611.07948))
- `Digest: November 11` relevance and boundary cell (verbatim): It is adjacent for 9D's interpretability emphasis as a case where layerwise internal measurements are turned into a decision about a response rather than a description of a representation. Abstract-only: the abstract reports no accuracy or AUROC values and no list of baselines, and it does not test whether the same signal would rank training datapoints or guide a training decision. ([abstract](https://arxiv.org/abs/2611.07948))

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

- Current record page: https://arxiv.org/abs/2611.07948
- Versioned PDF: https://arxiv.org/pdf/2611.07948v2
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-12.xml` (SHA-256 `d541cf176e9f4e7c642b8c476b9a2a007b0bac21d2a8769bf2d17a5bc459ac8a`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.07948 (captured bytes SHA-256 `8ee78c310e9e0885539d69d87c5b527e37e419f6d8afc8f2f4da3565a78c2d6a`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 308

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

