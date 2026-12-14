---
type: paper
provenance: external-literature
paper_id: PPR-DOI-3C9493EF2F657CD9
title: "WebRL: Training LLM Web Agents via Self-Evolving Online Curriculum Reinforcement Learning"
authors: ["Zehan Qi", "Xiao Liu", "Iat Long Iong", "Hanyu Lai", "Xueqiao Sun", "Wenyi Zhao", "Yu Yang", "Xinyue Yang", "Jiadai Sun", "Shuntian Yao", "Tianjie Zhang", "Wei Xu", "Jie Tang", "Yuxiao Dong"]
year: 2024
doi: "10.48550/arxiv.2411.02337"
doi_type: arxiv-repository-doi
arxiv: "2411.02337v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2411.02337"
latest_url: "https://arxiv.org/abs/2411.02337"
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
arxiv_comment: "Published as a conference paper at ICLR 2025"
sweep_id: sweep-20261213-rl-envs
sweep_cluster: "C1: Automated RL Env & Task Synthesis"
short_label: "WebRL"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "2546986752e81db6292a12730cd5cac5abe32b7aa937247aa74c5590ec698439"
datacite_json_sha256: "b32cfd652f51793efff812ec079e757daab0cb834ed019708e7935197ee7dcdc"
arxiv_abs_html_sha256: "857649f7c75120edf751438af35c3df8bf9323225105ebd7a2cbe61da3d6014a"
metadata_verified_on: 2026-12-13
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261213-rl-envs
tags: [paper, external-literature, sweep-20261213-rl-envs, rl-environments, agent-evals, verifiers, metadata-only]
---

# WebRL: Training LLM Web Agents via Self-Evolving Online Curriculum Reinforcement Learning

> **Verification boundary:** identity, ordered listed authors, year, current version (`v3`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2411.02337v3` (published 2024-11-04, updated 2025-01-27; live abs label `v3`; primary category `cs.CL`).
- **Sweep cluster:** C1: Automated RL Env & Task Synthesis (`WebRL`).
- **arXiv comment:** Published as a conference paper at ICLR 2025
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Large language models (LLMs) have shown remarkable potential as autonomous agents, particularly in web-based tasks. However, existing LLM web agents heavily rely on expensive proprietary LLM APIs, while open LLMs lack the necessary decision-making capabilities. This paper introduces WebRL, a self-evolving online curriculum reinforcement learning framework designed to train high-performance web agents using open LLMs. WebRL addresses three key challenges in building LLM web agents, including the scarcity of training tasks, sparse feedback signals, and policy distribution drift in online learning. Specifically, WebRL incorporates 1) a self-evolving curriculum that generates new tasks from unsuccessful attempts, 2) a robust outcome-supervised reward model (ORM), and 3) adaptive reinforcement learning strategies to ensure consistent improvements. We apply WebRL to transform open Llama-3.1 and GLM-4 models into proficient web agents. On WebArena-Lite, WebRL improves the success rate of Llama-3.1-8B from 4.8% to 42.4%, and from 6.1% to 43% for GLM-4-9B. These open models significantly surpass the performance of GPT-4-Turbo (17.6%) and GPT-4o (13.9%) and outperform previous state-of-the-art web agents trained on open LLMs (AutoWebGLM, 18.2%). Our findings demonstrate WebRL's effectiveness in bridging the gap between open and proprietary LLM-based web agents, paving the way for more accessible and powerful autonomous web interaction systems.

## Triage summary (abstract-level; NOT full-text audited)

- Self-evolving online curriculum RL for web agents generating new difficulty-calibrated tasks directly from failed trajectories.
- **Collection index:** [[papers/sweep-20261213-rl-envs/README|RL Tasks, Environments, Verifiers & Evals Sweep (2024–2026)]]
- **Sweep synthesis:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]]
