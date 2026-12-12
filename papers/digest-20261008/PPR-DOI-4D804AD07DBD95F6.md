---
type: paper
provenance: external-literature
paper_id: PPR-DOI-4D804AD07DBD95F6
title: "Cost-Efficient Theorem Proving via Agent Orchestration in Program Verification"
authors: ["Shuangjie Yao", "Nikolaus Holzer", "Mark Paul Santolucito", "Baishakhi Ray", "Suman Jana", "Dongdong She"]
year: 2026
doi: "10.48550/arxiv.2610.09681"
doi_type: arxiv-repository-doi
arxiv: "2610.09681v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.09681"
latest_url: "https://arxiv.org/abs/2610.09681"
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
categories: ["cs.AI", "cs.LO", "cs.PL", "cs.SE"]
primary_category: "cs.AI"
digest_date: October 7–8
digest_section: "Safety, alignment, and other standing foundations"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147"
arxiv_api_bytes_sha256: "ac1af7c563111da866add2651f1c7177d97f8e43111bd1417c071676787fa8c3"
datacite_json_sha256: "e63fec3e9b2cdbbecd823b771e4898164e65b056a6fc3b97b9f415698b8f1926"
arxiv_abs_html_sha256: "2e74bc9ce7a20d9f35a3057d75ab2a19b613b8cdc6fd42ea9536bbc2f3a54ff6"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261008
digest_source: "[[syntheses/digest-20261008/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007-20261008|October 7–8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261008, metadata-only]
---

# Cost-Efficient Theorem Proving via Agent Orchestration in Program Verification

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

- `Digest: October 7–8`; ledger line 540; section: Safety, alignment, and other standing foundations; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: October 7–8` paper/priority cell (verbatim): **Cost-Efficient Theorem Proving via Agent Orchestration in Program Verification** · P2
- `Digest: October 7–8` status/evidence cell (verbatim): New; v1; abstract; Thu listing
- `Digest: October 7–8` finding cell (verbatim): CoCo-Prover formalizes cost-efficient program proving as metalevel decision-making over two-level AND/OR proof and lemma-dependency graphs; on five Lean 4 program verification benchmarks it achieves the best solve rate on every benchmark, up to 100% on two, and reduces cost by up to 30.9% versus the strongest baseline with the strongest LLM evaluated. ([abstract](https://arxiv.org/abs/2610.09681))
- `Digest: October 7–8` relevance and boundary cell (verbatim): Directly relevant to the formal-reasoning program, which cares about proof search under cost rather than pass rates alone. Abstract-only: the success-versus-cost frontier and the 30.9% saving are summarized without per-benchmark cost baselines or compute-matched controls, and no proof-correctness rate beyond solve rate is given. ([abstract](https://arxiv.org/abs/2610.09681))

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

- Current record page: https://arxiv.org/abs/2610.09681
- Versioned PDF: https://arxiv.org/pdf/2610.09681v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-14.xml` (SHA-256 `ac1af7c563111da866add2651f1c7177d97f8e43111bd1417c071676787fa8c3`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.09681 (captured bytes SHA-256 `e63fec3e9b2cdbbecd823b771e4898164e65b056a6fc3b97b9f415698b8f1926`)
- Frozen digest artifact: `attachments/arxiv-digest-20261008/digest.md` SHA-256 `0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147`
- Digest ledger line: 540

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

