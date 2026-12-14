---
type: paper
provenance: external-literature
paper_id: PPR-DOI-EF84E16734FDE12B
title: "CrashTransfer: Evaluating Autonomous Vehicle Safety with Dashcam Crash-Conditioned World Models"
authors: ["Kensuke Nakamura", "Wenhao Ding", "Ran Tian", "Apoorva Sharma", "Karen Leung", "Boris Ivanovic", "Marco Pavone", "Andrea Bajcsy", "Sushant Veer"]
year: 2026
doi: "10.48550/arxiv.2612.03058"
doi_type: arxiv-repository-doi
arxiv: "2612.03058v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2612.03058"
latest_url: "https://arxiv.org/abs/2612.03058"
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
categories: ["cs.RO", "cs.CV"]
primary_category: "cs.RO"
arxiv_comment: "11 tables, 5 figures"
sweep_id: sweep-20261214-rl-envs-update
sweep_cluster: "C4: Env Infrastructure, RLVR Stacks & World Models"
short_label: "CrashTransfer"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "6d44320c0a736ab78918e34020ee3f99891112a913aadfbb1dc2e0cbbc16cd04"
datacite_json_sha256: "df37d81f7920db61fa99b6dddaf5a3bb2a3d89a49afc5fa40f9c73ba837f81ad"
arxiv_abs_html_sha256: "02db9687592a47201f4814544a5656dd9afa321eb1ca44df90db6ccff990a528"
metadata_verified_on: 2026-12-14
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261214-rl-envs-update
tags: [paper, external-literature, sweep-20261214-rl-envs-update, rl-environments, agent-evals, verifiers, metadata-only]
---

# CrashTransfer: Evaluating Autonomous Vehicle Safety with Dashcam Crash-Conditioned World Models

> **Verification boundary:** identity, ordered listed authors, year, current version (`v2`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2612.03058v2` (published 2026-12-02, updated 2026-12-11; live abs label `v2`; primary category `cs.RO`).
- **Sweep cluster:** C4: Env Infrastructure, RLVR Stacks & World Models (`CrashTransfer`).
- **arXiv comment:** 11 tables, 5 figures
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Assessing the safety of autonomous driving policies requires evaluation in realistic scenarios with exposure to crashes and near-misses that are undesirable to collect at scale with production vehicle fleets. Physics-based simulation offers controlled, repeatable evaluation, but its usefulness depends on realistic models of surrounding-agent behavior. Driving world models can learn such behavior directly from observation data, yet models trained primarily on nominal driving often fail to reliably produce safety-critical interactions. We introduce CrashTransfer, a framework that leverages unstructured dashcam crash footage to construct reusable safety-critical driving scenarios for evaluation in physics-based simulation. Our core contribution is a reference-conditioned video world model that transfers unsafe interactions from naturalistic dashcam footage into counterfactual continuations of initially safe fleet driving scenes. An agentic reconstruction procedure then recovers trajectories from the generated videos and constructs simulator-ready driving logs. Replaying the recovered non-ego trajectories enables closed-loop evaluation of different policies against the same surrounding-agent behavior. In closed-loop log-replay evaluation, we deploy 11 driving policies and reveal that even the safest policies incur collisions in 18.4\% of our generated scenarios. Our results establish a practical route from naturalistic failure videos to reusable scenarios for closed-loop safety benchmarking.

## Triage summary (abstract-level; NOT full-text audited)

- Reference-conditioned video world model transferring naturalistic dashcam crashes into counterfactual simulator-ready logs for repeatable closed-loop AV safety benchmarking.
- **Collection index:** [[papers/sweep-20261214-rl-envs-update/README|RL Environments, Evals & Tasks Dec 14 Update]]
- **Sweep synthesis & GitHub directory:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-UPDATE-20261214]] (extending [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]])
