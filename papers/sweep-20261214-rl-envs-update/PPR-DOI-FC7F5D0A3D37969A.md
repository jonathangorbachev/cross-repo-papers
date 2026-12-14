---
type: paper
provenance: external-literature
paper_id: PPR-DOI-FC7F5D0A3D37969A
title: "ColorGUI Technical Report: A Robust Real-Device Mobile GUI Agent Built on Model-Harness Co-Evolution"
authors: ["Teng Wang", "Qiqiang Lin", "Hongjiang Chen", "Jinxiang Xia", "Jiamu Zhou", "Xiaoyun Mo", "Junjie Wu", "Jiaye Wang", "Yingyun Cui", "Heyuan Huang", "Jihong Wang", "Xiangmou Qu", "Jiaxin Yin", "Mingzhi Wang", "Jiadeng Huang", "Yin Zhao", "Haoyu Zhang", "Weiwen Liu", "Zhuosheng Zhang", "Weinan Zhang", "Xingyu Lou", "Jun Wang"]
year: 2026
doi: "10.48550/arxiv.2612.18323"
doi_type: arxiv-repository-doi
arxiv: "2612.18323v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.18323"
latest_url: "https://arxiv.org/abs/2612.18323"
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
sweep_id: sweep-20261214-rl-envs-update
sweep_cluster: "C1: Automated RL Env & Task Synthesis"
short_label: "ColorGUI"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "6d44320c0a736ab78918e34020ee3f99891112a913aadfbb1dc2e0cbbc16cd04"
datacite_json_sha256: "9df30516e3b8aeb16173e2fcbe4d9cf79fb924dd8726a9e0c5ab64c33be09c1b"
arxiv_abs_html_sha256: "6076fb72654dd8baab09292e55ae15f18e3883db3f5dbd1d6d0d842ebfb62d15"
metadata_verified_on: 2026-12-14
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261214-rl-envs-update
tags: [paper, external-literature, sweep-20261214-rl-envs-update, rl-environments, agent-evals, verifiers, metadata-only]
---

# ColorGUI Technical Report: A Robust Real-Device Mobile GUI Agent Built on Model-Harness Co-Evolution

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2612.18323v1` (published 2026-12-11, updated 2026-12-11; live abs label `v1`; primary category `cs.AI`).
- **Sweep cluster:** C1: Automated RL Env & Task Synthesis (`ColorGUI`).
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Building reliable mobile GUI agents for real-world deployment requires not only strong model capabilities but also continuous adaptation to evolving application environments and execution requirements. We present ColorGUI, a production-oriented mobile GUI agent system built on the co-evolution of the model and Harness. The Harness coordinates knowledge-conditioned planning, stepwise action generation, and asynchronous memory compression, while automated failure-driven knowledge evolution improves task execution through validated standard operating procedures (SOPs) without updating model parameters. To align training and deployment, we establish a Harness-aware data flywheel that collects real-device trajectories across more than 100 applications and continuously adapts training data to model and Harness updates. Our post-training pipeline combines decision-level offline RL, which optimizes the Operator using more than 150K training samples without additional application execution, with online RL, which jointly optimizes the Operator and Compressor through real-device rollouts on about 1.5K verifiable tasks across real applications and trace-grounded mock apps. To assess real-world capabilities and guide system evolution, we construct a user-oriented internal benchmark of 1,000 manually authored tasks across more than 80 applications, with multi-dimensional evaluation and structured failure analysis. Built on a 27B backbone, ColorGUI achieves success rates of 76.7% on our internal benchmark and 86.32% on the GUI-only split of MobileWorld without SOP assistance, outperforming all compared models and agents on both benchmarks. In a separate evaluation on 206 tasks selected through automated failure detection, SOP guidance improves success rate by 4.85 percentage points. Asynchronous dual-screenshot memory compression reduces mean step latency by 28.4%-50.2% over synchronous execution.

## Triage summary (abstract-level; NOT full-text audited)

- Real-device mobile GUI agent co-evolving model and harness via 150K offline + 1.5K verifiable real/mock-app online RL tasks and a 1,000-task multi-app benchmark.
- **Collection index:** [[papers/sweep-20261214-rl-envs-update/README|RL Environments, Evals & Tasks Dec 14 Update]]
- **Sweep synthesis & GitHub directory:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-UPDATE-20261214]] (extending [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]])
