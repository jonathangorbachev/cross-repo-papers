---
type: paper
provenance: external-literature
paper_id: PPR-DOI-8E668DD24DBA81B7
title: "High-quality Data Do not Mean Safe! Poisoning LLMs after Data Selection"
authors: ["Kaiyang Li", "Jiahao Chen", "Yuwen Pu", "Chunyi Zhou", "Tong Zhang", "Bin Cai", "Chunqiang Hu", "Haibo Hu"]
year: 2026
doi: "10.48550/arxiv.2610.01367"
doi_type: arxiv-repository-doi
arxiv: "2610.01367v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.01367"
latest_url: "https://arxiv.org/abs/2610.01367"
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
digest_date: October 2
digest_section: "AI safety and alignment"
digest_priority: P2
digest_role: annotated-ledger
review_depth: abstract-level-by-digest-author
digest_sha256: "01c587040cdf589647c94d4c82f6bf58348e386f3400e0ce005d99100d71182d"
arxiv_api_bytes_sha256: "239b16095fa4a3d6764c67031146e1bad1e58c76b18de4b0a9faa79219f5cb74"
datacite_json_sha256: "f404abe46521af45bd19ced7c1b44b1cfdafd5822ec5848956061e9563e50c85"
arxiv_abs_html_sha256: "cb9818b11826c3bb7914b6607021e23527937b64937777de257f04ba7b5df320"
metadata_verified_on: 2026-10-03
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest-digest-20261001-20261002
digest_source: "[[syntheses/digest-20261001-20261002/SYN-ALL-TOPICS-ARXIV-DIGEST-20261001-20261002|October 1-2 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-digest-20261001-20261002, metadata-only]
---

# High-quality Data Do not Mean Safe! Poisoning LLMs after Data Selection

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

- Digest date: October 2; section: AI safety and alignment; priority: P2; review depth: abstract level by digest author
- Digest title: High-quality Data Do not Mean Safe! Poisoning LLMs after Data Selection
- Version/evidence cell: v1; abstract
- Digest finding: Bi-QSTO optimizes poisoning samples to pass quality-based selection while preserving safety-degrading fine-tuning influence. [arXiv abstract](https://arxiv.org/abs/2610.01367) The study reports retained high-quality examples with harmful-like layerwise gradient patterns and transfer across selection methods. [arXiv abstract](https://arxiv.org/abs/2610.01367)
- Digest relevance and boundary: Make safety collateral an independent sealed outcome for every data-quality or learnability selector. Gradient-pattern similarity is presented as a possible explanation, not a proven causal certificate of a sample's future safety impact. [arXiv abstract](https://arxiv.org/abs/2610.01367)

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

- Current record page: https://arxiv.org/abs/2610.01367
- Versioned PDF: https://arxiv.org/pdf/2610.01367v1
- Official export API batch bytes: `.cache/arxiv-digest-20261001-20261002/arxiv/` (SHA-256 `239b16095fa4a3d6764c67031146e1bad1e58c76b18de4b0a9faa79219f5cb74`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.01367 (captured bytes SHA-256 `f404abe46521af45bd19ced7c1b44b1cfdafd5822ec5848956061e9563e50c85`)
- Frozen digest artifact: `attachments/arxiv-digest-20261001-20261002/digest.md` SHA-256 `01c587040cdf589647c94d4c82f6bf58348e386f3400e0ce005d99100d71182d`
- Digest ledger line: 338

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

