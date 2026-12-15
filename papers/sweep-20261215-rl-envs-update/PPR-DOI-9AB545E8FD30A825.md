---
type: paper
provenance: external-literature
paper_id: PPR-DOI-9AB545E8FD30A825
title: "Harness-MU: A Safe, Governed, and Effective Harness for Multi-User LLM Agents"
authors: ["Wangxuan Fan", "Xiaoyu Nie", "Zhongxiang Dai"]
year: 2026
doi: "10.48550/arxiv.2606.21856"
doi_type: arxiv-repository-doi
arxiv: "2606.21856v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2606.21856"
latest_url: "https://arxiv.org/abs/2606.21856"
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
categories: ["cs.CR", "cs.AI"]
primary_category: "cs.CR"
github_repos: []
sweep_id: sweep-20261215-rl-envs-update
sweep_cluster: "C6: Reward Hacking, Sandbox Security & Eval Integrity"
short_label: "Harness-MU"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "d805875110b23d5f30e772ad76ca4df19ae7440e03f362dbedeb6b17457a4750"
datacite_json_sha256: "9350ca1e43031cc5ef847af557dd9e93a585c4c24900c98905da26f15e69763b"
arxiv_abs_html_sha256: "2d4fc91368b839b0d3f9da82e92c1f85ab4e8e5374a36c7b0bc6c23820691a9e"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261215-rl-envs-update
tags: [paper, external-literature, sweep-20261215-rl-envs-update, rl-environments, agent-evals, verifiers, metadata-only]
---

# Harness-MU: A Safe, Governed, and Effective Harness for Multi-User LLM Agents

> **Verification boundary:** identity, ordered listed authors, year, current version (`v2`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2606.21856v2` (published 2026-06-20, updated 2026-12-13; live abs label `v2`; primary category `cs.CR`).
- **Digest source:** Shortlisted in Tuesday, December 15, 2026 digest (`attachments/arxiv-digest-20261215/appendix-shortlist.md`).
- **Sweep cluster:** C6: Reward Hacking, Sandbox Security & Eval Integrity (`Harness-MU`).
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Large language model (LLM) agents in multi-user settings must enforce access permissions and resolve authority conflicts, yet single-user training leaves prompt-based safeguards vulnerable under multi-turn attacks. Our key insight is that governance constraints---who is authorized, what is restricted, and whose instructions take precedence---are deterministic runtime variables best enforced by execution hooks rather than entrusted solely to the LLM. We present \textbf{Harness-MU}, a model-agnostic, zero-tuning \underline{harness} for \underline{m}ulti-\underline{u}ser LLM agents that decouples generation from safety orchestration via resource-scoped context isolation and per-turn pre-delivery checks. Across four frontier open-weight model families on \textit{Muses-Bench}, Harness-MU eliminates observed lexical and confirmed semantic leakage across all access-control attacks while raising authorized utility to 0.999--1.000 (+3.0--20.5 percentage points) and improving conflict instruction-following accuracy by up to +18.9 percentage points. Harness-MU advances \textit{Harness Engineering}, showing that runtime infrastructure is an effective foundation for multi-principal LLM governance.

## Triage summary (abstract-level; NOT full-text audited)

- Zero-tuning multi-user agent runtime harness enforcing deterministic resource-scoped isolation and pre-delivery hooks on Muses-Bench.
- **Collection index:** [[papers/sweep-20261215-rl-envs-update/README|RL Environments, Evals & Tasks Dec 15 Update]]
- **Sweep synthesis & GitHub directory:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-UPDATE-20261215]] (extending [[SYN-RL-ENVIRONMENTS-AND-EVALS-UPDATE-20261214]] and [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]])
