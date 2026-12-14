---
type: paper
provenance: external-literature
paper_id: PPR-DOI-9D3C48D23A6A30DF
title: "SWE-RL: Advancing LLM Reasoning via Reinforcement Learning on Open Software Evolution"
authors: ["Yuxiang Wei", "Olivier Duchenne", "Jade Copet", "Quentin Carbonneaux", "Lingming Zhang", "Daniel Fried", "Gabriel Synnaeve", "Rishabh Singh", "Sida I. Wang"]
year: 2025
doi: "10.48550/arxiv.2502.18449"
doi_type: arxiv-repository-doi
arxiv: "2502.18449v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2502.18449"
latest_url: "https://arxiv.org/abs/2502.18449"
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
categories: ["cs.SE", "cs.AI", "cs.CL"]
primary_category: "cs.SE"
arxiv_comment: "Accepted to NeurIPS 2025 Main Track"
sweep_id: sweep-20261213-rl-envs
sweep_cluster: "C2: Coding & SWE RL Environment Scaling"
short_label: "SWE-RL"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "2546986752e81db6292a12730cd5cac5abe32b7aa937247aa74c5590ec698439"
datacite_json_sha256: "ee9b887e7cc424c328161807157f11b2baec4dde99f4335ce7d913ad1a1c4990"
arxiv_abs_html_sha256: "bce2ddbf0a2641d0ddf4d47dd1c205c943f4da99e21276d848bb45ec1703dea3"
metadata_verified_on: 2026-12-13
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261213-rl-envs
tags: [paper, external-literature, sweep-20261213-rl-envs, rl-environments, agent-evals, verifiers, metadata-only]
---

# SWE-RL: Advancing LLM Reasoning via Reinforcement Learning on Open Software Evolution

> **Verification boundary:** identity, ordered listed authors, year, current version (`v2`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2502.18449v2` (published 2025-02-25, updated 2025-12-01; live abs label `v2`; primary category `cs.SE`).
- **Sweep cluster:** C2: Coding & SWE RL Environment Scaling (`SWE-RL`).
- **arXiv comment:** Accepted to NeurIPS 2025 Main Track
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

The recent DeepSeek-R1 release has demonstrated the immense potential of reinforcement learning (RL) in enhancing the general reasoning capabilities of large language models (LLMs). While DeepSeek-R1 and other follow-up work primarily focus on applying RL to competitive coding and math problems, this paper introduces SWE-RL, the first approach to scale RL-based LLM reasoning for real-world software engineering. Leveraging a lightweight rule-based reward (e.g., the similarity score between ground-truth and LLM-generated solutions), SWE-RL enables LLMs to autonomously recover a developer's reasoning processes and solutions by learning from extensive open-source software evolution data -- the record of a software's entire lifecycle, including its code snapshots, code changes, and events such as issues and pull requests. Trained on top of Llama 3, our resulting reasoning model, Llama3-SWE-RL-70B, achieves a 41.0% solve rate on SWE-bench Verified -- a human-verified collection of real-world GitHub issues. To our knowledge, this is the best performance reported for medium-sized (<100B) LLMs to date, even comparable to leading proprietary LLMs like GPT-4o. Surprisingly, despite performing RL solely on software evolution data, Llama3-SWE-RL has even emerged with generalized reasoning skills. For example, it shows improved results on five out-of-domain tasks, namely, function coding, library use, code reasoning, mathematics, and general language understanding, whereas a supervised-finetuning baseline even leads to performance degradation on average. Overall, SWE-RL opens up a new direction to improve the reasoning capabilities of LLMs through reinforcement learning on massive software engineering data.

## Triage summary (abstract-level; NOT full-text audited)

- Scales software RL over open software evolution histories using lightweight rule-based patch-similarity rewards.
- **Collection index:** [[papers/sweep-20261213-rl-envs/README|RL Tasks, Environments, Verifiers & Evals Sweep (2024–2026)]]
- **Sweep synthesis:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]]
