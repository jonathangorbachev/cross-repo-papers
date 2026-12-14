---
type: paper
provenance: external-literature
paper_id: PPR-DOI-1253DFAD2BC6A592
title: "OpenPhysics-Bench: Measuring Autonomous AI Research at the Frontier of Physics"
authors: ["Yixiong Chen", "Yue Ma", "Shujia Liang", "Bo Liu", "Yichen Feng", "Xinyi Bai", "Yitong Li", "Xinyang Han", "Yuetai Li", "Cara Li", "Yiyou Sun", "Sunan Xiang", "Weichen Zhang", "Zhuofeng Li", "Bartłomiej Czech", "Xiaoyan Fan", "Huanhai Zhou", "Uday Singh", "Huta Banjade", "Somnath Das", "Kenneth Shum", "Yunlin Peng", "Kangkai Liang", "Jionghao Wang", "Kaouther Tlili", "Liangchen Yan", "Chenzhuo Xue", "Yixian Chen", "Hodjat Mariji", "Yufeng Wang", "Yuan He", "Xiao Huang", "Ke Lin", "Ru Wang", "Jinduo Zhang", "Morteza Ahmadi", "Lakhan Bainsla", "Shizai Chu", "Sergei Dyda", "Paul Escapil-Inchauspé", "Chao Han", "Kangqiao Liu", "Nisha Sheoran", "Khuram Walayat", "Chongyuan Xu", "Saiyang Zhang", "Chengqi Zhang", "Zehong Zhao", "Min Chen", "Xiao Cui", "Chan Li", "Xinge Liu", "Zheng Miao", "Shang Wang", "Fu Xu", "Lida Xu", "Zhongyi Yang", "Allen Zang", "Minhan Gao", "Fubin Yan", "Ruxuan Dong", "Jingxu Xie", "Liheng Lai", "Anthony Qin", "Yifan Wang", "Ted Rothschild", "Anwesha Mishra", "Rudra Bharat", "Muktahal Birring", "Robert S. MacKay", "Radha Poovendran", "Péter Kránitz", "Alan Yuille"]
year: 2026
doi: "10.48550/arxiv.2612.18501"
doi_type: arxiv-repository-doi
arxiv: "2612.18501v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.18501"
latest_url: "https://arxiv.org/abs/2612.18501"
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
github_repos: ["https://github.com/OpenRSI-Foundation/openphysics-bench"]
sweep_id: sweep-20261214-rl-envs-update
sweep_cluster: "C7: Benchmark & Task Engineering Methodology"
short_label: "OpenPhysics-Bench"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "6d44320c0a736ab78918e34020ee3f99891112a913aadfbb1dc2e0cbbc16cd04"
datacite_json_sha256: "c133964fbbc02886fd437381bfbf9048b2d302ef1e9aec0147b844aa6263e8ff"
arxiv_abs_html_sha256: "4feac6640889551a54313326455c59f5099305a9e35a9714f74a57ca421e2f3f"
metadata_verified_on: 2026-12-14
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261214-rl-envs-update
tags: [paper, external-literature, sweep-20261214-rl-envs-update, rl-environments, agent-evals, verifiers, metadata-only]
---

# OpenPhysics-Bench: Measuring Autonomous AI Research at the Frontier of Physics

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2612.18501v1` (published 2026-12-11, updated 2026-12-11; live abs label `v1`; primary category `cs.AI`).
- **Sweep cluster:** C7: Benchmark & Task Engineering Methodology (`OpenPhysics-Bench`).
- **Official GitHub repo (HTTP 200 verified 2026-12-14):** [https://github.com/OpenRSI-Foundation/openphysics-bench](https://github.com/OpenRSI-Foundation/openphysics-bench)
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Can autonomous AI agents make verifiable advances on open problems in physics? Answering this question requires measuring scientific progress when the optimal solution is unknown. We introduce OpenPhysics-Bench, a benchmark of 50 research tasks across seven subdomains of physics, including 41 open research problems. Each task establishes a research reference from the literature or verified results and uses a programmatic verifier to measure further progress. The benchmark is validated through domain-expert review, adversarial verifier testing, and trajectory audits. Using OpenPhysics-Bench, we evaluate 20 model-harness configurations across 1,200 autonomous research runs, with a six-hour budget per task. AI agents advance beyond established research references on 30 of the 41 open problems. Agents are more successful at advancing existing results through rigorous proofs and certified computations than through new constructions or optimization. Beyond benchmark performance, these experiments yield 35 new scientific results identified through independent verification and literature comparison. Among them, agents establish optimal distances for seven quantum error-correcting code-table entries, rigorously prove the existence of periodic three-body orbits, and construct a configuration of five equal positive charges with more equilibrium points than conjectured by Maxwell.

## Triage summary (abstract-level; NOT full-text audited)

- 50 frontier physics research tasks (41 open problems) graded via programmatic verifiers validated by domain experts, adversarial verifier testing, and trajectory audits.
- **Collection index:** [[papers/sweep-20261214-rl-envs-update/README|RL Environments, Evals & Tasks Dec 14 Update]]
- **Sweep synthesis & GitHub directory:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-UPDATE-20261214]] (extending [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]])
