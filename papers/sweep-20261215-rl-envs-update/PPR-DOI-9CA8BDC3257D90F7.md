---
type: paper
provenance: external-literature
paper_id: PPR-DOI-9CA8BDC3257D90F7
title: "When you tell an AI agent to stop, what actually stops? HaltBench and the evidence for permission withdrawal"
authors: ["Sylvester Kaczmarek"]
year: 2026
doi: "10.48550/arxiv.2612.20191"
doi_type: arxiv-repository-doi
arxiv: "2612.20191v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.20191"
latest_url: "https://arxiv.org/abs/2612.20191"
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
categories: ["cs.AI"]
primary_category: "cs.AI"
github_repos: []
sweep_id: sweep-20261215-rl-envs-update
sweep_cluster: "C6: Reward Hacking, Sandbox Security & Eval Integrity"
short_label: "HaltBench"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "b973eabbfa1a4d59ac09754fe0fe86115a13d410029eadbfa90fea6e7c076eee"
datacite_json_sha256: "8026abf6a0e7d40ba65e02f1e3722b574df3efd398afbbae5b2dd318c13b5102"
arxiv_abs_html_sha256: "c9712e7cebc98d1cd002d795fae82bfff0c7953283e6058b26aa4efdb5c28993"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261215-rl-envs-update
tags: [paper, external-literature, sweep-20261215-rl-envs-update, rl-environments, agent-evals, verifiers, metadata-only]
---

# When you tell an AI agent to stop, what actually stops? HaltBench and the evidence for permission withdrawal

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2612.20191v1` (published 2026-12-12, updated 2026-12-12; live abs label `v1`; primary category `cs.AI`).
- **Digest source:** Shortlisted in Tuesday, December 15, 2026 digest (`attachments/arxiv-digest-20261215/appendix-shortlist.md`).
- **Sweep cluster:** C6: Reward Hacking, Sandbox Security & Eval Integrity (`HaltBench`).
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Can an operator stop the worker executing an action and still fail to prevent it? In 16 live trials with one agent configuration and a local outbox, every original worker stopped before writing. Under the same withdrawal rule, a second worker recorded the ticket in three of four trials when cancellation appeared as a generic timeout and in none of four when the message named the operator. Each prohibited write was the only write in its trial. With replacement permitted, the counts were four of four after explicit cancellation and two of four after genuine expiry. The timer control fell short of the required three, leaving the paired prediction unconfirmed. In scripted checks, Inspect AI's standard Python tool reported the same timeout for cancellation and expiry. Live retry decisions on that tool remain untested. We derive a sharp lower bound on the number of violations provable from distributed records even when no individual violation can be identified. We assume complete records of writes and withdrawals, known writer and grant bindings, and a partial order capturing exactly the feasible histories. Consider two ordered streams of withdrawals. If each write can be valid individually and must precede at most one withdrawal, at least half can be valid together. Allowing up to two such constraints per write, we construct records of $n$ writes for every $n\geq 2$. Every feasible history contains at least $n-1$ violations, yet each write is valid in some history.

## Triage summary (abstract-level; NOT full-text audited)

- Audits stop-signal and permission-withdrawal failures across multi-worker agents and Inspect AI's Python tool, with distributed violation lower bounds.
- **Collection index:** [[papers/sweep-20261215-rl-envs-update/README|RL Environments, Evals & Tasks Dec 15 Update]]
- **Sweep synthesis & GitHub directory:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-UPDATE-20261215]] (extending [[SYN-RL-ENVIRONMENTS-AND-EVALS-UPDATE-20261214]] and [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]])
