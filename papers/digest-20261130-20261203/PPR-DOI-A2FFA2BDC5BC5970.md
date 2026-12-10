---
type: paper
provenance: external-literature
paper_id: PPR-DOI-A2FFA2BDC5BC5970
title: "Youtu-VL 2.0: Unlocking Native Multimodal Intelligence with Modality-Aware Capacity, Routing, and Memory"
authors: ["Qinglong Zhang", "Yun Liu", "Yunjia Xi", "Junru Lu", "Lingfeng Qiao", "Xinyi Dai", "Qianwen Zhang", "Haoyu Cao", "Di Yin", "Qiang Lin", "Xing Sun", "Yinghui Li", "Jiarui Qin", "Yinsong Liu", "Deqiang Jiang", "Yunhang Shen", "Ke Li", "Xin Li", "Yongheng Zhang", "Biao Liu", "Daixian Liu", "Ao Shen", "Xianjie Liu", "Qian Cao", "Xueyan Wu", "Guotao Liang", "Yucheng Zhou", "Hang Zheng", "Renting Rui", "Qingyao Li", "Yanshu Li", "Zhuoshi Pan", "Yingqi Shi", "Jiayi Kuang", "Tianxiang Jiang", "Yilin Long"]
year: 2026
doi: "10.48550/arxiv.2611.40926"
doi_type: arxiv-repository-doi
arxiv: "2611.40926v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.40926"
latest_url: "https://arxiv.org/abs/2611.40926"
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
categories: ["cs.CV", "cs.CL"]
primary_category: "cs.CV"
digest_date: 2026-12-03
digest_section: "Pre-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "e7276a82f0103653aa35f2b19c10664239947f90c6f47b693ff0f79467e0f4f8"
datacite_json_sha256: "f1a6ba7ed2f5f0ea4ac2ee0659a332abd025af0c1858bd41f4c2387e10d3a4e9"
arxiv_abs_html_sha256: "1d6e85504ad6fecc47d3b2cc6fc01a881fc8690b86b97cb264f85006def66b30"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Youtu-VL 2.0: Unlocking Native Multimodal Intelligence with Modality-Aware Capacity, Routing, and Memory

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

- `Digest: November 30–December 3`; ledger line 144; section: Pre-training; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Youtu-VL 2.0: Unlocking Native Multimodal Intelligence with Modality-Aware Capacity, Routing, and Memory** · P2
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: November 30–December 3` finding cell (verbatim): Youtu-VL2.0-32B-A4B-Base feeds Qwen3-VL vision features into an autoregressive decoder interleaving KDA and gated DSA layers at a 3:1 ratio with four-stream Gated Residual connections and a token-level modality label coordinating modality-partitioned shared experts (MMoE), auxiliary-loss-free Quantile Balancing, and text-selective Engram memory. Pre-trained on 15.2T tokens up to a 256K context window using exact per-rank vision-language quotas and a co-designed fused training stack, the model reports strong results across text, continuation-based multimodal, and 256K long-context evaluations. ([abstract](https://arxiv.org/abs/2611.40926))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Illustrates concrete pre-training architecture and systems choices for hybrid linear/sparse-attention multimodal MoEs and auxiliary-loss-free routing at scale. Abstract-only: reports no benchmark scores, baseline comparisons, compute costs, or ablations isolating MMoE, Quantile Balancing, and Engram. ([abstract](https://arxiv.org/abs/2611.40926))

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

- Current record page: https://arxiv.org/abs/2611.40926
- Versioned PDF: https://arxiv.org/pdf/2611.40926v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-15.xml` (SHA-256 `e7276a82f0103653aa35f2b19c10664239947f90c6f47b693ff0f79467e0f4f8`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.40926 (captured bytes SHA-256 `f1a6ba7ed2f5f0ea4ac2ee0659a332abd025af0c1858bd41f4c2387e10d3a4e9`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.40926.html` (SHA-256 `1d6e85504ad6fecc47d3b2cc6fc01a881fc8690b86b97cb264f85006def66b30`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 144

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
