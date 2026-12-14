---
type: paper
provenance: external-literature
paper_id: PPR-DOI-8294CA3F56DCC34F
title: "Absolute Zero: Reinforced Self-play Reasoning with Zero Data"
authors: ["Andrew Zhao", "Yiran Wu", "Yang Yue", "Tong Wu", "Quentin Xu", "Yang Yue", "Matthieu Lin", "Shenzhi Wang", "Qingyun Wu", "Zilong Zheng", "Gao Huang"]
year: 2025
doi: "10.48550/arxiv.2505.03335"
doi_type: arxiv-repository-doi
arxiv: "2505.03335v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2505.03335"
latest_url: "https://arxiv.org/abs/2505.03335"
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
categories: ["cs.LG", "cs.AI", "cs.CL"]
primary_category: "cs.LG"
sweep_id: sweep-20261213-rl-envs
sweep_cluster: "C3: Self-Play, Curriculum & UED"
short_label: "Absolute Zero (AZR)"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "2546986752e81db6292a12730cd5cac5abe32b7aa937247aa74c5590ec698439"
datacite_json_sha256: "647ee9584cce4a0fee006d4e16d3fabfb26831eed25e40f18217038e614e1a09"
arxiv_abs_html_sha256: "ce3c66d35aeacd0a62c3679d49f8c526bd3538beb74e97d7c1e62e102928d459"
metadata_verified_on: 2026-12-13
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261213-rl-envs
tags: [paper, external-literature, sweep-20261213-rl-envs, rl-environments, agent-evals, verifiers, metadata-only]
---

# Absolute Zero: Reinforced Self-play Reasoning with Zero Data

> **Verification boundary:** identity, ordered listed authors, year, current version (`v3`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2505.03335v3` (published 2025-05-06, updated 2025-10-16; live abs label `v3`; primary category `cs.LG`).
- **Sweep cluster:** C3: Self-Play, Curriculum & UED (`Absolute Zero (AZR)`).
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Reinforcement learning with verifiable rewards (RLVR) has shown promise in enhancing the reasoning capabilities of large language models by learning directly from outcome-based rewards. Recent RLVR works that operate under the zero setting avoid supervision in labeling the reasoning process, but still depend on manually curated collections of questions and answers for training. The scarcity of high-quality, human-produced examples raises concerns about the long-term scalability of relying on human supervision, a challenge already evident in the domain of language model pretraining. Furthermore, in a hypothetical future where AI surpasses human intelligence, tasks provided by humans may offer limited learning potential for a superintelligent system. To address these concerns, we propose a new RLVR paradigm called Absolute Zero, in which a single model learns to propose tasks that maximize its own learning progress and improves reasoning by solving them, without relying on any external data. Under this paradigm, we introduce the Absolute Zero Reasoner (AZR), a system that self-evolves its training curriculum and reasoning ability by using a code executor to both validate proposed code reasoning tasks and verify answers, serving as an unified source of verifiable reward to guide open-ended yet grounded learning. Despite being trained entirely without external data, AZR achieves overall SOTA performance on coding and mathematical reasoning tasks, outperforming existing zero-setting models that rely on tens of thousands of in-domain human-curated examples. Furthermore, we demonstrate that AZR can be effectively applied across different model scales and is compatible with various model classes.

## Triage summary (abstract-level; NOT full-text audited)

- Zero-data reinforced self-play where one LLM proposes and solves code-reasoning tasks verified by a Python executor.
- **Collection index:** [[papers/sweep-20261213-rl-envs/README|RL Tasks, Environments, Verifiers & Evals Sweep (2024–2026)]]
- **Sweep synthesis:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]]
