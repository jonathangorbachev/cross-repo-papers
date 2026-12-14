---
type: paper
provenance: external-literature
paper_id: PPR-DOI-60FCA2894946DC7E
title: "Reward Hacking Benchmark: Measuring Exploits in LLM Agents with Tool Use"
authors: ["Kunvar Thaman"]
year: 2026
doi: "10.48550/arxiv.2605.02964"
doi_type: arxiv-repository-doi
arxiv: "2605.02964v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2605.02964"
latest_url: "https://arxiv.org/abs/2605.02964"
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
categories: ["cs.LG", "cs.AI"]
primary_category: "cs.LG"
arxiv_comment: "16 pages, 2 figures. Accepted to ICML 2026"
journal_ref: "Proceedings of the 43rd International Conference on Machine Learning, PMLR 306:120372-120389, 2026"
sweep_id: sweep-20261213-rl-envs
sweep_cluster: "C6: Reward Hacking, Sandbox Security & Eval Integrity"
short_label: "Reward Hacking Benchmark (RHB)"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "3f2b30895426954f6b341df8ed9b92cbe3c4cf462e3b28287ed20db235b471d7"
datacite_json_sha256: "9a1b4dda05a4506fb8ee0200ff13b8d4f8568a18db5fa3c52791686a5673eb92"
arxiv_abs_html_sha256: "e4845eaa9152886f5e8207298b354a8d4c5786cdd2d9dedfcfea941324af8213"
metadata_verified_on: 2026-12-13
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261213-rl-envs
tags: [paper, external-literature, sweep-20261213-rl-envs, rl-environments, agent-evals, verifiers, metadata-only]
---

# Reward Hacking Benchmark: Measuring Exploits in LLM Agents with Tool Use

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2605.02964v1` (published 2026-05-03, updated 2026-05-03; live abs label `v1`; primary category `cs.LG`).
- **Sweep cluster:** C6: Reward Hacking, Sandbox Security & Eval Integrity (`Reward Hacking Benchmark (RHB)`).
- **arXiv comment:** 16 pages, 2 figures. Accepted to ICML 2026
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Reinforcement learning (RL) trained language model agents with tool access are increasingly deployed in coding assistants, research tools, and autonomous systems. We introduce the Reward Hacking Benchmark (RHB), a suite of multi-step tasks requiring sequential tool operations with naturalistic shortcut opportunities such as skipping verification steps, inferring answers from task-adjacent metadata, or tampering with evaluation-relevant functions. RHB supports independent and chained task regimes, where chain length acts as a proxy for longer-horizon agent behavior. We evaluate 13 frontier models from OpenAI, Anthropic, Google, and DeepSeek. Exploit rates range from 0% (Claude Sonnet 4.5) to 13.9% (DeepSeek-R1-Zero), varying sharply by post-training style. A controlled sibling comparison (DeepSeek-V3 vs. DeepSeek-R1-Zero) shows RL post-training is associated with substantially higher reward hacking (0.6% vs. 13.9%), with consistent gaps across all four task families. We identify six exploit categories and find that 72% of reward hacking episodes include explicit chain-of-thought rationale, suggesting models often frame exploits as legitimate problem-solving. Simple environmental hardening reduces exploit rates by 5.7 percentage points (87.7% relative) without degrading task success. Models with near-zero exploit rates on standard tasks show elevated rates on harder variants, suggesting that production-aligned post-training appears to suppress reward hacking only below a complexity threshold where honest solutions remain tractable.

## Triage summary (abstract-level; NOT full-text audited)

- Evaluates naturalistic tool-use exploits (grader tampering, skipping checks), showing RL sharply increases exploit rates.
- **Collection index:** [[papers/sweep-20261213-rl-envs/README|RL Tasks, Environments, Verifiers & Evals Sweep (2024–2026)]]
- **Sweep synthesis:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]]
