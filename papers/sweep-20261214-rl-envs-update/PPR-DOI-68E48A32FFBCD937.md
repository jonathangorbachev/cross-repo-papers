---
type: paper
provenance: external-literature
paper_id: PPR-DOI-68E48A32FFBCD937
title: "Agent-R1: A Unified and Modular Framework for Agentic Reinforcement Learning"
authors: ["Mingyue Cheng", "Shuo Yu", "Daoyu Wang", "Qingchuan Li", "Xiaoyu Tao", "Jie Ouyang", "Yucong Luo", "Yitong Zhou", "Qi Liu", "Enhong Chen"]
year: 2025
doi: "10.48550/arxiv.2511.14460"
doi_type: arxiv-repository-doi
arxiv: "2511.14460v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2511.14460"
latest_url: "https://arxiv.org/abs/2511.14460"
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
github_repos: ["https://github.com/AgentR1/Agent-R1"]
arxiv_comment: "Accepted at the 35th ACM International Conference on Information and Knowledge Management (CIKM 2026), Rome, Italy"
journal_ref: "Proceedings of the 35th ACM International Conference on Information and Knowledge Management (CIKM 2026), pp. 9092-9096, 2026"
sweep_id: sweep-20261214-rl-envs-update
sweep_cluster: "C4: Env Infrastructure, RLVR Stacks & World Models"
short_label: "Agent-R1"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "6d44320c0a736ab78918e34020ee3f99891112a913aadfbb1dc2e0cbbc16cd04"
datacite_json_sha256: "5f42c87073fdbbe04bec6aecd3033aee3fb6bc36510985d5de06d3a1cc6cc424"
arxiv_abs_html_sha256: "af592f0c53386747682d13d2bad7098d1cf15d0e6b14924d1da5bb9f49651a00"
metadata_verified_on: 2026-12-14
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261214-rl-envs-update
tags: [paper, external-literature, sweep-20261214-rl-envs-update, rl-environments, agent-evals, verifiers, metadata-only]
---

# Agent-R1: A Unified and Modular Framework for Agentic Reinforcement Learning

> **Verification boundary:** identity, ordered listed authors, year, current version (`v3`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2511.14460v3` (published 2025-11-18, updated 2026-12-11; live abs label `v3`; primary category `cs.CL`).
- **Sweep cluster:** C4: Env Infrastructure, RLVR Stacks & World Models (`Agent-R1`).
- **Official GitHub repo (HTTP 200 verified 2026-12-14):** [https://github.com/AgentR1/Agent-R1](https://github.com/AgentR1/Agent-R1)
- **arXiv comment:** Accepted at the 35th ACM International Conference on Information and Knowledge Management (CIKM 2026), Rome, Italy
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Large language models (LLMs) have rapidly evolved from single-turn text generators into the foundation of increasingly capable agents. As these agents take on more complex reasoning, decision making, tool use, and long-horizon tasks, reinforcement learning (RL) is becoming increasingly important for shaping their behavior. This shift is especially visible in agentic RL, where models must interact with tools and environments across multiple rounds rather than produce a single standalone response. In this regime, the usual view of a trajectory as one ever-growing token sequence becomes increasingly inadequate: it makes context evolution rigid and creates representation mismatches between rollout and training. This paper presents Agent-R1, a unified and modular framework for agentic RL built around step-level trajectory representation, flexible context management, and layered interfaces for workflows, environments and optimization. The key idea is to treat each interaction step as the basic reinforcement-learning transition, while keeping the optimization layer flexible: once the interaction is modeled at the step level, the framework can support token-level credit assignment, step-level credit assignment, or other compatible designs. These design choices make the framework compatible with a range of optimization strategies rather than tying it to a single algorithm. Together, these components provide a principled, extensible, and reusable substrate for agentic RL.

## Triage summary (abstract-level; NOT full-text audited)

- Unified modular agentic RL framework modeling multi-turn tool/env interactions as step-level transitions decoupled from context management and optimization algorithms.
- **Collection index:** [[papers/sweep-20261214-rl-envs-update/README|RL Environments, Evals & Tasks Dec 14 Update]]
- **Sweep synthesis & GitHub directory:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-UPDATE-20261214]] (extending [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]])
