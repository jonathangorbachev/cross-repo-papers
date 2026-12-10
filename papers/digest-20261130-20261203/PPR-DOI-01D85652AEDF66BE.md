---
type: paper
provenance: external-literature
paper_id: PPR-DOI-01D85652AEDF66BE
title: "KDA+: Understanding and Mitigating Recurrent State Instability"
authors: ["Xichong Zhang", "Xixuan Hao", "Zhichen Liu", "Le Zhou", "Zeyu Zhang", "Boyu Chen", "Mingfei Lu", "Zehao Lin", "Bo Tang", "Yonggang Zhang", "Linyun Liu", "Feiyu Xiong", "Jianlin Su", "Zhiyu Li"]
year: 2026
doi: "10.48550/arxiv.2611.34051"
doi_type: arxiv-repository-doi
arxiv: "2611.34051v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2611.34051"
latest_url: "https://arxiv.org/abs/2611.34051"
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
categories: ["cs.CL", "cs.LG"]
primary_category: "cs.CL"
digest_date: 2026-12-03
digest_section: "Pre-training"
digest_listing_type: Revision
digest_version_cell: v3
digest_priority: P2
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: true
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "ea502c601d5d133afd53226dd802f446d0e0286de8f8ab9378596f8ee89a1d8e"
datacite_json_sha256: "d49209d07276c40d712e409e7c69e545b9af54525b2b96b18bfed3fd140afa5e"
arxiv_abs_html_sha256: "d821194c7eb1c42f63b1e3f162039a1a710ebfd649639ef0c8f38ebbaa6ad530"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# KDA+: Understanding and Mitigating Recurrent State Instability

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

- `Digest: November 30–December 3`; ledger line 134; section: Pre-training; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **KDA+: Understanding and Mitigating Recurrent State Instability** · P2
- `Digest: November 30–December 3` status/evidence cell (verbatim): Revision; v3; abstract; Mon listing; prior digest
- `Digest: November 30–December 3` finding cell (verbatim): Tracing Gated DeltaNet-2 (GDN-2) long-context training failures to non-normal erase operators induced by asymmetric read/write directions, KDA+ pairs symmetric Kimi Delta Attention updates with independent channel-wise erase/write gates and decay-regulated residual writing to guarantee an O(sqrt(T)) state-growth bound alongside chunkwise parallel execution. At 1.6B scale, KDA+ stabilizes training and improves over GDN-2 by 6.80 points on 128K average RULER in the recurrent setting and 0.62 points average accuracy across nine downstream tasks in the hybrid setting. ([abstract](https://arxiv.org/abs/2611.34051))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Addresses pre-training stability and linear-attention recurrent state dynamics for long-context modeling via operator-norm analysis. Abstract-only: omits training token budgets, the nine downstream task identities, throughput/memory overhead vs. GDN-2 and KDA, and stability beyond 128K or 1.6B scale. ([abstract](https://arxiv.org/abs/2611.34051))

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

- Current record page: https://arxiv.org/abs/2611.34051
- Versioned PDF: https://arxiv.org/pdf/2611.34051v3
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-07.xml` (SHA-256 `ea502c601d5d133afd53226dd802f446d0e0286de8f8ab9378596f8ee89a1d8e`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.34051 (captured bytes SHA-256 `d49209d07276c40d712e409e7c69e545b9af54525b2b96b18bfed3fd140afa5e`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.34051.html` (SHA-256 `d821194c7eb1c42f63b1e3f162039a1a710ebfd649639ef0c8f38ebbaa6ad530`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 134

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
