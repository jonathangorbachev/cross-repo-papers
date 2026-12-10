---
type: paper
provenance: external-literature
paper_id: PPR-DOI-2598CBDD632DB2F5
title: "Beyond Routing Flips: Asymmetric Silencing, Entropy Divergence, and Bitwise-Exact Diagnosis of MoE Reinforcement Learning"
authors: ["Zhiyuan Zhang"]
year: 2026
doi: "10.48550/arxiv.2612.02954"
doi_type: arxiv-repository-doi
arxiv: "2612.02954v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2612.02954"
latest_url: "https://arxiv.org/abs/2612.02954"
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
categories: ["cs.LG"]
primary_category: "cs.LG"
digest_date: 2026-12-03
digest_section: "Post-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "70721e81485d8bd10e86b0bd38d1835213071bd53e171d7573c0b453a1045b69"
datacite_json_sha256: "f8edb8253f01ceae4a43da1de40dcce6755b1ebd1ddce883470f15765ac7b63f"
arxiv_abs_html_sha256: "a00aa38f2839d5177d78e4978b52e2cb2a23e5fce22d1ab83094660be9e0648d"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Beyond Routing Flips: Asymmetric Silencing, Entropy Divergence, and Bitwise-Exact Diagnosis of MoE Reinforcement Learning

> **Verification boundary:** identity, ordered listed authors, year, current version and landing page were
> re-derived from the retrieved official arXiv export-API bytes and DataCite bytes, with the live abstract page
> captured for the version label. This digest is **first-party**: produced by this vault's own
> literature-window-digests pipeline (screening and annotation drafted by agent readers, parent-verified),
> not supplied by an outside author; its cells remain triage, not evidence. The paper text, tables, figures,
> methods and results have **not** been audited for this note. Repository DOI establishes no journal
> publication and no peer review.

## Record status

- **Active arXiv record** (no withdrawal statement in the retrieved API comment, title or abstract bytes).
- Positive-evidence eligibility: **not assessed**. Scientific claim eligibility: **not assessed**.

## Digest-reported triage (NOT verified by this note)

- `Digest: November 30–December 3`; ledger line 228; section: Post-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Beyond Routing Flips: Asymmetric Silencing, Phase Bifurcation, and Bitwise-Exact Diagnosis of MoE Reinforcement Learning** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; targeted full text; Thu listing
- `Digest: November 30–December 3` finding cell (verbatim): Across 16–48 layer MoE models, row-scaled Ozaki integer arithmetic (A3W2) reduces BF16 routing flips from 40.4% (OLMoE-1B-7B), 59.7% (DeepSeek-V2-Lite), and 95.8% (Qwen3-30B-A3B-Base) to 0.000% (\|∆ppl\| ≤ 0.04%) across RTX 4090, A100, H100, and 4.87M online RL tokens while full-layer 16/16 integer KV caching (with active-row compaction and fused log-probs) speeds A100 320-token decode 14.16× (223.5 → 15.6 s). Across 15 OLMoE-1B-7B GRPO runs on RLVR-GSM evaluated on 1,319 held-out GSM8K items, PPO clipping induces 2:1 asymmetric high-entropy silencing (−3.17% for A > 0 vs. −1.66% for A < 0 in the 100-step exact-entropy repeat) with 29.2%–30.4% of all silenced tokens across A0_log seeds occurring at zero current-position routing flips, while online A0_log over-sharpens in 3/3 seeds (exploratory −2.58 pp vs. detached) and 10× noisier A7_log blocks sharpening in 3/3 seeds, yielding a null preregistered interaction (+0.20 pp, 90% CI [−5.60, +6.00]). ([full text](https://arxiv.org/pdf/2612.02954v1))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Critical mechanistic dissection for MoE post-training RL stability, showing why single-step routing replay leaves a 29.2%–30.4% zero-flip silencing floor, why cold-start probes inflate step-50 AdamW parameter shifts by 4.6–14.5×, and why local clipping rules decouple from trajectory endpoints. Bounded by all 15 online GRPO runs using 3 seeds/arm on OLMoE-1B-7B-0125-DPO and RLVR-GSM/GSM8K with frozen experts and 80% power only at ≈ 2.50 pp (leaving preregistered A5−A0_det at −0.68 pp unresolved and A0_log−A0_det at −2.58 pp exploratory), historical A5 incurring 5.96× per-token compute cost, pending unified A100 and step-50 seven-cell runs, and omitted post-page-8 conclusion/references/appendices. ([full text](https://arxiv.org/pdf/2612.02954v1))

Also listed in the December 9 digest (same identity; the note lives in the November 30–December 3 collection):

- `Digest: December 9`; ledger line 175; section: Post-training; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 9` paper/priority cell (verbatim): **Beyond Routing Flips: Asymmetric Silencing, Entropy Divergence, and Bitwise-Exact Diagnosis of MoE Reinforcement Learning** · P1
- `Digest: December 9` status/evidence cell (verbatim): Revision; v2; abstract; Wed listing; prior digest
- `Digest: December 9` finding cell (verbatim): Traces sampler-trainer mismatch across three MoE families and 15 GRPO runs, showing row-scaled Ozaki eliminates BF16 routing flips from 40.4% (OLMoE), 59.7% (DeepSeek-V2-Lite), and 95.8% (Qwen3-30B-A3B-Base) to zero within 0.04% relative perplexity change at a 14.16x median A100 speedup, while causal-prefix replay restores 4,432 of 4,741 (93.48%) current-position-matched silenced tokens across 300 batches. In the highest entropy quartile of the A0-s2 repeat, PPO clipping reduces positive and negative coefficient mass by 3.17% and 1.66% (pooled ratio down 1.54% in 95 of 100 batches), though preregistered accuracy contrasts remain inconclusive (-0.68 percentage points, 90% Welch CI [-2.08,+0.71]). ([abstract](https://arxiv.org/abs/2612.02954))
- `Digest: December 9` relevance and boundary cell (verbatim): Crucial post-training systems and model-dynamics diagnosis for sparse MoE RL, revealing how clipped objectives convert subtle numerical differences into asymmetric gradient silencing and entropy divergence. Abstract-only: does not specify the downstream RL benchmarks, total training step budgets, or whether accuracy differences emerge over longer runs. ([abstract](https://arxiv.org/abs/2612.02954))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Elimination of BF16 routing flips across three MoE families under Ozaki A3W2 within |∆ppl| ≤ 0.04% — 40.4%/59.7%/95.8% → 0.000% flips (|∆ppl| ≤ 0.04%) (p. 1): "Our row-scaled Ozaki integer reference reduces BF16 routing flips from 40.4% on OLMoE-1B-7B (16L), 59.7% on DeepSeek-V2-Lite (26L), and 95.8% on Qwen3-30B-A3B-Base (48L) to 0.000% (|∆ppl| ≤ 0.04%)"
- 2:1 asymmetric PPO suppression of high-entropy positive-advantage signal vs. negative signal — −3.17% vs. −1.66% (∼2:1, 100/100 batches) (p. 1): "PPO clipping—not ratio reweighting alone—induces asymmetric silencing that suppresses high-entropy positive-advantage signal ∼2:1 over negative signal (−3.17% vs. −1.66%, driven by 3,427 unclipped A < 0, r > 1.2 tokens; 100/100 batches)."
- Zero-flip silencing residual bounding single-step routing replay — 29.2%–30.4% silencing at 0 current-position flips (p. 5): "Tokens with ≥ 1 current-position flip drive 69.6%–70.8% of silencing (rate rising 6×, 0.21% → 1.30% at 4–7 flipped layers). Yet the 55.0% with zero current flips retain 29.2%–30.4% of silencing (28.1%–29.3% dirty prefix; 0.6%–1.4% clean prefix)."
- Preregistered 90% CI contrasts for A5−A0_det and A7∆−A0∆ interaction on GSM8K — A5−A0_det: −0.68 pp; A7∆−A0∆: +0.20 pp (p=0.928) (p. 5): "Preregistered (90% CI): A5−A0_det (Welch): −0.68 pp [−2.08, +0.71] | Interaction A7∆ − A0∆ (paired): +0.20 pp [−5.60, +6.00] (p=0.928)"

- Boundary (search pipeline): Online RL findings are confined to a single 1B-active MoE model (OLMoE-1B-7B-0125-DPO) with frozen experts on one math benchmark (RLVR-GSM/GSM8K) over 100 updates and 3 seeds/arm; Ozaki execution uses an FP backward surrogate in online A5 rather than full bitwise backward, and pages 9–10 (and top of 11) are omitted from the digest text.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.02954v2` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.02954
- Versioned PDF: https://arxiv.org/pdf/2612.02954v2
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/shared/arxiv/overlap-batch-01.xml` (SHA-256 `70721e81485d8bd10e86b0bd38d1835213071bd53e171d7573c0b453a1045b69`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.02954 (captured bytes SHA-256 `f8edb8253f01ceae4a43da1de40dcce6755b1ebd1ddce883470f15765ac7b63f`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/shared/abs/2612.02954.html` (SHA-256 `a00aa38f2839d5177d78e4978b52e2cb2a23e5fce22d1ab83094660be9e0648d`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 228 (and 175 in the December 9 digest)

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
