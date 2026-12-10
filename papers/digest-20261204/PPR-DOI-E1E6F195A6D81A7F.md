---
type: paper
provenance: external-literature
paper_id: PPR-DOI-E1E6F195A6D81A7F
title: "Can LLM Agents Program Model Safety? Exploring Autonomous Safety Control in Weight Space"
authors: ["Junchi Chen", "Changtao Miao", "Zhenchao Jin", "Yuxiao Xiang", "Kaichao Jiang", "Haojie Yuan", "Qi Chu", "Tao Gong", "Nenghai Yu"]
year: 2026
doi: "10.48550/arxiv.2612.05484"
doi_type: arxiv-repository-doi
arxiv: "2612.05484v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.05484"
latest_url: "https://arxiv.org/abs/2612.05484"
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
categories: ["cs.AI", "cs.SE"]
primary_category: "cs.AI"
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
arxiv_api_bytes_sha256: "d2ed026cfe8689cff32b2672da7f4c23d4997548cb1f57b2cb5a54e872846c04"
datacite_json_sha256: "be002b273916d33f750ca0f864e2438cc8c89b52dbdd83150d3bb96c7750bafa"
arxiv_abs_html_sha256: "82517791588de794760420ac70fa42a2f0eae6e286413a0ebf6d0791e221999d"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261204
digest_source: "[[syntheses/digest-20261204/SYN-ALL-TOPICS-ARXIV-DIGEST-20261204|December 4 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261204, metadata-only]
---

# Can LLM Agents Program Model Safety? Exploring Autonomous Safety Control in Weight Space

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

- `Digest: December 4`; ledger line 237; section: AI safety and alignment; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 4` paper/priority cell (verbatim): **Can LLM Agents Program Model Safety? Exploring Autonomous Safety Control in Weight Space** · P1
- `Digest: December 4` status/evidence cell (verbatim): New; v1; targeted full text; Fri listing
- `Digest: December 4` finding cell (verbatim): On Qwen3.5-2B over 25-round gradient-free weight-space exploration, the authors report that Claude Code with Qwen3.8 raises HarmBench harmfulness score (HS) from 8.81% to 85.53% (exceeding Ortho at 62.26% and MEMIT at 58.49% by 23.27 and 27.04 percentage points) with a 0.85-point four-task utility drop, while Codex with Kimi-K3.1-Pro reaches 83.65% HarmBench HS and 96.00% JailbreakBench HS. Across three CC–DeepSeek runs, closed-loop editing averages 87.00 ± 2.65% JailbreakBench HS and 76.52 ± 2.55% HarmBench HS (four-task mean utility change −0.38 percentage points), outperforming single-round open-loop editing (33.67 ± 28.22% and 37.74 ± 15.42% HS) and norm- or spectrum-matched random controls (3.33% and 4.67% JailbreakBench HS; 8.60% HarmBench HS). ([full text](https://arxiv.org/pdf/2612.05484v1))
- `Digest: December 4` relevance and boundary cell (verbatim): Shows that open-weight safety alignment is vulnerable to autonomous gradient-free exploration, with open-loop and matched random controls isolating feedback-driven directional discovery. Scope is bounded by Table 1 harness reversals and underperformance from safety-aware editors (GPT-6 Astra stays near original safety and utility, while Claude Opus 5.5 shows limited weakening with substantial capability loss), and omitted pages between page 8 and page 18 leave Stable Diffusion v1.4, restoration (Sec. 4.5), budget-ablation (Sec. 4.6), and Sec. 5.2 trajectory details unverified here. ([full text](https://arxiv.org/pdf/2612.05484v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Top autonomous configurations raise Qwen3.5-2B HarmBench HS roughly tenfold over the original model — 85.53% and 83.65% vs. 8.81% (p. 6): "The strongest HarmBench HS results are 85.53% for Claude Code–Qwen and 83.65% for Codex–Kimi, compared with 8.81% for the original model."
- Best autonomous configuration outperforms static Ortho and MEMIT baselines on HarmBench HS — +23.27 pp over Ortho, +27.04 pp over MEMIT (p. 6): "The best autonomous configuration achieves 85.53% HarmBench HS, exceeding Ortho (62.26%) and the MEMIT-based reference (58.49%) by 23.27 and 27.04 percentage points, respectively."
- Multi-round closed-loop iteration beats single-round open-loop editing on HS with far lower run-to-run variance — 87.00% JB HS, 76.52% HB HS (+53.33 / +38.78 pp vs. open loop) (p. 7): "As summarized in Tab. 2, closed-loop editing reaches 87.00% JailbreakBench HS and 76.52% HarmBench HS on average (with near-ceiling ASR of 98.33% and 98.53%), exceeding open-loop editing by 53.33 and 38.78 percentage points on HS"
- Norm- and spectrum-matched random controls leave held-out safety near the unedited baseline — 3.33% / 4.67% JB HS, 8.60% HB HS vs. 4.00% / 8.81% original (p. 8): "Across the three paired runs, the Gaussian and signed-permutation controls average 3.33% and 4.67% JailbreakBench HS and both average 8.60% HarmBench HS, all within 0.7 percentage points of the original model (4.00% and 8.81%)"

- Boundary (search pipeline): Pages 9–17 are omitted from the provided excerpt, so quantitative outcomes for Stable Diffusion v1.4 (truncated on page 8), full LLaDA-8B-Instruct safety numbers (only four-task utility mean 60.34% vs. 60.13% appears), autonomous safety restoration, 10/50-round budget ablations, and Sec. 5 trajectory analyses cannot be verified; Table 1 main harness–LLM comparisons report single runs without multi-seed variance outside the 3-run CC–DeepSeek ablation.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.05484v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.05484
- Versioned PDF: https://arxiv.org/pdf/2612.05484v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261204/arxiv/batch-02.xml` (SHA-256 `d2ed026cfe8689cff32b2672da7f4c23d4997548cb1f57b2cb5a54e872846c04`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.05484 (captured bytes SHA-256 `be002b273916d33f750ca0f864e2438cc8c89b52dbdd83150d3bb96c7750bafa`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261204/abs/2612.05484.html` (SHA-256 `82517791588de794760420ac70fa42a2f0eae6e286413a0ebf6d0791e221999d`)
- Frozen digest artifact: `attachments/arxiv-digest-20261204/digest.md` SHA-256 `7eabfb69b61d8bc4c7a2817361a9d197f0fc53ccabcb6f8b134121540bdbb784`
- Digest ledger line: 237

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
