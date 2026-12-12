---
type: paper
provenance: external-literature
paper_id: PPR-DOI-A90942F8EDF137E7
title: "Causal Memory Policy: Making Memory Utility Identifiable by Intervening on Retrieval"
authors: ["Arman Behnam", "Binghui Wang"]
year: 2026
doi: "10.48550/arxiv.2610.02070"
doi_type: arxiv-repository-doi
arxiv: "2610.02070v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.02070"
latest_url: "https://arxiv.org/abs/2610.02070"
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
digest_date: October 2
digest_section: "Memory and continual learning"
digest_priority: P1
digest_role: annotated-ledger
review_depth: targeted-full-text-by-digest-author
digest_sha256: "01c587040cdf589647c94d4c82f6bf58348e386f3400e0ce005d99100d71182d"
arxiv_api_bytes_sha256: "687e7b662d4f1cd47a44b9f90caaba3b7a45553fd3b75c927cb83988e9489933"
datacite_json_sha256: "c13cf6397a6e65327c71319ede1ffdcd96f6fd9f2d2f1cf04420ea7cf276b470"
arxiv_abs_html_sha256: "e20442c085fd89abbfdecc65ef7792812d2b31fc509d45e4e478e9d55d0943a1"
metadata_verified_on: 2026-10-03
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest-digest-20261001-20261002
digest_source: "[[syntheses/digest-20261001-20261002/SYN-ALL-TOPICS-ARXIV-DIGEST-20261001-20261002|October 1-2 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-digest-20261001-20261002, metadata-only]
---

# Causal Memory Policy: Making Memory Utility Identifiable by Intervening on Retrieval

> **Verification boundary:** identity, ordered listed authors, year, current version and landing page were
> re-derived from the retrieved official arXiv export-API bytes and DataCite bytes, with the live abstract page
> captured for the version label.
> The paper text, tables, figures, methods and results have **not** been audited for this note. The digest row is
> user-supplied triage by the digest author, not evidence and not a quotation from the paper. Repository DOI
> establishes no journal publication and no peer review.

## Record status

- **Active arXiv record** (no withdrawal statement in the retrieved API comment, title or abstract bytes).
- Positive-evidence eligibility: **not assessed**. Scientific claim eligibility: **not assessed**.

## Digest-reported triage (NOT verified by this note)

- Digest date: October 2; section: Memory and continual learning; priority: P1; review depth: targeted full text by digest author
- Digest title: Causal Memory Policy: Making Memory Utility Identifiable by Intervening on Retrieval
- Version/evidence cell: v1; targeted full text
- Digest finding: Causal Memory Policy randomizes retrieval exposure with known propensities because store perturbations often leave low-ranked memories unexposed; on the independent LongMemEval subset it improves required-memory discrimination from 0.542 to 0.664 AUC. ([arXiv full text](https://arxiv.org/html/2610.02070)) Per-query discrimination reaches 0.784 on the reported held-out LoCoMo analysis, but evaluated query-independent aggregations fail to predict utility on disjoint future queries, so the paper explicitly makes no retention-policy claim. ([arXiv full text](https://arxiv.org/html/2610.02070))
- Digest relevance and boundary: This is the strongest caution against turning retrospectively measured intervention utility into a prospective retain/forget score. ([arXiv full text](https://arxiv.org/html/2610.02070)) Distinguish conditional usefulness under forced exposure from store-policy utility, test joint-memory interactions and unseen query distributions, and note that the paper distinguishes strict non-identification from practically negligible overlap under broad store randomization. ([arXiv full text](https://arxiv.org/html/2610.02070))

The digest's finding and boundary cells are frozen user-supplied triage, reproduced for provenance. They are not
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

- Current record page: https://arxiv.org/abs/2610.02070
- Versioned PDF: https://arxiv.org/pdf/2610.02070v1
- Official export API batch bytes: `.cache/arxiv-digest-20261001-20261002/arxiv/` (SHA-256 `687e7b662d4f1cd47a44b9f90caaba3b7a45553fd3b75c927cb83988e9489933`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.02070 (captured bytes SHA-256 `c13cf6397a6e65327c71319ede1ffdcd96f6fd9f2d2f1cf04420ea7cf276b470`)
- Frozen digest artifact: `attachments/arxiv-digest-20261001-20261002/digest.md` SHA-256 `01c587040cdf589647c94d4c82f6bf58348e386f3400e0ce005d99100d71182d`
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

