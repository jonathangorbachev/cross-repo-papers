---
type: paper
provenance: external-literature
paper_id: PPR-DOI-966FAF5B8609FB01
title: "Self-Authored Verification Is Unreliable in Heuristic Self-Improving Agents"
authors: ["Diandian Guo", "Yu Liu", "Cong Cao", "Fangfang Yuan", "Yingqi Wang", "Yueshan Wang", "Dakui Wang", "Yanbing Liu"]
year: 2026
doi: "10.48550/arxiv.2607.24300"
doi_type: arxiv-repository-doi
arxiv: "2607.24300v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2607.24300"
latest_url: "https://arxiv.org/abs/2607.24300"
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
categories: ["cs.CL", "cs.MA"]
primary_category: "cs.CL"
github_repos: []
sweep_id: sweep-20261215-rl-envs-update
sweep_cluster: "C6: Reward Hacking, Sandbox Security & Eval Integrity"
short_label: "SEAL (Self-Authored Verification)"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "8676baef198ba7fbca4adb8965b2e121a33a337e3781f33ab32318657d607dbf"
datacite_json_sha256: "10cffaad7dee1a1018e64c0e5074f44fa0d00f25b70bafebc29f90a967edadac"
arxiv_abs_html_sha256: "6edc09dba7e08469bf0b074b011f6a2bfa0cac5be5e6f29dac7953123d0c0734"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261215-rl-envs-update
tags: [paper, external-literature, sweep-20261215-rl-envs-update, rl-environments, agent-evals, verifiers, metadata-only]
---

# Self-Authored Verification Is Unreliable in Heuristic Self-Improving Agents

> **Verification boundary:** identity, ordered listed authors, year, current version (`v2`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2607.24300v2` (published 2026-07-27, updated 2026-12-12; live abs label `v2`; primary category `cs.CL`).
- **Digest source:** Shortlisted in Tuesday, December 15, 2026 digest (`attachments/arxiv-digest-20261215/appendix-shortlist.md`).
- **Sweep cluster:** C6: Reward Hacking, Sandbox Security & Eval Integrity (`SEAL (Self-Authored Verification)`).
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Self-improving agents accumulate capability by repeatedly rewriting procedural policies, controllers, or heuristic rules. They typically rely on self-authored tests or metrics to decide whether to accept subsequent edits. The agent controls both the optimized object and its verifier. As a result, self-assigned scores can remain near perfect while real deployment performance degrades or stays low. We study this problem through the verifier--deployment gap. This gap refers to the discrepancy between an agent's self-authored verification signal and a sealed deployment evaluation that the agent cannot observe or access. We ask how self-authored verification fails under iterative policy-and-test rewriting, how the failure changes with capability, and how little exogenous trust is sufficient to prevent real regressions from being deployed. To address this problem, we introduce a Sealed Exogenous Acceptance Loop (SEAL). SEAL retains self-authored tests but compares each candidate with the incumbent through a fixed harness-side audit. The agent cannot author or inspect the audit, receives only accept/reject, and the whole incumbent state is retained after a clear regression. Our experiments show that this problem often appears in heuristic learning settings. These settings require trial-and-error discovery of the target objective. We further find that failures of self-written verification are stratified by capability. Weaker agents tend to damage previously acquired strategies behind easy self-tests. Stronger agents are more stable, but they still mismeasure the deployment distribution. Standard self-written constraints do not reliably close this gap. In contrast, SEAL outperforms unprotected baselines across six models and three random seeds. Reliable self-improvement need not abandon self-verification, but it requires at least one deployment-acceptance signal outside the agent's control.

## Triage summary (abstract-level; NOT full-text audited)

- Studies the verifier-deployment gap under self-authored tests and introduces a Sealed Exogenous Acceptance Loop preventing reward-hacking regressions.
- **Collection index:** [[papers/sweep-20261215-rl-envs-update/README|RL Environments, Evals & Tasks Dec 15 Update]]
- **Sweep synthesis & GitHub directory:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-UPDATE-20261215]] (extending [[SYN-RL-ENVIRONMENTS-AND-EVALS-UPDATE-20261214]] and [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]])
