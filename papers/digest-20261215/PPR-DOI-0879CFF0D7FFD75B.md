---
type: paper
provenance: external-literature
paper_id: PPR-DOI-0879CFF0D7FFD75B
title: "Practical Implications of Softmax and Cross-Entropy Numerical Issues"
authors: ["Chang Sun", "Haiyang Wang"]
year: 2026
doi: "10.48550/arxiv.2612.21198"
doi_type: arxiv-repository-doi
arxiv: "2612.21198v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.21198"
latest_url: "https://arxiv.org/abs/2612.21198"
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
digest_date: 2026-12-15
digest_section: "Pre-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42"
arxiv_api_bytes_sha256: "153954c42500d4cb9a9b3827fb2f2081f58478979fdbaec455fbbb6edd14788a"
datacite_json_sha256: "c212a6d7ad1f469319c6ab0b4cd1eb57c3d62bfa5901f1d50f6fafbf59861e49"
arxiv_abs_html_sha256: "af7464c4ce454b7d5857a70adabcaac1946094f083754d2c0f15be72dd76edb5"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261215
digest_source: "[[syntheses/digest-20261215/SYN-ALL-TOPICS-ARXIV-DIGEST-20261215|December 15 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261215, metadata-only]
---

# Practical Implications of Softmax and Cross-Entropy Numerical Issues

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

- `Digest: December 15`; ledger line 125; section: Pre-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 15` paper/priority cell (verbatim): **Practical Implications of Softmax and Cross-Entropy Numerical Issues** · P1
- `Digest: December 15` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: December 15` finding cell (verbatim): Across controlled diagnostics and language-model validations up to 8B parameters (Qwen3-1.7B/8B-Base, Gemma-2-2B-it, Llama-3.1-Tulu-3-8B-SFT/DPO), standard GPU softmax kernels already promote online reductions to FP32 (cliff 15.36 to 15.99 vs. 5.55 for unpromoted std-BF16), and Barron et al.'s output-loss fixes alter trajectories beyond hardware nondeterminism only when conditions (C1)-(C3) hold and improve held-out outcomes only under deterministic noise-free rule condition (C4). Consequently, practical 2-epoch GSM8K SFT on Qwen3-1.7B-Base (5 paired seeds, held-out ΔNLL within 1 SEM of zero and repeat-run variance), 300k-step Two-Hop GPT-2 grokking (~0.99 test accuracy in both arms), T = 1 distillation, and Tülu-3 8B DPO (update-shift increment no larger than the repeat-run floor, unlike BF16 sequence-sum caching) show no practical gain over standard FP32-accumulated loss, whereas extending zero-sum conservation to Triton FlashAttention-2 backward kernels reduces dQ and dK gradient error across all four pretrained models. ([full text](https://arxiv.org/pdf/2612.21198v1))
- `Digest: December 15` relevance and boundary cell (verbatim): Essential boundary check for pre/mid/post-training kernel engineering, clarifying that standard CUDA/Triton FP32 reduction promotion, O(1) active batch tokens, and upstream BF16 transformer rounding neutralize output-loss softmax fixes in realistic LLM pipelines while highlighting BF16 sequence-sum DPO caching and FlashAttention-2 backward zero-sum conservation as the real numerical levers. Sharp boundary: FlashAttention-2 zero-sum projection is tested only on 10 captured layers/model (S in [337, 787]) and isolated B200 kernel runtimes (S in {2k, 4k}) without end-to-end training runs, LM distillation/DPO comparisons use single-step probes, and pages 11-12 are truncated in the excerpt. ([full text](https://arxiv.org/pdf/2612.21198v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Standard GPU softmax implementations accumulate online reductions in FP32, placing the empirical collapse cliff at 15.4-16.0 versus 5.55 for unpromoted BF16. — 15.4-16.0 vs. 5.55 (p. 4): "Empirical collapse cliff cacc (margin my at which g̃y first rounds to zero) on BF16 input logits at V = 256,000. Standard GPU implementations accumulate online reductions in FP32, placing cacc at 15.4-16.0."
- Warm LM checkpoints on GSM8K and Tülu-3 remain in the O(1) soft-token regime with batch perplexity well above unity. — PPL 1.2-1.6 (GSM8K), ~2.9 (Tülu-3) (p. 7): "According to the perplexity condition described in Section 3.2, all four warm checkpoints stay in the Θ(1) soft-token regime on ground-truth dataset responses because batch perplexity PPL remains well above unity (1.2-1.6 on GSM8K and ∼ 2.9 on Tülu-3)."
- Five-seed 2-epoch GSM8K SFT on Qwen3-1.7B-Base shows zero within one SEM between corrected and standard cross-entropy for both FP32 and BF16 loss variants. — 0 within 1 SEM across 5 seeds (p. 9): "Across five same seeds, each of two epoch SFT on the full training set, Figure 6b shows that shifts for both corr-FP32 vs std-FP32 and corr-BF16 vs std-BF16 include zero in the one SEM band, and the FP32 spread is compatible with the repeat-run variance."
- FlashAttention-2 zero-sum projection exhibits moderate runtime overhead across both standard (Qwen3-1.7B) and softcapped (Gemma-2-2B) attention architectures. — moderate overhead across 3 configs (p. 10): "As in Figure 7c, zero-sum projection has moderate overhead on all three configs, while promoted D matmul is faster on the softcapped attention models (Gemma-2-2B) while exact ∆i is faster on the standard attention models (Qwen3-1.7B)."

- Boundary (search pipeline): End-to-end LLM pretraining is not tested (only 97.8M Two-Hop GPT-2 and warm-checkpoint single-step probes up to 8B), T = 1 distillation and DPO are evaluated via single-step cloned-AdamW shifts rather than full training runs, Section 5 Figure 7 reports dQ/dK error and B200 runtime ratios graphically without tabulated numbers, and pages 10-12 (Conclusions and early references) are omitted in the provided excerpt.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.21198v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.21198
- Versioned PDF: https://arxiv.org/pdf/2612.21198v1
- Official export API batch bytes: `.cache/arxiv-digest-20261215/arxiv/batch-05.xml` (SHA-256 `153954c42500d4cb9a9b3827fb2f2081f58478979fdbaec455fbbb6edd14788a`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.21198 (captured bytes SHA-256 `c212a6d7ad1f469319c6ab0b4cd1eb57c3d62bfa5901f1d50f6fafbf59861e49`)
- Live abstract page capture: `.cache/arxiv-digest-20261215/abs/2612.21198.html` (SHA-256 `af7464c4ce454b7d5857a70adabcaac1946094f083754d2c0f15be72dd76edb5`)
- Frozen digest artifact: `attachments/arxiv-digest-20261215/digest.md` SHA-256 `a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42`
- Digest ledger line: 125

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
