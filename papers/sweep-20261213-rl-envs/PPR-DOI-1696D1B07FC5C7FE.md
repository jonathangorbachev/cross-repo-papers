---
type: paper
provenance: external-literature
paper_id: PPR-DOI-1696D1B07FC5C7FE
title: "DR Tulu: Reinforcement Learning with Evolving Rubrics for Deep Research"
authors: ["Rulin Shao", "Akari Asai", "Shannon Zejiang Shen", "Hamish Ivison", "Varsha Kishore", "Jingming Zhuo", "Xinran Zhao", "Molly Park", "Samuel G. Finlayson", "David Sontag", "Tyler Murray", "Sewon Min", "Pradeep Dasigi", "Luca Soldaini", "Faeze Brahman", "Wen-tau Yih", "Tongshuang Wu", "Luke Zettlemoyer", "Yoon Kim", "Hannaneh Hajishirzi", "Pang Wei Koh"]
year: 2025
doi: "10.48550/arxiv.2511.19399"
doi_type: arxiv-repository-doi
arxiv: "2511.19399v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2511.19399"
latest_url: "https://arxiv.org/abs/2511.19399"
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
categories: ["cs.CL", "cs.AI", "cs.LG"]
primary_category: "cs.CL"
arxiv_comment: "ICML 2026"
sweep_id: sweep-20261213-rl-envs
sweep_cluster: "C5: Verifiers, Rubrics & Reward Design"
short_label: "DR Tulu (RLER)"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "b7e47e87145f351a7a75d8e72c784c07c932475dd7b1459cb45ea08323823f11"
datacite_json_sha256: "992e99fe21916914a9b07bbb159041c1a00388f461b3eec3509f306975ead2f6"
arxiv_abs_html_sha256: "a72be4e8f9f89c621fefdddad62ca770f545872a76f3faeb48b36c9c5462d333"
metadata_verified_on: 2026-12-13
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261213-rl-envs
tags: [paper, external-literature, sweep-20261213-rl-envs, rl-environments, agent-evals, verifiers, metadata-only]
---

# DR Tulu: Reinforcement Learning with Evolving Rubrics for Deep Research

> **Verification boundary:** identity, ordered listed authors, year, current version (`v3`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2511.19399v3` (published 2025-11-24, updated 2026-05-15; live abs label `v3`; primary category `cs.CL`).
- **Sweep cluster:** C5: Verifiers, Rubrics & Reward Design (`DR Tulu (RLER)`).
- **arXiv comment:** ICML 2026
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Deep research agents perform multi-step research to produce long-form, well-attributed answers. However, most open deep research agents are trained on easily verifiable short-form QA tasks via reinforcement learning with verifiable rewards, which does not extend to realistic long-form tasks. We address this with Reinforcement Learning with Evolving Rubrics (RLER), where rubrics are constructed and maintained to co-evolve with the policy model during training. This allows the rubrics to incorporate newly explored information from search and contrasting model responses, enabling better fact checking and more discriminative on-policy feedback. Using RLER, we develop Deep Research Tulu (DR Tulu-8B), the first fully open model that is directly trained for open-ended, long-form deep research. Across four long-form deep research benchmarks in science, healthcare, and general domains, DR Tulu substantially outperforms existing open deep research agents (by 15.6% over Tongyi DR on average) and matches or exceeds proprietary deep research agents (by 0.7% over OpenAI DR on average), while being significantly smaller and cheaper per query (1000x cheaper than OpenAI DR per query).

## Triage summary (abstract-level; NOT full-text audited)

- Reinforcement Learning with Evolving Rubrics dynamically updating deep-research criteria from retrieved evidence and rollouts.
- **Collection index:** [[papers/sweep-20261213-rl-envs/README|RL Tasks, Environments, Verifiers & Evals Sweep (2024–2026)]]
- **Sweep synthesis:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]]
