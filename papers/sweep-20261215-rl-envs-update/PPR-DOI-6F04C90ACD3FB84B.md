---
type: paper
provenance: external-literature
paper_id: PPR-DOI-6F04C90ACD3FB84B
title: "Planning from Imitation: Slow Features and On-Policy Data for JEPA World Models"
authors: ["Zihao Ren", "Shuyuan Zhu", "Feiyu Chen", "Yajun Qiu", "Jinyu Qiu", "Jiamu Hu", "Zihao Wang", "Wanmin Wu"]
year: 2026
doi: "10.48550/arxiv.2612.22322"
doi_type: arxiv-repository-doi
arxiv: "2612.22322v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.22322"
latest_url: "https://arxiv.org/abs/2612.22322"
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
categories: ["cs.LG", "cs.RO"]
primary_category: "cs.LG"
github_repos: ["https://github.com/rzh-98/planning-from-imitation"]
sweep_id: sweep-20261215-rl-envs-update
sweep_cluster: "C4: Env Infrastructure, RLVR Stacks & World Models"
short_label: "Planning from Imitation (JEPA WM)"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "6185c0082dc3e47df203e9622b570a21016ebf9c4c715febea8fa5c149c4659d"
datacite_json_sha256: "75f2821d257a102596416e9a4a58c03b1288d10256e1d73055433562b19484c4"
arxiv_abs_html_sha256: "5fe677334d0dde0caabcda6f3cbe2d429d5787f830d9f263c2cf237b0198ad2c"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261215-rl-envs-update
tags: [paper, external-literature, sweep-20261215-rl-envs-update, rl-environments, agent-evals, verifiers, metadata-only]
---

# Planning from Imitation: Slow Features and On-Policy Data for JEPA World Models

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2612.22322v1` (published 2026-12-14, updated 2026-12-14; live abs label `v1`; primary category `cs.LG`).
- **Digest source:** Shortlisted in Tuesday, December 15, 2026 digest (`attachments/arxiv-digest-20261215/appendix-shortlist.md`).
- **Sweep cluster:** C4: Env Infrastructure, RLVR Stacks & World Models (`Planning from Imitation (JEPA WM)`).
- **Official GitHub repo (HTTP 200 verified 2026-12-15):** [https://github.com/rzh-98/planning-from-imitation](https://github.com/rzh-98/planning-from-imitation)
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Joint-embedding predictive architecture (JEPA) world models learn latent dynamics from offline trajectories without reconstruction, and reach a goal by searching for actions whose predicted embedding approaches the goal embedding. However, the same trajectories can also train a goal-conditioned imitation policy without search, and the standard protocol does not show in which cases planning outperforms such a policy. In experiments with LeWM on four tasks, we observe that imitation can outperform the planner by a wide margin under this protocol, in which the start and the goal lie on one training trajectory; on PushT, both fail on most episodes once the goal is taken from another trajectory, where planning is expected to help. We attribute these failures to two problems: the latent $L_2$ distance saturates beyond a short range and provides no search direction toward distant goals, and the learned predictor is optimistic about the plans that the search selects. To address both problems, we propose Planning from Imitation, a planner that initializes its search from the imitation policy, scores plans with a closed-form slow-feature distance on the frozen latent, and refines its predictor and policy on its own trajectories. At the planning cost of LeWM, it solves 84.6% of official and 59.4% of cross-trajectory goals on PushT, against 69.8% and 8.2% for imitation trained on the same data; it outperforms imitation in every PushT setting and is the best planner in every PushT and Cube setting. Code is available at https://github.com/rzh-98/planning-from-imitation.

## Triage summary (abstract-level; NOT full-text audited)

- Audits JEPA world-model planning on PushT/Cube, fixing latent L2 saturation and predictor optimism with slow-feature scoring and on-policy refinement.
- **Collection index:** [[papers/sweep-20261215-rl-envs-update/README|RL Environments, Evals & Tasks Dec 15 Update]]
- **Sweep synthesis & GitHub directory:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-UPDATE-20261215]] (extending [[SYN-RL-ENVIRONMENTS-AND-EVALS-UPDATE-20261214]] and [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]])
