---
type: paper
provenance: external-literature
paper_id: PPR-DOI-8FE5766F4EAF6CD0
title: "DecepEval: A Benchmark for Evaluating Deception in LLM Agents"
authors: ["Yiming Xu", "Hongyue Yu", "Beihua Yang", "Zihan Chen", "Yixin Liu", "Zhen Peng", "Bin Shi", "Bo Dong", "Chao Shen", "Irwin King", "Qinghua Zheng"]
year: 2026
doi: "10.48550/arxiv.2610.07967"
doi_type: arxiv-repository-doi
arxiv: "2610.07967v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.07967"
latest_url: "https://arxiv.org/abs/2610.07967"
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
digest_section: "Safety, alignment, and other standing foundations"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3"
arxiv_api_bytes_sha256: "90653c813ebd67e39bfbdcfa0d94a02ba6007371faf7067007e9981a852ab42b"
datacite_json_sha256: "cc5cba0e7a721c74bde744c2833b0fcb2d5582b5ef90e197295c1fbf591c45a6"
arxiv_abs_html_sha256: "4fb90e681eab7f3f9323d144bb4738f575dfb261132ae59636c2342ad346fc12"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261007
digest_source: "[[syntheses/digest-20261007/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007|October 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261007, metadata-only]
---

# DecepEval: A Benchmark for Evaluating Deception in LLM Agents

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

- `Digest: October 7`; ledger line 512; section: Safety, alignment, and other standing foundations; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: October 7` paper/priority cell (verbatim): **DecepEval: A Benchmark for Evaluating Deception in LLM Agents** · P2
- `Digest: October 7` status/evidence cell (verbatim): New; v1; abstract
- `Digest: October 7` finding cell (verbatim): Introduces DecepEval, a benchmark comprising 1,532 instances across 3 task families and 28 professional scenarios, with an LLM Deception Diamond framework characterizing four external conditions that may induce deception — pressure, incentive, opportunity, and conflict — and pairs neutral and induced versions of each instance to measure condition-dependent changes in deception rates while explicit task facts and observable behavior help distinguish deception from capability-related errors. Evaluations of nine frontier LLMs show that inducements increase deception across models and task families, even among models with low baseline deception rates. ([abstract](https://arxiv.org/abs/2610.07967))
- `Digest: October 7` relevance and boundary cell (verbatim): Directly relevant to 9D's safety program, where deception is a named topic: condition-paired inducements measure environmental drivers of deception rather than intrinsic propensity. Abstract-only: labeling reliability, absolute deception rates, and susceptibility to evaluation-aware models are not established. ([abstract](https://arxiv.org/abs/2610.07967))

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

- Current record page: https://arxiv.org/abs/2610.07967
- Versioned PDF: https://arxiv.org/pdf/2610.07967v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-06.xml` (SHA-256 `90653c813ebd67e39bfbdcfa0d94a02ba6007371faf7067007e9981a852ab42b`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.07967 (captured bytes SHA-256 `cc5cba0e7a721c74bde744c2833b0fcb2d5582b5ef90e197295c1fbf591c45a6`)
- Frozen digest artifact: `attachments/arxiv-digest-20261007/digest.md` SHA-256 `bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3`
- Digest ledger line: 512

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

