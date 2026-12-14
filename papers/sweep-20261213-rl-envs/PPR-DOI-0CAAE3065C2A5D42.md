---
type: paper
provenance: external-literature
paper_id: PPR-DOI-0CAAE3065C2A5D42
title: "Kimi k1.5: Scaling Reinforcement Learning with LLMs"
authors: ["Kimi Team", "Angang Du", "Bofei Gao", "Bowei Xing", "Changjiu Jiang", "Cheng Chen", "Cheng Li", "Chenjun Xiao", "Chenzhuang Du", "Chonghua Liao", "Chuning Tang", "Congcong Wang", "Dehao Zhang", "Enming Yuan", "Enzhe Lu", "Fengxiang Tang", "Flood Sung", "Guangda Wei", "Guokun Lai", "Haiqing Guo", "Han Zhu", "Hao Ding", "Hao Hu", "Hao Yang", "Hao Zhang", "Haotian Yao", "Haotian Zhao", "Haoyu Lu", "Haoze Li", "Haozhen Yu", "Hongcheng Gao", "Huabin Zheng", "Huan Yuan", "Jia Chen", "Jianhang Guo", "Jianlin Su", "Jianzhou Wang", "Jie Zhao", "Jin Zhang", "Jingyuan Liu", "Junjie Yan", "Junyan Wu", "Lidong Shi", "Ling Ye", "Longhui Yu", "Mengnan Dong", "Neo Zhang", "Ningchen Ma", "Qiwei Pan", "Qucheng Gong", "Shaowei Liu", "Shengling Ma", "Shupeng Wei", "Sihan Cao", "Siying Huang", "Tao Jiang", "Weihao Gao", "Weimin Xiong", "Weiran He", "Weixiao Huang", "Weixin Xu", "Wenhao Wu", "Wenyang He", "Xianghui Wei", "Xianqing Jia", "Xingzhe Wu", "Xinran Xu", "Xinxing Zu", "Xinyu Zhou", "Xuehai Pan", "Y. Charles", "Yang Li", "Yangyang Hu", "Yangyang Liu", "Yanru Chen", "Yejie Wang", "Yibo Liu", "Yidao Qin", "Yifeng Liu", "Ying Yang", "Yiping Bao", "Yulun Du", "Yuxin Wu", "Yuzhi Wang", "Zaida Zhou", "Zhaoji Wang", "Zhaowei Li", "Zhen Zhu", "Zheng Zhang", "Zhexu Wang", "Zhilin Yang", "Zhiqi Huang", "Zihao Huang", "Ziyao Xu", "Zonghan Yang", "Zongyu Lin"]
year: 2025
doi: "10.48550/arxiv.2501.12599"
doi_type: arxiv-repository-doi
arxiv: "2501.12599v4"
arxiv_version: v4
url: "https://doi.org/10.48550/arxiv.2501.12599"
latest_url: "https://arxiv.org/abs/2501.12599"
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
categories: ["cs.AI", "cs.LG"]
primary_category: "cs.AI"
arxiv_comment: "25 pages"
sweep_id: sweep-20261213-rl-envs
sweep_cluster: "C4: Env Infrastructure, RLVR Stacks & World Models"
short_label: "Kimi k1.5"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "b7e47e87145f351a7a75d8e72c784c07c932475dd7b1459cb45ea08323823f11"
datacite_json_sha256: "2c6a853a9d602d908ea3e264c925642dbf5b65ecabb2ee088be118e06b93fa56"
arxiv_abs_html_sha256: "9b29cba5232f421ea82979a3ec4b660ffe54c6338ff23779cb66fe76e5dafd8f"
metadata_verified_on: 2026-12-13
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261213-rl-envs
tags: [paper, external-literature, sweep-20261213-rl-envs, rl-environments, agent-evals, verifiers, metadata-only]
---

# Kimi k1.5: Scaling Reinforcement Learning with LLMs

> **Verification boundary:** identity, ordered listed authors, year, current version (`v4`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2501.12599v4` (published 2025-01-22, updated 2025-06-03; live abs label `v4`; primary category `cs.AI`).
- **Sweep cluster:** C4: Env Infrastructure, RLVR Stacks & World Models (`Kimi k1.5`).
- **arXiv comment:** 25 pages
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Language model pretraining with next token prediction has proved effective for scaling compute but is limited to the amount of available training data. Scaling reinforcement learning (RL) unlocks a new axis for the continued improvement of artificial intelligence, with the promise that large language models (LLMs) can scale their training data by learning to explore with rewards. However, prior published work has not produced competitive results. In light of this, we report on the training practice of Kimi k1.5, our latest multi-modal LLM trained with RL, including its RL training techniques, multi-modal data recipes, and infrastructure optimization. Long context scaling and improved policy optimization methods are key ingredients of our approach, which establishes a simplistic, effective RL framework without relying on more complex techniques such as Monte Carlo tree search, value functions, and process reward models. Notably, our system achieves state-of-the-art reasoning performance across multiple benchmarks and modalities -- e.g., 77.5 on AIME, 96.2 on MATH 500, 94-th percentile on Codeforces, 74.9 on MathVista -- matching OpenAI's o1. Moreover, we present effective long2short methods that use long-CoT techniques to improve short-CoT models, yielding state-of-the-art short-CoT reasoning results -- e.g., 60.8 on AIME, 94.6 on MATH500, 47.3 on LiveCodeBench -- outperforming existing short-CoT models such as GPT-4o and Claude Sonnet 3.5 by a large margin (up to +550%).

## Triage summary (abstract-level; NOT full-text audited)

- Pairs verifiable rewards with explicit length reward shaping and curriculum sampling to curb CoT overthinking.
- **Collection index:** [[papers/sweep-20261213-rl-envs/README|RL Tasks, Environments, Verifiers & Evals Sweep (2024–2026)]]
- **Sweep synthesis:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]]
