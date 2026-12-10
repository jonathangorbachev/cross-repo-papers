---
type: paper
provenance: external-literature
paper_id: PPR-DOI-7C9D896AAFCB5ADE
title: "Scaling Looped MoE Language Models under Matched Budgets: Information Flow and Parameter Allocation"
authors: ["Shipeng Bai", "Jiayu Qin", "Hong Liu", "Xili Wang", "Jianchao Tan", "Jiacheng Li", "He Zhang", "Yifan Lu", "Jiaqi Zhang", "Kefeng Zhang", "Yuchen Xie", "Xunliang Cai"]
year: 2026
doi: "10.48550/arxiv.2611.34276"
doi_type: arxiv-repository-doi
arxiv: "2611.34276v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2611.34276"
latest_url: "https://arxiv.org/abs/2611.34276"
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
digest_date: 2026-12-03
digest_section: "Pre-training"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P1
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "ea502c601d5d133afd53226dd802f446d0e0286de8f8ab9378596f8ee89a1d8e"
datacite_json_sha256: "3280a455391cb49916bc3ed3177cbdf32965800a54859507f49963f62bb7e8a2"
arxiv_abs_html_sha256: "8a5dccfba13fefddb3a1cad77525094e493bb65f59995bdad8d838b7de39a692"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Scaling Looped MoE Language Models under Matched Budgets: Information Flow and Parameter Allocation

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

- `Digest: November 30–December 3`; ledger line 101; section: Pre-training; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Scaling Looped MoE Language Models under Matched Budgets: Information Flow and Parameter Allocation** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): Revision; v2; abstract; Mon listing
- `Digest: November 30–December 3` finding cell (verbatim): Under strict iso-parameter and iso-FLOP budgets, refining looped-transformer information flow with gated inner-loop state updates and cross-stage residuals yields an optimal single-pass core depth of 25%-35% of total unrolled depth when saved parameters are reallocated to extra routed experts. After 1T pre-training tokens, 69B MLA and 51B KDA looped MoE models outperform budget-matched non-recurrent baselines by 1.16 and 2.29 percentage points on average across four benchmarks, and achieve lower perplexity than prior looped methods at 200B tokens. ([abstract](https://arxiv.org/abs/2611.34276))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Large-scale controlled pre-training study clarifying compute-matched tradeoffs between recurrent depth and routed MoE capacity. Abstract-only: omits the four benchmark names, active parameter counts, wall-clock training/inference latency overhead, and exact 200B-token perplexity gaps. ([abstract](https://arxiv.org/abs/2611.34276))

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

- Current record page: https://arxiv.org/abs/2611.34276
- Versioned PDF: https://arxiv.org/pdf/2611.34276v2
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-07.xml` (SHA-256 `ea502c601d5d133afd53226dd802f446d0e0286de8f8ab9378596f8ee89a1d8e`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.34276 (captured bytes SHA-256 `3280a455391cb49916bc3ed3177cbdf32965800a54859507f49963f62bb7e8a2`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.34276.html` (SHA-256 `8a5dccfba13fefddb3a1cad77525094e493bb65f59995bdad8d838b7de39a692`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 101

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
