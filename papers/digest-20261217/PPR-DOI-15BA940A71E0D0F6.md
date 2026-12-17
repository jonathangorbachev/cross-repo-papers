---
type: paper
provenance: external-literature
paper_id: PPR-DOI-15BA940A71E0D0F6
title: "EnchTable: Unified Safety Alignment Transfer in Fine-tuned Large Language Models"
authors: ["Jialin Wu", "Kecen Li", "Zhicong Huang", "Xinfeng Li", "Xiaofeng Wang", "Cheng Hong"]
year: 2025
doi: "10.48550/arxiv.2511.09880"
doi_type: arxiv-repository-doi
arxiv: "2511.09880v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2511.09880"
latest_url: "https://arxiv.org/abs/2511.09880"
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
categories: ["cs.CL", "cs.CR"]
primary_category: "cs.CL"
digest_date: 2026-12-17
digest_section: "AI safety and alignment"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P3
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "5a51b1e1f3aedb70abf5a46d61faca63ee51d57f65ce19abde667888ead1ba10"
arxiv_api_bytes_sha256: "cf6222c2c5f0fbc7c0942535987fafa01824b49015d6fbabcf8caafa241f40ea"
datacite_json_sha256: "8b3a80f03de5f62a2332d5e3eb0853cc6a999447a845c3b74b9f74f7c7e79a37"
arxiv_abs_html_sha256: "d63e45409b12bf24b3150a2005382b145fd68f4a2d9430e6afcd1a16a53e8d15"
metadata_verified_on: 2026-12-17
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261217
digest_source: "[[syntheses/digest-20261217/SYN-ALL-TOPICS-ARXIV-DIGEST-20261217|December 17 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261217, metadata-only]
---

# EnchTable: Unified Safety Alignment Transfer in Fine-tuned Large Language Models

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

- `Digest: December 17`; ledger line 180; section: AI safety and alignment; priority: P3; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 17` paper/priority cell (verbatim): **EnchTable: Unified Safety Alignment Transfer in Fine-tuned Large Language Models** · P3
- `Digest: December 17` status/evidence cell (verbatim): Revision; v2; abstract; Thu listing
- `Digest: December 17` finding cell (verbatim): EnchTable combines Neural Tangent Kernel (NTK)-based safety vector distillation with interference-aware merging to transfer safety alignment into fine-tuned LLMs across three task domains and three LLM architectures without extensive retraining. Across eleven datasets against six parameter-modification and two inference-time alignment baselines, the authors report lower unsafe rates, higher utility, and stronger resistance to static and dynamic jailbreaking than vendor-released safety models. ([abstract](https://arxiv.org/abs/2511.09880))
- `Digest: December 17` relevance and boundary cell (verbatim): Post-training safety-retention approach aiming to decouple safety vectors from downstream domain reasoning via NTK distillation and merging. Abstract-only: reports no quantitative unsafe rates, utility deltas, architecture or dataset identities, compute budgets, or seed counts. ([abstract](https://arxiv.org/abs/2511.09880))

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

- Current record page: https://arxiv.org/abs/2511.09880
- Versioned PDF: https://arxiv.org/pdf/2511.09880v2
- Official export API batch bytes: `.cache/arxiv-digest-20261217/arxiv/batch-00.xml` (SHA-256 `cf6222c2c5f0fbc7c0942535987fafa01824b49015d6fbabcf8caafa241f40ea`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2511.09880 (captured bytes SHA-256 `8b3a80f03de5f62a2332d5e3eb0853cc6a999447a845c3b74b9f74f7c7e79a37`)
- Live abstract page capture: `.cache/arxiv-digest-20261217/abs/2511.09880.html` (SHA-256 `d63e45409b12bf24b3150a2005382b145fd68f4a2d9430e6afcd1a16a53e8d15`)
- Frozen digest artifact: `attachments/arxiv-digest-20261217/digest.md` SHA-256 `5a51b1e1f3aedb70abf5a46d61faca63ee51d57f65ce19abde667888ead1ba10`
- Digest ledger line: 180

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
