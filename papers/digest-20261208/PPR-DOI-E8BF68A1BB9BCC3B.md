---
type: paper
provenance: external-literature
paper_id: PPR-DOI-E8BF68A1BB9BCC3B
title: "Verifier Errors in RLVR: Reward Hacking, Limits of Feedback, and Selective Control"
authors: ["Christian Moya", "Elliott Thornley", "Guang Lin"]
year: 2026
doi: "10.48550/arxiv.2609.35677"
doi_type: arxiv-repository-doi
arxiv: "2609.35677v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2609.35677"
latest_url: "https://arxiv.org/abs/2609.35677"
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
digest_date: 2026-12-08
digest_section: "AI safety and alignment"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P3
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4"
arxiv_api_bytes_sha256: "3d7e73d491927dc93cdd5005f492da3324e7bb7146c4d86bc2796d4b1b119cee"
datacite_json_sha256: "97e80da13be216452d7e44bd699db254bbfaca18064ff4064bf1be1db0a05acc"
arxiv_abs_html_sha256: "0e89605668e25ed58932557df976b70a25298cd4557b5e18e170401b3c38e20c"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261208
digest_source: "[[syntheses/digest-20261208/SYN-ALL-TOPICS-ARXIV-DIGEST-20261208|December 8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261208, metadata-only]
---

# Verifier Errors in RLVR: Reward Hacking, Limits of Feedback, and Selective Control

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

- `Digest: December 8`; ledger line 336; section: AI safety and alignment; priority: P3; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 8` paper/priority cell (verbatim): **Verifier Errors in RLVR: Reward Hacking, Limits of Feedback, and Selective Control** · P3
- `Digest: December 8` status/evidence cell (verbatim): Revision; v2; abstract; Tue listing
- `Digest: December 8` finding cell (verbatim): Analyzes RLVR under imperfect verifiers using gradient flow, characterizing conditions where verifier reward rises while correctness falls and proving standard RLVR observations cannot reliably identify accepted errors or reduce them without sacrificing correct responses. Constructs a selective-control correction using additional correctness audits that lowers accepted-error probability and raises correct-response probability at the current policy when outweighing verifier error pressure, supported on log-linear and neural contextual bandits and a language model. ([abstract](https://arxiv.org/abs/2609.35677))
- `Digest: December 8` relevance and boundary cell (verbatim): Relevant to RLVR post-training safety and reward hacking, formalizing fundamental observability limits of noisy verifiers without external audits. Abstract-only: omits the language model identity, task domain, audit fraction required, and all empirical accuracy or error-reduction figures. ([abstract](https://arxiv.org/abs/2609.35677))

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

- Current record page: https://arxiv.org/abs/2609.35677
- Versioned PDF: https://arxiv.org/pdf/2609.35677v2
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261208/arxiv/batch-02.xml` (SHA-256 `3d7e73d491927dc93cdd5005f492da3324e7bb7146c4d86bc2796d4b1b119cee`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.35677 (captured bytes SHA-256 `97e80da13be216452d7e44bd699db254bbfaca18064ff4064bf1be1db0a05acc`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261208/abs/2609.35677.html` (SHA-256 `0e89605668e25ed58932557df976b70a25298cd4557b5e18e170401b3c38e20c`)
- Frozen digest artifact: `attachments/arxiv-digest-20261208/digest.md` SHA-256 `e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4`
- Digest ledger line: 336

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
