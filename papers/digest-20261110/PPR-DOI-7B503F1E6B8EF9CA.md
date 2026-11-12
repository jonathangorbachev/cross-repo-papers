---
type: paper
provenance: external-literature
paper_id: PPR-DOI-7B503F1E6B8EF9CA
title: "THEATRON: A Benchmark for Evaluating Persona Persistence in Long-Horizon LLM Decision-Making"
authors: ["Yuyan Wang", "Yuechen Jiang", "Zhiwei Liu", "Jimin Huang", "Sophia Ananiadou"]
year: 2026
doi: "10.48550/arxiv.2611.11487"
doi_type: arxiv-repository-doi
arxiv: "2611.11487v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.11487"
latest_url: "https://arxiv.org/abs/2611.11487"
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
digest_date: 2026-11-10
digest_section: "Persistent memory, embodied intelligence, and benchmarks"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "ba2d30e8ab219e4164c38fbb2c159c61cdada4e672f6f747a21ade491e4afc45"
datacite_json_sha256: "0b005a0db103093270b073a32f5ea2e229776db2b3fc0cb37cb77e527d825fe9"
arxiv_abs_html_sha256: "3b62ae2665d670f516a27ee4260f967b6d83309228ef02e07c3e133d9b9f20d2"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# THEATRON: A Benchmark for Evaluating Persona Persistence in Long-Horizon LLM Decision-Making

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

- `Digest: November 10`; ledger line 262; section: Persistent memory, embodied intelligence, and benchmarks; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **THEATRON: A Benchmark for Evaluating Persona Persistence in Long-Horizon LLM Decision-Making** · P2
- `Digest: November 10` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: November 10` finding cell (verbatim): Theatron is a controlled benchmark that uses financial replay to test whether persona information persists across multi-month sequential decisions, with fixed behavioral-finance personas, shared daily market evidence and trajectory-specific account-state feedback, and it evaluates zero-shot, one-shot and chain-of-thought persona injection across four LLMs. The authors report that persona conditioning produces systematic behavioral shifts beyond a no-persona baseline, but that apparently stable separation can arise from stereotyped action collapse, exposing a gap between observable persona-induced behaviour and a persistent, context-sensitive policy. ([abstract](https://arxiv.org/abs/2611.11487))
- `Digest: November 10` relevance and boundary cell (verbatim): It is a direct instance of the persistent-context question 9D's memory evaluation asks, whether conditioning survives a long trajectory rather than the next answer, and it names a failure mode, action collapse, that a memory benchmark must rule out. Abstract-only: the abstract gives no effect sizes, no number of trajectories and no per-model result, so it does not establish that any model holds a coherent persona policy or that the collapse diagnostic separates memorised behaviour from a genuine persistent state. ([abstract](https://arxiv.org/abs/2611.11487))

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

- Current record page: https://arxiv.org/abs/2611.11487
- Versioned PDF: https://arxiv.org/pdf/2611.11487v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-23.xml` (SHA-256 `ba2d30e8ab219e4164c38fbb2c159c61cdada4e672f6f747a21ade491e4afc45`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.11487 (captured bytes SHA-256 `0b005a0db103093270b073a32f5ea2e229776db2b3fc0cb37cb77e527d825fe9`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 262

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

