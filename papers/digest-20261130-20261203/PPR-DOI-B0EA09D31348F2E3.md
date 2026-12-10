---
type: paper
provenance: external-literature
paper_id: PPR-DOI-B0EA09D31348F2E3
title: "The Price of Choosing Examples: Context Overfitting in Adaptive In-Context Learning"
authors: ["Xiaoyu Li", "Jiangxuan Long"]
year: 2026
doi: "10.48550/arxiv.2611.21251"
doi_type: arxiv-repository-doi
arxiv: "2611.21251v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2611.21251"
latest_url: "https://arxiv.org/abs/2611.21251"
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
categories: ["cs.LG", "cs.CL", "stat.ML"]
primary_category: "cs.LG"
digest_date: 2026-12-03
digest_section: "Broader very interesting machine learning"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P3
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: true
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "5d45863dda7853efd95f7aed103f096dffa48e11133fc86e9b8cdbf907f70c6b"
datacite_json_sha256: "c31ee0ae19b5c698dc1fec4bfb066bb59c8f2540082500142b7f708f85bafe31"
arxiv_abs_html_sha256: "a26f0d8818634aae3da2b2875dd0f9ceec9b49f49516168eadb2bd736c1a6f82"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# The Price of Choosing Examples: Context Overfitting in Adaptive In-Context Learning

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

- `Digest: November 30–December 3`; ledger line 579; section: Broader very interesting machine learning; priority: P3; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **The Price of Choosing Examples: Context Overfitting in Adaptive In-Context Learning** · P3
- `Digest: November 30–December 3` status/evidence cell (verbatim): Revision; v2; abstract; Tue listing; prior digest
- `Digest: November 30–December 3` finding cell (verbatim): Modeling adaptive prompt and demonstration selection through transcript-based ghost-law transport and a compositional selection-capacity calculus κ, the authors prove minimax-optimal context-overfitting risk certificates scaling as √(κ/k) over k scored examples and derive SCAR, a Gibbs selector minimizing the PAC-Bayesian certificate. Across 24,000 selection trials spanning 64 prompt recipes on Banking77 with Qwen2.5-7B-Instruct and GPT-4.1-mini, SCAR achieves 100% empirical coverage and certifies gains over zero-shot risk on over 99% of draws from k=64 and k=128 examples, respectively. ([abstract](https://arxiv.org/abs/2611.21251))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Quantifies selection bias in adaptive in-context learning for broad ML evaluation, turning prompt-selection logs into formal generalization budgets. Abstract-only: validates empirically only on one intent-classification dataset (Banking77) over 64 recipes without reporting raw accuracy scores or comparing against held-out cross-validation. ([abstract](https://arxiv.org/abs/2611.21251))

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

- Current record page: https://arxiv.org/abs/2611.21251
- Versioned PDF: https://arxiv.org/pdf/2611.21251v2
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-06.xml` (SHA-256 `5d45863dda7853efd95f7aed103f096dffa48e11133fc86e9b8cdbf907f70c6b`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.21251 (captured bytes SHA-256 `c31ee0ae19b5c698dc1fec4bfb066bb59c8f2540082500142b7f708f85bafe31`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.21251.html` (SHA-256 `a26f0d8818634aae3da2b2875dd0f9ceec9b49f49516168eadb2bd736c1a6f82`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 579

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
