---
type: paper
provenance: external-literature
paper_id: PPR-DOI-1FDF7F305870BB4B
title: "Latent Depth Recursion Reveals Post-Training Dynamics in Multimodal LLMs"
authors: ["Sanghwan Kim", "Kristiyan Sakalyan", "Leo Schwinn", "Quentin Bouniot", "Zeynep Akata"]
year: 2026
doi: "10.48550/arxiv.2612.11435"
doi_type: arxiv-repository-doi
arxiv: "2612.11435v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.11435"
latest_url: "https://arxiv.org/abs/2612.11435"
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
digest_date: 2026-12-08
digest_section: "Post-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4"
arxiv_api_bytes_sha256: "d27e7047b2bbaa45c9e5103f242f36e96b580d7703cdaa5538e4a319edbcd446"
datacite_json_sha256: "3ac918ec9276783c25c91c82eb6845a7ab29a0d290e092979625c16c08b2699e"
arxiv_abs_html_sha256: "eff5bbd1d3972c1aea9062ed7e38c3a139547490e499ff4486d89309514e9581"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261208
digest_source: "[[syntheses/digest-20261208/SYN-ALL-TOPICS-ARXIV-DIGEST-20261208|December 8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261208, metadata-only]
---

# Latent Depth Recursion Reveals Post-Training Dynamics in Multimodal LLMs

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

- `Digest: December 8`; ledger line 226; section: Post-training; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 8` paper/priority cell (verbatim): **Latent Depth Recursion Reveals Post-Training Dynamics in Multimodal LLMs** · P2
- `Digest: December 8` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: December 8` finding cell (verbatim): Measuring the 'recursion budget'—errors corrected by re-executing a contiguous block of layers—across pretraining, multimodal continual pretraining, SFT, and RL reveals that latent depth recursion shrinks and becomes harder to route as post-training internalizes part of this computation into the default forward pass. Rather than relying on ineffective post-training test-time routing, recursion-aware post-training injects a fixed per-category recursion route during training as an inductive bias and outperforms parameter-matched GSPO in reasoning and perception. ([abstract](https://arxiv.org/abs/2612.11435))
- `Digest: December 8` relevance and boundary cell (verbatim): Links mechanistic interpretability of latent depth recursion to multimodal post-training dynamics, explaining why test-time layer routing saturates after SFT and RL. Abstract-only: omits model families, parameter counts, recursion-budget percentages, GSPO accuracy margins, and multi-category deployment costs given the per-category model requirement. ([abstract](https://arxiv.org/abs/2612.11435))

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

- Current record page: https://arxiv.org/abs/2612.11435
- Versioned PDF: https://arxiv.org/pdf/2612.11435v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261208/arxiv/batch-09.xml` (SHA-256 `d27e7047b2bbaa45c9e5103f242f36e96b580d7703cdaa5538e4a319edbcd446`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.11435 (captured bytes SHA-256 `3ac918ec9276783c25c91c82eb6845a7ab29a0d290e092979625c16c08b2699e`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261208/abs/2612.11435.html` (SHA-256 `eff5bbd1d3972c1aea9062ed7e38c3a139547490e499ff4486d89309514e9581`)
- Frozen digest artifact: `attachments/arxiv-digest-20261208/digest.md` SHA-256 `e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4`
- Digest ledger line: 226

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
