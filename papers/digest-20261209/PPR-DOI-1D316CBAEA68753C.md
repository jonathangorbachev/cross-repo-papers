---
type: paper
provenance: external-literature
paper_id: PPR-DOI-1D316CBAEA68753C
title: "Are We Really Measuring Forgetting? Pitfalls in Evaluating Machine Unlearning for Multimodal LLMs"
authors: ["Oscar Chew", "Po-Yi Lu", "Yi-Jie Cheng", "Kunal Jain", "Hsuan-Tien Lin", "Zhengzhong Tu", "Kuan-Hao Huang"]
year: 2026
doi: "10.48550/arxiv.2610.19613"
doi_type: arxiv-repository-doi
arxiv: "2610.19613v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2610.19613"
latest_url: "https://arxiv.org/abs/2610.19613"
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
digest_date: 2026-12-09
digest_section: "AI safety and alignment"
digest_listing_type: Revision
digest_version_cell: v3
digest_priority: P3
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: true
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e"
arxiv_api_bytes_sha256: "2f56099e173e0b33c382e5e56c15dd4029f65cce57984d47bed83e2f477c0f45"
datacite_json_sha256: "8ce70ebad3ab2fd4caafd80bf7f4d0d76d15e34db5305fbe31c2bd820f74a321"
arxiv_abs_html_sha256: "a9eda7cbc322a7011d2a00bd474fa6d4d4501ebe2f9c5c4593996d90024663b2"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261209
digest_source: "[[syntheses/digest-20261209/SYN-ALL-TOPICS-ARXIV-DIGEST-20261209|December 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261209, metadata-only]
---

# Are We Really Measuring Forgetting? Pitfalls in Evaluating Machine Unlearning for Multimodal LLMs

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

- `Digest: December 9`; ledger line 224; section: AI safety and alignment; priority: P3; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 9` paper/priority cell (verbatim): **Are We Really Measuring Forgetting? Pitfalls in Evaluating Machine Unlearning for Multimodal LLMs** · P3
- `Digest: December 9` status/evidence cell (verbatim): Revision; v3; abstract; Wed listing; prior digest
- `Digest: December 9` finding cell (verbatim): Identifies three evaluation pitfalls in multimodal LLM unlearning—missing heldout concept-wise splits, reliance on synthetic fine-tuned rather than real-world pre-trained knowledge, and uniform training settings across disparate methods—and introduces the GEMMU benchmark built on real-world knowledge. Re-evaluating representative unlearning methods under GEMMU reveals substantial generalization gaps that challenge prior benchmark conclusions. ([abstract](https://arxiv.org/abs/2610.19613))
- `Digest: December 9` relevance and boundary cell (verbatim): Directly relevant to safety and post-training unlearning evaluation, warning that flawed multimodal protocols can mistake instance-wise overfitting for genuine concept forgetting. Abstract-only: reports no dataset size, evaluated MLLM names, baseline unlearning methods, or quantitative generalization-gap magnitudes. ([abstract](https://arxiv.org/abs/2610.19613))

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

- Current record page: https://arxiv.org/abs/2610.19613
- Versioned PDF: https://arxiv.org/pdf/2610.19613v3
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261209/arxiv/batch-00.xml` (SHA-256 `2f56099e173e0b33c382e5e56c15dd4029f65cce57984d47bed83e2f477c0f45`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.19613 (captured bytes SHA-256 `8ce70ebad3ab2fd4caafd80bf7f4d0d76d15e34db5305fbe31c2bd820f74a321`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261209/abs/2610.19613.html` (SHA-256 `a9eda7cbc322a7011d2a00bd474fa6d4d4501ebe2f9c5c4593996d90024663b2`)
- Frozen digest artifact: `attachments/arxiv-digest-20261209/digest.md` SHA-256 `d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e`
- Digest ledger line: 224

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
