---
type: paper
provenance: external-literature
paper_id: PPR-DOI-5E3C454D154DF3CC
title: "Checklists Are Better Than Reward Models For Aligning Language Models"
authors: ["Vijay Viswanathan", "Yanchao Sun", "Shuang Ma", "Xiang Kong", "Meng Cao", "Graham Neubig", "Tongshuang Wu"]
year: 2025
doi: "10.48550/arxiv.2507.18624"
doi_type: arxiv-repository-doi
arxiv: "2507.18624v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2507.18624"
latest_url: "https://arxiv.org/abs/2507.18624"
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
arxiv_comment: "Presented at NeurIPS 2025"
sweep_id: sweep-20261213-rl-envs
sweep_cluster: "C5: Verifiers, Rubrics & Reward Design"
short_label: "Checklists / RLCF"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "b7e47e87145f351a7a75d8e72c784c07c932475dd7b1459cb45ea08323823f11"
datacite_json_sha256: "3adbc5ae1233c5d2d23c5fb6626beba5765268a3b3f1f05eaa9d8e6d5c16b4ee"
arxiv_abs_html_sha256: "cf38dcb344c5ea8855745b51054c73bcc56f4f0a00ab9ecece8e2250647f4791"
metadata_verified_on: 2026-12-13
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261213-rl-envs
tags: [paper, external-literature, sweep-20261213-rl-envs, rl-environments, agent-evals, verifiers, metadata-only]
---

# Checklists Are Better Than Reward Models For Aligning Language Models

> **Verification boundary:** identity, ordered listed authors, year, current version (`v2`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2507.18624v2` (published 2025-07-24, updated 2025-12-01; live abs label `v2`; primary category `cs.CL`).
- **Sweep cluster:** C5: Verifiers, Rubrics & Reward Design (`Checklists / RLCF`).
- **arXiv comment:** Presented at NeurIPS 2025
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Language models must be adapted to understand and follow user instructions. Reinforcement learning is widely used to facilitate this -- typically using fixed criteria such as "helpfulness" and "harmfulness". In our work, we instead propose using flexible, instruction-specific criteria as a means of broadening the impact that reinforcement learning can have in eliciting instruction following. We propose "Reinforcement Learning from Checklist Feedback" (RLCF). From instructions, we extract checklists and evaluate how well responses satisfy each item - using both AI judges and specialized verifier programs - then combine these scores to compute rewards for RL. We compare RLCF with other alignment methods applied to a strong instruction following model (Qwen2.5-7B-Instruct) on five widely-studied benchmarks -- RLCF is the only method to improve performance on every benchmark, including a 4-point boost in hard satisfaction rate on FollowBench, a 6-point increase on InFoBench, and a 3-point rise in win rate on Arena-Hard. These results establish checklist feedback as a key tool for improving language models' support of queries that express a multitude of needs.

## Triage summary (abstract-level; NOT full-text audited)

- Hybrid programmatic + LLM-judge instruction-specific checklists outperforming monolithic reward models.
- **Collection index:** [[papers/sweep-20261213-rl-envs/README|RL Tasks, Environments, Verifiers & Evals Sweep (2024–2026)]]
- **Sweep synthesis:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]]
