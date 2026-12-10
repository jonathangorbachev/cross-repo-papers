---
type: paper
provenance: external-literature
paper_id: PPR-DOI-6CEAA4D6CF482A7D
title: "Lock the Start, Soften the Rest: Split-Position Knowledge Distillation for Input-Free Continual Learning"
authors: ["Zhiyuan Gu", "Qinglin Ye", "Yu Fu", "Shilong Xu", "Xingyu Guo", "Wenchao Du", "Mingxue Liao"]
year: 2026
doi: "10.48550/arxiv.2612.14931"
doi_type: arxiv-repository-doi
arxiv: "2612.14931v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.14931"
latest_url: "https://arxiv.org/abs/2612.14931"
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
categories: ["cs.LG", "cs.AI"]
primary_category: "cs.LG"
digest_date: 2026-12-10
digest_section: "Post-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "c1b7f64dc7cdcec1ded9a97b8a6a5ca2f7fa8fd6fc2dc5d024ddb8d4d899241f"
arxiv_api_bytes_sha256: "73b5cd0290e95381c2467b03c20fb0d6ede3e48d3b4ab41d28234ea8aafe0e7e"
datacite_json_sha256: "0dcaf75e0e8e1641d8c3fe0e5af54c7a350c6bc9e66829dfccf6f3a05608c6f5"
arxiv_abs_html_sha256: "0f0070d537c24027c299542f922a1a24bc14449969ba99d12de9531cd00659a5"
metadata_verified_on: 2026-12-10
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261210
digest_source: "[[syntheses/digest-20261210/SYN-ALL-TOPICS-ARXIV-DIGEST-20261210|December 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261210, metadata-only]
---

# Lock the Start, Soften the Rest: Split-Position Knowledge Distillation for Input-Free Continual Learning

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

- `Digest: December 10`; ledger line 150; section: Post-training; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 10` paper/priority cell (verbatim): **Lock the Start, Soften the Rest: Split-Position Knowledge Distillation for Input-Free Continual Learning** · P2
- `Digest: December 10` status/evidence cell (verbatim): New; v1; abstract; Thu listing
- `Digest: December 10` finding cell (verbatim): Split-Position Knowledge Distillation (SPKD) enables input-free continual learning from only task prompts and compact output prototypes (1.73 KiB for all stored intent labels) by protecting valid first-token probability mass with a one-sided lock and distilling softened continuation distributions. Under a shared prompt at the 8B scale, SPKD outperforms sequential fine-tuning and uniform distillation, reaching 73.22% exact match with orthogonal updates, delivering its largest gain of 12.42 points when updating only the low-rank adapter's output factor, and leading the fifteen-task classification stream. ([abstract](https://arxiv.org/abs/2612.14931))
- `Digest: December 10` relevance and boundary cell (verbatim): Relevant to post-training continual learning and model optimization dynamics, diagnosing how answer prefixes shift deep-layer attention away from inputs while disproportionate gradient norms grow in low-rank output factors. Abstract-only: omits the specific model family, named benchmarks, baseline exact-match and invalid-output scores, absolute metrics on the fifteen-task and mixed-generation runs, hyperparameters such as temperature or rank, and seed counts. ([abstract](https://arxiv.org/abs/2612.14931))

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

- Current record page: https://arxiv.org/abs/2612.14931
- Versioned PDF: https://arxiv.org/pdf/2612.14931v1
- Official export API batch bytes: `.cache/arxiv-digest-20261210/arxiv/batch-03.xml` (SHA-256 `73b5cd0290e95381c2467b03c20fb0d6ede3e48d3b4ab41d28234ea8aafe0e7e`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.14931 (captured bytes SHA-256 `0dcaf75e0e8e1641d8c3fe0e5af54c7a350c6bc9e66829dfccf6f3a05608c6f5`)
- Live abstract page capture: `.cache/arxiv-digest-20261210/abs/2612.14931.html` (SHA-256 `0f0070d537c24027c299542f922a1a24bc14449969ba99d12de9531cd00659a5`)
- Frozen digest artifact: `attachments/arxiv-digest-20261210/digest.md` SHA-256 `c1b7f64dc7cdcec1ded9a97b8a6a5ca2f7fa8fd6fc2dc5d024ddb8d4d899241f`
- Digest ledger line: 150

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
