---
type: paper
provenance: external-literature
paper_id: PPR-DOI-37BDC8BF4A717515
title: "BFloat16 Writeback Freezing Makes LLM Unlearning Fragile to Wide-Gap Four-Bit Quantization"
authors: ["Weiye Yuan", "Xue Yuan"]
year: 2026
doi: "10.48550/arxiv.2611.38614"
doi_type: arxiv-repository-doi
arxiv: "2611.38614v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2611.38614"
latest_url: "https://arxiv.org/abs/2611.38614"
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
categories: ["cs.LG", "cs.CL"]
primary_category: "cs.LG"
digest_date: 2026-12-03
digest_section: "AI safety and alignment"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "338cbe3e808ec166dfb9258599e50eb80365a2f347c23763394d3c29ad4e603b"
datacite_json_sha256: "f0c52ab1543235ab94fa8ba5cc44f68643a7ceb85dfde88367bbab05a8177a48"
arxiv_abs_html_sha256: "c2fd79d8fdbbd5dee3e3b94105e5f0b6340bb8fdd0cf55c34bc5fd0a8e4a0e25"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# BFloat16 Writeback Freezing Makes LLM Unlearning Fragile to Wide-Gap Four-Bit Quantization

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

- `Digest: November 30–December 3`; ledger line 420; section: AI safety and alignment; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **BFloat16 Writeback Freezing Makes LLM Unlearning Fragile to Wide-Gap Four-Bit Quantization** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: November 30–December 3` finding cell (verbatim): Auditing seven public LLM unlearning repositories, Yuan and Yuan find that five default to pure-BF16 round-to-nearest (RN) storage on a single GPU (freezing 82.9% of weights on MUSE and 88%–92% on Llama and 94.8% on Qwen2.5 in open-unlearning), trapping updates inside \|w0\| <= 2^-8 where wide-gap four-bit quantizers erase them. On MUSE-News (Llama-2-7B, n=3), toggling only writeback to stochastic rounding (bf16+SR) unlocks 92.0% of weights, cuts Epoch-10 FP4 and per-channel GPTQ verbatim rebound from 30.21 to 0.09 and 19.01 to 0.21 (matching fp32 masters at 0.45 and 0.26), and reduces non-saturated early-stop FP4 rebound by 92.0% (+24.25 vs. +1.94 pp across 15 vs. 15 Run-2 checkpoints). ([full text](https://arxiv.org/pdf/2611.38614v1))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Matters directly for LLM unlearning, post-training safety, and quantization robustness because single-GPU BF16 RN defaults silently trigger pre-PTQ stall or catastrophic 4-bit rebound across Llama, Qwen2.5, Gemma-4-E4B, and Qwen3.8-27B (plus a Qwen2.5 refusal-template SFT probe), whereas multi-GPU ZeRO-3 FP32 masters mask the bug. Boundary: Theorem 1 has limited natural certificate coverage (17.8%–25.0% on Sym-INT4, 2.5% on NF4, 0% exact-zero FP4) and omits Hessian-coupled GPTQ (tested via a single-seed, 4-point sweep where hw0 co-varies with group size), update magnitude co-mediates recovery on natural runs, and unbiased writeback hits the 0.00% forget floor on GradDiff unless learning rate or stopping is re-tuned. ([full text](https://arxiv.org/pdf/2611.38614v1))

Also listed in the December 8 digest (same identity; the note lives in the November 30–December 3 collection):

- `Digest: December 8`; ledger line 300; section: AI safety and alignment; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 8` paper/priority cell (verbatim): **BFloat16 Writeback Freezing Makes LLM Unlearning Fragile to Wide-Gap Four-Bit Quantization** · P1
- `Digest: December 8` status/evidence cell (verbatim): Revision; v2; abstract; Tue listing; prior digest
- `Digest: December 8` finding cell (verbatim): Default BFloat16 round-to-nearest writeback in five of seven public unlearning codebases leaves 83% to 95% of weights frozen and concentrates updates near zero, causing forgotten text to rebound under wide-gap four-bit quantization. Replacing writeback with zero-memory unbiased stochastic rounding (SR) on MUSE-News with Llama-2-7B cuts Epoch 10 verbatim memorization from 30.21 to 0.09 under four-bit floating-point quantization (99.7%) and 19.01 to 0.21 under per-channel GPTQ (98.9%), and across three early-stop seeds reduces rebound from 24.25 to 1.94 percentage points (92.0%) and 9.35 to 0.28 (97.0%). ([abstract](https://arxiv.org/abs/2611.38614))
- `Digest: December 8` relevance and boundary cell (verbatim): Pinpoints a trainer-precision root cause for post-quantization unlearning fragility and resolves it with a drop-in kernel change validated across 1B-27B scales. Abstract-only: omits benign utility/retention scores, specific 1B-8B and 27B model identities, and coverage across diverse unlearning objectives. ([abstract](https://arxiv.org/abs/2611.38614))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Toggling only writeback to BF16+SR eliminates Epoch-10 FP4 and per-channel GPTQ verbatim rebound on MUSE-News (n=3), matching FP32 masters. — FP4 30.21->0.09 (-99.7%); GPTQ-Ch 19.01->0.21 (-98.9%); 92.0% weights unlocked (p. 4): "Toggling only writeback in the matched wrapper to bf16+SR unlocks 92.0% of weights, cutting FP4 VerbMem by 99.7% (30.21→0.09) and per-channel GPTQ by 98.9% (19.01→0.21), matching fp32 masters."
- In an independent +/-2-step early-stop re-run (Run 2, n=3), all 15 RN checkpoints rebound severely under FP4 whereas BF16+SR cuts mean rebound by 92.0%. — RN +24.25±0.97 pp (15/15 PL=-99.77) vs. BF16+SR +1.94±1.19 pp (-92.0%) (p. 4): "15/15 RN steps rebound +20.38–+27.11 pp (seed-mean +24.25±0.97 pp) and reach Target-oriented FP4 PrivLeak=−99.77 (∆PrivLeak −35.9 to −153.4; 13/15 drop ≥ 45 pts), while all 15/15 bf16+SR steps stay +0.36–+4.24 pp (seed-mean +1.94±1.19 pp, −92.0%"
- Strict zero-BF16/zero-TF32 FP32 surgeries on TOFU-1B establish that near-zero support suffices to cause FP4 rebound without any BF16 arithmetic. — +26.2 pp (near-zero, rho=0.175) vs. -0.9 pp (random) and -1.5 pp (large) (p. 6): "Direct fp32-to-FP4 rebounds +26.2 pp on near-zero masks (ρ=0.175, 65-st. eff bs=32 suite, Table 25) versus −0.9 pp (random) and −1.5 pp (large), matching bf16 export within 0.04 pp arm-mean for NPO"
- On Gemma-4-E4B NPO (n=3), pure-BF16 RN freezes weights and rebounds under FP4, NF4, and 20% pruning, whereas BF16+SR eliminates rebound and lowers unquantized forget. — RN +7.47/+5.04/+12.69 pp (FP4/NF4/P20); BF16+SR unlocks 59.2%, forget 6.18% (p. 7): "On google/gemma-4-E4B-it (42 layers, 3.95B 2D weights, n=3), NPO RN rebounds +7.47 pp (FP4), +5.04 pp (NF4), and +12.69 pp (P20 to 60.13% vs. Base 62.06%, ρP20 =0.016), whereas bf16+SR unlocks 59.2% (ρ≥0.997), lowers forget to 6.18%"

- Boundary (search pipeline): Section 8 (Conclusion and Limitations) and Appendix Tables 5–28 are omitted from the provided text excerpt; across Run 1 and Run 2 early-stop controls, non-deterministic BF16 training shifts unquantized PrivLeak substantially at fixed steps across runs and leaves paired unquantized PrivLeak mismatched in closest-VerbMem pairs, and default-LR GradDiff BF16+SR/FP32 runs hit the 0.00% forget floor where rebound suppression cannot be cleanly separated from saturation.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.38614v2` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.38614
- Versioned PDF: https://arxiv.org/pdf/2611.38614v2
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/shared/arxiv/overlap-batch-00.xml` (SHA-256 `338cbe3e808ec166dfb9258599e50eb80365a2f347c23763394d3c29ad4e603b`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.38614 (captured bytes SHA-256 `f0c52ab1543235ab94fa8ba5cc44f68643a7ceb85dfde88367bbab05a8177a48`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/shared/abs/2611.38614.html` (SHA-256 `c2fd79d8fdbbd5dee3e3b94105e5f0b6340bb8fdd0cf55c34bc5fd0a8e4a0e25`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 420 (and 300 in the December 8 digest)

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
