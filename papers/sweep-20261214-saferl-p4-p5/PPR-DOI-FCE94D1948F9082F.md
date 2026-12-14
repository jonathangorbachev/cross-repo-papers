---
type: paper
provenance: external-literature
paper_id: PPR-DOI-FCE94D1948F9082F
title: "The Intelligent Disobedience Game: Formulating Disobedience in Stackelberg Games and Markov Decision Processes"
authors: ["Benedikt Hornig", "Reuth Mirsky"]
year: 2026
doi: "10.48550/arxiv.2603.20994"
doi_type: arxiv-repository-doi
arxiv: "2603.20994v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2603.20994"
latest_url: "https://arxiv.org/abs/2603.20994"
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
categories: ["cs.AI", "cs.GT", "cs.LG"]
primary_category: "cs.AI"
arxiv_comment: "Accepted for presentation at the Rebellion and Disobedience in AI (RaD-AI) at AAMAS 2026"
sweep_id: sweep-20261214-saferl-p4-p5
sweep_cluster: "P4B: Constrained Mean-Field Games, Stackelberg & Competitive/Adversarial SafeMARL"
short_label: "Intelligent Disobedience Game (IDG)"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "3530b6c6ef7dff323476cf167472a391dec246eff79af99c61b100fe4f953cfb"
datacite_json_sha256: "96bfce5b660c4633b84552eca70203589af4bfcb14dc65fd5a3f8ffa11982530"
arxiv_abs_html_sha256: "70d8847d31f77446de3a38d14e1639b4377ac83050c168781687c9691a3bfead"
metadata_verified_on: 2026-12-14
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261214-saferl-p4-p5
tags: [paper, external-literature, sweep-20261214-saferl-p4-p5, safe-rl, safe-marl, saferl-p4-competitive-marl, metadata-only]
---

# The Intelligent Disobedience Game: Formulating Disobedience in Stackelberg Games and Markov Decision Processes

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2603.20994v1` (published 2026-03-22, updated 2026-03-22; live abs label `v1`; primary category `cs.AI`).
- **Sweep track:** P4B: Constrained Mean-Field Games, Stackelberg & Competitive/Adversarial SafeMARL (`Intelligent Disobedience Game (IDG)`).
- **Target survey open problem:** closes Section 6 gaps in [[PPR-DOI-C560051DB0DE15C8|Kushwaha et al. (2505.17342v2)]] (P4 Competitive SafeMARL / Constrained Markov Games and P5 Continual & Non-Stationary SafeRL / Dynamic SafeMARL).
- **arXiv comment:** Accepted for presentation at the Rebellion and Disobedience in AI (RaD-AI) at AAMAS 2026
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

In shared autonomy, a critical tension arises when an automated assistant must choose between obeying a human's instruction and deliberately overriding it to prevent harm. This safety-critical behavior is known as intelligent disobedience. To formalize this dynamic, this paper introduces the Intelligent Disobedience Game (IDG), a sequential game-theoretic framework based on Stackelberg games that models the interaction between a human leader and an assistive follower operating under asymmetric information. It characterizes optimal strategies for both agents across multi-step scenarios, identifying strategic phenomena such as ``safety traps,'' where the system indefinitely avoids harm but fails to achieve the human's goal. The IDG provides a needed mathematical foundation that enables both the algorithmic development of agents that can learn safe non-compliance and the empirical study of how humans perceive and trust disobedient AI. The paper further translates the IDG into a shared control Multi-Agent Markov Decision Process representation, forming a compact computational testbed for training reinforcement learning agents.

## Triage summary (abstract-level; NOT full-text audited)

- Models safety-critical non-compliance as an asymmetric-information Stackelberg game and shared-control MAMDP, characterizing strategic safety traps.
- **Collection index:** [[papers/sweep-20261214-saferl-p4-p5/README|SafeRL P4 & P5 Targeted Sweep (2023–2026)]]
- **Sweep synthesis:** [[SYN-SAFERL-P4-P5-COMPETITIVE-AND-NONSTATIONARY-20261214]]
