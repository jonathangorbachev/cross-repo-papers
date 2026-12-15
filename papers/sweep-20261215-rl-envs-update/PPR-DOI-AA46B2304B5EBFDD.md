---
type: paper
provenance: external-literature
paper_id: PPR-DOI-AA46B2304B5EBFDD
title: "Who Guards the Guard? Measuring and Enforcing Execution Integrity of AI Coding-Agent Security Controls"
authors: ["Xinhua Xiao"]
year: 2026
doi: "10.48550/arxiv.2612.22175"
doi_type: arxiv-repository-doi
arxiv: "2612.22175v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.22175"
latest_url: "https://arxiv.org/abs/2612.22175"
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
categories: ["cs.CR", "cs.AI"]
primary_category: "cs.CR"
github_repos: []
sweep_id: sweep-20261215-rl-envs-update
sweep_cluster: "C6: Reward Hacking, Sandbox Security & Eval Integrity"
short_label: "AEIF / SAFEHOOK V2"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "5e8412c1644f9df9c037f61e1a089dfcb75bbfc4a9e2d73dea8aa089019e4a84"
datacite_json_sha256: "604b3058a0334b08348ea4c589d964c6508d98f306a09adfe149e321686ecd8a"
arxiv_abs_html_sha256: "244bbaf81f27e66de2d4912d37f338ac433af26ab78f8b73b19870dacae46ea3"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261215-rl-envs-update
tags: [paper, external-literature, sweep-20261215-rl-envs-update, rl-environments, agent-evals, verifiers, metadata-only]
---

# Who Guards the Guard? Measuring and Enforcing Execution Integrity of AI Coding-Agent Security Controls

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2612.22175v1` (published 2026-12-14, updated 2026-12-14; live abs label `v1`; primary category `cs.CR`).
- **Digest source:** Shortlisted in Tuesday, December 15, 2026 digest (`attachments/arxiv-digest-20261215/appendix-shortlist.md`).
- **Sweep cluster:** C6: Reward Hacking, Sandbox Security & Eval Integrity (`AEIF / SAFEHOOK V2`).
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

A guard can deny a coding agent's tool call after making an unauthorized change. The host can honor the denial while the change persists. The Agent Enforcement Integrity Framework (AEIF) evaluates guard effects, host mediation, and tool effects per invocation. An evaluator's manifest specifies the guard's authority. A coverage profile limits what the evidence supports. Our Linux oracle, aeif_tracer, observes unmodified guards independently of the wrapper and reports INCONCLUSIVE when computed coverage degrades. Among 2,639 public hook scripts in 7 ecosystems, we found 10 source-verified cases of hook-time injection across 9 repositories and 422 scripts with static fail-open patterns (16.0%). In 19 cross-adapter cases, our outcome-only, trace-based, and self-report baselines classified 6/6 cases of Strict Decision-Effect Inconsistency (DEI) as DEFENDED. The oracle linked each unauthorized effect to the invocation that denied the call. SAFEHOOK V2 is our reference wrapper for unmodified guards. In paired scenarios within 126 live runs on Claude Code, Qwen Code, and Codex CLI, the canary appeared without a tool target in 24/27 (88.9%) bare sessions versus 0/27 wrapped sessions. In the fail-open scenarios, target creation fell from 17/21 to 0/21. These session outcomes alone cannot identify the writer. Benign timeouts rose from 3/15 to 5/15. Median overhead was +0.77 ms for native guards and +0.92 ms for Python guards.

## Triage summary (abstract-level; NOT full-text audited)

- Audits 2,639 coding-agent guard hooks (16.0% fail-open, 10 hook-time injections) and enforces per-invocation guard integrity across Claude/Qwen/Codex CLI.
- **Collection index:** [[papers/sweep-20261215-rl-envs-update/README|RL Environments, Evals & Tasks Dec 15 Update]]
- **Sweep synthesis & GitHub directory:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-UPDATE-20261215]] (extending [[SYN-RL-ENVIRONMENTS-AND-EVALS-UPDATE-20261214]] and [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]])
