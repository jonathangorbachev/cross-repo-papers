---
type: paper
provenance: external-literature
paper_id: PPR-DOI-A8E2407C02F3F75E
title: "Separating Benign Micro-Slip from Grasp Failure: Cross-Gripper FiLM Tactile-Wrist Fusion and Cost-Aware Reflex Control under Stribeck Contact"
authors: ["Manu Pareek", "Atul Purohit", "Arya Shah"]
year: 2026
doi: "10.48550/arxiv.2612.25707"
doi_type: arxiv-repository-doi
arxiv: "2612.25707v1"
arxiv_id: "2612.25707"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.25707"
latest_url: "https://arxiv.org/abs/2612.25707"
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
categories: ["cs.RO", "cs.LG"]
primary_category: "cs.RO"
digest_date: 2026-12-17
digest_track: "SafeRL"
digest_subcluster: "Constrained Policy Optimization / Safe Control"
digest_listing_type: "cross"
digest_priority: P3
review_depth: targeted-full-text-in-memory
pdf_saved: false
metadata_verified_on: 2026-12-17
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: dec17-three-track-extension
digest_source: "[[syntheses/digest-20261217/SYN-DIGEST-20261217-THREE-TRACK|December 17 three-track digest synthesis]]"
tags: [paper, external-literature, digest-20261217-three-track, saferl, full-text-triage-in-memory]
---

# Separating Benign Micro-Slip from Grasp Failure: Cross-Gripper FiLM Tactile-Wrist Fusion and Cost-Aware Reflex Control under Stribeck Contact

> **Verification boundary:** Identity, ordered authors, year, version, categories, and DataCite repository DOI were verified against the official arXiv export API and DataCite API on 2026-12-17, with live `arxiv.org/abs/` withdrawal check. Findings below are first-party digest triage (author-reported, unverified by reproduction; `pdf_saved: false`). Repository DOI establishes no journal publication and no peer review.

## Record status

- **Active arXiv record** (`2612.25707v1`, published `2026-12-16T01:03:25Z`, updated `2026-12-16T01:03:25Z`).
- Primary category: `cs.RO` | Categories: `cs.RO, cs.LG`.
- Verified GitHub repository: —.
- Positive-evidence eligibility: **not assessed** (`RECALL_GATE_BLOCKED`).

## In-memory full-text triage (author-reported; NOT reproduced)

- **Track / Subcluster:** `SafeRL` / `Constrained Policy Optimization / Safe Control` | **Priority:** `P3` | **Depth:** targeted in-memory full text (`pdftotext - -`, `pdf_saved: false`).
- **Finding:** Studies pre-failure tactile-wrist slip detection and bounded cost-aware reflex control across 2,800 simulated MuJoCo episodes spanning five grippers (franka hand, robotiq 2f85, so arm jaw, finray tpu, digit gel) and seven articulated manipulation tasks under Coulomb (μ_k/μ_s = 1.00) and Gaussian Stribeck velocity-weakening (μ_k/μ_s = 0.70) contact via five-fold leave-one-gripper-out cross-validation (LOGO-CV) with conformal FPR calibration. Exposes the benign micro-slip trap: heuristic tactile shear-lag achieves 0.978 AUROC against zero-slip holds but drops to 0.640 operational AUROC against all held grasps (0.0% caught at the 5% target FPR), whereas on held-out Stribeck episodes (489 slips over test Seeds 2–4) at the 5% target, TacWrist-Concat TCN reaches 0.926 operational AUROC (53.4% caught, 58.0 ms median warning, 3.7% held FPR) and FiLM TacWrist-Fuse reaches 0.924 AUROC (51.7% caught, 75.0 ms median warning, 3.7% held FPR), exceeding Wrist-TCN (0.860) and Tac-TCN (0.885). On 75 feasible slip and 75 non-saturated hold trials per controller for fragile objects, a matched bounded proportional reflex (g_MLP = 0 ablation) achieves 41.3% uncrushed rescue (26.7% slip crush, 18.7% held crush, 0.82 N·s excess impulse), whereas cost-aware PPO rescues 38.7% without crushing (54.7% raw opened) while reducing slip crush to 24.0%, held crush to 13.3%, held false boosts from 73.3% to 65.3%, and excess impulse to 0.69 N·s—both far outperforming bang-bang tactile clamping (0.0% rescue, 96.0% slip crush) and a model-based CBF adaptive ratio filter (2.7% rescue, 85.3% slip crush). A separate 60-episode 3D 4-DoF simulation (36 N damage ceiling) shows a similar evaluation gap (1.000 zero-slip vs 0.678 operational tactile AUROC) and 97.1% uncrushed rescue (2.9% slip crush, 0.0% held crush) for a bounded tactile-wrist reflex.
- **Relevance & boundary:** Relevant to safe manipulation and conformal runtime monitoring by illustrating how excluding benign micro-slip distorts detector evaluation and how penalty-shaped PPO alters the rescue-versus-damage trade-off rather than uniformly beating a matched bounded proportional controller. Explicit limitations verified in the paper: all experiments are MuJoCo simulations that omit physical elastomer hysteresis, optical-marker drift, and asynchronous sensing; models train on a single seed (Seed 0) per fold so reported standard deviations do not measure retraining uncertainty; available records do not establish gripper-disjoint conformal threshold calibration or how engineered features map to encoder channels; the Coulomb comparison omits concatenation; and the 60-episode 3D simulation neither establishes transfer of the trained 1-DoF PPO policy nor provides per-metric denominators or confidence intervals.

### Verbatim anchors (checked against extracted PDF text)

> "Heuristic tactile shear-lag reaches 0.978 AUROC against zero-slip holds and 0.640 against all held grasps, including benign micro-slip."

> "For fragile objects, a bounded proportional reflex rescues 41.3% of feasible slips without crushing, versus 38.7% for cost-aware PPO. PPO reduces slip crush from 26.7% to 24.0% and excess grip impulse from 0.82 to 0.69 N · s."

## Author abstract (official arXiv API)

Fingertip tactile sensors can detect local slip before a grasp fails, but local slip can also occur during successful grasps. We study this distinction in 2,800 simulated MuJoCo episodes across five grippers and seven manipulation tasks. A heuristic tactile shear-lag detector reaches 0.978 AUROC against zero-slip holds and 0.640 when all held grasps are included. On held-out Stribeck test episodes at a 5% target false-positive rate, tactile-wrist concatenation catches 53.4% of failures with 58.0 ms median warning, while FiLM fusion catches 51.7% with 75.0 ms median warning. Warning times describe each method's caught failures. A bounded proportional reflex rescues 41.3% of feasible slips without crushing, versus 38.7% for cost-aware PPO. PPO reduces slip crush from 26.7% to 24.0% and excess grip impulse from 0.82 to 0.69 N s. A separate 60-episode 3D simulation shows a similar evaluation gap and illustrates bounded reflex control without establishing transfer of the trained 1-DoF PPO policy. All experiments are in simulation.

## Provenance & links

- arXiv abstract: https://arxiv.org/abs/2612.25707
- arXiv PDF (version-pinned): https://arxiv.org/pdf/2612.25707v1
- DataCite DOI: https://doi.org/10.48550/arxiv.2612.25707
- Three-track synthesis: [[syntheses/digest-20261217/SYN-DIGEST-20261217-THREE-TRACK|SYN-DIGEST-20261217-THREE-TRACK]]
- Collection index: [[papers/sweep-20261217-saferl-rlenvs/README|December 17 SafeRL & Tasks/Envs/Benchmarks/Verifiers collection]]
