---
type: paper
provenance: external-literature
paper_id: PPR-DOI-C56B68AFE5B7911F
title: "Reinforcement Learning with Decision Models"
authors: ["Jiajun Fan", "Qinglong Zheng", "Ziwen Wang", "Bangji Yang", "Neil He", "Ruihan Guo", "Chaoran Cheng", "Ge Liu"]
year: 2026
doi: "10.48550/arxiv.2611.27068"
doi_type: arxiv-repository-doi
arxiv: "2611.27068v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2611.27068"
latest_url: "https://arxiv.org/abs/2611.27068"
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
github_repos: []
sweep_id: sweep-20261215-rl-envs-update
sweep_cluster: "C5: Verifiers, Rubrics & Reward Design"
short_label: "DM-PRM"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "f53e09ffe12e8fb1210851335d18f407e7d61c42ff6fa9996c9d749fda9d63e4"
datacite_json_sha256: "9d7940bc9ce1f361c58ef4a4e90580f06cd51a202911a10f5e825f75639c8bb9"
arxiv_abs_html_sha256: "f2914169031138bfbe3f90944e0ae1cd0c176e868a22f04c5f81388269f3a503"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261215-rl-envs-update
tags: [paper, external-literature, sweep-20261215-rl-envs-update, rl-environments, agent-evals, verifiers, metadata-only]
---

# Reinforcement Learning with Decision Models

> **Verification boundary:** identity, ordered listed authors, year, current version (`v3`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2611.27068v3` (published 2026-11-20, updated 2026-12-14; live abs label `v3`; primary category `cs.AI`).
- **Digest source:** Shortlisted in Tuesday, December 15, 2026 digest (`attachments/arxiv-digest-20261215/appendix-shortlist.md`).
- **Sweep cluster:** C5: Verifiers, Rubrics & Reward Design (`DM-PRM`).
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Reinforcement learning (RL) from verifiable outcomes gives a language agent one reward per episode: every step is credited alike, and nothing about the task is learned when all rollouts fail. The last mile, step-level credit, usually requires step labels, a learned critic, costly LLM judges or hand-written rules. We propose reinforcement learning with decision models: as RLHF, RLAIF and RL with verifiable rewards take the reward from human feedback, AI feedback and outcome checkers, it takes process-level rewards from a general-purpose decision model -- one answering yes/no questions with probabilities -- used zero-shot: no step labels, no fine-tuning, no separately trained critic or process reward model (PRM). Our instantiation, DM-PRM, asks one question per step and adds the standardised answers to the advantage, so it works with any advantage estimator; one model, with one question text per environment, serves household tasks, web shopping and multiple RL methods. With Qwen2.5-1.5B it lifts GRPO by over twenty points on ALFWorld and over ten on WebShop, overtakes GiGPO on ALFWorld and learns in far fewer iterations; it also improves GiGPO and GraphGPO on both benchmarks and reaches the highest success of our comparison, ahead of critic-based PPO and of state-of-the-art GiGPO, HGPO and GraphGPO. Its scores locate useful steps in failed rollouts, and trained agents drop idle actions and explore instead of circling. With decision models, step credit need not be learned: it can be asked for.

## Triage summary (abstract-level; NOT full-text audited)

- Zero-shot yes/no decision-model step rewards lifting GRPO by >20 pts on ALFWorld and >10 pts on WebShop without trained critics or PRMs.
- **Collection index:** [[papers/sweep-20261215-rl-envs-update/README|RL Environments, Evals & Tasks Dec 15 Update]]
- **Sweep synthesis & GitHub directory:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-UPDATE-20261215]] (extending [[SYN-RL-ENVIRONMENTS-AND-EVALS-UPDATE-20261214]] and [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]])
