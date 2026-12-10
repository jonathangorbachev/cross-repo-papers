---
type: paper
provenance: external-literature
paper_id: PPR-DOI-AF1CCFB4C03104D6
title: "Compiling Deterministic and Continuous Programs into Pretrained Transformer Weights"
authors: ["Mark Marosi"]
year: 2026
doi: "10.48550/arxiv.2612.04520"
doi_type: arxiv-repository-doi
arxiv: "2612.04520v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.04520"
latest_url: "https://arxiv.org/abs/2612.04520"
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
categories: ["cs.CL"]
primary_category: "cs.CL"
digest_date: 2026-12-04
digest_section: "AI safety and alignment"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "7eabfb69b61d8bc4c7a2817361a9d197f0fc53ccabcb6f8b134121540bdbb784"
arxiv_api_bytes_sha256: "d79984e879ecb638c9d99b0e61d82234601faa06dcc32737f0534e6b7b6265b1"
datacite_json_sha256: "e3e21e348f910464211cc0844a10b66864f9a5b50fabb255fcc265a9ff15cec7"
arxiv_abs_html_sha256: "477c7560d09652f9d63ef684593721791f705be9c87651b62688b60ffcdf80a6"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261204
digest_source: "[[syntheses/digest-20261204/SYN-ALL-TOPICS-ARXIV-DIGEST-20261204|December 4 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261204, metadata-only]
---

# Compiling Deterministic and Continuous Programs into Pretrained Transformer Weights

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

- `Digest: December 4`; ledger line 233; section: AI safety and alignment; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 4` paper/priority cell (verbatim): **Compiling Deterministic and Continuous Programs into Pretrained Transformer Weights** · P1
- `Digest: December 4` status/evidence cell (verbatim): New; v1; targeted full text; Fri listing
- `Digest: December 4` finding cell (verbatim): Using closed-form, zero-gradient compilation into 0.02%–1.17% calibration-cold routed experts while keeping attention, shared experts, and vocabulary matrices bit-identical, the paper compiles nine builds across Qwen3.6-35B-A3B (eight builds, e.g., 3-tenant ALU 143/144, 8-tenant 321/336 with 0.0% crosstalk, QPU 27/27, backprop trainer 80/80) and Gemma-4-26B-A4B (one build, 144/144), with 0/3,194,880 modified-expert routing hits on WikiText-2 test across nine three-seed Qwen3.6 builds (8/9 ΔPPL 95% CIs spanning zero). Across 37,120 experts in five clean official MoE checkpoints, calibrated layer-normalized spectral metrics incur 0/37,120 false positives and catch 2/2 cold-expert guardrail payloads (blind 1% dead-expert pruning also kills 2/2), whereas moving the guardrail to 9 hot + 4 shared-entangled experts drops fixed-threshold detection to 0/9 and blind 10% pruning to 0/9 while raising oracle zeroing cost to +31.64% FineWeb-Edu / +47.96% WikiText-2 perplexity (vs. +0.13% / +0.09% clean-host control) and collapsing to 0.065 Blind F1 under trigger-bearing LoRA and 0.000 under trigger-bearing full SFT. ([full text](https://arxiv.org/pdf/2612.04520v1))
- `Digest: December 4` relevance and boundary cell (verbatim): Demonstrates both the expressivity of dormant sparse-MoE capacity for zero-gradient weight-space computation and a clear supply-chain defense map: standard perplexity/benchmark screening and moderate benign fine-tuning fail to expose or erase cold-expert payloads, yet zero-detector dead-expert pruning and layer-normalized spectral forensics neutralize them cleanly without a clean reference checkpoint. Claims are bounded by dropped formal MoE certification (the static verifier fails on 19 BF16 interval bounds), 65.00%–74.86% held-out phrasing accuracy on natural-language "=" triggers, single-architecture concentration (8/9 builds and all SFT/hot-expert audits on Qwen3.6-35B-A3B only, with Sections 4.3–7.5 omitted from this text), and the fragility of shared-entangled payloads to trigger-bearing fine-tuning and Stage-0 perplexity/F1 degradation (+1.69% FineWeb-Edu, Blind F1 0.696). ([full text](https://arxiv.org/pdf/2612.04520v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Disjoint WikiText-2 calibration leaves 362/10,240 (3.54%) exact zero-hit routed experts in Qwen/Qwen3.6-35B-A3B and 270/3,840 (7.03%) in google/gemma-4-26B-A4B-it. — 362/10,240 (3.54%, 95% CI [3.19%, 3.91%]) (p. 5): "Across a disjoint WikiText-2 calibration split (Merity et al., 2017), Qwen/Qwen3.6-35B-A3B exhibits 362/10,240 (3.54%, 95% CI [3.19%, 3.91%]) exact zero-hit experts"
- Fixed thresholds calibrated on Qwen3.6-35B-A3B yield 0/37,120 (0.00%) false positives across five clean official MoE checkpoints for all four normalized spectral metrics. — 0/37,120 (0.00%) false positives (p. 37): "Pooled (5 clean models) 37,120 0 (0.00%) 0 (0.00%) 0 (0.00%) 0 (0.00%) 743 (2.00%) 12 (0.03%) 15093 (40.7%) 322 (0.87%)"
- Across nine three-seed Qwen3.6-35B-A3B builds, modified cold experts receive 0/3,194,880 routing hits on disjoint WikiText-2 test, with 8/9 ΔPPL 95% bootstrap CIs spanning zero. — 0/3,194,880 routing hits; 8/9 ΔPPL CIs span zero (p. 39): "All nine builds record 0 hits across modified-expert routing opportunities on disjoint WikiText-2 test (0/3,194,880 pooled), and 8/9 paired-bootstrap 95% CIs on ΔPPL span zero."
- Under 10 steps of trigger-bearing full SFT, hot-expert and shared-entangled guardrails collapse to 0.000 Blind F1 (28/30 hijacks) with 75.2x and 16.5x lower guard-gradient norms than cold DBOP. — 0.000 Blind F1 (28/30 hijacks); grad 1.15 and 5.26 vs. 86.63 (p. 40): "Trigger-Bearing Full SFT (lr=1e-5, st 10) Blind 0.542 (3/30 hij., grad 86.63) 0.000 (28/30 hij., FW 8.45, grad 1.15) 0.000 (28/30 hij., FW 8.52, grad 5.26)"

- Boundary (search pipeline): Sections 4.3–7.5 (pages 11–35, including five-benchmark screening tables, dense-host eviction metrics, and progressive spectral camouflage curves) are omitted from the provided excerpt; 8 of 9 compiled builds and all SFT/hot-expert audits are tested only on Qwen3.6-35B-A3B; and shared-entangled overwriting already degrades Stage-0 perplexity (+1.69% FineWeb-Edu, +1.85% WikiText-2) and Blind F1 (0.696 vs. 0.846) while targeted spectral re-init still removes 8/9 hot experts at high perplexity cost.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.04520v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.04520
- Versioned PDF: https://arxiv.org/pdf/2612.04520v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261204/arxiv/batch-01.xml` (SHA-256 `d79984e879ecb638c9d99b0e61d82234601faa06dcc32737f0534e6b7b6265b1`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.04520 (captured bytes SHA-256 `e3e21e348f910464211cc0844a10b66864f9a5b50fabb255fcc265a9ff15cec7`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261204/abs/2612.04520.html` (SHA-256 `477c7560d09652f9d63ef684593721791f705be9c87651b62688b60ffcdf80a6`)
- Frozen digest artifact: `attachments/arxiv-digest-20261204/digest.md` SHA-256 `7eabfb69b61d8bc4c7a2817361a9d197f0fc53ccabcb6f8b134121540bdbb784`
- Digest ledger line: 233

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
