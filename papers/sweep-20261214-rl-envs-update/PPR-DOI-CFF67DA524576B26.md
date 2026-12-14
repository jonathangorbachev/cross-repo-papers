---
type: paper
provenance: external-literature
paper_id: PPR-DOI-CFF67DA524576B26
title: "Action-Conditioned Video World Model as a Generalist Robotic Data Platform"
authors: ["Weiyang Jin", "Haoyu Wu", "Songchun Zhang", "Jun-hao Zhuang", "Yaowei Li", "Zihan Su", "Yuming Li", "Haoran Li", "Xinyu Lian", "Xiaoxiao Ma", "Sihan Xu", "Shuai Liu", "Haoyang Huang", "Zeyue Xue", "Nan Duan", "Xihui Liu"]
year: 2026
doi: "10.48550/arxiv.2612.18985"
doi_type: arxiv-repository-doi
arxiv: "2612.18985v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.18985"
latest_url: "https://arxiv.org/abs/2612.18985"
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
categories: ["cs.CV"]
primary_category: "cs.CV"
github_repos: ["https://github.com/WayneJin0918/Echo-RoboWorld"]
arxiv_comment: "37 pages, 17 figures. Project page: https://waynejin0918.github.io/echo-roboworld-page/"
sweep_id: sweep-20261214-rl-envs-update
sweep_cluster: "C4: Env Infrastructure, RLVR Stacks & World Models"
short_label: "Echo-RoboWorld"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "6d44320c0a736ab78918e34020ee3f99891112a913aadfbb1dc2e0cbbc16cd04"
datacite_json_sha256: "597fb0a9558f380ce475149998b0d95ee037cb533a6d03fda76a1bc6b14c0d2e"
arxiv_abs_html_sha256: "18764bf3417fa79db2f776cb9fee1c1d84c8d045803638015e7e4a549a9d6822"
metadata_verified_on: 2026-12-14
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261214-rl-envs-update
tags: [paper, external-literature, sweep-20261214-rl-envs-update, rl-environments, agent-evals, verifiers, metadata-only]
---

# Action-Conditioned Video World Model as a Generalist Robotic Data Platform

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2612.18985v1` (published 2026-12-11, updated 2026-12-11; live abs label `v1`; primary category `cs.CV`).
- **Sweep cluster:** C4: Env Infrastructure, RLVR Stacks & World Models (`Echo-RoboWorld`).
- **Official GitHub repo (HTTP 200 verified 2026-12-14):** [https://github.com/WayneJin0918/Echo-RoboWorld](https://github.com/WayneJin0918/Echo-RoboWorld)
- **arXiv comment:** 37 pages, 17 figures. Project page: https://waynejin0918.github.io/echo-roboworld-page/
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

A realistic robot video does not tell a learner which actions were commanded or whether task success was verified. We build Echo-RoboWorld, a robotic data platform that adapts an action-conditioned video world model to head-camera views and projects synchronized end-effector targets into each view to guide both arms. Each audited H-pack pairs the complete generated clip with its original commanded actions and source provenance, without assigning a task success label. On shared WorldArena scenes, Echo-RoboWorld achieves higher aesthetic quality (AQ) and lower FID and FVD than open baselines conditioned on text and an initial frame. In ERWBench's motion-focused evaluation, it outperforms DreamDojo with an Overall score of 75.32 versus 58.79. To probe action following, we hold or reverse the commanded trajectory and generate counterfactual futures from the same initial frame. During continued world-action pretraining at a fixed update count, expanding Mixture-H from 10k to 982k distinct windows monotonically reduces held-out action loss from 0.02561 to 0.00781. In a RoboTwin fine-tuning pilot, replacing 20% of simulator head views raises clean Elo by +52 over simulator-only training, whereas larger quotas hurt clean performance despite gains under randomization. Together, these results point to a single world model as a data platform for both pretraining and task fine-tuning.

## Triage summary (abstract-level; NOT full-text audited)

- Action-conditioned video world model as a generalist robotic data platform pairing audited video rollouts with commanded actions and counterfactual action-following probes.
- **Collection index:** [[papers/sweep-20261214-rl-envs-update/README|RL Environments, Evals & Tasks Dec 14 Update]]
- **Sweep synthesis & GitHub directory:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-UPDATE-20261214]] (extending [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]])
