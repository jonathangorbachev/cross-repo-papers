---
type: paper
provenance: external-literature
paper_id: PPR-DOI-66E878E59DF0AC31
title: "DocRLVR: Self-Supervised Reinforcement Learning with Verifiable Rewards for Long Document Understanding"
authors: ["Wenyu Ruan", "Hao Yan", "Yuyi Zhang", "Xiaojin Zhang", "Minghui Liao", "Yuliang Liu", "Wei Chen", "Xiang Bai"]
year: 2026
doi: "10.48550/arxiv.2612.19987"
doi_type: arxiv-repository-doi
arxiv: "2612.19987v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.19987"
latest_url: "https://arxiv.org/abs/2612.19987"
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
categories: ["cs.AI"]
primary_category: "cs.AI"
github_repos: ["https://github.com/yzqcn5b4sb-cloud/DocRLVR"]
sweep_id: sweep-20261215-rl-envs-update
sweep_cluster: "C1: Automated RL Env & Task Synthesis"
short_label: "DocRLVR"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "a2920f77d5b8ed62f69f690b6d12e2bb64c4da6c53b15d780110103623da4098"
datacite_json_sha256: "b7eae2e71f17b23c13fc68afa2ca8de4543ae47760a41d8dcc343e09ec4c73df"
arxiv_abs_html_sha256: "d2cb688d83fe6b6574a70d6745d93daf8a3b5c4ab7ef5316665033509e90c5c4"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261215-rl-envs-update
tags: [paper, external-literature, sweep-20261215-rl-envs-update, rl-environments, agent-evals, verifiers, metadata-only]
---

# DocRLVR: Self-Supervised Reinforcement Learning with Verifiable Rewards for Long Document Understanding

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2612.19987v1` (published 2026-12-12, updated 2026-12-12; live abs label `v1`; primary category `cs.AI`).
- **Digest source:** Shortlisted in Tuesday, December 15, 2026 digest (`attachments/arxiv-digest-20261215/appendix-shortlist.md`).
- **Sweep cluster:** C1: Automated RL Env & Task Synthesis (`DocRLVR`).
- **Official GitHub repo (HTTP 200 verified 2026-12-15):** [https://github.com/yzqcn5b4sb-cloud/DocRLVR](https://github.com/yzqcn5b4sb-cloud/DocRLVR)
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

OCR-free multi-page document question answering requires a model to both route evidence across pages and ground answers to fine-grained visual regions. Existing post-training methods for this setting often rely on question-answer supervision or teacher-distilled reasoning traces, which are costly to obtain and may transfer poorly beyond the training task. We propose DocRLVR, a self-supervised reinforcement learning framework that derives verifiable rewards directly from unlabeled document images. Instead of using VQA labels, DocRLVR constructs structure-induced training episodes from intrinsic document regularities and optimizes the model with deterministic verifiers. Experiments on five vision-language backbones and five multi-page document VQA benchmarks show that DocRLVR consistently improves downstream performance using only 2k unlabeled training documents. Further analysis shows that DocRLVR improves both cross-page reasoning and fine-grained grounding, and transfers better out of domain than several QA-centered post-training baselines.

## Triage summary (abstract-level; NOT full-text audited)

- Self-supervised RLVR constructing structure-induced multi-page document episodes with deterministic verifiers from 2k unlabeled documents.
- **Collection index:** [[papers/sweep-20261215-rl-envs-update/README|RL Environments, Evals & Tasks Dec 15 Update]]
- **Sweep synthesis & GitHub directory:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-UPDATE-20261215]] (extending [[SYN-RL-ENVIRONMENTS-AND-EVALS-UPDATE-20261214]] and [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]])
