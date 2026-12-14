---
type: paper
provenance: external-literature
paper_id: PPR-DOI-1EE835A97ECB9AE6
title: "DoS-VLA: Distilling Optimized Safety Policies into Vision-Language-Action Models"
authors: ["Diyuan Hou", "Yifan Tang", "Zhicheng Li", "MingMing Yu", "Yuxin Lin", "Jiabin Lou", "Jie Luo", "Zhaoxin Fan", "Wenjun Wu"]
year: 2026
doi: "10.48550/arxiv.2612.17024"
doi_type: arxiv-repository-doi
arxiv: "2612.17024v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.17024"
latest_url: "https://arxiv.org/abs/2612.17024"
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
categories: ["cs.RO", "cs.AI"]
primary_category: "cs.RO"
sweep_id: sweep-20261213-saferl-latest
sweep_track: "Safe Embodied / VLA RL"
reported_venue: "Dec 2026 preprint"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "b4c0cf46e3568cc651ccf35e81e291a905c067d8dd00a504462aaa5dfaa96e1c"
datacite_json_sha256: "7f46b6fb9acc378e8237bb663d0a16a40c93192dec28b99de8ae2c00c6c68e0a"
arxiv_abs_html_sha256: "6871347c0e462b22e1a93c0ecc4f3918e22f69a8cba87824aaa7d50138d19d8e"
metadata_verified_on: 2026-12-13
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261213-saferl-latest
tags: [paper, external-literature, sweep-20261213-saferl-latest, safe-rl, metadata-only]
---

# DoS-VLA: Distilling Optimized Safety Policies into Vision-Language-Action Models

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2612.17024v1` (published 2026-12-10, updated 2026-12-10; live abs label `v1`; primary category `cs.RO`).
- **Sweep track:** Safe Embodied / VLA RL (Dec 2026 preprint).
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Vision-Language-Action (VLA) models have demonstrated strong capabilities in robotic manipulation, but ensuring safety while maintaining task performance remains challenging. Existing runtime safety filters typically enforce geometric constraints by minimizing deviations from nominal actions, yet lack explicit guidance for advancing the task when those actions are obstructed. To address this limitation, we propose DoS-VLA, a two-stage framework comprising task-guided safety teacher construction and event-aware policy distillation. In the first stage, the teacher incorporates stage-dependent geometric goals into a control barrier function-based quadratic program to promote task progress under safety constraints. A reinforcement learning policy adaptively adjusts the guidance strength to balance adherence to nominal actions with progress toward these goals. In the second stage, event-aware flow matching distills the teacher's executed actions from successful, collision-free trajectories into a VLA student. The resulting student generates actions directly from observations and language instructions, without requiring privileged geometric information or online safety optimization. On SafeLIBERO, the adaptive teacher achieves a $64.25\%$ safe success rate (SSR) across 32 task--level configurations. Event-aware sampling achieves $66.94\%$ student SSR, compared with $64.50\%$ for uniform sampling, while attaining an $81.00\%$ task success rate.

## Triage summary (abstract-level; NOT full-text audited)

- DoS-VLA distilling SafeRL-optimized safety policies directly into Vision-Language-Action models.
- **Collection index:** [[papers/sweep-20261213-saferl-latest/README|Latest SafeRL Papers (Nov 23 – Dec 10, 2026)]]
- **Related SafeRL synthesis:** [[SYN-SAFERL-LANDSCAPE-20261211]]
