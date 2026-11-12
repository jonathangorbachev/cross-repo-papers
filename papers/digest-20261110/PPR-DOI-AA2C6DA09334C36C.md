---
type: paper
provenance: external-literature
paper_id: PPR-DOI-AA2C6DA09334C36C
title: "One Assistant, Many Memories: Benchmarking Real-World Group Assistance When Recall Is Not Enough"
authors: ["Zhanghao Hu", "Linhai Zhang", "Qian Zhao", "Qi Zhu", "Yuan Hua", "Di Liang", "Jiasheng Si", "Xin Zhao", "Yulan He", "Zhumin Chen", "Lin Gui"]
year: 2026
doi: "10.48550/arxiv.2611.04867"
doi_type: arxiv-repository-doi
arxiv: "2611.04867v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2611.04867"
latest_url: "https://arxiv.org/abs/2611.04867"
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
categories: ["cs.CL", "cs.AI"]
primary_category: "cs.CL"
digest_date: 2026-11-10
digest_section: "Associative-memory comparisons and unusual adjacent ideas"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: true
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "d541cf176e9f4e7c642b8c476b9a2a007b0bac21d2a8769bf2d17a5bc459ac8a"
datacite_json_sha256: "15c4e1395b94f6dd6b7c262f3b244ddd0e672fe3f938d6aff04ccf1b7a3f183a"
arxiv_abs_html_sha256: "86f09bd4d99d696100c3b9dcf2457fad16a86cdae523c1fbf516ba68a4509010"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# One Assistant, Many Memories: Benchmarking Real-World Group Assistance When Recall Is Not Enough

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

- `Digest: November 10`; ledger line 199; section: Associative-memory comparisons and unusual adjacent ideas; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **One Assistant, Many Memories: Benchmarking Real-World Group Assistance When Recall Is Not Enough** · P2
- `Digest: November 10` status/evidence cell (verbatim): Revision; v2; abstract; Tue listing; prior digest; prior search
- `Digest: November 10` finding cell (verbatim): GroupAssistBench is built from real-world group conversations with a deployed group assistant, covering 80,299 messages in 50 groups at a cost of over $53K, and it evaluates memory recall against reference answers (L1) separately from memory use on service requests without fixed answers (L2) across single, distributed and conflicting memories. Across evaluations of frontier models with full context, retrieval methods and memory systems, the strongest memory system rivals full context on recall but falls far behind on use, especially for distributed and conflicting memories. ([abstract](https://arxiv.org/abs/2611.04867))
- `Digest: November 10` relevance and boundary cell (verbatim): Separating recall from use with requests that have no fixed answer is the evaluation axis 9D's memory benchmarks currently lack, and the distributed and conflicting conditions are the hard cases. Abstract-only: no per-system numbers, rubric-validation statistic or breakdown by group size is given, so the size of the recall-versus-use gap cannot be read from the abstract. ([abstract](https://arxiv.org/abs/2611.04867))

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

- Current record page: https://arxiv.org/abs/2611.04867
- Versioned PDF: https://arxiv.org/pdf/2611.04867v2
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-12.xml` (SHA-256 `d541cf176e9f4e7c642b8c476b9a2a007b0bac21d2a8769bf2d17a5bc459ac8a`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.04867 (captured bytes SHA-256 `15c4e1395b94f6dd6b7c262f3b244ddd0e672fe3f938d6aff04ccf1b7a3f183a`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 199

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

