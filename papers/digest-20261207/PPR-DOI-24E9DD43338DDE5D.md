---
type: paper
provenance: external-literature
paper_id: PPR-DOI-24E9DD43338DDE5D
title: "Autoregressive-to-Block-Diffusion Transfer Needs Its Anchor"
authors: ["Haibo Feng", "Ruiqi Liang", "Dongyang Jin", "Huanyu Wang", "Jianguo Li", "Hanyang Peng", "Shiqi Yu"]
year: 2026
doi: "10.48550/arxiv.2612.07364"
doi_type: arxiv-repository-doi
arxiv: "2612.07364v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.07364"
latest_url: "https://arxiv.org/abs/2612.07364"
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
digest_date: 2026-12-07
digest_section: "Mid-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "eaa0c733b5d8db0b65d23463b783c5192748a33be5af6a833a2e3fb6e7181e02"
arxiv_api_bytes_sha256: "8f76b939cca1c321490751d85959527811d2567b79f078730bcc47db8755fc59"
datacite_json_sha256: "9fb5782300a2efc3d58a835b8beca8fe4e2089df729ef335a37bb2c4c544c986"
arxiv_abs_html_sha256: "4542492a6a327d1110fd40e7c8bfbcd4e3341a5c3f254033754325dd3960dd96"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261207
digest_source: "[[syntheses/digest-20261207/SYN-ALL-TOPICS-ARXIV-DIGEST-20261207|December 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261207, metadata-only]
---

# Autoregressive-to-Block-Diffusion Transfer Needs Its Anchor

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

- `Digest: December 7`; ledger line 179; section: Mid-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 7` paper/priority cell (verbatim): **Autoregressive-to-Block-Diffusion Transfer Needs Its Anchor** · P1
- `Digest: December 7` status/evidence cell (verbatim): New; v1; targeted full text; Mon listing
- `Digest: December 7` finding cell (verbatim): In the matched 16B Ling-mini-base-2.0 transfer at 500B CPT tokens plus SFT, replacing standard BD's first-block mixing with ReAnchor@0's single self-only anchor row raises Avg.-6 from 63.40 to 65.47 (versus 65.30 for SinkBias and 64.69 for Gate, beating standard BD on all six benchmarks) and retains a 2.64-point RULER-16K lead (88.76 vs. 86.12) under matched singleton evaluation geometry. Across 100B–700B CPT budgets it beats standard BD in 7 of 8 MMLU-Pro and IFEval comparisons (trailing only by 0.97 on MMLU-Pro at 100B), under 4:1 SWA-to-full mixed attention (100B CPT) it raises the four-task mean from 51.78 (Plain SWA) and 53.89 (StreamingLLM) to 54.28, and on Qwen3-0.6B-Base and Qwen3-1.7B both ReAnchor@0 and shifted ReAnchor@4 improve RULER-16K (+0.56/+0.96 and +0.85/+1.03, plus +7.24 to +10.52 across 3 seeds on an unfiltered Qwen3-1.7B subset). ([full text](https://arxiv.org/pdf/2612.07364v1))
- `Digest: December 7` relevance and boundary cell (verbatim): Directly actionable for AR-to-diffusion checkpoint conversion and hybrid SWA/full-attention adaptation: preserving destination column reachability is insufficient without preserving or recreating the source token's self-only query row that constructs the sink state. Sharp boundaries: the primary Ling and Qwen placement comparisons report single training seeds with deterministic greedy decoding (seed 42), private Ling corpora, no matched AR reference for capability retention, no direct comparison against Zhang et al.'s added-token method, and signs of forgetting by 700B (CMMLU -14.69, CEval -10.04 from 500B), while leaving the semantic content mediated by the anchor unresolved. ([full text](https://arxiv.org/pdf/2612.07364v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- ReAnchor@0 improves Avg.-6 and every individual benchmark over standard BD in the matched 500B Ling CPT-SFT transfer — 65.47 vs. 63.40 Avg.-6 (p. 5): "ReAnchor raises Avg.-6 from 63.40 to 65.47 and is higher than standard BD on MMLU-Pro (Wang et al. 2024), GPQA (Rein et al. 2023), MBPP (Austin et al. 2021b), GSM8K (Cobbe et al. 2021), IFEval (Zhou et al. 2023), and RULER-16K (Hsieh et al. 2024)."
- Both ReAnchor@0 and shifted ReAnchor@4 outperform standard BD on RULER-16K in dense Qwen3 SFT transfers — +0.56/+0.96 and +0.85/+1.03 (p. 6): "On Qwen3-0.6B-Base, ReAnchor@0 and ReAnchor@4 improve RULER-16K by 0.56 and 0.96 points, respectively. On Qwen3-1.7B, the corresponding improvements are 0.85 and 1.03 points."
- ReAnchor-trained Ling retains an advantage over standard BD even when both are evaluated under identical first-block size 1 geometry — +2.64 RULER-16K (88.76 vs. 86.12) (p. 6): "At this size, both checkpoints use the same singleton evaluation geometry, yet the ReAnchor-trained checkpoint retains a 2.64-point advantage."
- ReAnchor gains recur across 100B, 200B, 500B, and 700B Ling CPT budgets on IFEval and MMLU-Pro — 7 of 8 budget-benchmark wins (p. 7): "On IFEval, ReAnchor scores higher at all four budgets, with improvements of 0.74, 2.95, 0.92, and 5.17 points. On MMLU-Pro, it scores higher at 200B, 500B, and 700B by 1.40, 2.97, and 0.48 points, while standard BD is 0.97 points higher at 100B."

- Boundary (search pipeline): Primary Ling runs (100B-700B CPT) and Table 3 Qwen placement runs use a single training seed with deterministic greedy decoding (seed 42); Ling CPT/SFT corpora and the Table 3 Qwen subset manifest are private; cross-model LLaMA2-7B/Qwen3-8B checks and query-dominant dimension plots are qualitative single-head examples rather than population estimates; Zhang et al.'s added-token method was not directly compared; SinkBias beat ReAnchor on RULER-16K (90.24 vs. 88.76) and Gate beat ReAnchor on MBPP/GSM8K in Ling 500B.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.07364v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.07364
- Versioned PDF: https://arxiv.org/pdf/2612.07364v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261207/arxiv/batch-03.xml` (SHA-256 `8f76b939cca1c321490751d85959527811d2567b79f078730bcc47db8755fc59`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.07364 (captured bytes SHA-256 `9fb5782300a2efc3d58a835b8beca8fe4e2089df729ef335a37bb2c4c544c986`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261207/abs/2612.07364.html` (SHA-256 `4542492a6a327d1110fd40e7c8bfbcd4e3341a5c3f254033754325dd3960dd96`)
- Frozen digest artifact: `attachments/arxiv-digest-20261207/digest.md` SHA-256 `eaa0c733b5d8db0b65d23463b783c5192748a33be5af6a833a2e3fb6e7181e02`
- Digest ledger line: 179

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
