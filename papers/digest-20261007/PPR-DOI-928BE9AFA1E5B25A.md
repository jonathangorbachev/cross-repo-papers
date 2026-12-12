---
type: paper
provenance: external-literature
paper_id: PPR-DOI-928BE9AFA1E5B25A
title: "Privileged Context as Drift in On-Policy Self-Distillation"
authors: ["Ravenor Davion", "Nick Rui"]
year: 2026
doi: "10.48550/arxiv.2610.07842"
doi_type: arxiv-repository-doi
arxiv: "2610.07842v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.07842"
latest_url: "https://arxiv.org/abs/2610.07842"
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
categories: ["cs.LG"]
primary_category: "cs.LG"
digest_date: October 7
digest_section: "Memory writing, consolidation, and support validity"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: true
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3"
arxiv_api_bytes_sha256: "90653c813ebd67e39bfbdcfa0d94a02ba6007371faf7067007e9981a852ab42b"
datacite_json_sha256: "e76eee6a46c2aead255a7de6688f031414d1067482e89d9c9cd17cbf08a927fc"
arxiv_abs_html_sha256: "a939515d2e66e9d6d6437062c910414a46c25d39fd41d2f093c261ebf6c357c5"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261007
digest_source: "[[syntheses/digest-20261007/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007|October 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261007, metadata-only]
---

# Privileged Context as Drift in On-Policy Self-Distillation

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

- `Digest: October 7`; ledger line 328; section: Memory writing, consolidation, and support validity; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: true
- `Digest: October 7` paper/priority cell (verbatim): **Privileged Context as Drift in On-Policy Self-Distillation** · P2 †
- `Digest: October 7` status/evidence cell (verbatim): New; v1; abstract
- `Digest: October 7` finding cell (verbatim): Varies privileged-context content (a demonstration, feedback, or a rephrase) and source (external, self-generated with a verifier, or self-generated without a verifier) across nine combinations and three datasets in on-policy self-distillation of Qwen2.5-7B, measuring target-task accuracy, prior-task retention, reverse KL from the base policy, and parameter-update geometry. Holding source fixed, changing content spans a wider median KL range than holding content fixed and changing source (5.1 times for per-token KL, 2.2 times for per-sequence KL), and updates from adapters that share content are more closely aligned (mean cosine 0.571) than updates from adapters that share source (0.255). ([abstract](https://arxiv.org/abs/2610.07842))
- `Digest: October 7` relevance and boundary cell (verbatim): Relevant to 9D's learner-state-transition interests: which axis of a training-data design choice controls policy drift and retention is measured directly rather than assumed. Abstract-only: whether the KL and geometry alignments predict downstream retention outcomes, and generalization beyond Qwen2.5-7B and this recipe, are not established. ([abstract](https://arxiv.org/abs/2610.07842))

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

- Current record page: https://arxiv.org/abs/2610.07842
- Versioned PDF: https://arxiv.org/pdf/2610.07842v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-06.xml` (SHA-256 `90653c813ebd67e39bfbdcfa0d94a02ba6007371faf7067007e9981a852ab42b`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.07842 (captured bytes SHA-256 `e76eee6a46c2aead255a7de6688f031414d1067482e89d9c9cd17cbf08a927fc`)
- Frozen digest artifact: `attachments/arxiv-digest-20261007/digest.md` SHA-256 `bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3`
- Digest ledger line: 328

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

