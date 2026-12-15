---
type: paper
provenance: external-literature
paper_id: PPR-DOI-A0DA016B570084AE
title: "Learning Libraries of Scheduling Heuristics with Verifiable Rewards"
authors: ["Saif Punjwani", "Zhiting Zhu", "Wael Boukhobza", "Jiang Yan Xu", "Cong Ding", "Micah Goldblum", "Klaus Ma"]
year: 2026
doi: "10.48550/arxiv.2612.20271"
doi_type: arxiv-repository-doi
arxiv: "2612.20271v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.20271"
latest_url: "https://arxiv.org/abs/2612.20271"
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
categories: ["cs.LG", "cs.AI", "cs.CL", "cs.DC"]
primary_category: "cs.LG"
github_repos: []
sweep_id: sweep-20261215-rl-envs-update
sweep_cluster: "C1: Automated RL Env & Task Synthesis"
short_label: "RuleForge"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "434333eb9b9d2d0042ceeafb849f3aad80b05f27d34b42068a9ec6ba301043fb"
datacite_json_sha256: "b3d8860a28ab749f97eba2691afce3dd48268e31dd749f3a8534f3a8fc86c0ec"
arxiv_abs_html_sha256: "e36595fccb1339719d30613cff62efc13c4b1a09e9f1ecb2509c1f22504c7d36"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261215-rl-envs-update
tags: [paper, external-literature, sweep-20261215-rl-envs-update, rl-environments, agent-evals, verifiers, metadata-only]
---

# Learning Libraries of Scheduling Heuristics with Verifiable Rewards

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2612.20271v1` (published 2026-12-12, updated 2026-12-12; live abs label `v1`; primary category `cs.LG`).
- **Digest source:** Shortlisted in Tuesday, December 15, 2026 digest (`attachments/arxiv-digest-20261215/appendix-shortlist.md`).
- **Sweep cluster:** C1: Automated RL Env & Task Synthesis (`RuleForge`).
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

NP-hard problems are expensive to solve exactly at scale, so practitioners resort to heuristics, hand-written rules that execute quickly and give acceptable approximate answers. Workload scheduling is one such case. If a system receives more requests than it can serve, the rule chooses the next request, and experts rewrite the rule when the workload or goals change. Since a priority rule is a concise expression, and a simulator can score it precisely on recorded traces, those scores can serve as verifiable rewards to teach a language model to write such rules. But no rule will work well across all traffic patterns and service targets, so our goal is a library of complementary heuristics. We introduce RuleForge, a framework for building this library. On each round, we ask a writer model to write rules given scheduling goals the current library misses, test the candidates in a simulator, and retain those that most improve the library. We train the writer with a Shapley-value reward we call library credit, which rates each candidate by what it contributes over the current library across all training goals (giving duplicates zero credit and dividing joint gains among samples). A separate selector model learns which rule to use in each window of a workload, and we repeat the process several times to build a small library. For the same simulator budget or GPU time, RuleForge beats thirteen LLM-driven baselines on overloaded LLM inference scheduling and all eleven LLM-driven baselines tested on four classical NP-hard problems (job-shop and flow-shop scheduling, bin packing, and the traveling salesman problem). We attribute most of RuleForge's gain over CALM's reward to library credit. Using two public GPU cluster traces, RuleForge rules beat replays of documented policies of eight production schedulers in meeting more goals, while deciding within microseconds.

## Triage summary (abstract-level; NOT full-text audited)

- Simulator-scored RLVR with Shapley-value library-credit rewards evolving complementary heuristic libraries for LLM serving and NP-hard scheduling.
- **Collection index:** [[papers/sweep-20261215-rl-envs-update/README|RL Environments, Evals & Tasks Dec 15 Update]]
- **Sweep synthesis & GitHub directory:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-UPDATE-20261215]] (extending [[SYN-RL-ENVIRONMENTS-AND-EVALS-UPDATE-20261214]] and [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]])
