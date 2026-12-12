---
type: paper
provenance: external-literature
paper_id: PPR-DOI-633A723D69F8FD9E
title: "Safe Continuous-time Multi-Agent Reinforcement Learning via Epigraph Form"
authors: ["Xuefeng Wang", "Lei Zhang", "Henglin Pu", "Husheng Li", "Ahmed H. Qureshi"]
year: 2026
doi: "10.48550/arxiv.2602.17078"
doi_type: arxiv-repository-doi
arxiv: "2602.17078v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2602.17078"
latest_url: "https://arxiv.org/abs/2602.17078"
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
categories: ["cs.MA"]
primary_category: "cs.MA"
arxiv_comment: "Accepted by ICLR 2026. 27 pages, 15 figures"
sweep_id: sweep-20261211-saferl
sweep_track: "Track D (2026): Safe Multi-Agent RL (SafeMARL)"
reported_venue: "ICLR 2026"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "7fc1791a4d45f214aae44d9b4fad85050a286890c1d81279099dd30986fc469c"
datacite_json_sha256: "4e265a36ac0e9904c27e85ff1fe50d9b8e91bd93d7fd5f03a7d6ee78b5786b78"
arxiv_abs_html_sha256: "7f670cb6da2f1812711f1aa93898b815311a5fa8494cb40a54b8fff423add2bd"
metadata_verified_on: 2026-12-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261211-saferl
sweep_synthesis: "[[syntheses/sweep-20261211-saferl/SYN-SAFERL-LANDSCAPE-20261211|SafeRL Landscape Sweep (2026-12-11)]]"
tags: [paper, external-literature, sweep-20261211-saferl, safe-rl, metadata-only]
---

# Safe Continuous-time Multi-Agent Reinforcement Learning via Epigraph Form

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2602.17078v1` (published 2026-02-19, updated 2026-02-19; live abs label `v1`; primary category `cs.MA`).
- **Sweep track:** Track D (2026): Safe Multi-Agent RL (SafeMARL) (ICLR 2026).
- **arXiv comment:** Accepted by ICLR 2026. 27 pages, 15 figures
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Multi-agent reinforcement learning (MARL) has made significant progress in recent years, but most algorithms still rely on a discrete-time Markov Decision Process (MDP) with fixed decision intervals. This formulation is often ill-suited for complex multi-agent dynamics, particularly in high-frequency or irregular time-interval settings, leading to degraded performance and motivating the development of continuous-time MARL (CT-MARL). Existing CT-MARL methods are mainly built on Hamilton-Jacobi-Bellman (HJB) equations. However, they rarely account for safety constraints such as collision penalties, since these introduce discontinuities that make HJB-based learning difficult. To address this challenge, we propose a continuous-time constrained MDP (CT-CMDP) formulation and a novel MARL framework that transforms discrete MDPs into CT-CMDPs via an epigraph-based reformulation. We then solve this by proposing a novel physics-informed neural network (PINN)-based actor-critic method that enables stable and efficient optimization in continuous time. We evaluate our approach on continuous-time safe multi-particle environments (MPE) and safe multi-agent MuJoCo benchmarks. Results demonstrate smoother value approximations, more stable training, and improved performance over safe MARL baselines, validating the effectiveness and robustness of our method.

## Triage summary (abstract-level; NOT full-text audited)

- Safe continuous-time MARL via epigraph formulation for irregular/high-frequency multi-agent dynamics.
- **Collection index:** [[papers/sweep-20261211-saferl/README|SafeRL Landscape Sweep (2026-12-11)]]
- **Sweep synthesis:** [[syntheses/sweep-20261211-saferl/SYN-SAFERL-LANDSCAPE-20261211|SafeRL Landscape Sweep (2026-12-11)]]
