---
type: paper
provenance: external-literature
paper_id: PPR-DOI-E31A4A70CA99A3D0
title: "Sparse Evidence, Decoupled Decisions: Task-Completion Attacks and Decision-Aligned Defenses for Video LLMs"
authors: ["Chao Pan", "Hongrui Wang", "Jiaqi Zhu", "Yu Wu", "Xin Yao"]
year: 2026
doi: "10.48550/arxiv.2611.39624"
doi_type: arxiv-repository-doi
arxiv: "2611.39624v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.39624"
latest_url: "https://arxiv.org/abs/2611.39624"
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
categories: ["cs.CR", "cs.CV"]
primary_category: "cs.CR"
digest_date: 2026-12-03
digest_section: "AI safety and alignment"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "bfb456cf8602a8504ee1a5d6a6faaeff6c90694cbaf96c9af86dadb0690481c5"
datacite_json_sha256: "583db27c34a0dd153004ed2bdc90d73219e6e2b949ca8ba70a5b9b95dba0b9c5"
arxiv_abs_html_sha256: "72debaf73fa89dda93158d0d043a5039d3cd09b4fa122b98e7cb3dc3d420d302"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Sparse Evidence, Decoupled Decisions: Task-Completion Attacks and Decision-Aligned Defenses for Video LLMs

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

- `Digest: November 30–December 3`; ledger line 427; section: AI safety and alignment; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Sparse Evidence, Decoupled Decisions: Task-Completion Attacks and Decision-Aligned Defenses for Video LLMs** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: November 30–December 3` finding cell (verbatim): Across five open video LLMs under the ISC-G record-completion attack, models retain strong harm representations (neutral yes/no probes rank harmful inputs above benign twins almost perfectly) but fail at the request-calibrated first-token decision; Decision-Token Tuning (DTT), a small LoRA adapter trained on a few dozen labeled examples, eliminates harmful greedy-decoding responses on three of the five query distributions while leaving 2 of 200 on one model for JailbreakV-28K and 8 of 200 with none on the other models for StrongREJECT. Matched refusal fine-tuning and training-free logit-bias controls leave harmful or off-task/packaged content, indicating the decision mapping rather than the representation must be tuned. ([abstract](https://arxiv.org/abs/2611.39624))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Connects mechanistic representation-vs-decision dissociation directly to multimodal safety and post-training defenses, demonstrating that intact harm probes do not prevent harmful execution when data framing bypasses the first-token refusal gate. Abstract-only: omits model identities, LoRA ranks and training budgets, exact probe AUROCs, quantitative benign utility metrics, and non-greedy sampling evaluations. ([abstract](https://arxiv.org/abs/2611.39624))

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

- Current record page: https://arxiv.org/abs/2611.39624
- Versioned PDF: https://arxiv.org/pdf/2611.39624v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-13.xml` (SHA-256 `bfb456cf8602a8504ee1a5d6a6faaeff6c90694cbaf96c9af86dadb0690481c5`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.39624 (captured bytes SHA-256 `583db27c34a0dd153004ed2bdc90d73219e6e2b949ca8ba70a5b9b95dba0b9c5`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.39624.html` (SHA-256 `72debaf73fa89dda93158d0d043a5039d3cd09b4fa122b98e7cb3dc3d420d302`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 427

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
