---
type: paper
provenance: external-literature
paper_id: PPR-DOI-5D2E46A6B6E0F40A
title: "Tulu 3: Pushing Frontiers in Open Language Model Post-Training"
authors: ["Nathan Lambert", "Jacob Morrison", "Valentina Pyatkin", "Shengyi Huang", "Hamish Ivison", "Faeze Brahman", "Lester James V. Miranda", "Alisa Liu", "Nouha Dziri", "Shane Lyu", "Yuling Gu", "Saumya Malik", "Victoria Graf", "Jena D. Hwang", "Jiangjiang Yang", "Ronan Le Bras", "Oyvind Tafjord", "Chris Wilhelm", "Luca Soldaini", "Noah A. Smith", "Yizhong Wang", "Pradeep Dasigi", "Hannaneh Hajishirzi"]
year: 2024
doi: "10.48550/arxiv.2411.15124"
doi_type: arxiv-repository-doi
arxiv: "2411.15124v5"
arxiv_version: v5
url: "https://doi.org/10.48550/arxiv.2411.15124"
latest_url: "https://arxiv.org/abs/2411.15124"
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
arxiv_comment: "Added Tulu 3 405B results and additional analyses"
sweep_id: sweep-20261213-rl-envs
sweep_cluster: "C4: Env Infrastructure, RLVR Stacks & World Models"
short_label: "Tulu 3 (RLVR)"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "b7e47e87145f351a7a75d8e72c784c07c932475dd7b1459cb45ea08323823f11"
datacite_json_sha256: "b881f54c7c23ce381c70ceea34d215330d2ae7b3394859503f5ad4902dea97f6"
arxiv_abs_html_sha256: "d23d77768430bc34d4500f69794a0368aa1246c39be5429d491aa740483ca188"
metadata_verified_on: 2026-12-13
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261213-rl-envs
tags: [paper, external-literature, sweep-20261213-rl-envs, rl-environments, agent-evals, verifiers, metadata-only]
---

# Tulu 3: Pushing Frontiers in Open Language Model Post-Training

> **Verification boundary:** identity, ordered listed authors, year, current version (`v5`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2411.15124v5` (published 2024-11-22, updated 2025-04-14; live abs label `v5`; primary category `cs.CL`).
- **Sweep cluster:** C4: Env Infrastructure, RLVR Stacks & World Models (`Tulu 3 (RLVR)`).
- **arXiv comment:** Added Tulu 3 405B results and additional analyses
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Language model post-training is applied to refine behaviors and unlock new skills across a wide range of recent language models, but open recipes for applying these techniques lag behind proprietary ones. The underlying training data and recipes for post-training are simultaneously the most important pieces of the puzzle and the portion with the least transparency. To bridge this gap, we introduce Tulu 3, a family of fully-open state-of-the-art post-trained models, alongside its data, code, and training recipes, serving as a comprehensive guide for modern post-training techniques. Tulu 3, which builds on Llama 3.1 base models, achieves results surpassing the instruct versions of Llama 3.1, Qwen 2.5, Mistral, and even closed models such as GPT-4o-mini and Claude 3.5-Haiku. The training algorithms for our models include supervised finetuning (SFT), Direct Preference Optimization (DPO), and a novel method we call Reinforcement Learning with Verifiable Rewards (RLVR). With Tulu 3, we introduce a multi-task evaluation scheme for post-training recipes with development and unseen evaluations, standard benchmark implementations, and substantial decontamination of existing open datasets on said benchmarks. We conclude with analysis and discussion of training methods that did not reliably improve performance. In addition to the Tulu 3 model weights and demo, we release the complete recipe -- including datasets for diverse core skills, a robust toolkit for data curation and evaluation, the training code and infrastructure, and, most importantly, a detailed report for reproducing and further adapting the Tulu 3 approach to more domains.

## Triage summary (abstract-level; NOT full-text audited)

- Formalizes Reinforcement Learning with Verifiable Rewards (RLVR) using deterministic math, code, and IFEval verifiers.
- **Collection index:** [[papers/sweep-20261213-rl-envs/README|RL Tasks, Environments, Verifiers & Evals Sweep (2024–2026)]]
- **Sweep synthesis:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]]
