---
type: paper
provenance: external-literature
paper_id: PPR-DOI-D62E96A24F3C98CC
title: "The Race Is Decided Early! A Kernel Law Predicts Lock-In in Majority-Vote Test-Time RL"
authors: ["Jaeho Hwang", "Sehong Park", "Daejin Choi", "Uiwon Hwang"]
year: 2026
doi: "10.48550/arxiv.2611.11165"
doi_type: arxiv-repository-doi
arxiv: "2611.11165v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.11165"
latest_url: "https://arxiv.org/abs/2611.11165"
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
digest_date: 2026-11-10
digest_section: "Representation-space visualization and mechanistic interpretation"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "4acc396e3a707b8da2ba707c178764347dbe38ac45ee02edbd5c5104038ce76e"
datacite_json_sha256: "0d1a3c3a68c86a403224a06f47db6fb29133b57461c50dd62c8c937168f11927"
arxiv_abs_html_sha256: "7d9f008cff5b20b33c48dac280a1387962f70b13dbb379c02290b36425d6f8f9"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# The Race Is Decided Early! A Kernel Law Predicts Lock-In in Majority-Vote Test-Time RL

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

- `Digest: November 10`; ledger line 349; section: Representation-space visualization and mechanistic interpretation; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **The Race Is Decided Early! A Kernel Law Predicts Lock-In in Majority-Vote Test-Time RL** · P1
- `Digest: November 10` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: November 10` finding cell (verbatim): The paper shows that majority-vote test-time reinforcement learning locks each question into an answer through an early race between the answers that are close at the start, and derives the probability of each outcome, with a normal tail probability of the initial gap scaled by an explicit noise constant when each answer has its own logit. In a network the shared parameters' kernel makes trailing answers shift the leaders' gap, and in LoRA experiments with three models from two families predictions made before training with the kernel frozen at its start value forecast which answer each question locks into better than a logistic model refitted on the outcomes. ([abstract](https://arxiv.org/abs/2611.11165))
- `Digest: November 10` relevance and boundary cell (verbatim): This is a rare prospective test, since a measurement taken before training predicts a training outcome, which is the standard a learnability score should be held to. Abstract-only: no accuracy figures, question counts or effect sizes are given, the closed form is reported to match only where a pre-training check holds, and lock-in on unlabeled questions is not retention of a behaviour after further training. ([abstract](https://arxiv.org/abs/2611.11165))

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

- Current record page: https://arxiv.org/abs/2611.11165
- Versioned PDF: https://arxiv.org/pdf/2611.11165v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-22.xml` (SHA-256 `4acc396e3a707b8da2ba707c178764347dbe38ac45ee02edbd5c5104038ce76e`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.11165 (captured bytes SHA-256 `0d1a3c3a68c86a403224a06f47db6fb29133b57461c50dd62c8c937168f11927`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 349

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

