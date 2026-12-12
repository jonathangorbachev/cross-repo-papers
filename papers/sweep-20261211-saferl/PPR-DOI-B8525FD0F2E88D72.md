---
type: paper
provenance: external-literature
paper_id: PPR-DOI-B8525FD0F2E88D72
title: "SafeDojo: Safe Reinforcement Learning for VLA via Interactive World Model"
authors: ["Kai Tang", "Peidong Jia", "Zhong Chu", "Jiajun Cao", "Jixian Wu", "Bohua Zhang", "Rui Ma", "Fangyuan Zhao", "Sixiang Chen", "Yichen Guo", "Xiaowei Chi", "Chun-Kai Fan", "Kevin Zhang", "Jinchang Xu", "Fubing Yang", "Weishi Mi", "Xiaozhu Ju", "Jian Tang", "Shanghang Zhang"]
year: 2026
doi: "10.48550/arxiv.2606.20698"
doi_type: arxiv-repository-doi
arxiv: "2606.20698v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2606.20698"
latest_url: "https://arxiv.org/abs/2606.20698"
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
categories: ["cs.RO"]
primary_category: "cs.RO"
arxiv_comment: "CoRL 2026"
sweep_id: sweep-20261211-saferl
sweep_track: "Track C (2026): CBFs, HJ Reachability, Shielding, Diffusion & World Models"
reported_venue: "CoRL 2026"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "7fc1791a4d45f214aae44d9b4fad85050a286890c1d81279099dd30986fc469c"
datacite_json_sha256: "717eb73a3d36fee41f6dfb4dd399f2f9cdd29e72c436ff0b344a690bce726dfa"
arxiv_abs_html_sha256: "612a64d2817939c7d27863e84541160b81c4d4a224f2845e3e3a4f15b844d138"
metadata_verified_on: 2026-12-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261211-saferl
sweep_synthesis: "[[syntheses/sweep-20261211-saferl/SYN-SAFERL-LANDSCAPE-20261211|SafeRL Landscape Sweep (2026-12-11)]]"
tags: [paper, external-literature, sweep-20261211-saferl, safe-rl, metadata-only]
---

# SafeDojo: Safe Reinforcement Learning for VLA via Interactive World Model

> **Verification boundary:** identity, ordered listed authors, year, current version (`v2`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2606.20698v2` (published 2026-06-15, updated 2026-10-21; live abs label `v2`; primary category `cs.RO`).
- **Sweep track:** Track C (2026): CBFs, HJ Reachability, Shielding, Diffusion & World Models (CoRL 2026).
- **arXiv comment:** CoRL 2026
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Safe control is a prerequisite for real-world embodied intelligence, for which safe reinforcement learning has emerged as a promising paradigm. However, existing safe reinforcement learning methods either require costly real-world exploration or depend on hand-crafted safety functions. Neither scales to vision-language-action models deployed in open-world physical environments. We propose SafeDojo, a model-based safe reinforcement learning framework that improves vision-language-action policies through world-model imagination. SafeDojo performs online reinforcement learning on top of an interactive video world model. A ResNet success classifier scores predicted future frames, while a lightweight safety head predicts per-step contact probabilities from the current latent context and proposed action chunk, jointly assessing task execution and trajectory safety. These decoupled signals are balanced through Lagrangian-constrained GRPO. On SafeLIBERO Level I, SafeDojo improves average safe-success rate by 8.25 percentage points over the strongest baseline; on the zero-shot Level II setting, it is competitive with the strongest model-free baseline. Real-world Franka deployment further shows the best average task and safe-success rates across five tasks. These results support world-model-based safe reinforcement learning as a promising path toward safer embodied intelligence.

## Triage summary (abstract-level; NOT full-text audited)

- SafeDojo safe RL for Vision-Language-Action models via interactive world models.
- **Collection index:** [[papers/sweep-20261211-saferl/README|SafeRL Landscape Sweep (2026-12-11)]]
- **Sweep synthesis:** [[syntheses/sweep-20261211-saferl/SYN-SAFERL-LANDSCAPE-20261211|SafeRL Landscape Sweep (2026-12-11)]]
