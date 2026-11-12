---
type: paper
provenance: external-literature
paper_id: PPR-DOI-EC0214C74C2D9AA0
title: "Safety Direction Adapter: A Training-Free Post-Hoc Safety Patch for Fine-Tuned Open-Weight LLMs"
authors: ["Chansu Han", "Takeshi Takahashi"]
year: 2026
doi: "10.48550/arxiv.2611.10056"
doi_type: arxiv-repository-doi
arxiv: "2611.10056v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.10056"
latest_url: "https://arxiv.org/abs/2611.10056"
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
categories: ["cs.CR"]
primary_category: "cs.CR"
digest_date: 2026-11-10
digest_section: "Safety, alignment, and other standing foundations"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: true
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "d589c1d45b97c53d2903edf439c66be97166624e407fa700ede21955802d9580"
datacite_json_sha256: "27bdf68c370159f88cb0aad9075a9258bf57ee52ce8ad591c1a4875cdbeb1fd9"
arxiv_abs_html_sha256: "35db5866ff07049d96f123088ad755763d1127c547f18e0efab2b97401e84b47"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# Safety Direction Adapter: A Training-Free Post-Hoc Safety Patch for Fine-Tuned Open-Weight LLMs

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

- `Digest: November 10`; ledger line 463; section: Safety, alignment, and other standing foundations; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: true
- `Digest: November 10` paper/priority cell (verbatim): **Safety Direction Adapter: A Training-Free Post-Hoc Safety Patch for Fine-Tuned Open-Weight LLMs** · P2 †
- `Digest: November 10` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: November 10` finding cell (verbatim): Across six direction extractors, 14 checkpoints from two 1-2B lineages and 8B and 27B fleets with 5 checkpoints each on 15 benchmarks and 12538 prompts, SDA improves the Llama four-axis mean by about 2.3 points against a 4.2-point instruct-relative gap, about 55 percent recovery, with Safety gaining about 8.5 points against about 4.9 points of mean degradation. ([abstract](https://arxiv.org/abs/2611.10056))
- `Digest: November 10` relevance and boundary cell (verbatim): Relevant as a training-free, weight-level repair evaluated under one shared multi-axis safety-utility protocol across many public fine-tunes, which is the comparison structure any post-hoc intervention should have to pass. Abstract-only: the extractors, the benchmark composition and the attack model are not described, and the authors explicitly do not claim robustness to adaptive or white-box attacks. ([abstract](https://arxiv.org/abs/2611.10056))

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

- Current record page: https://arxiv.org/abs/2611.10056
- Versioned PDF: https://arxiv.org/pdf/2611.10056v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-18.xml` (SHA-256 `d589c1d45b97c53d2903edf439c66be97166624e407fa700ede21955802d9580`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.10056 (captured bytes SHA-256 `27bdf68c370159f88cb0aad9075a9258bf57ee52ce8ad591c1a4875cdbeb1fd9`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 463

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

