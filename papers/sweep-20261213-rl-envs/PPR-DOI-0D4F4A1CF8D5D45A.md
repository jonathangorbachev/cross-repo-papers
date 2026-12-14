---
type: paper
provenance: external-literature
paper_id: PPR-DOI-0D4F4A1CF8D5D45A
title: "AgentGym: Evolving Large Language Model-based Agents across Diverse Environments"
authors: ["Zhiheng Xi", "Yiwen Ding", "Wenxiang Chen", "Boyang Hong", "Honglin Guo", "Junzhe Wang", "Dingwen Yang", "Chenyang Liao", "Xin Guo", "Wei He", "Songyang Gao", "Lu Chen", "Rui Zheng", "Yicheng Zou", "Tao Gui", "Qi Zhang", "Xipeng Qiu", "Xuanjing Huang", "Zuxuan Wu", "Yu-Gang Jiang"]
year: 2024
doi: "10.48550/arxiv.2406.04151"
doi_type: arxiv-repository-doi
arxiv: "2406.04151v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2406.04151"
latest_url: "https://arxiv.org/abs/2406.04151"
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
categories: ["cs.AI", "cs.CL"]
primary_category: "cs.AI"
arxiv_comment: "Project site: https://agentgym.github.io"
sweep_id: sweep-20261213-rl-envs
sweep_cluster: "C1: Automated RL Env & Task Synthesis"
short_label: "AgentGym"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "2546986752e81db6292a12730cd5cac5abe32b7aa937247aa74c5590ec698439"
datacite_json_sha256: "8590830c8c13219eaf694790d4333aa31ae9cca9ba520dfafcd64f54271d5a64"
arxiv_abs_html_sha256: "b211bb7cf7c5f60aeeec4e32853bd7595b7df0ee608b8c80562a47b518d797ec"
metadata_verified_on: 2026-12-13
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261213-rl-envs
tags: [paper, external-literature, sweep-20261213-rl-envs, rl-environments, agent-evals, verifiers, metadata-only]
---

# AgentGym: Evolving Large Language Model-based Agents across Diverse Environments

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2406.04151v1` (published 2024-06-06, updated 2024-06-06; live abs label `v1`; primary category `cs.AI`).
- **Sweep cluster:** C1: Automated RL Env & Task Synthesis (`AgentGym`).
- **arXiv comment:** Project site: https://agentgym.github.io
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Building generalist agents that can handle diverse tasks and evolve themselves across different environments is a long-term goal in the AI community. Large language models (LLMs) are considered a promising foundation to build such agents due to their generalized capabilities. Current approaches either have LLM-based agents imitate expert-provided trajectories step-by-step, requiring human supervision, which is hard to scale and limits environmental exploration; or they let agents explore and learn in isolated environments, resulting in specialist agents with limited generalization. In this paper, we take the first step towards building generally-capable LLM-based agents with self-evolution ability. We identify a trinity of ingredients: 1) diverse environments for agent exploration and learning, 2) a trajectory set to equip agents with basic capabilities and prior knowledge, and 3) an effective and scalable evolution method. We propose AgentGym, a new framework featuring a variety of environments and tasks for broad, real-time, uni-format, and concurrent agent exploration. AgentGym also includes a database with expanded instructions, a benchmark suite, and high-quality trajectories across environments. Next, we propose a novel method, AgentEvol, to investigate the potential of agent self-evolution beyond previously seen data across tasks and environments. Experimental results show that the evolved agents can achieve results comparable to SOTA models. We release the AgentGym suite, including the platform, dataset, benchmark, checkpoints, and algorithm implementations. The AgentGym suite is available on https://github.com/WooooDyy/AgentGym.

## Triage summary (abstract-level; NOT full-text audited)

- Unified HTTP/client-server multi-environment suite spanning web, coding, SQL, embodied, and text-game tasks.
- **Collection index:** [[papers/sweep-20261213-rl-envs/README|RL Tasks, Environments, Verifiers & Evals Sweep (2024–2026)]]
- **Sweep synthesis:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]]
