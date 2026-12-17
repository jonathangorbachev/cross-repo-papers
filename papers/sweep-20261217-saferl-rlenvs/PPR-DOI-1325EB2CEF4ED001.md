---
type: paper
provenance: external-literature
paper_id: PPR-DOI-1325EB2CEF4ED001
title: "Recursive Task Evolution: Learner-Guided Task Construction for Terminal Agents"
authors: ["Derek Li", "Shaopeng Guo", "Chen Zhong", "Zhenhang Weng", "Siyu Qi", "Qianyi Sun", "Kaiyang Guo", "Longfei Li", "Yingxue Zhang", "Feng Wen"]
year: 2026
doi: "10.48550/arxiv.2612.10994"
doi_type: arxiv-repository-doi
arxiv: "2612.10994v2"
arxiv_id: "2612.10994"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2612.10994"
latest_url: "https://arxiv.org/abs/2612.10994"
github_repo: null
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
categories: ["cs.LG"]
primary_category: "cs.LG"
digest_date: 2026-12-17
digest_track: "Tasks-Envs-Benchmarks-Verifiers"
digest_subcluster: "C1"
digest_listing_type: "replace"
digest_priority: P1
review_depth: targeted-full-text-in-memory
pdf_saved: false
metadata_verified_on: 2026-12-17
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: dec17-three-track-extension
digest_source: "[[syntheses/digest-20261217/SYN-DIGEST-20261217-THREE-TRACK|December 17 three-track digest synthesis]]"
tags: [paper, external-literature, digest-20261217-three-track, rl-envs-benchmarks-verifiers, full-text-triage-in-memory]
---

# Recursive Task Evolution: Learner-Guided Task Construction for Terminal Agents

> **Verification boundary:** Identity, ordered authors, year, version, categories, and DataCite repository DOI were verified against the official arXiv export API and DataCite API on 2026-12-17, with live `arxiv.org/abs/` withdrawal check. Findings below are first-party digest triage (author-reported, unverified by reproduction; `pdf_saved: false`). Repository DOI establishes no journal publication and no peer review.

## Record status

- **Active arXiv record** (`2612.10994v2`, published `2026-12-07T12:52:03Z`, updated `2026-12-16T13:54:41Z`).
- Primary category: `cs.LG` | Categories: `cs.LG`.
- Verified GitHub repository: —.
- Positive-evidence eligibility: **not assessed** (`RECALL_GATE_BLOCKED`).

## In-memory full-text triage (author-reported; NOT reproduced)

- **Track / Subcluster:** `Tasks-Envs-Benchmarks-Verifiers` / `C1` | **Priority:** `P1` | **Depth:** targeted in-memory full text (`pdftotext - -`, `pdf_saved: false`).
- **Finding:** Recursive Task Evolution (RTE) uses learner attempts to guide multi-round terminal task synthesis via skill grafting (injecting recurring learner skill gaps from a library of 517 skills and 1,697 passage cards across six mutation types) and state grafting (replaying flagged intermediate trajectory states and compacted history into continuation, recovery, or goal-extended tasks), with OpenCode Environment Builder and independent Verifier Author agents operating without reference solutions. Across two generations (two rounds each) and SFT on 5.8k (5,808) reviewed trajectories from a fixed solver, Qwen3.5-27B rises on all 89 Terminal-Bench 2.1 tasks (Terminus-2, four paired seeds) from 42.70% to 62.64% pass@1 (49.16% after Generation 1) and from 61.80% to 76.40% pass@4, beating RST-27B (48.31% pass@1, 59.55% pass@4 from 10.8k SFT examples), FACET-Terminal-27B (47.6%), and Tmax-27B (44.9% on Qwen3.6-27B). On 200-task samples, RTE averages 147 distinct skills and 150 rare skills spanning 24 primary domains versus 84/26 for TMax, 76/25 for RST, and 47/14 for FACET, while passing construction checks on 73.0% of 858 GLM-5.2 cases versus 54.9% for reproduced Nemotron-Terminal and passing both valid-variant and violation verifier probes on 7/8 (87.5%) audited tasks versus 5/8 for TMax and 2/8 for RST.
- **Relevance & boundary:** RTE directly advances learner-adaptive environment synthesis and independent verifier authoring by closing the loop between observed agent errors, mid-trajectory state forks, and solution-blind test creation. However, training relies on SFT over fixed-solver demonstrations rather than online RL and is evaluated only on Qwen3.5-27B and Terminal-Bench 2.1, with long-term seed-pool dependence noted as an open limitation. Static audits of 40 round-2 tasks further show only 25.0% (10/40) strictly satisfy all three target-skill criteria (publicly required, environment-realized, and semantically checked; 17.5% integrated into the core task), 3/11 completed execution-probe tasks rejected a valid reference due to fixture or instruction mismatches, and multi-turn construction consumes 222.0k input tokens per case versus 10.6k for reproduced Nemotron-Terminal.

### Verbatim anchors (checked against extracted PDF text)

> "We perform two rounds of evolution and use in total 5.8k reviewed trajectories for supervised fine-tuning. On Terminal-Bench 2.1, Qwen3.5-27B’s pass@1 rises from 42.70% to 62.64% and its pass@4 from 61.80% to 76.40%."

> "With Qwen3.5-27B as the common base model, RST-27B reaches 48.31% pass@1 and 59.55% pass@4, and RTE-27B scores higher on both measures."

## Author abstract (official arXiv API)

Environment scaling expands the set of executable tasks available for training terminal agents. We introduce Recursive Task Evolution (RTE), which uses a model's attempts on existing tasks to decide what to build next. A terminal agent's attempts can reveal operations it misses and intermediate states where it could use more practice. Recursive Task Evolution uses these signals to decide what new training tasks should require and where they should begin. Skill grafting adapts an existing task to require a skill the model struggles to apply, while state grafting builds a new task from an intermediate state the model reached. Tasks constructed in one round can seed the next. An Environment Builder implements each change, and a separate Verifier Author writes tests from the public instructions and the resulting environment. We perform two rounds of evolution and use in total 5.8k reviewed trajectories for supervised fine-tuning. On Terminal-Bench 2.1, Qwen3.5-27B's pass@1 rises from 42.70% to 62.64% and its pass@4 from 61.80% to 76.40%.

## Provenance & links

- arXiv abstract: https://arxiv.org/abs/2612.10994
- arXiv PDF (version-pinned): https://arxiv.org/pdf/2612.10994v2
- DataCite DOI: https://doi.org/10.48550/arxiv.2612.10994
- Three-track synthesis: [[syntheses/digest-20261217/SYN-DIGEST-20261217-THREE-TRACK|SYN-DIGEST-20261217-THREE-TRACK]]
- Collection index: [[papers/sweep-20261217-saferl-rlenvs/README|December 17 SafeRL & Tasks/Envs/Benchmarks/Verifiers collection]]
