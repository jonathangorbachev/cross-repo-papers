---
type: paper
provenance: external-literature
paper_id: PPR-DOI-1BBB55E3C3CA04CA
title: "DeepSeek LLM: Scaling Open-Source Language Models with Longtermism"
authors: [" DeepSeek-AI", " :", "Xiao Bi", "Deli Chen", "Guanting Chen", "Shanhuang Chen", "Damai Dai", "Chengqi Deng", "Honghui Ding", "Kai Dong", "Qiushi Du", "Zhe Fu", "Huazuo Gao", "Kaige Gao", "Wenjun Gao", "Ruiqi Ge", "Kang Guan", "Daya Guo", "Jianzhong Guo", "Guangbo Hao", "Zhewen Hao", "Ying He", "Wenjie Hu", "Panpan Huang", "Erhang Li", "Guowei Li", "Jiashi Li", "Yao Li", "Y. K. Li", "Wenfeng Liang", "Fangyun Lin", "A. X. Liu", "Bo Liu", "Wen Liu", "Xiaodong Liu", "Xin Liu", "Yiyuan Liu", "Haoyu Lu", "Shanghao Lu", "Fuli Luo", "Shirong Ma", "Xiaotao Nie", "Tian Pei", "Yishi Piao", "Junjie Qiu", "Hui Qu", "Tongzheng Ren", "Zehui Ren", "Chong Ruan", "Zhangli Sha", "Zhihong Shao", "Junxiao Song", "Xuecheng Su", "Jingxiang Sun", "Yaofeng Sun", "Minghui Tang", "Bingxuan Wang", "Peiyi Wang", "Shiyu Wang", "Yaohui Wang", "Yongji Wang", "Tong Wu", "Y. Wu", "Xin Xie", "Zhenda Xie", "Ziwei Xie", "Yiliang Xiong", "Hanwei Xu", "R. X. Xu", "Yanhong Xu", "Dejian Yang", "Yuxiang You", "Shuiping Yu", "Xingkai Yu", "B. Zhang", "Haowei Zhang", "Lecong Zhang", "Liyue Zhang", "Mingchuan Zhang", "Minghua Zhang", "Wentao Zhang", "Yichao Zhang", "Chenggang Zhao", "Yao Zhao", "Shangyan Zhou", "Shunfeng Zhou", "Qihao Zhu", "Yuheng Zou"]
year: 2024
doi: "10.48550/arxiv.2401.02954"
doi_type: arxiv-repository-doi
arxiv: "2401.02954v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2401.02954"
latest_url: "https://arxiv.org/abs/2401.02954"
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
categories: ["cs.CL", "cs.AI", "cs.LG"]
primary_category: "cs.CL"
crossref_key: "2401.02954"
crossref_found_in: ["external:web"]
crossref_role: agent-triage-not-evidence
author_metadata_quirk: true
crossref_papers_json_sha256: "48c72709d693aba2dd1365e0c05475c58df84a86191ea8492cf1231163b63ea7"
crossref_subset_sha256: "cc0e7207f84b2d6e57dfb5faaa2eddf2f49813407e12bd8f4ef5b0aa513c945d"
arxiv_api_bytes_sha256: "de5a349a50a7090db37844c0b36d7fe28ee4ea7c77a1966f60094be9933e6760"
datacite_json_sha256: "2f4c9d0ed8db0fa25f93c96db5f6adfc113978427a7a7590cd24f7237c65183e"
arxiv_abs_html_sha256: "61cd2edd64cb84bfa7002ab2e4c0d7253b3568a2ab23603a118fc157d5e0f19c"
metadata_verified_on: 2026-10-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-crossref-small-to-large-20261015
crossref_source: "[[syntheses/crossref-small-to-large-20261015/SYN-SMALL-SCALE-PREDICTS-LARGE-LM-20261015|Small-to-large crossref synthesis, 2026-10-15]]"
tags: [paper, external-literature, crossref-small-to-large-20261015, metadata-only]
---

# DeepSeek LLM: Scaling Open-Source Language Models with Longtermism

> **Verification boundary:** identity, ordered listed authors, year, current version and landing page were
> re-derived from the retrieved official arXiv export-API bytes and DataCite bytes, with the live abstract page
> captured for the version label. The nominating cross-reference is **first-party**: a 2026-10-15 research-crossref
> run (agent readers screened a web search and checked each identity against the arXiv API; host-validated), not
> an outside author's list; its fields remain triage, not evidence. The paper text, tables, figures, methods and
> results have **not** been audited for this note. Repository DOI establishes no journal publication and no peer review.

## Record status

- **Active arXiv record** (no withdrawal statement in the retrieved API comment or live abstract page).
- Positive-evidence eligibility: **not assessed**. Scientific claim eligibility: **not assessed**.
- Author metadata quirk: official API author list contains name fragment(s) [' DeepSeek-AI', ' :']; the listed order cannot be rendered unambiguously as a citation author list. DataCite lists the same ordered creators, so identity holds; the list above reproduces the official API bytes.

## Crossref triage (NOT verified by this note)

- `Crossref: small-to-large 2026-10-15`; papers.json entry 40; out_external.json entry 28; found in: external:web; crossref identity check by the agent reader: arXiv API abstract
- `Crossref: small-to-large 2026-10-15` categories (agent-assigned): C1, C3
- `Crossref: small-to-large 2026-10-15` disposition (agent-assigned): direct
- `Crossref: small-to-large 2026-10-15` transfer result (agent-assigned): holds
- `Crossref: small-to-large 2026-10-15` small setting (verbatim): small-scale scaling-law and hyperparameter studies
- `Crossref: small-to-large 2026-10-15` large target (verbatim): DeepSeek LLM 7B and 67B
- `Crossref: small-to-large 2026-10-15` finding (verbatim): DeepSeek re-studies scaling laws (incl. hyperparameters and model/data allocation) at small scale and uses them to guide 7B and 67B training.

These fields are frozen first-party triage drafted by agent readers from abstracts, reproduced for
provenance. They are not independently extracted paper findings, and no experiment was reproduced.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2401.02954
- Versioned PDF: https://arxiv.org/pdf/2401.02954v1
- Official export API batch bytes: `.cache/crossref-small-to-large-20261015/arxiv/batch-01.xml` (SHA-256 `de5a349a50a7090db37844c0b36d7fe28ee4ea7c77a1966f60094be9933e6760`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2401.02954 (captured bytes SHA-256 `2f4c9d0ed8db0fa25f93c96db5f6adfc113978427a7a7590cd24f7237c65183e`)
- Frozen crossref list: `attachments/crossref-small-to-large-20261015/papers.json` SHA-256 `48c72709d693aba2dd1365e0c05475c58df84a86191ea8492cf1231163b63ea7` (entry 40); selected subset `attachments/crossref-small-to-large-20261015/selected-not-in-vault.json` SHA-256 `cc0e7207f84b2d6e57dfb5faaa2eddf2f49813407e12bd8f4ef5b0aa513c945d`
- Frozen external-screen output: `attachments/crossref-small-to-large-20261015/out_external.json` SHA-256 `edd06df548b30b720b47e3465f47dbd621a0770aeda2c5e1b6671042dd42826b` (entry 28)

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

