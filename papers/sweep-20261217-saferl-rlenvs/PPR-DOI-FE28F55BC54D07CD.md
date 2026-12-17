---
type: paper
provenance: external-literature
paper_id: PPR-DOI-FE28F55BC54D07CD
title: "Correlation Is Not Agreement: Rethinking World Models as Robot Policy Evaluators"
authors: ["Qin Zhao", "Haobo Li", "Yanhong Zeng", "Xinyang Wang", "Zeyu Lou", "Yujun Shen", "Bo Dai"]
year: 2026
doi: "10.48550/arxiv.2612.26425"
doi_type: arxiv-repository-doi
arxiv: "2612.26425v1"
arxiv_id: "2612.26425"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.26425"
latest_url: "https://arxiv.org/abs/2612.26425"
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
categories: ["cs.RO", "cs.CV"]
primary_category: "cs.RO"
digest_date: 2026-12-17
digest_track: "Tasks-Envs-Benchmarks-Verifiers"
digest_subcluster: "C4"
digest_listing_type: "cross"
digest_priority: P1
review_depth: targeted-full-text-in-memory
pdf_saved: false
metadata_verified_on: 2026-12-17
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: dec17-three-track-extension
digest_source: "[[syntheses/digest-20261217/SYN-DIGEST-20261217-THREE-TRACK|December 17 three-track digest synthesis]]"
tags: [paper, external-literature, digest-20261217-three-track, rl-envs-benchmarks-verifiers, full-text-triage-in-memory]
---

# Correlation Is Not Agreement: Rethinking World Models as Robot Policy Evaluators

> **Verification boundary:** Identity, ordered authors, year, version, categories, and DataCite repository DOI were verified against the official arXiv export API and DataCite API on 2026-12-17, with live `arxiv.org/abs/` withdrawal check. Findings below are first-party digest triage (author-reported, unverified by reproduction; `pdf_saved: false`). Repository DOI establishes no journal publication and no peer review.

## Record status

- **Active arXiv record** (`2612.26425v1`, published `2026-12-16T11:52:18Z`, updated `2026-12-16T11:52:18Z`).
- Primary category: `cs.RO` | Categories: `cs.RO, cs.CV`.
- Verified GitHub repository: —.
- Positive-evidence eligibility: **not assessed** (`RECALL_GATE_BLOCKED`).

## In-memory full-text triage (author-reported; NOT reproduced)

- **Track / Subcluster:** `Tasks-Envs-Benchmarks-Verifiers` / `C4` | **Priority:** `P1` | **Depth:** targeted in-memory full text (`pdftotext - -`, `pdf_saved: false`).
- **Finding:** TwinTrial is a paired world-model policy-evaluator audit on a Franka Research 3 DROID setup that initializes both open-loop replay (measured robot states) and 30 s closed-loop rollouts (450 frames at 15 Hz) from the same 419 real trials across three policies (π0, π0-FAST, π0.5) and seven tasks (plus 119 RoboArena open-loop episodes), scored by one real-video-calibrated VLM judge (GPT-6.1-sol, 97.1% agreement with human labels on our robot and 95.8% on RoboArena). Across Ctrl-World and four controlled extrinsics-free Wan2.2-TI2V-5B models (Ego-100k pretrained on 2.23M egocentric clips with a Unified Action Representation and 100k DROID steps, plus 20k variants Ego-20k, Wan-init, and + real rollouts), four of five models rank the three policies perfectly (τ = 1) yet open-loop verdict agreement is only 39.4–60.9% (Ego-100k gets 46.1% wrong and underestimates success rates by 43 points, with cell τ = 0.61), driven by one-sided pessimism (FFR 54.7–90.3% vs. 1.8% on real video; at most 21% on invalid rollouts; 81.2% of false failures confirmed in a 128-rollout blind human check), while closed-loop agreement is only 47.5–52.3% versus 71.4% for repeated real trials. Controlled ablations show egocentric pretraining raises open-loop agreement by +8.4 points (−15.5 FFR), scaling post-training from 20k to 100k adds +6.2 points and drops closed-loop invalid rollouts from 35.3% to 14.3% (vs. 34.8–38.9% for all others), and adding RoboArena rollouts achieves the highest RoboArena agreement (94.1%, AUROC 0.88) while lowering closed-loop agreement on the authors' unseen site by −3.8 points; single-rollout trust filters help catch degraded Ctrl-World videos (held-out combined AUROC 0.62) but fail on Ego-100k's clean false failures (AUROC 0.48; pooled judge confidence AUROC 0.37 open-loop and 0.44 closed-loop on real successes).
- **Relevance & boundary:** TwinTrial is foundational for world-model-based RL and policy evaluation because it proves that aggregate policy-ranking correlation masks pervasive per-trial false failures on contact-induced object-state changes and that single-rollout trust signals must be validated per world model via open-loop calibration on the target setup. Explicit boundaries include training each world model once (no multi-seed variance, one rollout per trial and setting) on a single primary embodiment (Franka DROID, three policies, seven tasks; RoboArena has only 12 real successes out of 119 episodes, precluding aggregate metrics) and sharing Ctrl-World's fixed action adapter across all closed-loop comparisons. Moreover, the 128-rollout blind human audit excludes Ego-100k (with inter-annotator agreement on 28 rollouts) and shows GPT-6.1-sol rejects 34.5% of human-accepted generated rollouts—accounting for about a fifth of false failures (shifting pooled FFR from 68.6% to 56.1%)—while closed-loop reference-free fidelity correlations rest on only five models.

### Verbatim anchors (checked against extracted PDF text)

> "Based on TwinTrial and these world models, we find that correlation is not agreement, as a world model can rank policies in the exact real order (τ =1) while getting 46% of its verdicts wrong and underestimating success rates by 43 points. Even on measured motion, world models reproduce only 39–61% of real verdicts."

> "Similarly, in closed loop the agreement is only 48–52%, well below the 71% between repeated real trials."

## Author abstract (official arXiv API)

Action-conditioned world models are increasingly used to evaluate robot policies without real rollouts, and recent systems report near-perfect correlation between imagined and real success rates. Yet prior work scores open-loop replay by video fidelity and closed-loop rollouts by aggregate correlation, leaving unclear whether individual verdicts agree with the real robot and which imagined rollouts can be trusted. We introduce TwinTrial, a paired protocol on a Franka DROID setup in which open-loop replay and closed-loop rollouts start from the initial frames of the same 419 real trials of three policies and are scored by one judge calibrated on real video (97.1% agreement with human labels). To study what makes such an evaluator reliable, we design Ego-100k, a world model pretrained on egocentric human video that needs no camera calibration. With its controlled variants and Ctrl-World as an external reference, it separates the effects of human-video pretraining, post-training length, and real policy rollouts. We find that correlation is not agreement: a world model can rank policies in the exact real order ($τ=1$) while getting 46% of its verdicts wrong and underestimating success rates by 43 points. Even on measured motion, world models reproduce only 39-61% of real verdicts, and almost all errors are real successes rendered as clean failures, contrary to the optimism reported in prior work. In closed loop, agreement is only 48-52%, well below the 71% between repeated real trials. Human-video pretraining and longer post-training reduce these false failures, and real policy rollouts improve agreement in the setting they come from. Finally, single-rollout trust signals catch degraded videos and hesitant verdicts but miss the clean false failures on which the judge is most confident, so they must be validated against real outcomes for each world model.

## Provenance & links

- arXiv abstract: https://arxiv.org/abs/2612.26425
- arXiv PDF (version-pinned): https://arxiv.org/pdf/2612.26425v1
- DataCite DOI: https://doi.org/10.48550/arxiv.2612.26425
- Three-track synthesis: [[syntheses/digest-20261217/SYN-DIGEST-20261217-THREE-TRACK|SYN-DIGEST-20261217-THREE-TRACK]]
- Collection index: [[papers/sweep-20261217-saferl-rlenvs/README|December 17 SafeRL & Tasks/Envs/Benchmarks/Verifiers collection]]
