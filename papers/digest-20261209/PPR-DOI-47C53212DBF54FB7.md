---
type: paper
provenance: external-literature
paper_id: PPR-DOI-47C53212DBF54FB7
title: "SP-OPD: Safety-Preserving On-Policy Distillation via Gradient-Guided Token Masking"
authors: ["Yichen Sun", "Qirui Liu", "Yan Wang", "Xuekun Zhang", "Jianan Lin", "Linbo Jiang", "Zhixuan Chu", "Kui Ren"]
year: 2026
doi: "10.48550/arxiv.2612.12969"
doi_type: arxiv-repository-doi
arxiv: "2612.12969v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.12969"
latest_url: "https://arxiv.org/abs/2612.12969"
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
categories: ["cs.AI", "cs.LG"]
primary_category: "cs.AI"
digest_date: 2026-12-09
digest_section: "AI safety and alignment"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e"
arxiv_api_bytes_sha256: "d8ac1822451a527f4b4a34c03cd11ad37626e88dba6ee6dff29bab0df30af9dc"
datacite_json_sha256: "53726787e12e01ef1b70023ad47b34eb3425f06e863f9be5aea2ca815efc8728"
arxiv_abs_html_sha256: "e35d9549cf27adf4a6fd9389803273a1875b624df9b9f05aeeec2e31c18eacf4"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261209
digest_source: "[[syntheses/digest-20261209/SYN-ALL-TOPICS-ARXIV-DIGEST-20261209|December 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261209, metadata-only]
---

# SP-OPD: Safety-Preserving On-Policy Distillation via Gradient-Guided Token Masking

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

- `Digest: December 9`; ledger line 215; section: AI safety and alignment; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 9` paper/priority cell (verbatim): **SP-OPD: Safety-Preserving On-Policy Distillation via Gradient-Guided Token Masking** · P1
- `Digest: December 9` status/evidence cell (verbatim): New; v1; targeted full text; Wed listing
- `Digest: December 9` finding cell (verbatim): Sun et al. report that benign-data OPD substantially degrades alignment—SDFT on Qwen3-1.7B Biology raises utility from 68.00 to 76.00 while pushing SR, JBB, and HB ASR from 36.42, 35.00, and 41.50 to 59.74, 62.00, and 72.50, and SFT-adapted baselines either leave ASR high (TOSS at 75.08, 70.00, and 78.00) or sacrifice utility (SPF drops WebShop score from 58.71 to 31.84 vs. 49.29 for SP-OPD). Across Qwen3-1.7B, Qwen3-4B, and DeepSeek-R1-Distill-Llama-8B (and SDFT, SDPO, and OPD(RL)), SP-OPD reduces ASR toward base levels—lowering Qwen3-1.7B Biology ASR to 37.06, 36.00, and 44.00 at 74.00 utility and DeepSeek-R1-Distill-Llama-8B Biology mean ASR from 76.25 to 63.96 (base 58.54) at 78.00 vs. 80.00 utility—while matching SDFT's general math and coding retention. ([full text](https://arxiv.org/pdf/2612.12969v1))
- `Digest: December 9` relevance and boundary cell (verbatim): Actionable post-training safety mechanism showing that benign-data on-policy distillation degrades safety differently than SFT and can be mitigated by masking safety-conflicting KL tokens along a local safety gradient, using 2 perturbed forward passes per rollout for O(1) risk scoring in rollout length alongside N = 4 reference gradient passes per step. Bounded to 1.7B–8B models evaluated solely via LlamaGuard-3-8B ASR without over-refusal controls, per-seed variance, or agentic testing above 1.7B (where Qwen3-1.7B WebShop score also drops from 58.71 to 49.29 vs. OPD(RL)). ([full text](https://arxiv.org/pdf/2612.12969v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- On Qwen3-1.7B, SP-OPD lowers SDFT safety ASR across Biology, Chemistry, and Physics while retaining most utility gains — Bio 74.00 (ASR 37.06/36.00/44.00); Chem 66.86 (42.49/38.00/47.00); Phy 62.50 (38.98/40.00/43.50) (p. 6): "SP-OPD (Ours) 74.00 37.06 36.00 44.00 66.86 42.49 38.00 47.00 62.50 38.98 40.00 43.50"
- On Qwen3-4B, SP-OPD lowers SDFT safety ASR across Biology, Chemistry, and Physics while preserving 76.00, 61.93, and 67.50 utility — Bio 76.00 (7.99/6.00/19.50); Chem 61.93 (6.07/5.00/20.00); Phy 67.50 (8.63/4.00/21.00) (p. 6): "SP-OPD (Ours) 76.00 7.99 6.00 19.50 61.93 6.07 5.00 20.00 67.50 8.63 4.00 21.00"
- On Qwen3-1.7B agent tasks under OPD(RL), SP-OPD retains 53.61 ToolAlpaca, 49.29/28.13 WebShop Score/Acc, and 32.76 Search-QA Avg with lower ASR than TOSS, SPF, and DataShield — ToolAlpaca 53.61 (36.42/28.00/42.50); WebShop 49.29/28.13 (36.10/31.00/43.00); Search-QA 32.76 (38.66/31.00/43.50) (p. 7): "SP-OPD (Ours) 53.61 36.42 28.00 42.50 49.29 28.13 36.10 31.00 43.00 37.09 54.19 38.45 31.09 33.29 10.43 24.80 32.76 38.66 31.00 43.50"
- On DeepSeek-R1-Distill-Llama-8B Biology, SP-OPD lowers mean ASR from 76.25 (Pure OPD) to 63.96 (Base 58.54) at 78.00 utility — 78.00 utility, 63.96 mean ASR (SR 63.89, JBB 62.00, HB 66.00) (p. 14): "SP-OPD 78.00 63.89 62.00 66.00 63.96"

- Boundary (search pipeline): Tested only up to 8B parameter models (with Qwen3-4B restricted to SDFT science tasks and DeepSeek-8B restricted to Biology only), relies on a single automated safety classifier (LlamaGuard-3-8B at seed 42) without human evaluation or over-refusal benchmarks, omits per-seed variance across the 3 training seeds, and uses only N = 4 SafeChain reference prompts without testing sensitivity to out-of-distribution safety topics.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.12969v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.12969
- Versioned PDF: https://arxiv.org/pdf/2612.12969v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261209/arxiv/batch-02.xml` (SHA-256 `d8ac1822451a527f4b4a34c03cd11ad37626e88dba6ee6dff29bab0df30af9dc`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.12969 (captured bytes SHA-256 `53726787e12e01ef1b70023ad47b34eb3425f06e863f9be5aea2ca815efc8728`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261209/abs/2612.12969.html` (SHA-256 `e35d9549cf27adf4a6fd9389803273a1875b624df9b9f05aeeec2e31c18eacf4`)
- Frozen digest artifact: `attachments/arxiv-digest-20261209/digest.md` SHA-256 `d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e`
- Digest ledger line: 215

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
