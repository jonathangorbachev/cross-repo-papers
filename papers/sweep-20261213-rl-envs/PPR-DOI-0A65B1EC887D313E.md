---
type: paper
provenance: external-literature
paper_id: PPR-DOI-0A65B1EC887D313E
title: "Training Agents Inside of Scalable World Models"
authors: ["Danijar Hafner", "Wilson Yan", "Timothy Lillicrap"]
year: 2025
doi: "10.48550/arxiv.2509.24527"
doi_type: arxiv-repository-doi
arxiv: "2509.24527v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2509.24527"
latest_url: "https://arxiv.org/abs/2509.24527"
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
categories: ["cs.AI", "cs.LG", "cs.RO", "stat.ML"]
primary_category: "cs.AI"
arxiv_comment: "Website: https://danijar.com/dreamer4/"
sweep_id: sweep-20261213-rl-envs
sweep_cluster: "C4: Env Infrastructure, RLVR Stacks & World Models"
short_label: "Dreamer 4"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "b7e47e87145f351a7a75d8e72c784c07c932475dd7b1459cb45ea08323823f11"
datacite_json_sha256: "1292f9978a2bece85ba427c7f110cfca7112ed0a2b41375f779479b7a01b1796"
arxiv_abs_html_sha256: "388d44e25bf1aa6316a1a1bc910f889c357152bbcceedd8b13a30080f47c507c"
metadata_verified_on: 2026-12-13
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261213-rl-envs
tags: [paper, external-literature, sweep-20261213-rl-envs, rl-environments, agent-evals, verifiers, metadata-only]
---

# Training Agents Inside of Scalable World Models

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2509.24527v1` (published 2025-09-29, updated 2025-09-29; live abs label `v1`; primary category `cs.AI`).
- **Sweep cluster:** C4: Env Infrastructure, RLVR Stacks & World Models (`Dreamer 4`).
- **arXiv comment:** Website: https://danijar.com/dreamer4/
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

World models learn general knowledge from videos and simulate experience for training behaviors in imagination, offering a path towards intelligent agents. However, previous world models have been unable to accurately predict object interactions in complex environments. We introduce Dreamer 4, a scalable agent that learns to solve control tasks by reinforcement learning inside of a fast and accurate world model. In the complex video game Minecraft, the world model accurately predicts object interactions and game mechanics, outperforming previous world models by a large margin. The world model achieves real-time interactive inference on a single GPU through a shortcut forcing objective and an efficient transformer architecture. Moreover, the world model learns general action conditioning from only a small amount of data, allowing it to extract the majority of its knowledge from diverse unlabeled videos. We propose the challenge of obtaining diamonds in Minecraft from only offline data, aligning with practical applications such as robotics where learning from environment interaction can be unsafe and slow. This task requires choosing sequences of over 20,000 mouse and keyboard actions from raw pixels. By learning behaviors in imagination, Dreamer 4 is the first agent to obtain diamonds in Minecraft purely from offline data, without environment interaction. Our work provides a scalable recipe for imagination training, marking a step towards intelligent agents.

## Triage summary (abstract-level; NOT full-text audited)

- Scalable transformer world model enabling long-horizon mouse-and-keyboard RL inside imagination without online interaction.
- **Collection index:** [[papers/sweep-20261213-rl-envs/README|RL Tasks, Environments, Verifiers & Evals Sweep (2024–2026)]]
- **Sweep synthesis:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]]
