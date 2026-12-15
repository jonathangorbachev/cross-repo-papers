---
type: paper
provenance: external-literature
paper_id: PPR-DOI-20C486C2A026B4EC
title: "Meta-Cognitive Memory Policy Optimization for Long-Horizon LLM Agents"
authors: ["Ziyan Liu", "Zhezheng Hao", "Yeqiu Chen", "Hong Wang", "Jingren Hou", "Ruiyi Ding", "Yongkang Yang", "Wence Ji", "Wei Xia", "Feng Liu"]
year: 2026
doi: "10.48550/arxiv.2605.30159"
doi_type: arxiv-repository-doi
arxiv: "2605.30159v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2605.30159"
latest_url: "https://arxiv.org/abs/2605.30159"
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
sweep_cluster: "C4: Env Infrastructure, RLVR Stacks & World Models"
short_label: "MMPO"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "de497dcd96f5cff533e414dcf4b0113595fb063c1611ea31a5ef7d967a476222"
datacite_json_sha256: "ae8bd73a21351a07b89b0badc4595f2a408018a1beb01d057d26372f15eeb33b"
arxiv_abs_html_sha256: "cf86699474ef22d650ed75180905597df2d7bd489242357260baa25ea873c818"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261215-rl-envs-update
tags: [paper, external-literature, sweep-20261215-rl-envs-update, rl-environments, agent-evals, verifiers, metadata-only]
---

# Meta-Cognitive Memory Policy Optimization for Long-Horizon LLM Agents

> **Verification boundary:** identity, ordered listed authors, year, current version (`v2`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2605.30159v2` (published 2026-05-28, updated 2026-12-14; live abs label `v2`; primary category `cs.AI`).
- **Digest source:** Shortlisted in Tuesday, December 15, 2026 digest (`attachments/arxiv-digest-20261215/appendix-shortlist.md`).
- **Sweep cluster:** C4: Env Infrastructure, RLVR Stacks & World Models (`MMPO`).
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Memory-augmented LLM agents tackle complex long-horizon tasks by recursively summarizing interaction trajectories into compact memory. However, existing approaches typically train these memory policies using outcome-based reinforcement learning, failing to localize where intermediate memory quality degrades. As interactions unfold, ambiguous recursive summaries progressively discard task-relevant information and introduce semantic noise. This exacerbates belief deviation, obscuring the agent's estimate of the latent task state and ultimately derailing long-horizon reasoning. We therefore argue that memory optimization should target not only trajectory-level success but also belief preservation during recursive summarization. To this end, we introduce Belief Entropy, a self-supervised proxy that probes how uncertain the model remains about the latent task state given its current memory. Based on this proxy, we propose Metacognitive Memory Policy Optimization (MMPO). Instead of relying only on sparse outcome-based signals, MMPO provides fine-grained, memory-specific supervision via explicitly penalizing summaries that induce high epistemic uncertainty. Experiments show that MMPO consistently outperforms existing methods on diverse long-horizon tasks, maintaining 97.1% performance even when scaled to 1.75M-token contexts.

## Triage summary (abstract-level; NOT full-text audited)

- Uses self-supervised Belief Entropy to penalize lossy recursive summaries in long-horizon agentic RL, keeping 97.1% accuracy at 1.75M-token contexts.
- **Collection index:** [[papers/sweep-20261215-rl-envs-update/README|RL Environments, Evals & Tasks Dec 15 Update]]
- **Sweep synthesis & GitHub directory:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-UPDATE-20261215]] (extending [[SYN-RL-ENVIRONMENTS-AND-EVALS-UPDATE-20261214]] and [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]])
