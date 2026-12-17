---
type: paper
provenance: external-literature
paper_id: PPR-DOI-51123ABB08DFDEF9
title: "Self-Verifier Capture in Unified Visual Generators: Diagnosing and Repairing Closed-Loop Self-Reward"
authors: ["Binyan Chen", "Tong Pan"]
year: 2026
doi: "10.48550/arxiv.2610.16500"
doi_type: arxiv-repository-doi
arxiv: "2610.16500v2"
arxiv_id: "2610.16500"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2610.16500"
latest_url: "https://arxiv.org/abs/2610.16500"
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
categories: ["cs.CV"]
primary_category: "cs.CV"
digest_date: 2026-12-17
digest_track: "Tasks-Envs-Benchmarks-Verifiers"
digest_subcluster: "C6"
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

# Self-Verifier Capture in Unified Visual Generators: Diagnosing and Repairing Closed-Loop Self-Reward

> **Verification boundary:** Identity, ordered authors, year, version, categories, and DataCite repository DOI were verified against the official arXiv export API and DataCite API on 2026-12-17, with live `arxiv.org/abs/` withdrawal check. Findings below are first-party digest triage (author-reported, unverified by reproduction; `pdf_saved: false`). Repository DOI establishes no journal publication and no peer review.

## Record status

- **Active arXiv record** (`2610.16500v2`, published `2026-10-12T09:48:48Z`, updated `2026-12-16T07:01:30Z`).
- Primary category: `cs.CV` | Categories: `cs.CV`.
- Verified GitHub repository: —.
- Positive-evidence eligibility: **not assessed** (`RECALL_GATE_BLOCKED`).

## In-memory full-text triage (author-reported; NOT reproduced)

- **Track / Subcluster:** `Tasks-Envs-Benchmarks-Verifiers` / `C6` | **Priority:** `P1` | **Depth:** targeted in-memory full text (`pdftotext - -`, `pdf_saved: false`).
- **Finding:** Diagnoses self-verifier capture—rising self-reward paired with falling external-panel quality (frozen HPSv2, PickScore, and ImageReward)—in unified visual generators (Scale-RAE with Qwen2.5-1.5B + 2.4B DiT, and Show-o2-1.5B) trained with 5-seed stopped-advantage TVE–Gibbs GRPO. A matched 2 × 2 Scale-RAE study crossing semantic Yes-logit vs. denoising-confidence reward and shared vs. frozen rank-16 LoRA reads shows that a frozen semantic verifier is still exploited within the pretrained typicality region (θ0-reference NLL distance 0.345 vs. 0.414 95th-percentile), dropping GenEval by 7.6 points and DPG-Bench by 3.0 (vs. −0.3/−0.2 GenEval in denoising controls), while shared weights add judge rewriting despite stop-gradient (GenEval −9.4, DPG-Bench −3.9; median shared–frozen divergence gap +3.93, exact one-sided p ≃ 0.004; fixed-probe AUC stays 0.812 frozen but falls to 0.630 shared) and frozen-verifier Spearman agreement with the external panel decays from 0.76 to 0.18 under policy drift (with self-labeled refresh peaks shrinking from 0.50 to 0.19 across five rounds). Locking the verifier after a W = 250-step warm-up, computing decode-free dense latent reward across noise levels, and using a drift-triggered controller to decode TopK high-gap rollouts for sparse external anchoring (Ka = 3 of G = 12) with residual propagation at nominal budget q = 1/16 (qeff = 0.0616) reaches 0.602 GenEval / 81.3 DPG-Bench on Scale-RAE (2.91 s/step vs. 7.43 s/step all-external panel and 10.38 s/step every-rollout VLM prompt-alignment baseline at 0.560/79.0; +4.2/+2.3 over the VLM baseline; 61.1% non-tied human prompt-faithfulness win rate across 100 prompts, 95% CI [51.7%, 70.3%]) and 0.784/86.3 on Show-o2 (+2.3/+0.7 over 0.761/85.6).
- **Relevance & boundary:** Directly informs reward-hacking mitigation in closed-loop RL verifiers by proving that advantage stop-gradient fails to stop weight-sharing judge corruption, that locking alone leaves blind-spot exploitation and policy-drift staleness (unfixed by self-labeled refreshes or dense KL alone), and that drift-triggered sparse external anchoring beats full-coverage external VLM judging at 16× lower decode coverage. Explicit boundaries: capture decomposition and human evaluation are performed only on Scale-RAE (with aggregate failure and repair verified on Show-o2), both bases are continuous latent-flow generators whose dense reward relies on continuous latent noising (effectiveness for discrete autoregressive generators with internal verifiers remains open), human rendering-quality win rate (53.1%, 95% CI [45.9%, 60.3%]) spans 50%, and anchoring still requires a frozen parameter-disjoint external scorer panel.

### Verbatim anchors (checked against extracted PDF text)

> "All five shared D values exceed all five frozen values (exact one-sided p ≃ 0.004; Mann and Whitney 1947), with median gap +3.93."

> "Dense latent reward crosses above it, with paired lower bounds of +0.33/+0.58; adaptive control then reaches 0.602/81.3, outperforming the baseline by +4.2/+2.3, with lower bounds of +2.20/ + 1.47."

## Author abstract (official arXiv API)

Image-space rewards for latent visual generators require decoding and a separate judge. Unified visual generators can reuse their understanding pathway for decode-free, self-supplied reward. A feedback loop forms when the model trains on the scores it assigns to its own outputs. When self-reward rises while independently measured quality falls, we call this failure self-verifier capture. Experiments on Scale-RAE show that the generator can exploit blind spots in a frozen verifier. With shared trainable weights, generator updates also rewrite the verifier's scoring function, even when reward gradients are stopped. As the generator changes, the frozen verifier grows stale, agreeing less with independent evaluators on newly generated samples. Our method freezes the verifier after warm-up to prevent rewriting and uses sparse, independent image scores to counter exploitation. The frozen verifier provides dense semantic reward by scoring generated latents at multiple noise levels. A controller uses disagreement between the evolving and frozen verifiers to select which rollouts to decode and score, then uses those external scores to calibrate rewards for other rollouts in the same group. With an external scoring budget of $1/16$ of rollouts, our method achieves significantly higher GenEval and DPG-Bench scores on both Scale-RAE and Show-o2 than a baseline that scores every rollout for prompt alignment.

## Provenance & links

- arXiv abstract: https://arxiv.org/abs/2610.16500
- arXiv PDF (version-pinned): https://arxiv.org/pdf/2610.16500v2
- DataCite DOI: https://doi.org/10.48550/arxiv.2610.16500
- Three-track synthesis: [[syntheses/digest-20261217/SYN-DIGEST-20261217-THREE-TRACK|SYN-DIGEST-20261217-THREE-TRACK]]
- Collection index: [[papers/sweep-20261217-saferl-rlenvs/README|December 17 SafeRL & Tasks/Envs/Benchmarks/Verifiers collection]]
