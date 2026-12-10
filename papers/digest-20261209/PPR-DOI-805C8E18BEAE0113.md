---
type: paper
provenance: external-literature
paper_id: PPR-DOI-805C8E18BEAE0113
title: "Toward Plasticity-Preserving KL Regularization for Capability Retention in LLM Reinforcement Learning"
authors: ["Li Wang", "Xiaodong Lu", "Xiaohan Wang", "Jiajun Chai", "Wei Lin", "Tianhao Peng", "Guojun Yin"]
year: 2026
doi: "10.48550/arxiv.2608.01743"
doi_type: arxiv-repository-doi
arxiv: "2608.01743v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2608.01743"
latest_url: "https://arxiv.org/abs/2608.01743"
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
categories: ["cs.LG", "cs.CL"]
primary_category: "cs.LG"
digest_date: 2026-12-09
digest_section: "Post-training"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e"
arxiv_api_bytes_sha256: "2f56099e173e0b33c382e5e56c15dd4029f65cce57984d47bed83e2f477c0f45"
datacite_json_sha256: "b087ad73250b7867bb116477146866b8915f5138e021116ba35b518ce62110d7"
arxiv_abs_html_sha256: "e7bafbe59a0b60f597c5567ebcb38cde16b5c9bfaa44c483d46bc745ffeddcf5"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261209
digest_source: "[[syntheses/digest-20261209/SYN-ALL-TOPICS-ARXIV-DIGEST-20261209|December 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261209, metadata-only]
---

# Toward Plasticity-Preserving KL Regularization for Capability Retention in LLM Reinforcement Learning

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

- `Digest: December 9`; ledger line 183; section: Post-training; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 9` paper/priority cell (verbatim): **Toward Plasticity-Preserving KL Regularization for Capability Retention in LLM Reinforcement Learning** · P2
- `Digest: December 9` status/evidence cell (verbatim): Revision; v2; abstract; Wed listing
- `Digest: December 9` finding cell (verbatim): Proposes Correctness-Conditioned KL Regularization (CoKL), instantiated with forward KL in a finite-group post-training objective that constrains correctness-conditioned response distributions without directly anchoring incorrect outputs or total correctness mass. Shows that full-policy forward and reverse KL induce a strict optimal correctness gap when the reference policy is imperfect whereas CoKL avoids this limitation, achieving a more favorable balance between target-task improvement and prior-capability retention than existing regularization methods in controlled multi-solution environments and continual post-training across multiple model scales. ([abstract](https://arxiv.org/abs/2608.01743))
- `Digest: December 9` relevance and boundary cell (verbatim): Addresses catastrophic forgetting versus exploration plasticity in post-training RL by refining standard KL penalties used in policy optimization. Abstract-only: omits model families, scales, benchmarks, baseline comparisons, and quantitative retention or task-gain margins. ([abstract](https://arxiv.org/abs/2608.01743))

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

- Current record page: https://arxiv.org/abs/2608.01743
- Versioned PDF: https://arxiv.org/pdf/2608.01743v2
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261209/arxiv/batch-00.xml` (SHA-256 `2f56099e173e0b33c382e5e56c15dd4029f65cce57984d47bed83e2f477c0f45`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2608.01743 (captured bytes SHA-256 `b087ad73250b7867bb116477146866b8915f5138e021116ba35b518ce62110d7`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261209/abs/2608.01743.html` (SHA-256 `e7bafbe59a0b60f597c5567ebcb38cde16b5c9bfaa44c483d46bc745ffeddcf5`)
- Frozen digest artifact: `attachments/arxiv-digest-20261209/digest.md` SHA-256 `d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e`
- Digest ledger line: 183

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
