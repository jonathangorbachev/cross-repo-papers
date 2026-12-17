---
type: paper
provenance: external-literature
paper_id: PPR-DOI-FF82EAA4502D1DCC
title: "Towards Pretraining and Scaling Pure Boolean Language Models"
authors: ["Huzi Cheng", "Jiachen Zhao"]
year: 2026
doi: "10.48550/arxiv.2612.25444"
doi_type: arxiv-repository-doi
arxiv: "2612.25444v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.25444"
latest_url: "https://arxiv.org/abs/2612.25444"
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
digest_date: 2026-12-17
digest_section: "Pre-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "5a51b1e1f3aedb70abf5a46d61faca63ee51d57f65ce19abde667888ead1ba10"
arxiv_api_bytes_sha256: "c0c6a8fe5789857ee6ab7554a423c38d096eba271f518aa0b6568ed5796debd9"
datacite_json_sha256: "3389e84e16549846c99133645f8287b33d11930935c85cf8652d79a2508de7fc"
arxiv_abs_html_sha256: "5dd69f14c8ad66e6db98f3d8527ba76fca86e22f7417f890625bb02987ebbd87"
metadata_verified_on: 2026-12-17
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261217
digest_source: "[[syntheses/digest-20261217/SYN-ALL-TOPICS-ARXIV-DIGEST-20261217|December 17 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261217, metadata-only]
---

# Towards Pretraining and Scaling Pure Boolean Language Models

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

- `Digest: December 17`; ledger line 111; section: Pre-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 17` paper/priority cell (verbatim): **Towards Pretraining and Scaling Pure Boolean Language Models** · P1
- `Digest: December 17` status/evidence cell (verbatim): New; v1; targeted full text; Thu listing
- `Digest: December 17` finding cell (verbatim): On FineWeb BPE-4096 up to 20M tokens and 155.19M LUT-4 gates (Large), the authors report that BoolGPT test cross-entropy decreases across 20 of 20 adjacent token-budget steps (reaching 4.2570 nats/token, or 1.839 BPB, on Large) and outperforms matched twin-initialized Frozen-Trunk controls at 10M tokens by 0.2642, 0.3843, and 0.4397 nats/token on Small-mid, Base, and Large. Against matched FP32 Pre-LN Transformer trunks, BoolGPT beats zero-momentum SGD0 in 22 of 24 settings and Adam in all 16 comparisons from 100K to 3M tokens, but trails Adam across all four sizes at 10M and 20M tokens (4.3575 ± 0.0056 vs. 4.0023 ± 0.0110 on Base at 20M across three seeds) while cutting RTX 5090 peak training memory by 72.5% on Large (4.18 vs. 15.22 GiB) with activation recomputation enabled only for BoolGPT. ([full text](https://arxiv.org/pdf/2612.25444v1))
- `Digest: December 17` relevance and boundary cell (verbatim): Demonstrates that direct discrete LUT-4 wire and truth-table updates can pretrain multiplier-free Transformer trunks up to 155.19M gates with systematic data and circuit scaling beyond outer vocabulary adaptation. Bounded to 20M FineWeb tokens on a custom BPE-4096 split with floating-point wte and lm_head still trained by Adam, mostly single-seed grid runs, coupled depth/width/gate scaling, and an asymmetric memory comparison against Adam without activation recomputation, with Adam overtaking BoolGPT between 3M and 10M tokens. ([full text](https://arxiv.org/pdf/2612.25444v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Learned Boolean gates substantially outperform matched frozen-gate trunks at 10M tokens, with widening gains at larger sizes. — -0.2642, -0.3843, -0.4397 nats/token (35.6% PPL reduction at Large) (p. 7): "discrete gate learning lowers test CE by 0.2642 nats/token on Small-mid, 0.3843 on Base, and 0.4397 on Large (a 35.6% perplexity reduction at Large)."
- BoolGPT beats FP32 Adam at early token budgets (100K-3M) but Adam overtakes BoolGPT by 10M and 20M tokens. — Leads 16/16 (100K-3M); trails 8/8 (10M-20M) (p. 8): "From 100K through 3M tokens, BoolGPT leads Adam in all 16 comparisons (by 0.5206 nats/token on Large at 3M, 4.7731 vs. 5.2937). At 10M and 20M tokens Adam leads at all four sizes"
- BoolGPT with packed wires and activation recomputation lowers peak RTX 5090 training memory compared to Adam without recomputation. — -37.2% to -72.5% peak training memory (p. 9): "Across the four measured presets, BoolGPT lowers peak training memory relative to Adam by 37.2% on Small (0.22 vs. 0.34 GiB), 57.0% on Small-mid (0.43 vs. 1.00 GiB), 68.4% on Base (1.16 vs. 3.66 GiB), and 72.5% on Large (4.18 vs. 15.22 GiB)."
- Chunked sequential testing across 128-token chunks is the largest ablation driver on Small-mid at 10M tokens. — +0.1139±0.0051 nats/token (p. 9): "Replacing 128-token chunks with individual tokens produces the largest increase in test CE (+0.1139±0.0051 nats/token)."

- Boundary (search pipeline): Most of the 24-cell scaling grid (Table 2A) is single-seed, with three-seed variance reported only for Small-mid at 10M, Base at 20M, and Small-mid ablations; the peak memory reduction (Table 3) compares BoolGPT with activation recomputation and 2-sequence attention grouping against Adam without activation recomputation, conflating architectural memory savings with recomputation; parts of Section 4.1-4.2 and appendix text were omitted in the provided excerpt.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.25444v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.25444
- Versioned PDF: https://arxiv.org/pdf/2612.25444v1
- Official export API batch bytes: `.cache/arxiv-digest-20261217/arxiv/batch-01.xml` (SHA-256 `c0c6a8fe5789857ee6ab7554a423c38d096eba271f518aa0b6568ed5796debd9`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.25444 (captured bytes SHA-256 `3389e84e16549846c99133645f8287b33d11930935c85cf8652d79a2508de7fc`)
- Live abstract page capture: `.cache/arxiv-digest-20261217/abs/2612.25444.html` (SHA-256 `5dd69f14c8ad66e6db98f3d8527ba76fca86e22f7417f890625bb02987ebbd87`)
- Frozen digest artifact: `attachments/arxiv-digest-20261217/digest.md` SHA-256 `5a51b1e1f3aedb70abf5a46d61faca63ee51d57f65ce19abde667888ead1ba10`
- Digest ledger line: 111

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
