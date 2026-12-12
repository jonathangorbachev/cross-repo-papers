---
type: paper
provenance: external-literature
paper_id: PPR-DOI-EB2947F2950F3ACB
title: "From Gradients to Capabilities: Understanding Multi-Teacher On-Policy Distillation"
authors: ["Siqi Zhu", "Suozhi Huang", "Kaixuan Zhang", "Yuheng Yang", "Zhanyang Jin", "Yihang Sun", "Jiaxuan You"]
year: 2026
doi: "10.48550/arxiv.2610.02179"
doi_type: arxiv-repository-doi
arxiv: "2610.02179v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.02179"
latest_url: "https://arxiv.org/abs/2610.02179"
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
digest_date: October 2
digest_section: "Data learnability and training value"
digest_priority: P2
digest_role: annotated-ledger
review_depth: abstract-level-by-digest-author
digest_sha256: "01c587040cdf589647c94d4c82f6bf58348e386f3400e0ce005d99100d71182d"
arxiv_api_bytes_sha256: "687e7b662d4f1cd47a44b9f90caaba3b7a45553fd3b75c927cb83988e9489933"
datacite_json_sha256: "f4f03fc635ede86af50b957f206aebbbe32fecbf48cd12f47aac12381c066b04"
arxiv_abs_html_sha256: "8732f73563494a9527cf39984a11a350eccd41f3c64dcf4d069553b3b646a143"
metadata_verified_on: 2026-10-03
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest-digest-20261001-20261002
digest_source: "[[syntheses/digest-20261001-20261002/SYN-ALL-TOPICS-ARXIV-DIGEST-20261001-20261002|October 1-2 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-digest-20261001-20261002, metadata-only]
---

# From Gradients to Capabilities: Understanding Multi-Teacher On-Policy Distillation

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

- Digest date: October 2; section: Data learnability and training value; priority: P2; review depth: abstract level by digest author
- Digest title: From Gradients to Capabilities: Understanding Multi-Teacher On-Policy Distillation
- Version/evidence cell: v1; abstract
- Digest finding: Multi-teacher distillation gradients, Adam updates and realized low-precision parameter changes can disagree substantially about how different the teacher signals are [arXiv abstract](https://arxiv.org/abs/2610.02179). Loss averaging and vocabulary approximation interact, with reported task effects changing direction across averaging conventions [arXiv abstract](https://arxiv.org/abs/2610.02179).
- Digest relevance and boundary: Use realized optimizer updates and precision-aware state as baselines, not raw gradient alignment alone [arXiv abstract](https://arxiv.org/abs/2610.02179). The studied teachers share initialization, and transport to independently trained teachers or robot policies remains an experiment to run [arXiv abstract](https://arxiv.org/abs/2610.02179).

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

- Current record page: https://arxiv.org/abs/2610.02179
- Versioned PDF: https://arxiv.org/pdf/2610.02179v1
- Official export API batch bytes: `.cache/arxiv-digest-20261001-20261002/arxiv/` (SHA-256 `687e7b662d4f1cd47a44b9f90caaba3b7a45553fd3b75c927cb83988e9489933`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.02179 (captured bytes SHA-256 `f4f03fc635ede86af50b957f206aebbbe32fecbf48cd12f47aac12381c066b04`)
- Frozen digest artifact: `attachments/arxiv-digest-20261001-20261002/digest.md` SHA-256 `01c587040cdf589647c94d4c82f6bf58348e386f3400e0ce005d99100d71182d`
- Digest ledger line: 289

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

