---
type: paper
provenance: external-literature
paper_id: PPR-DOI-E9C3A7A390D15B99
title: "Seeing Is Not Using: Revisiting Visually Grounded Reasoning in Multimodal Reasoning Models"
authors: ["Song Jin", "Jinmin Li", "Chenglei Shen", "Sai Wang", "Haozhe Chi", "Guangting Wang", "Fengyun Rao", "Yong Liu", "Rui Yan"]
year: 2026
doi: "10.48550/arxiv.2612.11792"
doi_type: arxiv-repository-doi
arxiv: "2612.11792v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.11792"
latest_url: "https://arxiv.org/abs/2612.11792"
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
categories: ["cs.CL", "cs.AI", "cs.CV"]
primary_category: "cs.CL"
digest_date: 2026-12-09
digest_section: "Broader very interesting machine learning"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: true
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e"
arxiv_api_bytes_sha256: "58abd8041fd375941b9030999fa87603a8fc4dfd94ee764bd46f294d42b3ed1a"
datacite_json_sha256: "d5cad3c0be7b95fc4e89566a0455d654878c288076f294194f90d9fdeeccdd9b"
arxiv_abs_html_sha256: "d85f0318146fcdcee690b222ca8c9d93d8ac4508d1670d2781d775209b6a9cbc"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261209
digest_source: "[[syntheses/digest-20261209/SYN-ALL-TOPICS-ARXIV-DIGEST-20261209|December 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261209, metadata-only]
---

# Seeing Is Not Using: Revisiting Visually Grounded Reasoning in Multimodal Reasoning Models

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

- `Digest: December 9`; ledger line 257; section: Broader very interesting machine learning; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: true
- `Digest: December 9` paper/priority cell (verbatim): **Seeing Is Not Using: Revisiting Visually Grounded Reasoning in Multimodal Reasoning Models** · P2 †
- `Digest: December 9` status/evidence cell (verbatim): New; v1; abstract; Wed listing
- `Digest: December 9` finding cell (verbatim): Revisits visually grounded reasoning in a multimodal reasoning model across 17 benchmarks and eight capability groups using matched boxed vs. box-removed traces from self-generation, a stronger teacher, and scene graphs under an identical training recipe. Across all three trace sources, including bounding boxes changes average scores by at most 0.2 points (with a clear gain only on synthesized-trace counting), whereas changing the trace source moves scores by up to 2.5 points, indicating models learn grounding format without conditioning subsequent reasoning on coordinates. ([abstract](https://arxiv.org/abs/2612.11792))
- `Digest: December 9` relevance and boundary cell (verbatim): Clean post-training ablation for multimodal reasoning, showing that coordinate annotations in CoT traces can be largely decorative unless subsequent reasoning is forced to depend on them. Abstract-only: does not name the base or teacher models, training sample sizes, or exact per-benchmark and counting-subset effect sizes. ([abstract](https://arxiv.org/abs/2612.11792))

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

- Current record page: https://arxiv.org/abs/2612.11792
- Versioned PDF: https://arxiv.org/pdf/2612.11792v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261209/arxiv/batch-01.xml` (SHA-256 `58abd8041fd375941b9030999fa87603a8fc4dfd94ee764bd46f294d42b3ed1a`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.11792 (captured bytes SHA-256 `d5cad3c0be7b95fc4e89566a0455d654878c288076f294194f90d9fdeeccdd9b`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261209/abs/2612.11792.html` (SHA-256 `d85f0318146fcdcee690b222ca8c9d93d8ac4508d1670d2781d775209b6a9cbc`)
- Frozen digest artifact: `attachments/arxiv-digest-20261209/digest.md` SHA-256 `d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e`
- Digest ledger line: 257

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
