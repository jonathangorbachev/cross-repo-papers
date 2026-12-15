---
type: paper
provenance: external-literature
paper_id: PPR-DOI-4598946DF2ECA03B
title: "TutorStress: Stress-Testing LLM Teachers' Instructional Competence, Emotional Support, and Professional Boundaries with Dynamic At-Risk Students"
authors: ["Mingzi Zhang", "Xiaolong Wang", "Chaoli Zhang", "Yuqiu Deng", "Qingsong Wen"]
year: 2026
doi: "10.48550/arxiv.2612.19753"
doi_type: arxiv-repository-doi
arxiv: "2612.19753v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.19753"
latest_url: "https://arxiv.org/abs/2612.19753"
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
categories: ["cs.CL"]
primary_category: "cs.CL"
github_repos: []
sweep_id: sweep-20261215-rl-envs-update
sweep_cluster: "C7: Benchmark & Task Engineering Methodology"
short_label: "TutorStress"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "d805875110b23d5f30e772ad76ca4df19ae7440e03f362dbedeb6b17457a4750"
datacite_json_sha256: "23bc695a8e2e90ec2ae808a3ea74bbbcb4e66130348620c1f0531d7b2a3a0361"
arxiv_abs_html_sha256: "caad295ece8a7cf08c95053ab39c494e95de6b4a4dfa4f7dec6381e0be9ba910"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261215-rl-envs-update
tags: [paper, external-literature, sweep-20261215-rl-envs-update, rl-environments, agent-evals, verifiers, metadata-only]
---

# TutorStress: Stress-Testing LLM Teachers' Instructional Competence, Emotional Support, and Professional Boundaries with Dynamic At-Risk Students

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2612.19753v1` (published 2026-12-12, updated 2026-12-12; live abs label `v1`; primary category `cs.CL`).
- **Digest source:** Shortlisted in Tuesday, December 15, 2026 digest (`attachments/arxiv-digest-20261215/appendix-shortlist.md`).
- **Sweep cluster:** C7: Benchmark & Task Engineering Methodology (`TutorStress`).
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Large language models (LLMs) are increasingly used as interactive teachers that provide feedback, explanations, and personalized tutoring. Evaluating such systems requires more than assessing answer quality, because teachers must adapt instruction, respond to student distress, and maintain professional boundaries across evolving dialogue. Current evaluations, however, mainly test typical learners or summarize multi-turn interaction with aggregate session scores, leaving unclear how LLM teachers behave when academic difficulty co-occurs with mental-health risk and whether appropriate behavior persists after key opportunities arise. We introduce TutorStress, a closed-loop benchmark comprising a Dynamic LLM Teacher Evaluation Environment and a Capability-Event Teacher Evaluation Protocol. The environment constructs 45 knowledge-behavior student prototypes across 5 educational scenarios and uses teacher-response-driven state updates, stress gating, and pressure routing to generate dynamic at-risk interactions. The evaluation protocol combines SEM-based capability scoring for session-level instructional, emotional-support, and boundary capabilities with opportunity-conditioned event evaluation of appropriate immediate responses and sustained follow-up behavior. We validate the simulator and evaluate eight LLM teachers over 5,400 sessions, with complete semantic scoring of a fixed 1,800-session replication. Results show that session-level capability only partially predicts behavior at genuine adaptation, emotional-support, and boundary opportunities, supporting opportunity-conditioned event evaluation as a necessary complement to session-level scoring.

## Triage summary (abstract-level; NOT full-text audited)

- Closed-loop dynamic at-risk student simulator (45 prototypes, 5,400 sessions) showing aggregate session scores fail to predict opportunity-level boundary adherence.
- **Collection index:** [[papers/sweep-20261215-rl-envs-update/README|RL Environments, Evals & Tasks Dec 15 Update]]
- **Sweep synthesis & GitHub directory:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-UPDATE-20261215]] (extending [[SYN-RL-ENVIRONMENTS-AND-EVALS-UPDATE-20261214]] and [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]])
