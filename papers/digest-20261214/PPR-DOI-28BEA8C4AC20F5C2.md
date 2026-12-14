---
type: paper
provenance: external-literature
paper_id: PPR-DOI-28BEA8C4AC20F5C2
title: "Pretraining Loss Landscape Predicts Downstream Task Performance of Instruction-tuned and Quantized Large Language Models"
authors: ["Gennaro Gala", "Johannes C. Thiele", "Xin Wang"]
year: 2026
doi: "10.48550/arxiv.2612.18699"
doi_type: arxiv-repository-doi
arxiv: "2612.18699v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.18699"
latest_url: "https://arxiv.org/abs/2612.18699"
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
categories: ["cs.AI", "cs.CL"]
primary_category: "cs.AI"
digest_date: 2026-12-14
digest_section: "Model dynamics and physics"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "a9f4f5f56ace7433e722353d52bb1497e1cff0d999b56c65f7bc7079aa40d14c"
arxiv_api_bytes_sha256: "28675da6750a81a9dae1d8419d3c6b77b9eda82fed569543822b02f43f1de2ab"
datacite_json_sha256: "09ccc802c7ced6051088368ee6f7caeb1af6198e156fc51bb775228a651884cc"
arxiv_abs_html_sha256: "eca9c4266f31c6d3a73e00fba8787747798b738fecbf277fba8d881f29249a8d"
metadata_verified_on: 2026-12-14
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261214
digest_source: "[[syntheses/digest-20261214/SYN-ALL-TOPICS-ARXIV-DIGEST-20261214|December 14 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261214, metadata-only]
---

# Pretraining Loss Landscape Predicts Downstream Task Performance of Instruction-tuned and Quantized Large Language Models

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

- `Digest: December 14`; ledger line 174; section: Model dynamics and physics; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 14` paper/priority cell (verbatim): **Pretraining Loss Landscape Predicts Downstream Task Performance of Instruction-tuned and Quantized Large Language Models** · P2
- `Digest: December 14` status/evidence cell (verbatim): New; v1; targeted full text; Mon listing
- `Digest: December 14` finding cell (verbatim): Across Gemma 3 models (270M to 27B) evaluated on 256 C4 validation examples and quantized to int8, int4, mxfp8, mxfp6, and mxfp4 (with and without GPTQ), the authors report that ridge-sigmoid models fit on radial pretraining loss perturbations (SNR 100 dB to 0 dB in 4 dB steps, 3 random directions each) reduce downstream prediction MSE relative to unperturbed pretraining loss alone from 0.0224 to 0.0019 (HellaSwag), 0.0077 to 0.0014 (Winogrande), 0.0379 to 0.0044 (MMLU), and 0.2803 to 0.0631 (GSM8K) when predicting instruction-tuned variants from pretrained ones, and from 0.0113, 0.0042, 0.0244, and 0.0852 down to 0.0003, 0.0005, 0.0015, and 0.0110 when predicting quantized models from full-precision ones. Within Gemma 3, models fit below 27B extrapolate to 27B variants (reducing MSE from 0.0085 to 0.0025 on HellaSwag, 0.0065 to 0.0044 on Winogrande, 0.0438 to 0.0173 on MMLU, and 0.1923 to 0.0431 on GSM8K), whereas models fit on Gemma 3 fail to transfer across families, increasing MSE across all four tasks to 0.1690–0.3414 (vs. 0.0222–0.2266 for the null baseline) on Gemma 4 and 0.0505–0.5395 (vs. 0.0042–0.1116) on Llama 3.2. ([full text](https://arxiv.org/pdf/2612.18699v1))
- `Digest: December 14` relevance and boundary cell (verbatim): Offers a fast, forward-only radial probe of the pretraining loss basin for anticipating post-training and quantization degradation within a model family without Hessian computation or full downstream sweeps. Purely correlational and family-specific: predictions break down across architectures (Gemma 4, Llama 3.2), degrade on chain-of-thought math (GSM8K), depend on 256 C4 examples and 3 perturbation directions without variance bars or comparisons to simpler sharpness baselines, and do not test whether regularizing radial loss actually improves post-training outcomes. ([full text](https://arxiv.org/pdf/2612.18699v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Pretraining loss is measured as bits_per_byte over the first 256 C4 English validation examples across 4 downstream benchmarks. — 256 C4 examples; HellaSwag, Winogrande, MMLU, GSM8K (p. 2): "Evaluation of pretraining loss is on the validation split of the C4 English data set (allenai/c4), over the first 256 examples."
- The radial predictor is substantially more accurate on simpler benchmarks than on chain-of-thought math reasoning (GSM8K). — GSM8K MSE 0.0631 (Exp A) and 0.0110 (Exp B) vs. 0.0003–0.0044 on other tasks (p. 5): "the predictive model is much more accurate in predicting simpler task accuracies, but less so in tasks requiring chain-of-thought reasoning, such as GSM8K."
- Instruction-tuning drifts weights by about 40–50 dB SNR in Gemma 3, except 1B pretrained and IT models which appear far apart with an intervening loss ridge. — 40–50 dB SNR drift (except gemma-3-1b) (p. 10): "At all model scales, instruction-tuning resulted in a similar drift in parameter space, at about 40-50 dB of SNR, with the exception of gemma-3-1b-pt and gemma-3-1b-it, that are outstandingly distant from each other"
- Predictive features fit on Gemma 3 models under 27B extrapolate to predict both pretrained and instruction-tuned 27B variants and their quantized versions. — Exp D MSE: 0.0025 (HellaSwag), 0.0044 (Winogrande), 0.0173 (MMLU), 0.0431 (GSM8K) (p. 11): "In Experiment D, we fit a predictive model on all variants of Gemma 3 models under 27B, and test on all variants of gemma-3-27b-pt and gemma-3-27b-it."

- Boundary (search pipeline): Pretraining loss is evaluated on only 256 C4 examples with 3 random perturbation directions per SNR without reporting uncertainty across seeds/directions; the ridge predictor is not compared against simpler local sharpness/SAM baselines or single-SNR predictors; and no causal regularization experiment is conducted to test whether optimizing radial landscape features improves post-training performance.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.18699v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.18699
- Versioned PDF: https://arxiv.org/pdf/2612.18699v1
- Official export API batch bytes: `.cache/arxiv-digest-20261214/arxiv/batch-02.xml` (SHA-256 `28675da6750a81a9dae1d8419d3c6b77b9eda82fed569543822b02f43f1de2ab`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.18699 (captured bytes SHA-256 `09ccc802c7ced6051088368ee6f7caeb1af6198e156fc51bb775228a651884cc`)
- Live abstract page capture: `.cache/arxiv-digest-20261214/abs/2612.18699.html` (SHA-256 `eca9c4266f31c6d3a73e00fba8787747798b738fecbf277fba8d881f29249a8d`)
- Frozen digest artifact: `attachments/arxiv-digest-20261214/digest.md` SHA-256 `a9f4f5f56ace7433e722353d52bb1497e1cff0d999b56c65f7bc7079aa40d14c`
- Digest ledger line: 174

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
