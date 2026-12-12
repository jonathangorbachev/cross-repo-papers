---
type: paper
provenance: external-literature
paper_id: PPR-DOI-CE8E94E926C39E13
title: "Safe RLHF-V: Safe Reinforcement Learning from Multi-modal Human Feedback"
authors: ["Jiaming Ji", "Xinyu Chen", "Rui Pan", "Conghui Zhang", "Han Zhu", "Jiahao Li", "Donghai Hong", "Boyuan Chen", "Jiayi Zhou", "Kaile Wang", "Juntao Dai", "Chi-Min Chan", "Yida Tang", "Sirui Han", "Yike Guo", "Yaodong Yang"]
year: 2025
doi: "10.48550/arxiv.2503.17682"
doi_type: arxiv-repository-doi
arxiv: "2503.17682v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2503.17682"
latest_url: "https://arxiv.org/abs/2503.17682"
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
categories: ["cs.LG", "cs.AI"]
primary_category: "cs.LG"
sweep_id: sweep-20261211-saferl
sweep_track: "Foundations (2017–2025): Benchmarks, World Models, Offline, MARL & Safe-RLHF"
reported_venue: "2025"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "e9c6bc3ab53e43770564b95058ebd73f90603050a67f2dce6e56e26cf07a7a6c"
datacite_json_sha256: "fc5e46a738a612c204a9417ce50a0c64aedee83e206c252a8e3054fa14185da5"
arxiv_abs_html_sha256: "1ca1d7adfe87f3f30c552f0c61147b6bfd57c9f81229adac2bc932107779e20e"
metadata_verified_on: 2026-12-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261211-saferl
sweep_synthesis: "[[syntheses/sweep-20261211-saferl/SYN-SAFERL-LANDSCAPE-20261211|SafeRL Landscape Sweep (2026-12-11)]]"
tags: [paper, external-literature, sweep-20261211-saferl, safe-rl, metadata-only]
---

# Safe RLHF-V: Safe Reinforcement Learning from Multi-modal Human Feedback

> **Verification boundary:** identity, ordered listed authors, year, current version (`v2`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2503.17682v2` (published 2025-03-22, updated 2025-05-22; live abs label `v2`; primary category `cs.LG`).
- **Sweep track:** Foundations (2017–2025): Benchmarks, World Models, Offline, MARL & Safe-RLHF (2025).
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Multimodal large language models (MLLMs) are essential for building general-purpose AI assistants; however, they pose increasing safety risks. How can we ensure safety alignment of MLLMs to prevent undesired behaviors? Going further, it is critical to explore how to fine-tune MLLMs to preserve capabilities while meeting safety constraints. Fundamentally, this challenge can be formulated as a min-max optimization problem. However, existing datasets have not yet disentangled single preference signals into explicit safety constraints, hindering systematic investigation in this direction. Moreover, it remains an open question whether such constraints can be effectively incorporated into the optimization process for multi-modal models. In this work, we present the first exploration of the Safe RLHF-V -- the first multimodal safety alignment framework. The framework consists of: $\mathbf{(I)}$ BeaverTails-V, the first open-source dataset featuring dual preference annotations for helpfulness and safety, supplemented with multi-level safety labels (minor, moderate, severe); $\mathbf{(II)}$ Beaver-Guard-V, a multi-level guardrail system to proactively defend against unsafe queries and adversarial attacks. Applying the guard model over five rounds of filtering and regeneration significantly enhances the precursor model's overall safety by an average of 40.9%. $\mathbf{(III)}$ Based on dual preference, we initiate the first exploration of multi-modal safety alignment within a constrained optimization. Experimental results demonstrate that Safe RLHF effectively improves both model helpfulness and safety. Specifically, Safe RLHF-V enhances model safety by 34.2% and helpfulness by 34.3%.

## Triage summary (abstract-level; NOT full-text audited)

- Safe RLHF-V extending dual-preference CMDP safety alignment to multimodal VLMs (BeaverTails-V).
- **Collection index:** [[papers/sweep-20261211-saferl/README|SafeRL Landscape Sweep (2026-12-11)]]
- **Sweep synthesis:** [[syntheses/sweep-20261211-saferl/SYN-SAFERL-LANDSCAPE-20261211|SafeRL Landscape Sweep (2026-12-11)]]
