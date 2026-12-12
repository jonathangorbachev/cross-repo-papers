---
type: paper
provenance: external-literature
paper_id: PPR-DOI-75A9F5727B38DDF2
title: "Contract-Based Compositional Shielding for Safe Multi-Agent Reinforcement Learning"
authors: ["Omar Adalat", "Edwin Hamel-De le Court", "Francesco Belardinelli"]
year: 2026
doi: "10.48550/arxiv.2606.14130"
doi_type: arxiv-repository-doi
arxiv: "2606.14130v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2606.14130"
latest_url: "https://arxiv.org/abs/2606.14130"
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
categories: ["cs.LG", "cs.MA"]
primary_category: "cs.LG"
arxiv_comment: "Accepted to EUMAS 2026, the 23rd European Conference on Multi-Agent Systems"
sweep_id: sweep-20261211-saferl
sweep_track: "Track D (2026): Safe Multi-Agent RL (SafeMARL)"
reported_venue: "EUMAS 2026"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "7fc1791a4d45f214aae44d9b4fad85050a286890c1d81279099dd30986fc469c"
datacite_json_sha256: "3c9af7bfb67792960b9c25486e52fc2b327dc3b9ec369b7a0b88a90fc7aca194"
arxiv_abs_html_sha256: "fefb117c5341e59e2c013e233451791a564b7d998f9eee086aae0afc42562981"
metadata_verified_on: 2026-12-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261211-saferl
sweep_synthesis: "[[syntheses/sweep-20261211-saferl/SYN-SAFERL-LANDSCAPE-20261211|SafeRL Landscape Sweep (2026-12-11)]]"
tags: [paper, external-literature, sweep-20261211-saferl, safe-rl, metadata-only]
---

# Contract-Based Compositional Shielding for Safe Multi-Agent Reinforcement Learning

> **Verification boundary:** identity, ordered listed authors, year, current version (`v2`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2606.14130v2` (published 2026-06-12, updated 2026-07-09; live abs label `v2`; primary category `cs.LG`).
- **Sweep track:** Track D (2026): Safe Multi-Agent RL (SafeMARL) (EUMAS 2026).
- **arXiv comment:** Accepted to EUMAS 2026, the 23rd European Conference on Multi-Agent Systems
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Safe coordination problems surface in multi-agent reinforcement learning when global safety cannot be enforced by any agent unilaterally: the admissibility of one agent's action may depend on the dynamics of other agents. Decentralised shields can enforce safety at runtime, but purely factorised permissions often exclude optimal team behaviour that is safe only through coordination. We study deterministic safety guarantees for agents trained and deployed under decentralised execution, recovering team-optimal safe behaviour without centralised runtime control. Agents have a shared global specification $φ$ in the safety fragment of Linear Temporal Logic ($\mathsf{LTL}_{\mathsf{safe}}$ ), and select among tuples of local $\mathsf{LTL}_{\mathsf{safe}}$ obligations whose conjunction implies the global specification $φ$. Each agent may rely on the other agents' local obligations as assumptions because the whole contract tuple is certified simultaneously and allows projection into local action masks. At learning time, a non-stationary multi-armed bandit chooses among a library of local $\mathsf{LTL}_{\mathsf{safe}}$ obligations to select the tuple that optimises team reward, all without forgoing end-to-end safety. We evaluate the approach across 6 environments and 15 algorithmic variants.

## Triage summary (abstract-level; NOT full-text audited)

- Contract-based compositional shielding for decentralized runtime safety in MARL.
- **Collection index:** [[papers/sweep-20261211-saferl/README|SafeRL Landscape Sweep (2026-12-11)]]
- **Sweep synthesis:** [[syntheses/sweep-20261211-saferl/SYN-SAFERL-LANDSCAPE-20261211|SafeRL Landscape Sweep (2026-12-11)]]
