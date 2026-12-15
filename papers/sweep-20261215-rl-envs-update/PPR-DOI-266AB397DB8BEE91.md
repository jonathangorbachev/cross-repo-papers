---
type: paper
provenance: external-literature
paper_id: PPR-DOI-266AB397DB8BEE91
title: "Trustworthy Evaluation of Deployed LLM Agents: Closing the Loop from Measurement to Release"
authors: ["Ruifeng Ren", "Gun Ahn"]
year: 2026
doi: "10.48550/arxiv.2611.07051"
doi_type: arxiv-repository-doi
arxiv: "2611.07051v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2611.07051"
latest_url: "https://arxiv.org/abs/2611.07051"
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
sweep_cluster: "C7: Benchmark & Task Engineering Methodology"
short_label: "Closed-Loop Deployed Agent Eval"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "d805875110b23d5f30e772ad76ca4df19ae7440e03f362dbedeb6b17457a4750"
datacite_json_sha256: "dd52e9d6a2fd95796fdf15e546cd4220ebce0d0cf28fa2616fdf4347ceebc968"
arxiv_abs_html_sha256: "cc9857825888dd85405f2430305920084eb04d5c9fd60667b745dad2e815dfa8"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261215-rl-envs-update
tags: [paper, external-literature, sweep-20261215-rl-envs-update, rl-environments, agent-evals, verifiers, metadata-only]
---

# Trustworthy Evaluation of Deployed LLM Agents: Closing the Loop from Measurement to Release

> **Verification boundary:** identity, ordered listed authors, year, current version (`v2`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2611.07051v2` (published 2026-11-04, updated 2026-12-13; live abs label `v2`; primary category `cs.AI`).
- **Digest source:** Shortlisted in Tuesday, December 15, 2026 digest (`attachments/arxiv-digest-20261215/appendix-shortlist.md`).
- **Sweep cluster:** C7: Benchmark & Task Engineering Methodology (`Closed-Loop Deployed Agent Eval`).
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Systems that pass validation still fail once deployed, and for LLM agents the gap opens twice: in the agent and in the judges that monitor it. We present closed-loop evaluation, a framework that treats post-deployment evaluation as measurement under biased raters and censored outcomes. It separates the acquisition of checkable observations from deterministic analysis, so that conclusions at four levels, from single calls to user outcomes, are computed by versioned rules; it admits an observation only when judges from different model families agree; and it closes two loops, one that corrects the evaluation and one that gates agent releases (tested offline). Applied to all real-user traffic of a production business-analysis agent (4,393 sessions, 964 double-rated), it shows that execution monitoring sees only 19% of flagged sessions, that the agent's long reports are free of internal contradiction in 20% of cases, a defect hidden when evaluators saw truncated text, and that rule-derived outcomes agree across models better than direct labels (kappa 0.84 vs. 0.52). Its self-audit forced eleven corrections: five judged items held only within one model family, and one only under one way of presenting the text (kappa 0.66 vs. 0.28). Six lessons for trustworthy evaluation in deployment follow.

## Triage summary (abstract-level; NOT full-text audited)

- Audits 4,393 real production agent sessions showing execution monitoring flags only 19% of defects and cross-family rule-derived outcomes lift kappa 0.52 to 0.84.
- **Collection index:** [[papers/sweep-20261215-rl-envs-update/README|RL Environments, Evals & Tasks Dec 15 Update]]
- **Sweep synthesis & GitHub directory:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-UPDATE-20261215]] (extending [[SYN-RL-ENVIRONMENTS-AND-EVALS-UPDATE-20261214]] and [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]])
