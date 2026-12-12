---
type: paper
provenance: external-literature
paper_id: PPR-DOI-79EA01A9C7F5E2B6
title: "Benchmarking and Enhancing Skill-Level Memory for Partially Observable Robotic Manipulation"
authors: ["Yansong Shi", "Jiange Yang", "Xijie Yang", "Shaowei Zhang", "Yuhan Zhu", "Tao Lu", "Limin Wang"]
year: 2026
doi: "10.48550/arxiv.2609.38886"
doi_type: arxiv-repository-doi
arxiv: "2609.38886v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2609.38886"
latest_url: "https://arxiv.org/abs/2609.38886"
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
categories: ["cs.RO"]
primary_category: "cs.RO"
digest_date: October 1
digest_section: "Memory and continual learning"
digest_priority: P1
digest_role: annotated-ledger
review_depth: targeted-full-text-by-digest-author
digest_sha256: "01c587040cdf589647c94d4c82f6bf58348e386f3400e0ce005d99100d71182d"
arxiv_api_bytes_sha256: "e2d850530354b050fd4f2e5c8a5d8aaa3035e781e0a96b1855a93b0eef6dc603"
datacite_json_sha256: "025ccee20c29e0dbed475b266758f5e0b07e155087ba041bb7d6dd2c18999189"
arxiv_abs_html_sha256: "ac0d98f0e218ea0a8eed4b120365543efa13f14a0daf56f92272e19c8ec5e280"
metadata_verified_on: 2026-10-03
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest-digest-20261001-20261002
digest_source: "[[syntheses/digest-20261001-20261002/SYN-ALL-TOPICS-ARXIV-DIGEST-20261001-20261002|October 1-2 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-digest-20261001-20261002, metadata-only]
---

# Benchmarking and Enhancing Skill-Level Memory for Partially Observable Robotic Manipulation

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

- Digest date: October 1; section: Memory and continual learning; priority: P1; review depth: targeted full text by digest author
- Digest title: Benchmarking and Enhancing Skill-Level Memory for Partially Observable Robotic Manipulation
- Version/evidence cell: v1; targeted full text
- Digest finding: HIDE isolates counting, historical-state recall and progress tracking across 15 manipulation tasks; SEEK combines windowed context, persistent anchors and a learned stage counter. ([arXiv full text](https://arxiv.org/html/2609.38886)) SEEK reaches 62.9% average success versus 51.2% for SAM2Act+, using 100 demonstrations and 25 held-out episodes per task; stage annotations train the counter, while inference advances it from predictions. ([arXiv full text](https://arxiv.org/html/2609.38886))
- Digest relevance and boundary: This is a useful controlled hidden-state battery, with an important supervision boundary: task-stage annotations are available in training rather than being discovered without guidance. ([arXiv full text](https://arxiv.org/html/2609.38886)) Use matched annotation and observation budgets, counter corruption/reset interventions and per-category failures; the paper's controlled tasks and evaluation episodes do not establish broad independent-seed deployment robustness. ([arXiv full text](https://arxiv.org/html/2609.38886))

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

- Current record page: https://arxiv.org/abs/2609.38886
- Versioned PDF: https://arxiv.org/pdf/2609.38886v1
- Official export API batch bytes: `.cache/arxiv-digest-20261001-20261002/arxiv/` (SHA-256 `e2d850530354b050fd4f2e5c8a5d8aaa3035e781e0a96b1855a93b0eef6dc603`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.38886 (captured bytes SHA-256 `025ccee20c29e0dbed475b266758f5e0b07e155087ba041bb7d6dd2c18999189`)
- Frozen digest artifact: `attachments/arxiv-digest-20261001-20261002/digest.md` SHA-256 `01c587040cdf589647c94d4c82f6bf58348e386f3400e0ce005d99100d71182d`
- Digest ledger line: 205

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

