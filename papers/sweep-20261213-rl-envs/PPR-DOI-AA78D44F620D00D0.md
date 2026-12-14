---
type: paper
provenance: external-literature
paper_id: PPR-DOI-AA78D44F620D00D0
title: "SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering"
authors: ["John Yang", "Carlos E. Jimenez", "Alexander Wettig", "Kilian Lieret", "Shunyu Yao", "Karthik Narasimhan", "Ofir Press"]
year: 2024
doi: "10.48550/arxiv.2405.15793"
doi_type: arxiv-repository-doi
arxiv: "2405.15793v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2405.15793"
latest_url: "https://arxiv.org/abs/2405.15793"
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
categories: ["cs.SE", "cs.AI", "cs.CL", "cs.HC", "cs.LG"]
primary_category: "cs.SE"
arxiv_comment: "Code, data, and demo available at https://swe-agent.com"
sweep_id: sweep-20261213-rl-envs
sweep_cluster: "C2: Coding & SWE RL Environment Scaling"
short_label: "SWE-agent"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "2546986752e81db6292a12730cd5cac5abe32b7aa937247aa74c5590ec698439"
datacite_json_sha256: "43b02a4dccf4621e7d3aaf68e3eed3a0d94416e3871faec5c0a86c1c349dab07"
arxiv_abs_html_sha256: "b15ffa3d75f53ab4663c3fd09409bd4ec9559bd1ed829791ed086b0483db5f73"
metadata_verified_on: 2026-12-13
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261213-rl-envs
tags: [paper, external-literature, sweep-20261213-rl-envs, rl-environments, agent-evals, verifiers, metadata-only]
---

# SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering

> **Verification boundary:** identity, ordered listed authors, year, current version (`v3`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2405.15793v3` (published 2024-05-06, updated 2024-11-11; live abs label `v3`; primary category `cs.SE`).
- **Sweep cluster:** C2: Coding & SWE RL Environment Scaling (`SWE-agent`).
- **arXiv comment:** Code, data, and demo available at https://swe-agent.com
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Language model (LM) agents are increasingly being used to automate complicated tasks in digital environments. Just as humans benefit from powerful software applications, such as integrated development environments, for complex tasks like software engineering, we posit that LM agents represent a new category of end users with their own needs and abilities, and would benefit from specially-built interfaces to the software they use. We investigate how interface design affects the performance of language model agents. As a result of this exploration, we introduce SWE-agent: a system that facilitates LM agents to autonomously use computers to solve software engineering tasks. SWE-agent's custom agent-computer interface (ACI) significantly enhances an agent's ability to create and edit code files, navigate entire repositories, and execute tests and other programs. We evaluate SWE-agent on SWE-bench and HumanEvalFix, achieving state-of-the-art performance on both with a pass@1 rate of 12.5% and 87.7%, respectively, far exceeding the previous state-of-the-art achieved with non-interactive LMs. Finally, we provide insight on how the design of the ACI can impact agents' behavior and performance.

## Triage summary (abstract-level; NOT full-text audited)

- Introduces the Agent-Computer Interface (ACI) design principle for linter-guarded, windowed coding agent environments.
- **Collection index:** [[papers/sweep-20261213-rl-envs/README|RL Tasks, Environments, Verifiers & Evals Sweep (2024–2026)]]
- **Sweep synthesis:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]]
