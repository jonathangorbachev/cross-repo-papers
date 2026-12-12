---
type: paper
provenance: external-literature
paper_id: PPR-DOI-94B9D3FFF51D8AC9
title: "Safe-RULE: Safe Reinforcement UnLEarning"
authors: ["Shixiong Jiang", "Taozheng Zhu", "Fanxin Kong"]
year: 2026
doi: "10.48550/arxiv.2606.09559"
doi_type: arxiv-repository-doi
arxiv: "2606.09559v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2606.09559"
latest_url: "https://arxiv.org/abs/2606.09559"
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
categories: ["cs.LG", "cs.AI", "cs.CR", "cs.RO"]
primary_category: "cs.LG"
arxiv_comment: "20 pages, 3 figures"
sweep_id: sweep-20261211-saferl
sweep_track: "Track C (2026): CBFs, HJ Reachability, Shielding, Diffusion & World Models"
reported_venue: "2026 preprint"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "7fc1791a4d45f214aae44d9b4fad85050a286890c1d81279099dd30986fc469c"
datacite_json_sha256: "0d2e5b23348fa3662b31b4a7b556e710c11acc7c726c853bef32f8119148d5c5"
arxiv_abs_html_sha256: "171eaa1ed4e63c45ca90a6710d56d60a47186d15a3b196210709b3d123945730"
metadata_verified_on: 2026-12-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261211-saferl
sweep_synthesis: "[[syntheses/sweep-20261211-saferl/SYN-SAFERL-LANDSCAPE-20261211|SafeRL Landscape Sweep (2026-12-11)]]"
tags: [paper, external-literature, sweep-20261211-saferl, safe-rl, metadata-only]
---

# Safe-RULE: Safe Reinforcement UnLEarning

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2606.09559v1` (published 2026-06-08, updated 2026-06-08; live abs label `v1`; primary category `cs.LG`).
- **Sweep track:** Track C (2026): CBFs, HJ Reachability, Shielding, Diffusion & World Models (2026 preprint).
- **arXiv comment:** 20 pages, 3 figures
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Offline safe reinforcement learning (Safe RL) enables policy learning without online interactions, making it suitable for safety-critical systems such as robotics systems. However, its reliance on static datasets exposes offline Safe RL to data poisoning attacks, where adversaries inject malicious samples that compromise safety and induce unsafe policy behavior. In this work, we propose a new learning paradigm, named safe reinforcement unlearning (Safe-RULE), used as a defense framework to remove the influence of poisoned data without retraining from scratch or requiring access to the original training environment. We further extend reinforcement unlearning to offline Safe RL by explicitly accounting for both task performance and safety constraints during the unlearning process. Experiments across benchmark Safe RL tasks demonstrate that our approach effectively enhances safety performance against data poisoning attacks.

## Triage summary (abstract-level; NOT full-text audited)

- Safe-RULE machine unlearning for offline SafeRL to remove poisoned safety trajectories.
- **Collection index:** [[papers/sweep-20261211-saferl/README|SafeRL Landscape Sweep (2026-12-11)]]
- **Sweep synthesis:** [[syntheses/sweep-20261211-saferl/SYN-SAFERL-LANDSCAPE-20261211|SafeRL Landscape Sweep (2026-12-11)]]
