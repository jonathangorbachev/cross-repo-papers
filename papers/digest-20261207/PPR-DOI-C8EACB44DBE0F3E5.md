---
type: paper
provenance: external-literature
paper_id: PPR-DOI-C8EACB44DBE0F3E5
title: "Seeing is Not Necessary: Rethinking the Limitation of Visual Grounding in Multimodal Reinforcement Learning with Verifiable Rewards"
authors: ["Quanlin Chen", "Kun Xiang", "Terry Jingchen Zhang", "Bokai Zhou", "Xiuwei Chen", "Chunjin Ye", "Haijun Wu", "Weijie Huang", "Shunlin Rong", "Xianming Liu", "Xiaodan Liang"]
year: 2026
doi: "10.48550/arxiv.2612.06700"
doi_type: arxiv-repository-doi
arxiv: "2612.06700v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.06700"
latest_url: "https://arxiv.org/abs/2612.06700"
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
categories: ["cs.CV", "cs.AI", "cs.CL"]
primary_category: "cs.CV"
digest_date: 2026-12-07
digest_section: "Post-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "eaa0c733b5d8db0b65d23463b783c5192748a33be5af6a833a2e3fb6e7181e02"
arxiv_api_bytes_sha256: "add37e2b04d6d5ccc0bd5033cd4920635c5ea637187924c2798bf838a99f29c8"
datacite_json_sha256: "97df7d9ecbfffbf2896dfcb76fc0e4b68554201b6100cf14319ce546babb4fa8"
arxiv_abs_html_sha256: "ae358258817dd9d94dda28a5678548995af53cb9276d9f294c43d01e6f9a7de6"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261207
digest_source: "[[syntheses/digest-20261207/SYN-ALL-TOPICS-ARXIV-DIGEST-20261207|December 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261207, metadata-only]
---

# Seeing is Not Necessary: Rethinking the Limitation of Visual Grounding in Multimodal Reinforcement Learning with Verifiable Rewards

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

- `Digest: December 7`; ledger line 191; section: Post-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 7` paper/priority cell (verbatim): **Seeing is Not Necessary: Rethinking the Limitation of Visual Grounding in Multimodal Reinforcement Learning with Verifiable Rewards** · P1
- `Digest: December 7` status/evidence cell (verbatim): New; v1; targeted full text; Mon listing
- `Digest: December 7` finding cell (verbatim): Across six MLLMs trained with GRPO on Qwen3.8-27B-filtered vision-necessary datasets, Blind RL still improves over Instruct on most benchmarks—e.g., on Qwen3-VL-4B gaining +3.98 vs. +6.84 percentage points on ViRL39K and +2.51 vs. +4.89 on PhysRL-38K—with Blind RL gain retention correlating across 19 model–dataset combinations with shared Sentence-BERT reasoning shifts (Pearson r = 0.676), alongside Qwen3-VL-4B reductions in PhysRL-38K generation-cutoff rates (62.6% to 41.2% under Blind RL vs. 62.9% to 36.1% under Standard RL) and Thyme-RL image-free refusals (15.5% to 0.5%). On ToySet with Qwen3-VL-4B, freezing the vision tower during L3-trained RLVR retains most of Standard RLVR's average gain (+7.69 vs. +8.18 over the 82.79 base) whereas freezing the LLM drops to +2.70 (comparable to Blind RL at +2.78), while Blind RL degrades accuracy below the 77.08 base only on prior-conflicting L2 examples (74.70 vs. 84.52 with images). ([full text](https://arxiv.org/pdf/2612.06700v1))
- `Digest: December 7` relevance and boundary cell (verbatim): Crucial warning for multimodal post-training and RLVR evaluations: outcome-reward benchmark gains conflate visual grounding with LLM-side response formatting, loop reduction, and answer completion, while Blind RL specifically degrades accuracy when textual priors conflict with visual evidence. Sharp boundaries: four negative-transfer model–dataset pairs on Thyme-RL and CLEVR were excluded, Gemma3-4B on CLEVR collapsed after 10 steps (evaluated at step 5 and excluded from the correlation), ToySet ablations and checkpoint behavioral breakdowns (judged by Qwen3.8-27B) only test Qwen3-VL-4B, and no seed counts or variance bars are reported. ([full text](https://arxiv.org/pdf/2612.06700v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Freezing the vision tower preserves most RLVR gains on ToySet compared to freezing the LLM (Qwen3-VL-4B) — L3 avg +7.69 (Frozen Vision) vs. +2.70 (Frozen LLM) and +8.18 (Standard) (p. 4): "Comparing standard RLVR with frozen-vision RLVR shows that freezing the vision tower has a substantially smaller impact on overall performance than freezing the LLM."
- Blind RL on vision-determined ToySet Level 3 still improves L3 accuracy — 76.41% to 79.76% (p. 5): "Table 1 shows that even on Level 3, blind RL training still improves L3 accuracy from 76.41% to 79.76% ."
- Shared Sentence-BERT semantic shift correlates with Blind RL gain retention across 19 combinations — Pearson r = 0.676 (n = 19) (p. 6): "Figure 4 shows a positive association between shared semantic shift and gain retention across 19 model–training dataset combinations (we exclude Gemma3-4B on CLEVR from the correlation analyses because its reported checkpoint is at step 5), with Pearson r = 0.676."
- Blind RL reduces generation-cutoff rates nearly as much as Standard RL on PhysRL-38K (Qwen3-VL-4B) — 62.6% to 41.2% (Blind) vs. 62.9% to 36.1% (Standard) (p. 7): "On PhysRL-38K, for example, the generation-cutoff rate decreases from 62.9% to 36.1% under standard RL and from 62.6% to 41.2% under blind RL."

- Boundary (search pipeline): No multi-seed runs or variance estimates are reported; negative-transfer cases (4 combinations) are excluded; ToySet and longitudinal behavioral analyses are restricted to Qwen3-VL-4B and rely on an LLM judge (Qwen3.8-27B) for behavioral categorization; and pages 9–21 of the appendix are omitted in the provided text excerpt.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.06700v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.06700
- Versioned PDF: https://arxiv.org/pdf/2612.06700v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261207/arxiv/batch-01.xml` (SHA-256 `add37e2b04d6d5ccc0bd5033cd4920635c5ea637187924c2798bf838a99f29c8`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.06700 (captured bytes SHA-256 `97df7d9ecbfffbf2896dfcb76fc0e4b68554201b6100cf14319ce546babb4fa8`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261207/abs/2612.06700.html` (SHA-256 `ae358258817dd9d94dda28a5678548995af53cb9276d9f294c43d01e6f9a7de6`)
- Frozen digest artifact: `attachments/arxiv-digest-20261207/digest.md` SHA-256 `eaa0c733b5d8db0b65d23463b783c5192748a33be5af6a833a2e3fb6e7181e02`
- Digest ledger line: 191

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
