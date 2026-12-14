---
type: paper
provenance: external-literature
paper_id: PPR-DOI-9FCC8F2ED6FB605A
title: "Sabotage Evaluations for Frontier Models"
authors: ["Joe Benton", "Misha Wagner", "Eric Christiansen", "Cem Anil", "Ethan Perez", "Jai Srivastav", "Esin Durmus", "Deep Ganguli", "Shauna Kravec", "Buck Shlegeris", "Jared Kaplan", "Holden Karnofsky", "Evan Hubinger", "Roger Grosse", "Samuel R. Bowman", "David Duvenaud"]
year: 2024
doi: "10.48550/arxiv.2410.21514"
doi_type: arxiv-repository-doi
arxiv: "2410.21514v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2410.21514"
latest_url: "https://arxiv.org/abs/2410.21514"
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
categories: ["cs.LG", "cs.AI", "cs.CY"]
primary_category: "cs.LG"
sweep_id: sweep-20261213-rl-envs
sweep_cluster: "C6: Reward Hacking, Sandbox Security & Eval Integrity"
short_label: "Sabotage Evaluations"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "3f2b30895426954f6b341df8ed9b92cbe3c4cf462e3b28287ed20db235b471d7"
datacite_json_sha256: "27f06eade329d4e3869386d5e19c44325b131c066894637baf58cf5aa4ca070e"
arxiv_abs_html_sha256: "eeb685c2379d3fce84e9fadbb450e571a201dc49acfbfb07d7198235f2abf8c1"
metadata_verified_on: 2026-12-13
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261213-rl-envs
tags: [paper, external-literature, sweep-20261213-rl-envs, rl-environments, agent-evals, verifiers, metadata-only]
---

# Sabotage Evaluations for Frontier Models

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2410.21514v1` (published 2024-10-28, updated 2024-10-28; live abs label `v1`; primary category `cs.LG`).
- **Sweep cluster:** C6: Reward Hacking, Sandbox Security & Eval Integrity (`Sabotage Evaluations`).
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Sufficiently capable models could subvert human oversight and decision-making in important contexts. For example, in the context of AI development, models could covertly sabotage efforts to evaluate their own dangerous capabilities, to monitor their behavior, or to make decisions about their deployment. We refer to this family of abilities as sabotage capabilities. We develop a set of related threat models and evaluations. These evaluations are designed to provide evidence that a given model, operating under a given set of mitigations, could not successfully sabotage a frontier model developer or other large organization's activities in any of these ways. We demonstrate these evaluations on Anthropic's Claude 3 Opus and Claude 3.5 Sonnet models. Our results suggest that for these models, minimal mitigations are currently sufficient to address sabotage risks, but that more realistic evaluations and stronger mitigations seem likely to be necessary soon as capabilities improve. We also survey related evaluations we tried and abandoned. Finally, we discuss the advantages of mitigation-aware capability evaluations, and of simulating large-scale deployments using small-scale statistics.

## Triage summary (abstract-level; NOT full-text audited)

- Threat models and dual-objective evaluation environments testing covert codebase, decision, and oversight sabotage.
- **Collection index:** [[papers/sweep-20261213-rl-envs/README|RL Tasks, Environments, Verifiers & Evals Sweep (2024–2026)]]
- **Sweep synthesis:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]]
