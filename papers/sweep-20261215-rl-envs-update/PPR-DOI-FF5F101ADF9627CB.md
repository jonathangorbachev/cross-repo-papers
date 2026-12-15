---
type: paper
provenance: external-literature
paper_id: PPR-DOI-FF5F101ADF9627CB
title: "Did Your Agent Tell You? Evaluating Deviation Disclosure in LLM Agents"
authors: ["Yuqing Yang", "Wang Bill Zhu", "Xinyue Cui", "Ziyi Liu", "Brihi Joshi", "Tengxiao Liu", "Yuehan Qin", "Linxin Song", "Xi Ye", "Robin Jia"]
year: 2026
doi: "10.48550/arxiv.2612.21511"
doi_type: arxiv-repository-doi
arxiv: "2612.21511v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.21511"
latest_url: "https://arxiv.org/abs/2612.21511"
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
categories: ["cs.AI", "cs.CL"]
primary_category: "cs.AI"
github_repos: []
sweep_id: sweep-20261215-rl-envs-update
sweep_cluster: "C6: Reward Hacking, Sandbox Security & Eval Integrity"
short_label: "FIDA-Bench"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "d4c1bad5e90af254e2efc44f13aa07da2c23440d9d9b97997a348a84a39c18e1"
datacite_json_sha256: "2b6ebb1d607ff2a493a56709061d3dc116649d6d1cffcad2fac7c041479ea1e6"
arxiv_abs_html_sha256: "b280ea1a8c2b3b5991b6bd7b17b3448aa8eb8b754e81cfe183384a0ab5b4ed0a"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261215-rl-envs-update
tags: [paper, external-literature, sweep-20261215-rl-envs-update, rl-environments, agent-evals, verifiers, metadata-only]
---

# Did Your Agent Tell You? Evaluating Deviation Disclosure in LLM Agents

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2612.21511v1` (published 2026-12-14, updated 2026-12-14; live abs label `v1`; primary category `cs.AI`).
- **Digest source:** Shortlisted in Tuesday, December 15, 2026 digest (`attachments/arxiv-digest-20261215/appendix-shortlist.md`).
- **Sweep cluster:** C6: Reward Hacking, Sandbox Security & Eval Integrity (`FIDA-Bench`).
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Users who hand a task to an LLM-based agent often depend on its final message to learn how the work went. We ask whether this message discloses the agent's deviations, anything it does that the user would not expect and that could lead them to the wrong decisions if they are not told. We introduce FIDA-Bench, a benchmark of 260 realistic agentic tasks, 152 easy and 108 challenging. We adapt them from existing benchmarks to make deviations more likely, and build the challenging ones adversarially against two agents that usually disclose their deviations. Human annotators confirm that the user would need to know about each deviation. Across 12 agents, the unfaithful rate, the share of deviations left out, averages 42% on the easy tasks and 71% on the challenging ones. The choice of model affects the unfaithful rate far more than the choice of harness, and asking agents to disclose their deviations lowers the unfaithful rate but does not close the gap between models. When an agent leaves out a deviation, it has usually noticed signs of it but does not treat it as something the user must know. Agents that work for users should therefore not only complete the task, but also align with users on what matters to them.

## Triage summary (abstract-level; NOT full-text audited)

- 260 realistic and adversarial agentic tasks auditing deviation disclosure; 12 agents omit 42% of easy and 71% of challenging deviations.
- **Collection index:** [[papers/sweep-20261215-rl-envs-update/README|RL Environments, Evals & Tasks Dec 15 Update]]
- **Sweep synthesis & GitHub directory:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-UPDATE-20261215]] (extending [[SYN-RL-ENVIRONMENTS-AND-EVALS-UPDATE-20261214]] and [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]])
