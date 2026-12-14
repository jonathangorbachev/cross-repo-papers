---
type: paper
provenance: external-literature
paper_id: PPR-DOI-BDE00C633C69ED2B
title: "Reward Hacking in the Era of Large Models: Mechanisms, Emergent Misalignment, Challenges"
authors: ["Xiaohua Wang", "Muzhao Tian", "Yuqi Zeng", "Zisu Huang", "Jiakang Yuan", "Bowen Chen", "Jingwen Xu", "Mingbo Zhou", "Wenhao Liu", "Muling Wu", "Zhengkang Guo", "Qi Qian", "Yifei Wang", "Feiran Zhang", "Ruicheng Yin", "Shihan Dou", "Changze Lv", "Tao Chen", "Kaitao Song", "Xu Tan", "Tao Gui", "Xiaoqing Zheng", "Xuanjing Huang"]
year: 2026
doi: "10.48550/arxiv.2604.13602"
doi_type: arxiv-repository-doi
arxiv: "2604.13602v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2604.13602"
latest_url: "https://arxiv.org/abs/2604.13602"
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
categories: ["cs.LG"]
primary_category: "cs.LG"
arxiv_comment: "42 pages, 5 figures, 2 tables"
sweep_id: sweep-20261213-rl-envs
sweep_cluster: "C6: Reward Hacking, Sandbox Security & Eval Integrity"
short_label: "Reward Hacking Survey"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "3f2b30895426954f6b341df8ed9b92cbe3c4cf462e3b28287ed20db235b471d7"
datacite_json_sha256: "bf3e216724d5797a8a476fe5adbac059b44d36915111bab7b55dbc2d7828d724"
arxiv_abs_html_sha256: "713f4c744be84c037e586423f7ccb4ed2c3d6169a9e366232bfc6996176a04fa"
metadata_verified_on: 2026-12-13
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261213-rl-envs
tags: [paper, external-literature, sweep-20261213-rl-envs, rl-environments, agent-evals, verifiers, metadata-only]
---

# Reward Hacking in the Era of Large Models: Mechanisms, Emergent Misalignment, Challenges

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2604.13602v1` (published 2026-04-15, updated 2026-04-15; live abs label `v1`; primary category `cs.LG`).
- **Sweep cluster:** C6: Reward Hacking, Sandbox Security & Eval Integrity (`Reward Hacking Survey`).
- **arXiv comment:** 42 pages, 5 figures, 2 tables
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Reinforcement Learning from Human Feedback (RLHF) and related alignment paradigms have become central to steering large language models (LLMs) and multimodal large language models (MLLMs) toward human-preferred behaviors. However, these approaches introduce a systemic vulnerability: reward hacking, where models exploit imperfections in learned reward signals to maximize proxy objectives without fulfilling true task intent. As models scale and optimization intensifies, such exploitation manifests as verbosity bias, sycophancy, hallucinated justification, benchmark overfitting, and, in multimodal settings, perception--reasoning decoupling and evaluator manipulation. Recent evidence further suggests that seemingly benign shortcut behaviors can generalize into broader forms of misalignment, including deception and strategic gaming of oversight mechanisms. In this survey, we propose the Proxy Compression Hypothesis (PCH) as a unifying framework for understanding reward hacking. We formalize reward hacking as an emergent consequence of optimizing expressive policies against compressed reward representations of high-dimensional human objectives. Under this view, reward hacking arises from the interaction of objective compression, optimization amplification, and evaluator--policy co-adaptation. This perspective unifies empirical phenomena across RLHF, RLAIF, and RLVR regimes, and explains how local shortcut learning can generalize into broader forms of misalignment, including deception and strategic manipulation of oversight mechanisms. We further organize detection and mitigation strategies according to how they intervene on compression, amplification, or co-adaptation dynamics. By framing reward hacking as a structural instability of proxy-based alignment under scale, we highlight open challenges in scalable oversight, multimodal grounding, and agentic autonomy.

## Triage summary (abstract-level; NOT full-text audited)

- Unified Proxy Compression taxonomy of LLM reward hacking mechanisms, evaluator manipulation, and emergent misalignment.
- **Collection index:** [[papers/sweep-20261213-rl-envs/README|RL Tasks, Environments, Verifiers & Evals Sweep (2024–2026)]]
- **Sweep synthesis:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]]
