---
type: paper
provenance: external-literature
paper_id: PPR-DOI-AC02B54B40F7D663
title: "Contract-enabled Communication for Safe Multi-Agent Reinforcement Learning"
authors: ["Omar Adalat", "Edwin Hamel-De le Court", "Francesco Belardinelli"]
year: 2026
doi: "10.48550/arxiv.2612.00538"
doi_type: arxiv-repository-doi
arxiv: "2612.00538v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.00538"
latest_url: "https://arxiv.org/abs/2612.00538"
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
categories: ["cs.LG", "cs.AI", "cs.LO", "cs.MA"]
primary_category: "cs.LG"
sweep_id: sweep-20261211-saferl
sweep_track: "Track D (2026): Safe Multi-Agent RL (SafeMARL)"
reported_venue: "2026 preprint"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "7fc1791a4d45f214aae44d9b4fad85050a286890c1d81279099dd30986fc469c"
datacite_json_sha256: "ab0191f0d95def078fb02562675ab7cfe705552aceafbba97a2a87eb1c3bc631"
arxiv_abs_html_sha256: "a395d72f241574a3d30587437d941dea86e1e80a4ba82888c2dde828866893fc"
metadata_verified_on: 2026-12-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261211-saferl
sweep_synthesis: "[[syntheses/sweep-20261211-saferl/SYN-SAFERL-LANDSCAPE-20261211|SafeRL Landscape Sweep (2026-12-11)]]"
tags: [paper, external-literature, sweep-20261211-saferl, safe-rl, metadata-only]
---

# Contract-enabled Communication for Safe Multi-Agent Reinforcement Learning

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2612.00538v1` (published 2026-11-30, updated 2026-11-30; live abs label `v1`; primary category `cs.LG`).
- **Sweep track:** Track D (2026): Safe Multi-Agent RL (SafeMARL) (2026 preprint).
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

We study safe learning in cooperative decentralised partially observable Markov decision processes (Dec-POMDPs) with a shared infinite-horizon safety objective and a strict team communication budget. We introduce \emph{communication-aware contract shielding}, in which a decentralised two-phase shield first masks independently selected broadcasts, so every joint combination satisfies the budget constraint and preserves a safe continuation, then masks physical actions using an episode-selected assume-guarantee contract. Each agent's masks read only a finite summary of its local history, and we characterise when a finite shield preserves optimal safe return. To quantify communication, we compute worst-case token usage for a shield and policies whose choice supports depend on its finite memory, and the least such usage among safe deterministic policies using that memory. Our experiments cover 18 algorithmic variants on 7 communication-sensitive environments with up to 10 agents.

## Triage summary (abstract-level; NOT full-text audited)

- Contract-enabled communication for Safe Multi-Agent Reinforcement Learning.
- **Collection index:** [[papers/sweep-20261211-saferl/README|SafeRL Landscape Sweep (2026-12-11)]]
- **Sweep synthesis:** [[syntheses/sweep-20261211-saferl/SYN-SAFERL-LANDSCAPE-20261211|SafeRL Landscape Sweep (2026-12-11)]]
