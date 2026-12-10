---
type: paper
provenance: external-literature
paper_id: PPR-DOI-CE3E0D47DCCC3EDA
title: "CausalViT: A Native Causal Vision Encoder at Million-Token Scale"
authors: ["Muxi Diao", "Lele Yang", "Jiankang Chen", "Bin Wen", "Jiapeng Chen", "Xiaohui Chen", "Yulong Chen", "Yuzhe Chen", "Anran Ding", "Haonan Fan", "Yiyang Fan", "Hongyi Fu", "Xujie Han", "Yufei Han", "Wentao Hong", "Kaiyu Jiang", "Shixin Jiang", "Bingyi Li", "Chunyang Li", "Xiaowei Li", "Yingxin Li", "Zihan Lin", "Changyi Liu", "Mingqiao Liu", "Xikai Liu", "Xinwei Long", "Yancheng Long", "Zeyi Lu", "Na Nie", "Yijie Nie", "Qile Su", "Jianxiong Wang", "Xu Wang", "Yunkun Wang", "Zeyu Wang", "Qingliu Wu", "Yu Xia", "Hanwei Xiao", "Haoyang Xu", "Wenbin Xu", "Zhonghao Yan", "Haoyu Zhang", "Luoyuan Zhang", "Qi Zhang", "Tianke Zhang", "Xuanyu Zheng", "Lingzhi Zhou", "Tingting Gao", "Chengru Song"]
year: 2026
doi: "10.48550/arxiv.2612.11463"
doi_type: arxiv-repository-doi
arxiv: "2612.11463v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2612.11463"
latest_url: "https://arxiv.org/abs/2612.11463"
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
categories: ["cs.CV"]
primary_category: "cs.CV"
digest_date: 2026-12-10
digest_section: "Pre-training"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P2
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "c1b7f64dc7cdcec1ded9a97b8a6a5ca2f7fa8fd6fc2dc5d024ddb8d4d899241f"
arxiv_api_bytes_sha256: "661b9094013ae096c22d3703722c82d002369e01d1b09009a9445de70ad44567"
datacite_json_sha256: "35e19639c75e11984288ca6b33d54e42a53706621709bcac180bfb523623a484"
arxiv_abs_html_sha256: "5842ac6f7104def7c6e82bad04b33b28fb86f71039dfc03f4c1e4b0ad32ce891"
metadata_verified_on: 2026-12-10
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261210
digest_source: "[[syntheses/digest-20261210/SYN-ALL-TOPICS-ARXIV-DIGEST-20261210|December 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261210, metadata-only]
---

# CausalViT: A Native Causal Vision Encoder at Million-Token Scale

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

- `Digest: December 10`; ledger line 125; section: Pre-training; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 10` paper/priority cell (verbatim): **CausalViT: A Native Causal Vision Encoder at Million-Token Scale** · P2
- `Digest: December 10` status/evidence cell (verbatim): Revision; v2; abstract; Thu listing
- `Digest: December 10` finding cell (verbatim): CausalViT combines a 3:1 hybrid spatiotemporal backbone of Kimi Delta Attention (fixed-size recurrent state) and Mixture-of-Time Attention, pretrained in two stages on 20B image-text pairs then 5B image-text plus 1M-hour video-text data, outperforming mainstream vision encoders across image retrieval, image understanding (+3.40 average), and long-video benchmarks. Paired with PatchSelector and dense-to-sparse on-policy distillation, it drops 60%-75% of visual tokens near-losslessly for a 2.23x LLM prefill speedup at 256K context. ([abstract](https://arxiv.org/abs/2612.11463))
- `Digest: December 10` relevance and boundary cell (verbatim): Relevant to pre-training and efficient multimodal architectures, demonstrating constant-memory causal visual encoding and sparse token distillation for long-horizon video and agentic prefill. Abstract-only: omits parameter count, baseline encoder names, exact retrieval and long-video scores, and accuracy deltas under 60%-75% pruning. ([abstract](https://arxiv.org/abs/2612.11463))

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

- Current record page: https://arxiv.org/abs/2612.11463
- Versioned PDF: https://arxiv.org/pdf/2612.11463v2
- Official export API batch bytes: `.cache/arxiv-digest-20261210/arxiv/batch-01.xml` (SHA-256 `661b9094013ae096c22d3703722c82d002369e01d1b09009a9445de70ad44567`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.11463 (captured bytes SHA-256 `35e19639c75e11984288ca6b33d54e42a53706621709bcac180bfb523623a484`)
- Live abstract page capture: `.cache/arxiv-digest-20261210/abs/2612.11463.html` (SHA-256 `5842ac6f7104def7c6e82bad04b33b28fb86f71039dfc03f4c1e4b0ad32ce891`)
- Frozen digest artifact: `attachments/arxiv-digest-20261210/digest.md` SHA-256 `c1b7f64dc7cdcec1ded9a97b8a6a5ca2f7fa8fd6fc2dc5d024ddb8d4d899241f`
- Digest ledger line: 125

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
