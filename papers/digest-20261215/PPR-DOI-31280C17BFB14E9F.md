---
type: paper
provenance: external-literature
paper_id: PPR-DOI-31280C17BFB14E9F
title: "Nex N3-266B-Base Technical Report: Scaling Human Supervision to the Full Pre-training Corpus"
authors: ["Kangjie Bao", "Xiaojie Cai", "Xintong Cai", "Jiayi Chen", "Junwei Chen", "Yu Chen", "Sikai Cheng", "Yuhao Cheng", "Jinquan Dai", "Siyuan Feng", "Bin Fu", "Dayuan Fu", "Qipeng Guo", "Zhulin Hu", "Yaxing Huang", "Shuomeng Jia", "Mohan Jiang", "Yiming Jiang", "Keyang Lei", "Hongliang Li", "Xuefeng Li", "Zhaocheng Li", "Yaling Liang", "Dingyi Liu", "Pengfei Liu", "Xinghan Liu", "Yixiu Liu", "Pengrui Lu", "Tiantian Mi", "Yu Qiao", "Yiwei Qin", "Junhao Shi", "Runzhou Shi", "Jiadi Su", "Ning Sun", "Xiangchen Sun", "Bohao Tang", "Hanning Wang", "Keqi Wang", "Pan Wang", "Shaojing Wang", "Yishuo Wang", "Zhixin Wang", "Shenyu Wu", "Muhang Xie", "Tianze Xu", "Lyumanshan Ye", "Shun Ye", "Hongche Yu", "Junjie Yu", "Ruisong Yuan", "Jiashuo Zhang", "Lantian Zhang", "Ruihang Zhang", "Bin Zhao", "Chenyang Zhou", "Wenhong Zhu", "Zemu Zhu", "Yumin Zhuang"]
year: 2026
doi: "10.48550/arxiv.2612.19608"
doi_type: arxiv-repository-doi
arxiv: "2612.19608v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.19608"
latest_url: "https://arxiv.org/abs/2612.19608"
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
categories: ["cs.CL"]
primary_category: "cs.CL"
digest_date: 2026-12-15
digest_section: "Pre-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42"
arxiv_api_bytes_sha256: "86317e1c9a7788b050ccb4663605c9e05ed5777efce20865e0f45a432a50e882"
datacite_json_sha256: "09c38706861e7db1034fb70ee5589c46f1778056d6f6b99460b5e679e68f9aa1"
arxiv_abs_html_sha256: "68744e4d22bf475617862d1f11b43746af858f2beb7ca77bd2e273dffde0b2b4"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261215
digest_source: "[[syntheses/digest-20261215/SYN-ALL-TOPICS-ARXIV-DIGEST-20261215|December 15 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261215, metadata-only]
---

# Nex N3-266B-Base Technical Report: Scaling Human Supervision to the Full Pre-training Corpus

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

- `Digest: December 15`; ledger line 119; section: Pre-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 15` paper/priority cell (verbatim): **Nex N3-266B-Base Technical Report: Scaling Human Supervision to the Full Pre-training Corpus** · P1
- `Digest: December 15` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: December 15` finding cell (verbatim): Training N3-266B-Base (266B total, 13B active parameters) from scratch on 15.8T tokens using agentic meta-loop verification across 4,000+ datasets, the report finds an average of 80.63 on 17 contamination-screened prompted benchmarks (comparable to Hy4-Flash-Base at 80.47 and ahead of DeepSeek-V4-Flash-Base at 80.05 and MiMo-V2.5-Base at 79.17) and a lead after identical one-epoch Tiny-SFT on 18 general benchmarks (76.30 vs. 74.11 for Hy4-Flash-Base) and five of six agentic benchmarks. Controlled ablations show data and optimizer decisions fail to transfer naively: concentrating 164M target tokens into 20B vs. 200B training tokens boosts SimpleQA LLM-judge accuracy from 71.7% to 74.6%, restricting Muon to FFN layers costs roughly 10% extra tokens on pilot-40B-A3B vs. 30% or more on pilot-266B-A13B from 200B tokens onward, and CSA phase vulnerability reaches 28.91 pp on NIAH-P (73.58% mean) while staying at most 0.70 pp on RULER and 0.22 pp on AIME 2026. ([full text](https://arxiv.org/pdf/2612.19608v1))
- `Digest: December 15` relevance and boundary cell (verbatim): Directly relevant to pre-training data engineering, optimizer scaling, and base-model evaluation because it pairs end-to-end pipeline verification with contamination detection and shows switching between few-shot and zero-shot prompting flips the top-ranked model on 14 of 15 benchmarks. Boundaries include single-run frontier training, log-perplexity sensitivity to tokenizers and mixtures (weaker on untargeted news and fiction), formal-proof comparisons against vendor post-trained models, and omission of Sections 3.1.2 (in part)–8, References, Appendices A–B.2 (in part), B.3 (Table 19 onward), and C in the provided excerpt. ([full text](https://arxiv.org/pdf/2612.19608v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Prompted and Tiny-SFT benchmark comparison against frontier base models — 80.63 vs. 80.47 prompted; 76.30 vs. 74.11 Tiny-SFT general; leads 5/6 agentic (p. 1): "N3-266B-Base achieves an average score of 80.63 across 17 screened benchmarks, on par with Hy4-Flash-Base (80.47). After the same lightweight SFT, it leads across 18 general benchmarks (76.30 vs. 74.11) and on five of six agentic benchmarks."
- Higher target-data concentration yields better recall for identical 164M target-token exposure — 74.6% vs. 71.7% LLM judge (+2.9); 54.0% vs. 49.4% exact match (+4.6) (p. 8): "The high-concentration run outperforms the low-concentration run on both metrics (Table 3): 74.6% vs. 71.7% under the LLM judge (+2.9 points) and 54.0% vs. 49.4% on exact match (+4.6 points)."
- Data-efficiency penalty of restricting Muon to FFN layers scales from ~10% to >=30% with model size — ~10% extra tokens (40B) vs. >=30% extra tokens (266B) from 200B onward (p. 8): "While the two scales look similar at 100B tokens (34% vs. 36%), from 200B onward pilot-40B-A3B needs roughly 10% more tokens whereas pilot-266B-A13B needs 30% or more."
- CSA stride-four phase vulnerability does not generalize beyond single-token NIAH-P retrieval — <=0.70 pp on RULER and 0.22 pp on AIME 2026 vs. up to 33.20 pp on NIAH-P (p. 6): "Every gap measured outside NIAH-P stays below 1 pp: at most 0.69 and 0.70 pp for the RULER macro score at 32K and 128K, and 0.22 pp on AIME 2026. In contrast, NIAH-P separates the retrieval accuracy by at most 33.20 pp."

- Boundary (search pipeline): Pages 9-46 (Sections 3.1.2-8 and Appendices A-B.2) are omitted from the provided excerpt, preventing direct inspection of per-benchmark tables, meta-loop error rates, and full training dynamics; N3-266B-Base is a single frontier training run without seed variance; Tiny-SFT evaluations on formal theorem proving compare a Tiny-SFT model against vendors' fully post-trained models rather than matched-recipe baselines.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.19608v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.19608
- Versioned PDF: https://arxiv.org/pdf/2612.19608v1
- Official export API batch bytes: `.cache/arxiv-digest-20261215/arxiv/batch-03.xml` (SHA-256 `86317e1c9a7788b050ccb4663605c9e05ed5777efce20865e0f45a432a50e882`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.19608 (captured bytes SHA-256 `09c38706861e7db1034fb70ee5589c46f1778056d6f6b99460b5e679e68f9aa1`)
- Live abstract page capture: `.cache/arxiv-digest-20261215/abs/2612.19608.html` (SHA-256 `68744e4d22bf475617862d1f11b43746af858f2beb7ca77bd2e273dffde0b2b4`)
- Frozen digest artifact: `attachments/arxiv-digest-20261215/digest.md` SHA-256 `a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42`
- Digest ledger line: 119

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
