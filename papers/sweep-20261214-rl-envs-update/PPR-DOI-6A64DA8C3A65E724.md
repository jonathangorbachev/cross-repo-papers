---
type: paper
provenance: external-literature
paper_id: PPR-DOI-6A64DA8C3A65E724
title: "RSI-Compass: An Extensible Framework for Evaluating Autonomous Research, Self-Improvement, and Recursive Self-Improvement"
authors: ["Lucian Gu", "Hugo Liu", "Phoenix Yang", "Qianjun Pan", "Harold Liu", "Daniel Zhao", "Tong Li", "Bob Ye", "Cyrus Lin", "Gilfoyle Xu", "Yan Qiao", "Orleans Ou", "Kai Chen"]
year: 2026
doi: "10.48550/arxiv.2612.18769"
doi_type: arxiv-repository-doi
arxiv: "2612.18769v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.18769"
latest_url: "https://arxiv.org/abs/2612.18769"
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
github_repos: ["https://github.com/hypervolve-ai/rsi-compass"]
arxiv_comment: "tech report"
sweep_id: sweep-20261214-rl-envs-update
sweep_cluster: "C7: Benchmark & Task Engineering Methodology"
short_label: "RSI-Compass"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "6d44320c0a736ab78918e34020ee3f99891112a913aadfbb1dc2e0cbbc16cd04"
datacite_json_sha256: "91b4bbfd7910d27fcea9163f03b1e93d58c81166d2693920ffccc358ed18f5ea"
arxiv_abs_html_sha256: "d9e46d6848e0cc7e46f1d32d121ef6a5516d5753d08f9f33fe13c4ee189bc281"
metadata_verified_on: 2026-12-14
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261214-rl-envs-update
tags: [paper, external-literature, sweep-20261214-rl-envs-update, rl-environments, agent-evals, verifiers, metadata-only]
---

# RSI-Compass: An Extensible Framework for Evaluating Autonomous Research, Self-Improvement, and Recursive Self-Improvement

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2612.18769v1` (published 2026-12-11, updated 2026-12-11; live abs label `v1`; primary category `cs.AI`).
- **Sweep cluster:** C7: Benchmark & Task Engineering Methodology (`RSI-Compass`).
- **Official GitHub repo (HTTP 200 verified 2026-12-14):** [https://github.com/hypervolve-ai/rsi-compass](https://github.com/hypervolve-ai/rsi-compass)
- **arXiv comment:** tech report
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Whether an artificial intelligence (AI) system can learn from its own research experience to become a stronger researcher, and ultimately accelerate its own improvement, is one of the defining open problems of the field. As frontier agents begin executing long-horizon machine learning and scientific workflows, turning self-improvement (SI) and recursive self-improvement (RSI) from speculation into empirical science has become a central challenge. Yet existing evaluations leave a major blind spot: autonomous research benchmarks freeze the agent and grade only a single task outcome, whereas agent self-evolution benchmarks rely on short, simplified tasks that neither reflect real research complexity nor test whether gains transfer or compound. We introduce RSI-Compass, an open, extensible evaluation framework and benchmark suite for measuring autonomous research, self-improvement, and recursive self-improvement under leakage-free controls. Evaluating six frontier research systems and three distinct self-evolution paradigms uncovers three main findings: (i) no single frontier system dominates across AI systems and scientific discovery; (ii) outer-loop self-improvement reliably boosts long-horizon research, enabling a mid-tier agent to rival or surpass stronger static frontier systems; yet (iii) naive evolution is brittle, as aggressive updates trigger negative transfer when target models scale up and harness gains attenuate across environments. Built to be plug-and-play and algorithm-agnostic, RSI-Compass provides open tasks, verifiable containers, and a live leaderboard for researchers building and benchmarking the next generation of self-improving agents. Code: https://github.com/hypervolve-ai/rsi-compass

## Triage summary (abstract-level; NOT full-text audited)

- Extensible leakage-free benchmark suite with verifiable containers evaluating autonomous research, self-improvement, and recursive self-improvement across scaling transfer regimes.
- **Collection index:** [[papers/sweep-20261214-rl-envs-update/README|RL Environments, Evals & Tasks Dec 14 Update]]
- **Sweep synthesis & GitHub directory:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-UPDATE-20261214]] (extending [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]])
