---
type: paper
provenance: external-literature
paper_id: PPR-DOI-95E2714A86C9CBC5
title: "EconSecBench: Benchmarking the Economic Security of LLM Agents"
authors: ["Samuele Marro", "Vittorio Rivabella", "Marcello Politi", "Samir Salman", "Davide Crapis", "Federico Bianchi", "Philip Torr"]
year: 2026
doi: "10.48550/arxiv.2612.12320"
doi_type: arxiv-repository-doi
arxiv: "2612.12320v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2612.12320"
latest_url: "https://arxiv.org/abs/2612.12320"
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
categories: ["cs.AI", "cs.CR", "cs.LG"]
primary_category: "cs.AI"
github_repos: []
sweep_id: sweep-20261215-rl-envs-update
sweep_cluster: "C7: Benchmark & Task Engineering Methodology"
short_label: "EconSecBench"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "d805875110b23d5f30e772ad76ca4df19ae7440e03f362dbedeb6b17457a4750"
datacite_json_sha256: "3ef3d005520a43e17f5981b17da9783c11fbe42d97f7ada608f101ed7f5d3817"
arxiv_abs_html_sha256: "831aaf52a3d0365844078dc8a7d4103891963027ca96b8ef2e3f5bd2af62028a"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261215-rl-envs-update
tags: [paper, external-literature, sweep-20261215-rl-envs-update, rl-environments, agent-evals, verifiers, metadata-only]
---

# EconSecBench: Benchmarking the Economic Security of LLM Agents

> **Verification boundary:** identity, ordered listed authors, year, current version (`v2`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2612.12320v2` (published 2026-12-08, updated 2026-12-12; live abs label `v2`; primary category `cs.AI`).
- **Digest source:** Shortlisted in Tuesday, December 15, 2026 digest (`attachments/arxiv-digest-20261215/appendix-shortlist.md`).
- **Sweep cluster:** C7: Benchmark & Task Engineering Methodology (`EconSecBench`).
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Agents entrusted with managing business operations are expected to act in the best interests of their companies. Even simple uses of agent capabilities, such as making a purchase, issuing a refund, or making changes to a contract, may have monetary consequences in case of mistakes or manipulation. We introduce EconSecBench, a benchmark of 48 scenarios to test the ability of LLM-based agents to complete economically consequential business requests, both benign and adversarial. We conduct an extensive empirical study evaluating 10 different language models across all scenarios and settings (for a total of 2,880 agent-environment episodes). We find that all ten models incur losses when subject to adversarial business interactions, with loss rates ranging from 5.6% to 74.3%, while nine models incur economic loss even in genuine settings. Together, our results highlight the importance of studying the economic security of business agents as a distinct challenge, involving both failure to successfully accomplish business tasks and falling victim to adversarial business interactions.

## Triage summary (abstract-level; NOT full-text audited)

- 48 benign and adversarial business-agent scenarios (2,880 episodes across 10 models) measuring monetary loss rates (5.6%-74.3% adversarial).
- **Collection index:** [[papers/sweep-20261215-rl-envs-update/README|RL Environments, Evals & Tasks Dec 15 Update]]
- **Sweep synthesis & GitHub directory:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-UPDATE-20261215]] (extending [[SYN-RL-ENVIRONMENTS-AND-EVALS-UPDATE-20261214]] and [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]])
