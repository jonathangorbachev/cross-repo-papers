---
type: paper
provenance: external-literature
paper_id: PPR-DOI-B1ABD96D334E1BCB
title: "Dual-Tuned Experts: Classifier-First Training for Model Merging"
authors: ["Christos Georgakilas", "Aniello Panariello", "Samir El Karrat Moreno", "Simone Calderara", "Dimosthenis Karatzas", "Joost van de Weijer"]
year: 2026
doi: "10.48550/arxiv.2607.24465"
doi_type: arxiv-repository-doi
arxiv: "2607.24465v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2607.24465"
latest_url: "https://arxiv.org/abs/2607.24465"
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
categories: ["cs.CV"]
primary_category: "cs.CV"
digest_date: 2026-12-04
digest_section: "Mid-training"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P3
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "7eabfb69b61d8bc4c7a2817361a9d197f0fc53ccabcb6f8b134121540bdbb784"
arxiv_api_bytes_sha256: "505c54c8d4f1f9f761ff61bac28b48b7e3270d2f972b75203b881612ab82f98d"
datacite_json_sha256: "2dd6f223e44bf1b0150b244a1fedf053dfb5338762737da4809c884e51845dff"
arxiv_abs_html_sha256: "aa4fa1a5426e36b4401d61406cd1dc244a6f1498b61096d1ab1c6dd28727a97f"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261204
digest_source: "[[syntheses/digest-20261204/SYN-ALL-TOPICS-ARXIV-DIGEST-20261204|December 4 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261204, metadata-only]
---

# Dual-Tuned Experts: Classifier-First Training for Model Merging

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

- `Digest: December 4`; ledger line 185; section: Mid-training; priority: P3; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 4` paper/priority cell (verbatim): **Dual-Tuned Experts: Classifier-First Training for Model Merging** · P3
- `Digest: December 4` status/evidence cell (verbatim): Revision; v2; abstract; Fri listing
- `Digest: December 4` finding cell (verbatim): Introduces Dual-Tuned Experts (DTEs) for task-aware model merging, first learning a classifier on the frozen pre-trained backbone and then adapting the backbone with that classifier fixed. Reports consistent merged-system accuracy gains with existing merging operators, supported by mode-connectivity and representation-preservation analyses, across CLIP, DINOv2, and Llama 3 8B under both full-parameter vision fine-tuning and LoRA vision and language adaptation. ([abstract](https://arxiv.org/abs/2607.24465))
- `Digest: December 4` relevance and boundary cell (verbatim): Adjacent to post-training model merging and representation dynamics, demonstrating that decoupling classifier and backbone tuning improves multi-task mergeability. Abstract-only: lacks task counts, dataset names, merging operator names, accuracy numbers, and generative evaluations beyond classification. ([abstract](https://arxiv.org/abs/2607.24465))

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

- Current record page: https://arxiv.org/abs/2607.24465
- Versioned PDF: https://arxiv.org/pdf/2607.24465v2
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261204/arxiv/batch-00.xml` (SHA-256 `505c54c8d4f1f9f761ff61bac28b48b7e3270d2f972b75203b881612ab82f98d`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2607.24465 (captured bytes SHA-256 `2dd6f223e44bf1b0150b244a1fedf053dfb5338762737da4809c884e51845dff`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261204/abs/2607.24465.html` (SHA-256 `aa4fa1a5426e36b4401d61406cd1dc244a6f1498b61096d1ab1c6dd28727a97f`)
- Frozen digest artifact: `attachments/arxiv-digest-20261204/digest.md` SHA-256 `7eabfb69b61d8bc4c7a2817361a9d197f0fc53ccabcb6f8b134121540bdbb784`
- Digest ledger line: 185

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
