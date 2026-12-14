---
type: paper
provenance: external-literature
paper_id: PPR-DOI-42615E58FF8B4BB1
title: "HLE-Verified: A Systematic Verification and Structured Revision of Humanity's Last Exam"
authors: ["Weiqi Zhai", "Zhihai Wang", "Jinghang Wang", "Boyu Yang", "Xiaogang Li", "Xander Xu", "Bohan Wang", "Peng Wang", "Xingzhe Wu", "Anfeng Li", "Qiyuan Feng", "Yuhao Zhou", "Taolin Han", "Wenjie Luo", "Yiyuan Li", "Xiang Zheng", "Yaxuan Wang", "Ruixiang Luo", "Guojie Lin", "Peiyao Xiao", "Chengliang Xu", "Ben Wang", "Zeyu Wang", "Zichao Chen", "Jianan Ye", "Yijie Hu", "Jialong Chen", "Zongwen Shen", "Yuliang Xu", "An Yang", "Bowen Yu", "Dayiheng Liu", "Junyang Lin", "Hu Wei", "Que Shen", "Bing Zhao"]
year: 2026
doi: "10.48550/arxiv.2602.13964"
doi_type: arxiv-repository-doi
arxiv: "2602.13964v4"
arxiv_version: v4
url: "https://doi.org/10.48550/arxiv.2602.13964"
latest_url: "https://arxiv.org/abs/2602.13964"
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
arxiv_comment: "14 pages, 10 figures"
sweep_id: sweep-20261213-rl-envs
sweep_cluster: "C7: Benchmark & Task Engineering Methodology"
short_label: "HLE-Verified"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "e54f02d2b4d2a08af1ff975062101658763a96b9525e201437bae2786145d2b2"
datacite_json_sha256: "63c3bb63bb20c69cd8abde1f103980fad55879abd3fc85c4cae3d42f625e1a42"
arxiv_abs_html_sha256: "328efbe47b419d11b760173f8c1c9ce1e3fd8cb61ece1f03662d07a8e0507e7d"
metadata_verified_on: 2026-12-13
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261213-rl-envs
tags: [paper, external-literature, sweep-20261213-rl-envs, rl-environments, agent-evals, verifiers, metadata-only]
---

# HLE-Verified: A Systematic Verification and Structured Revision of Humanity's Last Exam

> **Verification boundary:** identity, ordered listed authors, year, current version (`v4`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2602.13964v4` (published 2026-02-15, updated 2026-08-17; live abs label `v4`; primary category `cs.CL`).
- **Sweep cluster:** C7: Benchmark & Task Engineering Methodology (`HLE-Verified`).
- **arXiv comment:** 14 pages, 10 figures
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Humanity's Last Exam (HLE) has become a widely used benchmark for evaluating frontier large language models on challenging, multi-domain questions. However, community-led analyses have raised concerns that HLE contains a non-trivial number of noisy items, which can bias evaluation results and distort cross-model comparisons. To address this challenge, we introduce HLE-Verified, a verified and revised version of HLE with a transparent verification protocol and fine-grained error taxonomy. Our construction follows a two-stage validation-and-repair workflow resulting in a certified benchmark. In Stage I, each item undergoes binary validation of the problem and final answer through domain-expert review and model-based cross-checks, yielding 668 verified items. In Stage II, flawed but fixable items are revised under strict constraints preserving the original evaluation intent, through dual independent expert repairs, model-assisted auditing, and final adjudication, resulting in 1,143 revised-and-certified items. The remaining 689 items are released as a documented uncertain set with explicit uncertainty sources and expertise tags for future refinement. We evaluate eight state-of-the-art language models on HLE and HLE-Verified, observing an average absolute accuracy gain of 7--10 percentage points on HLE-Verified. The improvement is particularly pronounced on items where the original problem statement and/or reference answer is erroneous, with gains of 30--40 percentage points. Our analyses further reveal a strong association between model confidence and the presence of errors in the problem statement or reference answer, supporting the effectiveness of our revisions. Overall, HLE-Verified improves HLE-style evaluations by reducing annotation noise and enabling more faithful measurement of model capabilities. Data is available at: https://huggingface.co/datasets/skylenage/HLE-Verified

## Triage summary (abstract-level; NOT full-text audited)

- Systematic post-hoc audit revising HLE to remove annotation noise, ambiguity, and erroneous reference keys.
- **Collection index:** [[papers/sweep-20261213-rl-envs/README|RL Tasks, Environments, Verifiers & Evals Sweep (2024–2026)]]
- **Sweep synthesis:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]]
