---
type: paper
provenance: external-literature
paper_id: PPR-DOI-CE528B8E5D8FBF21
title: "How Native Are Native Vision-Language Models?"
authors: ["Yiming Liu", "Linjie Li", "Jiawei Gu", "Shuai Liu", "Yuhui Zhang", "Qixin Xu", "Serena Yeung-Levy", "Ranjay Krishna"]
year: 2026
doi: "10.48550/arxiv.2612.15118"
doi_type: arxiv-repository-doi
arxiv: "2612.15118v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.15118"
latest_url: "https://arxiv.org/abs/2612.15118"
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
categories: ["cs.CV", "cs.CL"]
primary_category: "cs.CV"
digest_date: 2026-12-10
digest_section: "Pre-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "c1b7f64dc7cdcec1ded9a97b8a6a5ca2f7fa8fd6fc2dc5d024ddb8d4d899241f"
arxiv_api_bytes_sha256: "73b5cd0290e95381c2467b03c20fb0d6ede3e48d3b4ab41d28234ea8aafe0e7e"
datacite_json_sha256: "431b03c617452a0d0fe07ff13f0a164ff4b38c337f517c7972cbabc4b245c441"
arxiv_abs_html_sha256: "eefb88888a1015c183004c050fc1df69d725a273e7a2d62b19e2281acf8b8797"
metadata_verified_on: 2026-12-10
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261210
digest_source: "[[syntheses/digest-20261210/SYN-ALL-TOPICS-ARXIV-DIGEST-20261210|December 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261210, metadata-only]
---

# How Native Are Native Vision-Language Models?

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

- `Digest: December 10`; ledger line 122; section: Pre-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 10` paper/priority cell (verbatim): **How Native Are Native Vision-Language Models?** · P1
- `Digest: December 10` status/evidence cell (verbatim): New; v1; targeted full text; Thu listing
- `Digest: December 10` finding cell (verbatim): Across public native VLMs, layer-wise ImageNet probes and MMVP attention knockouts show text reads image tokens predominantly in middle layers (l/L = 0.46 to 0.71 overall, and 0.48 to 0.63 for NEO and Gemma-4-12B despite forming features by l/L = 0.23). Built from the same SigLIP2-distilled 28-layer Qwen3-0.6B weights and 1.3M caption pairs, the encoder-based VLM beats the native VLM on COCO perplexity (76.2 vs. 107.1), CAPEval coverage/precision (45.2/47.2 vs. 41.2/40.3), POPE (72.2 vs. 70.3), and SugarCrepe (75.2 vs. 72.1), while reading fixes reach at best 98.9 perplexity and cutting encoding at layer 14 (86.9 vs. 77.7 in the shared-weight two-pass model) or skipping language layers 1 to 14 (100.5) degrades toward native. ([full text](https://arxiv.org/pdf/2612.15118v1))
- `Digest: December 10` relevance and boundary cell (verbatim): Establishes an architectural depth-budgeting principle for native VLM design: removing a separate vision encoder does not eliminate the depth visual encoding needs, so spreading encoding across the same 28 layers starves image tokens of lower language-layer processing and middle-layer reading. Controlled tests are limited to Qwen3-0.6B (plus a 1.7B directional check) trained on 1.3M caption pairs after final-layer SigLIP2 distillation—with the encoder-based variant doubling computation spent on the image and CAPEval using a GPT-5.4 judge—leaving larger instruction-tuned models, from-scratch pretraining, and early-finishing visual objectives untested. ([full text](https://arxiv.org/pdf/2612.15118v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Early visual feature formation in public native VLMs does not shift text reading earlier than middle layers — Features form by ℓ/L = 0.23; reading remains at ℓ/L = 0.48–0.63 (0.46–0.71 across all checkpoints) (p. 4): "NEO and Gemma-4-12B form their features much earlier, by ℓ/L = 0.23, yet their text still reads mainly at 0.48 to 0.63. Early encoding therefore does not move reading earlier."
- Matched encoder-based VLM outperforms native VLM using identical distilled visual layers and data — Coverage 45.2 vs 41.2, precision 47.2 vs 40.3, caption perplexity 76.2 vs 107.1 (p. 5): "With distillation, the encoder-based model is better on every measure (Fig. 5). Compared with the native model, it raises coverage from 41.2 to 45.2 and precision from 40.3 to 47.2, and lowers caption perplexity from 107.1 to 76.2."
- Modifying cross-modal reading mechanisms fails to close the perplexity/precision gap to encoder-based models — Best reading fix (separate softmax): 98.9 vs 76.2 perplexity; 44.7 vs 47.2 precision (p. 6): "Even the separate softmax, the strongest variant, trails the encoder-based model in caption perplexity (98.9 vs. 76.2) and precision (44.7 vs. 47.2)."
- Skipping the lower 14 language layers in the shared-weight encoder-based model degrades perplexity toward native — 100.5 perplexity when entering at layer 15 vs 77.7 (two-pass) and 107.1 (native) (p. 8): "When the image enters at layer 15, the image tokens also skip these layers. Caption perplexity then rises to 100.5, close to the native model. The lower layers therefore matter both for reading the image and for passing it through."

- Boundary (search pipeline): Controlled comparisons primarily evaluate a single 0.6B backbone (28 layers) trained on 1.3M image-caption pairs using final-layer SigLIP2 distillation; the encoder-based and two-pass models use 1.7 times as long for pre-generation image processing (458/457 GFLOPs) as the native single-pass model; evaluation focuses heavily on caption perplexity, CAPEval (using GPT-5.4 as judge on 300 COCO images), POPE, and SugarCrepe rather than broad reasoning/VQA or instruction-tuned chat benchmarks; and multi-seed variance across training runs is not reported (only 95% CIs over evaluation samples/judge passes).

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.15118v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.15118
- Versioned PDF: https://arxiv.org/pdf/2612.15118v1
- Official export API batch bytes: `.cache/arxiv-digest-20261210/arxiv/batch-03.xml` (SHA-256 `73b5cd0290e95381c2467b03c20fb0d6ede3e48d3b4ab41d28234ea8aafe0e7e`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.15118 (captured bytes SHA-256 `431b03c617452a0d0fe07ff13f0a164ff4b38c337f517c7972cbabc4b245c441`)
- Live abstract page capture: `.cache/arxiv-digest-20261210/abs/2612.15118.html` (SHA-256 `eefb88888a1015c183004c050fc1df69d725a273e7a2d62b19e2281acf8b8797`)
- Frozen digest artifact: `attachments/arxiv-digest-20261210/digest.md` SHA-256 `c1b7f64dc7cdcec1ded9a97b8a6a5ca2f7fa8fd6fc2dc5d024ddb8d4d899241f`
- Digest ledger line: 122

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
