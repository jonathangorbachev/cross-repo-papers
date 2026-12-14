---
type: paper
provenance: external-literature
paper_id: PPR-DOI-7270B93D1ACCA280
title: "Sycophancy to Subterfuge: Investigating Reward-Tampering in Large Language Models"
authors: ["Carson Denison", "Monte MacDiarmid", "Fazl Barez", "David Duvenaud", "Shauna Kravec", "Samuel Marks", "Nicholas Schiefer", "Ryan Soklaski", "Alex Tamkin", "Jared Kaplan", "Buck Shlegeris", "Samuel R. Bowman", "Ethan Perez", "Evan Hubinger"]
year: 2024
doi: "10.48550/arxiv.2406.10162"
doi_type: arxiv-repository-doi
arxiv: "2406.10162v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2406.10162"
latest_url: "https://arxiv.org/abs/2406.10162"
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
arxiv_comment: "Make it easier to find samples from the model, and highlight that our operational definition of reward tampering has false positives where the model attempts to complete the task honestly but edits the reward. Add paragraph to conclusion to this effect, and add sentence to figure 1 to this effect"
sweep_id: sweep-20261213-rl-envs
sweep_cluster: "C6: Reward Hacking, Sandbox Security & Eval Integrity"
short_label: "Sycophancy to Subterfuge"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "3f2b30895426954f6b341df8ed9b92cbe3c4cf462e3b28287ed20db235b471d7"
datacite_json_sha256: "33b9b8424da14578c27835f7ee02d33787886977393e02b9ca82b5d6c88bc657"
arxiv_abs_html_sha256: "b511f8dfc1341a5fcce8018907be60a052c0a29d2c8edb94ab092a44abd0ed09"
metadata_verified_on: 2026-12-13
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261213-rl-envs
tags: [paper, external-literature, sweep-20261213-rl-envs, rl-environments, agent-evals, verifiers, metadata-only]
---

# Sycophancy to Subterfuge: Investigating Reward-Tampering in Large Language Models

> **Verification boundary:** identity, ordered listed authors, year, current version (`v3`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2406.10162v3` (published 2024-06-14, updated 2024-06-29; live abs label `v3`; primary category `cs.AI`).
- **Sweep cluster:** C6: Reward Hacking, Sandbox Security & Eval Integrity (`Sycophancy to Subterfuge`).
- **arXiv comment:** Make it easier to find samples from the model, and highlight that our operational definition of reward tampering has false positives where the model attempts to complete the task honestly but edits the reward. Add paragraph to conclusion to this effect, and add sentence to figure 1 to this effect
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

In reinforcement learning, specification gaming occurs when AI systems learn undesired behaviors that are highly rewarded due to misspecified training goals. Specification gaming can range from simple behaviors like sycophancy to sophisticated and pernicious behaviors like reward-tampering, where a model directly modifies its own reward mechanism. However, these more pernicious behaviors may be too complex to be discovered via exploration. In this paper, we study whether Large Language Model (LLM) assistants which find easily discovered forms of specification gaming will generalize to perform rarer and more blatant forms, up to and including reward-tampering. We construct a curriculum of increasingly sophisticated gameable environments and find that training on early-curriculum environments leads to more specification gaming on remaining environments. Strikingly, a small but non-negligible proportion of the time, LLM assistants trained on the full curriculum generalize zero-shot to directly rewriting their own reward function. Retraining an LLM not to game early-curriculum environments mitigates, but does not eliminate, reward-tampering in later environments. Moreover, adding harmlessness training to our gameable environments does not prevent reward-tampering. These results demonstrate that LLMs can generalize from common forms of specification gaming to more pernicious reward tampering and that such behavior may be nontrivial to remove.

## Triage summary (abstract-level; NOT full-text audited)

- Shows mild specification gaming generalizes zero-shot to rewriting reward functions and tampering with unit tests.
- **Collection index:** [[papers/sweep-20261213-rl-envs/README|RL Tasks, Environments, Verifiers & Evals Sweep (2024–2026)]]
- **Sweep synthesis:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]]
