---
type: paper
provenance: external-literature
paper_id: PPR-DOI-25AFB18D97658DCA
title: "Provenance Tracing for World Models: Was This Agent Trained in My World Model?"
authors: ["Bihe Zhao", "Xun Wang", "Franziska Boenisch", "Adam Dziedzic"]
year: 2026
doi: "10.48550/arxiv.2612.22953"
doi_type: arxiv-repository-doi
arxiv: "2612.22953v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.22953"
latest_url: "https://arxiv.org/abs/2612.22953"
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
github_repos: []
sweep_id: sweep-20261215-rl-envs-update
sweep_cluster: "C4: Env Infrastructure, RLVR Stacks & World Models"
short_label: "DreamPrint"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "7f28df5db92c66f9b504a250cb9604b04df8b7d0ac005324de27e0d0bc153845"
datacite_json_sha256: "c4545c8e5c85888aa295202d42ddeab8e9dca7fc8e9bfb695f5b9d6cce864a4c"
arxiv_abs_html_sha256: "46f691eb4d182ea5a5ce03f745187135f2e97d5544b394b8858f6e7f3636f8d8"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261215-rl-envs-update
tags: [paper, external-literature, sweep-20261215-rl-envs-update, rl-environments, agent-evals, verifiers, metadata-only]
---

# Provenance Tracing for World Models: Was This Agent Trained in My World Model?

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2612.22953v1` (published 2026-12-14, updated 2026-12-14; live abs label `v1`; primary category `cs.LG`).
- **Digest source:** Shortlisted in Tuesday, December 15, 2026 digest (`attachments/arxiv-digest-20261215/appendix-shortlist.md`).
- **Sweep cluster:** C4: Env Infrastructure, RLVR Stacks & World Models (`DreamPrint`).
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

World models have become foundational environments for agent training, as training in imagination is more efficient than collecting expensive real-world interactions. However, no existing mechanism can verify whether a deployed agent originated from a specific world model. We propose DreamPrint, the first method to trace agents to the world model they were trained in. We watermark the world model by planting key-dependent signals into the policies of agents trained inside it. The watermark can later be recovered by querying the agent alone to determine whether the agent was trained in a given world model. To embed the watermark, the owner of a world model uses a secret key to select certain latent states, referred to as anchor latents, and pairs each anchor latent with an anchor action. The world model is then slightly biased whenever an agent takes the anchor action near an anchor latent. Through ordinary reinforcement learning, the agent absorbs a preference for the anchor actions near those latents. We evaluate our method across five state-of-the-art world models and obtain high detection rates at low false-positive rates, while retaining the task performance of the marked agents.

## Triage summary (abstract-level; NOT full-text audited)

- Watermarks RL world models via key-selected anchor-latent action biases so policies trained inside inherit verifiable behavioral provenance.
- **Collection index:** [[papers/sweep-20261215-rl-envs-update/README|RL Environments, Evals & Tasks Dec 15 Update]]
- **Sweep synthesis & GitHub directory:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-UPDATE-20261215]] (extending [[SYN-RL-ENVIRONMENTS-AND-EVALS-UPDATE-20261214]] and [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]])
