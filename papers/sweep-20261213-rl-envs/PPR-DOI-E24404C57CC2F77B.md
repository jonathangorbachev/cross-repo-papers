---
type: paper
provenance: external-literature
paper_id: PPR-DOI-E24404C57CC2F77B
title: "CodeContests+: High-Quality Test Case Generation for Competitive Programming"
authors: ["Zihan Wang", "Siyao Liu", "Yang Sun", "Hongyan Li", "Kai Shen"]
year: 2025
doi: "10.48550/arxiv.2506.05817"
doi_type: arxiv-repository-doi
arxiv: "2506.05817v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2506.05817"
latest_url: "https://arxiv.org/abs/2506.05817"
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
categories: ["cs.SE", "cs.CL"]
primary_category: "cs.SE"
arxiv_comment: "28 pages, 7 figures"
sweep_id: sweep-20261213-rl-envs
sweep_cluster: "C5: Verifiers, Rubrics & Reward Design"
short_label: "CodeContests+"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "3f2b30895426954f6b341df8ed9b92cbe3c4cf462e3b28287ed20db235b471d7"
datacite_json_sha256: "68e4d6fbe55405b76173cd1cce106293f34a7a6fb0f71bd03e4f728d58717c0f"
arxiv_abs_html_sha256: "818f08368bc25068fc7eb99a958cd781a94a6afcd04e174fec4042a190dfb499"
metadata_verified_on: 2026-12-13
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261213-rl-envs
tags: [paper, external-literature, sweep-20261213-rl-envs, rl-environments, agent-evals, verifiers, metadata-only]
---

# CodeContests+: High-Quality Test Case Generation for Competitive Programming

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2506.05817v1` (published 2025-06-06, updated 2025-06-06; live abs label `v1`; primary category `cs.SE`).
- **Sweep cluster:** C5: Verifiers, Rubrics & Reward Design (`CodeContests+`).
- **arXiv comment:** 28 pages, 7 figures
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Competitive programming, due to its high reasoning difficulty and precise correctness feedback, has become a key task for both training and evaluating the reasoning capabilities of large language models (LLMs). However, while a large amount of public problem data, such as problem statements and solutions, is available, the test cases of these problems are often difficult to obtain. Therefore, test case generation is a necessary task for building large-scale datasets, and the quality of the test cases directly determines the accuracy of the evaluation. In this paper, we introduce an LLM-based agent system that creates high-quality test cases for competitive programming problems. We apply this system to the CodeContests dataset and propose a new version with improved test cases, named CodeContests+. We evaluated the quality of test cases in CodeContestsPlus. First, we used 1.72 million submissions with pass/fail labels to examine the accuracy of these test cases in evaluation. The results indicated that CodeContests+ achieves significantly higher accuracy than CodeContests, particularly with a notably higher True Positive Rate (TPR). Subsequently, our experiments in LLM Reinforcement Learning (RL) further confirmed that improvements in test case quality yield considerable advantages for RL.

## Triage summary (abstract-level; NOT full-text audited)

- Generator-validator multi-agent pipeline synthesizing and auditing competitive programming tests for higher TPR/TNR.
- **Collection index:** [[papers/sweep-20261213-rl-envs/README|RL Tasks, Environments, Verifiers & Evals Sweep (2024–2026)]]
- **Sweep synthesis:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]]
