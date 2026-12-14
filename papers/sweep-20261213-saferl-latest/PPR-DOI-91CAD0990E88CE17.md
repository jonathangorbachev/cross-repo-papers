---
type: paper
provenance: external-literature
paper_id: PPR-DOI-91CAD0990E88CE17
title: "FSC-PPO: Multi-Agent Reinforcement Learning on ORCA Feasible Velocity Sets for Safe Navigation"
authors: ["Jialin Ying", "Guohua Wu", "Yihuan Liao"]
year: 2026
doi: "10.48550/arxiv.2612.05478"
doi_type: arxiv-repository-doi
arxiv: "2612.05478v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.05478"
latest_url: "https://arxiv.org/abs/2612.05478"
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
categories: ["cs.RO", "cs.MA"]
primary_category: "cs.RO"
arxiv_comment: "19 pages, 10 figures"
sweep_id: sweep-20261213-saferl-latest
sweep_track: "Safe Multi-Agent RL (SafeMARL)"
reported_venue: "Dec 2026 preprint"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "b4c0cf46e3568cc651ccf35e81e291a905c067d8dd00a504462aaa5dfaa96e1c"
datacite_json_sha256: "fe1c183457ea3ac5fa1bba5d25142cad69728218ab39011753d8cae855791f33"
arxiv_abs_html_sha256: "10fc37cbae2ea0b72ded989510a4595ec05b847b6064aa89e12809299c85b2d0"
metadata_verified_on: 2026-12-13
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261213-saferl-latest
tags: [paper, external-literature, sweep-20261213-saferl-latest, safe-rl, metadata-only]
---

# FSC-PPO: Multi-Agent Reinforcement Learning on ORCA Feasible Velocity Sets for Safe Navigation

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2612.05478v1` (published 2026-12-03, updated 2026-12-03; live abs label `v1`; primary category `cs.RO`).
- **Sweep track:** Safe Multi-Agent RL (SafeMARL) (Dec 2026 preprint).
- **arXiv comment:** 19 pages, 10 figures
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

In multi-agent systems such as warehouse mobile robots, drone swarms, and autonomous vehicle fleets, agents must avoid collisions and reach their goals cooperatively using only local sensing. However, existing safe reinforcement learning methods either rely on heuristic reward shaping, expected cost constraints, or learned barrier functions whose safety is difficult to verify rigorously, or apply post-hoc projection to policy outputs, introducing gradient aliasing and entropy regularization distortion. To address these limitations, we propose Feasible-Set-Coordinate Proximal Policy Optimization (FSC-PPO). Each agent constructs its feasible velocity set online, uses a gauge map to establish a bijection between a fixed latent sampling space and the interior of the feasible velocity set, and invokes a fallback mechanism when the set is degenerate or empty. This enables the policy to sample and train directly within the feasible velocity set, so that safety is governed structurally by the set construction. Theoretical analysis establishes problem equivalence before and after the mapping, derives online-checkable safety criteria, and bounds the suboptimality gap of the restricted policy class. Experiments demonstrate that FSC-PPO achieves high safety alongside superior sample efficiency and task completion, and generalizes zero-shot to substantially larger teams.

## Triage summary (abstract-level; NOT full-text audited)

- FSC-PPO constraining multi-agent PPO inside collision-free ORCA feasible velocity sets.
- **Collection index:** [[papers/sweep-20261213-saferl-latest/README|Latest SafeRL Papers (Nov 23 – Dec 10, 2026)]]
- **Related SafeRL synthesis:** [[SYN-SAFERL-LANDSCAPE-20261211]]
