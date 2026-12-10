---
type: paper
provenance: external-literature
paper_id: PPR-DOI-6BBFF2770ACD1CBC
title: "Hybrid-Recast: Converting Qwen3 to a GQA-Mamba2 Hybrid"
authors: ["Chaoquan Lin", "Peixiang Tan", "Yihua Yu", "Meiqing Zhang"]
year: 2026
doi: "10.48550/arxiv.2612.04818"
doi_type: arxiv-repository-doi
arxiv: "2612.04818v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.04818"
latest_url: "https://arxiv.org/abs/2612.04818"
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
digest_section: "Mid-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "7eabfb69b61d8bc4c7a2817361a9d197f0fc53ccabcb6f8b134121540bdbb784"
arxiv_api_bytes_sha256: "d79984e879ecb638c9d99b0e61d82234601faa06dcc32737f0534e6b7b6265b1"
datacite_json_sha256: "a451726988ea9cd5ee72bcb4e017e033dfc66e8a38a58dec00bdb985e12de045"
arxiv_abs_html_sha256: "fee25f9748fce654a74af5155513cb6feab5edd7b371106153b7e8b238d44115"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261204
digest_source: "[[syntheses/digest-20261204/SYN-ALL-TOPICS-ARXIV-DIGEST-20261204|December 4 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261204, metadata-only]
---

# Hybrid-Recast: Converting Qwen3 to a GQA-Mamba2 Hybrid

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

- `Digest: December 4`; ledger line 182; section: Mid-training; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 4` paper/priority cell (verbatim): **Hybrid-Recast: Converting Qwen3 to a GQA-Mamba2 Hybrid** · P2
- `Digest: December 4` status/evidence cell (verbatim): New; v1; targeted full text; Fri listing
- `Digest: December 4` finding cell (verbatim): Converting Qwen3-8B into a 19-layer GQA and 17-layer Mamba2 hybrid using approximately 15 billion tokens (0.042% of Qwen3's 36 trillion pretraining tokens) across continued pretraining, offline KD, three-round SFT, and on-policy distillation, the authors report scores of 93.48 on GSM8K and 90.70 on MMLU-Redux, retaining 97.5% and 97.7% of Qwen3-8B's 95.83 and 92.80 baseline scores under their evaluation protocol. Including the 17.60 MiB of fixed Mamba2 states, calculated BF16 per-request cache memory drops by 35.0% at 1,024 cached tokens (93.6 vs. 144.0 MiB) and 45.7% at 8,192 cached tokens (625.6 vs. 1,152.0 MiB), while hidden-state distillation reduces measured step time from 394.8 s to 9.3 s compared to full-logit transfer. ([full text](https://arxiv.org/pdf/2612.04818v1))
- `Digest: December 4` relevance and boundary cell (verbatim): Demonstrates a data-light four-stage conversion recipe and a hidden-state distillation trick that achieves a 42.5-fold step-time speedup without altering full-vocabulary supervision. However, evaluation relies on single runs over only two short-context benchmarks (using an internal MMLU-Redux protocol without prompt or seed details), omits long-context, code, tool-use, stage-ablation, and end-to-end throughput measurements, and yields a larger analytical cache below 265 tokens. ([full text](https://arxiv.org/pdf/2612.04818v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- GSM8K and MMLU-Redux recovery across training stages, culminating in 93.48 and 90.70 after OPD — 93.48 GSM8K; 90.70 MMLU-Redux (p. 10): "GSM8K rises from 84.84 after offline KD to 89.08 after SFT and 93.48 after OPD. MMLU-Redux rises from 68.20 to 76.70 and then to 90.70, with its largest increase in the OPD stage."
- Analytical BF16 per-request cache reduction including 17.60 MiB of fixed Mamba2 states at 1,024 and 8,192 cached tokens — 35.0% less at 1,024 tokens; 45.7% less at 8,192 tokens (p. 11): "At 1,024 cached tokens, total cache use falls from 144.0 to 93.6 MiB per request. At 8,192 tokens it falls from 1,152.0 to 625.6 MiB (Table 9)."
- Distillation step-time speedup from transferring teacher hidden states rather than full logits at identical batch size and sequence length — 394.8 s to 9.3 s (42.5x speedup) (p. 11): "At the same global batch size and sequence length, transferring hidden states reduces the measured time per distillation step from 394.8 s to 9.3 s, a 42.5-fold speedup (Table 10)."
- Retention of original Qwen3-8B benchmark performance using ~15B additional training tokens — 97.5% GSM8K; 97.7% MMLU-Redux (p. 15): "With approximately 15 billion additional training tokens, the resulting model retains 97.5% of the baseline GSM8K score and 97.7% of the baseline MMLU-Redux score under our evaluation protocol."

- Boundary (search pipeline): No stage-removal ablations (e.g., skipping CPT or offline KD) are performed, historical comparison runs in Section 6.4 start from different checkpoints and vary data/settings simultaneously, larger teachers (Qwen3-30B/32B) and extra OPD/SFT runs degrade performance or exhibit abnormal loss increases, and total compute/sampling costs for teacher forwards and student rollouts are omitted.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.04818v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.04818
- Versioned PDF: https://arxiv.org/pdf/2612.04818v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261204/arxiv/batch-01.xml` (SHA-256 `d79984e879ecb638c9d99b0e61d82234601faa06dcc32737f0534e6b7b6265b1`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.04818 (captured bytes SHA-256 `a451726988ea9cd5ee72bcb4e017e033dfc66e8a38a58dec00bdb985e12de045`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261204/abs/2612.04818.html` (SHA-256 `fee25f9748fce654a74af5155513cb6feab5edd7b371106153b7e8b238d44115`)
- Frozen digest artifact: `attachments/arxiv-digest-20261204/digest.md` SHA-256 `7eabfb69b61d8bc4c7a2817361a9d197f0fc53ccabcb6f8b134121540bdbb784`
- Digest ledger line: 182

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
