---
type: paper
provenance: external-literature
paper_id: PPR-DOI-A81CA395EF4D4842
title: "TransMem: Transition-Aware Retrieval for Evolving Personal Memory"
authors: ["Shigeng Chen", "Linhao Luo", "Changlong Shi", "Zhangchi Qiu", "Shirui Pan"]
year: 2026
doi: "10.48550/arxiv.2611.10683"
doi_type: arxiv-repository-doi
arxiv: "2611.10683v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.10683"
latest_url: "https://arxiv.org/abs/2611.10683"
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
digest_date: 2026-11-10
digest_section: "CELL and 9D memory architecture"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "c3e8bcd4430039cdd36f2f35267f2bb4f776163b0004d53f8b03d94297d3f41a"
datacite_json_sha256: "45e042bcfde5e63d621d9437c3114de397c9731815e533edc1e099500f32931d"
arxiv_abs_html_sha256: "4d2ca2ba5487b42fc7d02c43849bc54ca32a4f0e48414251760d775441dcbb08"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# TransMem: Transition-Aware Retrieval for Evolving Personal Memory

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

- `Digest: November 10`; ledger line 175; section: CELL and 9D memory architecture; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **TransMem: Transition-Aware Retrieval for Evolving Personal Memory** · P2
- `Digest: November 10` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: November 10` finding cell (verbatim): TransMem stores preference updates as explicit transition records beside ordinary factual memories, routing interaction history into topic-structured memory graphs, detecting shift events, and retrieving factual anchors before adaptively expanding over the transition records at inference time. On PersonaMem and PersonaBench across two Qwen backbones the authors report that it outperforms representative retrieval-based and structured-memory baselines, and that controlled analyses separate the contribution of transition records and adaptive expansion from factual anchoring, chronological expansion, flat transition retrieval and fixed-hop traversal. ([abstract](https://arxiv.org/abs/2611.10683))
- `Digest: November 10` relevance and boundary cell (verbatim): This is prior art for memory that must represent change rather than only facts: the transition record is a candidate value type for a store whose reads must distinguish a superseded association from a current one. Abstract-only: no gains, history lengths or retrieval budgets are given, and beating retrieval baselines on two personalization benchmarks does not show that the stored transition is causally responsible for a downstream decision. ([abstract](https://arxiv.org/abs/2611.10683))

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

- Current record page: https://arxiv.org/abs/2611.10683
- Versioned PDF: https://arxiv.org/pdf/2611.10683v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-20.xml` (SHA-256 `c3e8bcd4430039cdd36f2f35267f2bb4f776163b0004d53f8b03d94297d3f41a`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.10683 (captured bytes SHA-256 `45e042bcfde5e63d621d9437c3114de397c9731815e533edc1e099500f32931d`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 175

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

