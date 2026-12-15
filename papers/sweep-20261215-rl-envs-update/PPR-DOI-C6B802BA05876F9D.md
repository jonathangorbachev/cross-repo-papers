---
type: paper
provenance: external-literature
paper_id: PPR-DOI-C6B802BA05876F9D
title: "VINTAGE: Reinforcing Omni-Modal Captioning with Verifiable Fine-Grained Caption Reward and Advantage-Guided Attention Calibration"
authors: ["Yuk Kwan Chong", "Weihao Gao", "Qiao Jin", "Zeyu Xie", "Haorong Hong", "Yuexian Zou"]
year: 2026
doi: "10.48550/arxiv.2612.20632"
doi_type: arxiv-repository-doi
arxiv: "2612.20632v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.20632"
latest_url: "https://arxiv.org/abs/2612.20632"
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
categories: ["cs.CV"]
primary_category: "cs.CV"
github_repos: ["https://github.com/echo-ikun/VINTAGE"]
sweep_id: sweep-20261215-rl-envs-update
sweep_cluster: "C5: Verifiers, Rubrics & Reward Design"
short_label: "VINTAGE"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "80079003c5c6286c284f553bd54c332072c62559ed67702a95539a256e0ae987"
datacite_json_sha256: "46cfba4a5b01c9c6b56b5a16bb7a0b9185d58d8ed82f8dbf129e161cc1823a27"
arxiv_abs_html_sha256: "f118942469eddcb53007526345e97877e049b69bf40e3d023b2cdb2380ecfb71"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261215-rl-envs-update
tags: [paper, external-literature, sweep-20261215-rl-envs-update, rl-environments, agent-evals, verifiers, metadata-only]
---

# VINTAGE: Reinforcing Omni-Modal Captioning with Verifiable Fine-Grained Caption Reward and Advantage-Guided Attention Calibration

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2612.20632v1` (published 2026-12-13, updated 2026-12-13; live abs label `v1`; primary category `cs.CV`).
- **Digest source:** Shortlisted in Tuesday, December 15, 2026 digest (`attachments/arxiv-digest-20261215/appendix-shortlist.md`).
- **Sweep cluster:** C5: Verifiers, Rubrics & Reward Design (`VINTAGE`).
- **Official GitHub repo (HTTP 200 verified 2026-12-15):** [https://github.com/echo-ikun/VINTAGE](https://github.com/echo-ikun/VINTAGE)
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Real-world understanding, reasoning, and control require models to track fine-grained visual and auditory evidence as events unfold. Omni-modal video captioning provides a natural interface, translating audiovisual streams into detailed text for downstream understanding and control. Supervised fine-tuning instills detailed captioning patterns, but teacher-forced imitation introduces exposure bias, allowing errors to compound in long, dense captions. Reinforcement learning enables on-policy optimization beyond imitation learning, but prevalent LLM-as-a-judge rewards reduce open-ended caption quality to a holistic scalar score with limited transparency and verifiability. We propose Verifiable Caption Reward (VCR), which converts fine-grained audiovisual annotations into attribute-level multiple-choice questions (MCQs) spanning visual, auditory, temporal, and cross-modal evidence, and scores each caption by a frozen proxy LLM's answer accuracy. Yet this sequence-level scalar reward does not directly supervise attention allocation across audiovisual and textual tokens. We further propose Advantage-Guided Attention Calibration (AGC), which uses VCR-derived rollout advantages to calibrate attention patterns associated with audiovisual evidence preservation. Using VCR and AGC, we train VINTAGE, a 3B omni-modal captioner that outperforms 7B and 30B open-source baselines across fine-grained captioning, caption-based QA, and audio-only reasoning, achieves the best open-source UGC-VideoCap audio score, and surpasses Gemini-3.0-Pro on VDC accuracy (+4.7 points) and Video-SALMONN2 missing-information error (-1.21). Code will be released at https://github.com/echo-ikun/VINTAGE.

## Triage summary (abstract-level; NOT full-text audited)

- Replaces holistic LLM-as-a-judge scalars with attribute-level MCQ Verifiable Caption Rewards and advantage-guided attention calibration.
- **Collection index:** [[papers/sweep-20261215-rl-envs-update/README|RL Environments, Evals & Tasks Dec 15 Update]]
- **Sweep synthesis & GitHub directory:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-UPDATE-20261215]] (extending [[SYN-RL-ENVIRONMENTS-AND-EVALS-UPDATE-20261214]] and [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]])
