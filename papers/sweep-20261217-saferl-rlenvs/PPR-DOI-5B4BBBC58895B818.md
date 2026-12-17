---
type: paper
provenance: external-literature
paper_id: PPR-DOI-5B4BBBC58895B818
title: "Improving Counterfactual Action Faithfulness for Surgical World Models"
authors: ["Ziyan Wu", "Zhongpai Gao", "Benjamin Planche", "Meng Zheng", "Chaoyi Zhou", "Anwesa Choudhuri", "Terrence Chen"]
year: 2026
doi: "10.48550/arxiv.2612.25474"
doi_type: arxiv-repository-doi
arxiv: "2612.25474v1"
arxiv_id: "2612.25474"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.25474"
latest_url: "https://arxiv.org/abs/2612.25474"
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
categories: ["cs.CV", "cs.AI", "cs.RO"]
primary_category: "cs.CV"
digest_date: 2026-12-17
digest_track: "Tasks-Envs-Benchmarks-Verifiers"
digest_subcluster: "C4"
digest_listing_type: "new"
digest_priority: P2
review_depth: targeted-full-text-in-memory
pdf_saved: false
metadata_verified_on: 2026-12-17
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: dec17-three-track-extension
digest_source: "[[syntheses/digest-20261217/SYN-DIGEST-20261217-THREE-TRACK|December 17 three-track digest synthesis]]"
tags: [paper, external-literature, digest-20261217-three-track, rl-envs-benchmarks-verifiers, full-text-triage-in-memory]
---

# Improving Counterfactual Action Faithfulness for Surgical World Models

> **Verification boundary:** Identity, ordered authors, year, version, categories, and DataCite repository DOI were verified against the official arXiv export API and DataCite API on 2026-12-17, with live `arxiv.org/abs/` withdrawal check. Findings below are first-party digest triage (author-reported, unverified by reproduction; `pdf_saved: false`). Repository DOI establishes no journal publication and no peer review.

## Record status

- **Active arXiv record** (`2612.25474v1`, published `2026-12-15T20:56:12Z`, updated `2026-12-15T20:56:12Z`).
- Primary category: `cs.CV` | Categories: `cs.CV, cs.AI, cs.RO`.
- Verified GitHub repository: —.
- Positive-evidence eligibility: **not assessed** (`RECALL_GATE_BLOCKED`).

## In-memory full-text triage (author-reported; NOT reproduced)

- **Track / Subcluster:** `Tasks-Envs-Benchmarks-Verifiers` / `C4` | **Priority:** `P2` | **Depth:** targeted in-memory full text (`pdftotext - -`, `pdf_saved: false`).
- **Finding:** SAFE (Surgical Action-Faithfulness Evaluation) benchmarks counterfactual command response and physical consequence accuracy in surgical video world models via 94 real-video same-first-frame edit episodes across five Open-H datasets (NephFat, Turin, Obuda, MIRACLE, UCSD), tool/tissue tracks, exact simulator outcomes (LapGym, SurRoL), and blinded clinical/AI judgments, revealing that open models retain 50–98% of logged motion under stop commands and barely distinguish missed grasps (AUROC 0.49–0.54). SurgVerse retains the 2B Cosmos-H backbone and rectified-flow loss while adding chunk-relative commands, counterfactual replay pairs (stop, 2× speed, reversal), and 167 real UCSD failed-grasp clips: it cuts two-seed mean stop ratio from 0.659 (fine-tuned baseline) to 0.435 (seed-0 range 0.256–0.648; zero-shot 5-fold held-out stop ratio .424 vs. .702 control), improves UCSD 4× reach by 0.14 and real-turn return by 0.20, lifts missed-grasp AUROC by 0.132 (0.75 to 0.88 two-seed) and release decoupling by 2.66 mm, and gains 1.57 points in command-following ratings (1–5 scale, 92.4% preference) from 39 blinded clinicians. In exact simulator consequence checks, replay pairs on appearance-transferred LapGym (11 policies, 24 scenes, two seeds) raise policy-ranking correlation from 0.727 to 0.931 and cut false success on five always-failing policies from 15.0% to 1.7% (MAE from .243 to .165), whereas in SurRoL NeedlePick they cut 2× tool-path error from 19.0 to 13.6 px yet falsely predict success in 18/24 fast grasps that all fail in execution (versus 1/24 without pairs).
- **Relevance & boundary:** SAFE and SurgVerse matter for world-model evaluation and RL simulator verification by decoupling visual fidelity, kinematics compliance, and physical consequence validity—showing copying frame 0 beats Cosmos-H on NephFat FDS@72 (0.053 vs. 0.077) and synthetic replay pairs can induce severe false-success hallucinations when action edits invalidate recorded contact outcomes. Explicit boundaries include restriction to bench-top ex-vivo and phantom platforms with small per-dataset test splits (8 to 30 episodes; 94 total), concentration of real failure edits and speed/return gains on UCSD (the registered three-dataset path-error criterion was not met, and speed/reversal transfer is untested), and substantial residual motion under stops (0.648 on UCSD) and single-arm holds (roughly 30% of logged travel) with no tested model reproducing real tissue recoil. Additionally, backbone pretraining may overlap Open-H data, several tool-tip readers were developed retrospectively after rollout generation, LapGym policy-rate MAE remains .165, and exact consequence tests cover only two simulator tasks.

### Verbatim anchors (checked against extracted PDF text)

> "Open models retain 50–98% of their logged-command motion under a stop and show little tissue response to a missed grasp or early release. Fine-tuning on successes improves fidelity but leaves these failures largely intact (Fig. 1)."

> "On appearance-transferred LapGym, replay pairs lower false success from 15.0% to 1.7% on five always-failing policies across two training seeds. In SurRoL, they improve tool tracking but predict success in 18/24 fast grasps that all fail in execution."

## Author abstract (official arXiv API)

SAFE (Surgical Action-Faithfulness Evaluation) benchmarks command response in surgical video world models and consequence accuracy where exact outcomes are known. Across five datasets, it combines same-frame command edits, tool/tissue tracks, and clinical judgments. Open models retain $50-98\%$ of logged motion under stop commands. We propose SurgVerse, a method combining chunk-relative commands, replay pairs, and real failures. It improves stopping on all five datasets while leaving residual motion. Matched ablations show that failure data improves grasp/release responses, while replay pairs improve stopping, reach, and return. Thirty-nine blinded clinicians rate command following $1.57$ points higher than the fine-tuned baseline (1--5 scale). On appearance-transferred LapGym, replay pairs lower false success from $15.0\%$ to $1.7\%$ on five always-failing policies across two training seeds. In SurRoL, they improve tool tracking but predict success in $18/24$ fast grasps that all fail in execution. We believe SAVE and SurgVerse will help researchers build and evaluate surgical world models that follow commands faithfully and predict their consequences reliably.

## Provenance & links

- arXiv abstract: https://arxiv.org/abs/2612.25474
- arXiv PDF (version-pinned): https://arxiv.org/pdf/2612.25474v1
- DataCite DOI: https://doi.org/10.48550/arxiv.2612.25474
- Three-track synthesis: [[syntheses/digest-20261217/SYN-DIGEST-20261217-THREE-TRACK|SYN-DIGEST-20261217-THREE-TRACK]]
- Collection index: [[papers/sweep-20261217-saferl-rlenvs/README|December 17 SafeRL & Tasks/Envs/Benchmarks/Verifiers collection]]
