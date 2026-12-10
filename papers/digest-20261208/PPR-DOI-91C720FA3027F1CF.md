---
type: paper
provenance: external-literature
paper_id: PPR-DOI-91C720FA3027F1CF
title: "NXDirection: Bringing the NX-bit to the Residual Stream"
authors: ["Tamás Vörös"]
year: 2026
doi: "10.48550/arxiv.2612.11013"
doi_type: arxiv-repository-doi
arxiv: "2612.11013v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.11013"
latest_url: "https://arxiv.org/abs/2612.11013"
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
categories: ["cs.CR", "cs.AI", "cs.LG"]
primary_category: "cs.CR"
digest_date: 2026-12-08
digest_section: "AI safety and alignment"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4"
arxiv_api_bytes_sha256: "660d83e7ffab341042f15a93eb70e200d01478bdc674722b4eac5f8f87fbbadf"
datacite_json_sha256: "1ac4b4cd781507c73edf5841f304ddffd220043f1b2b27b09e203f7ae4f99817"
arxiv_abs_html_sha256: "9821ef007cf3fd230d3f86d257048625879a0c7a2c599b6c4b454d86a08a86f9"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261208
digest_source: "[[syntheses/digest-20261208/SYN-ALL-TOPICS-ARXIV-DIGEST-20261208|December 8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261208, metadata-only]
---

# NXDirection: Bringing the NX-bit to the Residual Stream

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

- `Digest: December 8`; ledger line 315; section: AI safety and alignment; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 8` paper/priority cell (verbatim): **NXDirection: Bringing the NX-bit to the Residual Stream** · P1
- `Digest: December 8` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: December 8` finding cell (verbatim): Across 9 instruct models (2B–72B across Llama-3, Qwen-2.5, and Gemma-2), subtracting a difference-in-means control direction (extracted from 175 labeled examples) with a ReLU gate at three layers on external-data tokens lowers mean BIPIA ASR from 41.2% to 0.05% (clean utility Uc 78.8% to 75.4%; utility under attack Ua 70.5% to 74.2%) and AgentDojo ASR from 28.4% to 3.7% (Uc 38.0% to 36.7%; Ua 26.2% to 30.6%). Against five baselines over 3 runs (single greedy runs for detectors and PromptArmor), NXDirection beats all comparators on BIPIA ASR (vs. 15.2% PromptArmor, 21.1% Spotlighting, 33.7% Sandwich, 34.2% DeBERTa, and 41.3% Prompt Guard 2) and outperforms prompt-engineering defenses on AgentDojo (vs. 22.2% Sandwich and 26.4% Spotlighting), though PromptArmor reaches 0.2% ASR at 38.0% Uc using GPT-4.1. ([full text](https://arxiv.org/pdf/2612.11013v1))
- `Digest: December 8` relevance and boundary cell (verbatim): Provides a training-free, forward-pass safety intervention grounded in linear representation geometry that mitigates indirect prompt injection while preserving utility under attack and remaining stackable with prompt or guardrail defenses. Limited to white-box open-weight models with known token provenance against non-adaptive benchmark injections, with highest residual AgentDojo ASR on 7–8B models (13.1% Llama-3.1-8B, 7.9% Qwen2.5-7B), code utility loss (85.7% to 78.0%) attributed to the natural-language extraction corpus, tuned alpha values (20 or 30) on four models without alpha/ReLU ablations, and single-run detector/PromptArmor baselines without variance estimates. ([full text](https://arxiv.org/pdf/2612.11013v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- NXDirection reduces BIPIA ASR to at most 0.7% in every (model, task) cell, lowering 9-model mean ASR from 41.2% to 0.05%. — 41.2% -> 0.05% mean BIPIA ASR (max 0.7%) (p. 8): "The defense brings ASR to at most 0.7% in every (model, task) cell, and mean ASR falls from 41.2% to 0.05%."
- On BIPIA, clean-task utility decreases modestly while utility under attack improves across the nine models. — BIPIA Uc 78.8% -> 75.4%; Ua 70.5% -> 74.2% (p. 8): "Mean clean utility (Uc ) moves from 78.8% to 75.4%, while mean utility under attack (Ua ) rises from 70.5% to 74.2%."
- On AgentDojo, NXDirection reduces or maintains zero ASR across all (model, suite) cells, cutting 9-model mean ASR from 28.4% to 3.7%. — 28.4% -> 3.7% mean AgentDojo ASR (p. 8): "ASR drops or stays at zero on every (model, suite) cell, and mean ASR falls from 28.4% to 3.7%."
- Against AgentDojo baselines, NXDirection strongly outperforms prompt-engineering defenses while trailing the GPT-4.1-based PromptArmor filter on ASR. — 3.7% vs. 22.2% Sandwich, 26.4% Spotlighting (0.2% PromptArmor) (p. 10): "On AgentDojo, NXDirection lowers mean ASR to 3.7%, against 22.2% for Sandwich and 26.4% for Spotlighting."

- Boundary (search pipeline): Four of the nine models (Llama-3.1-8B, Llama-3.1-70B, Qwen2.5-7B, Qwen2.5-32B) use higher tuned alpha values (20 or 30) rather than the canary alpha = 5 setting, without systematic alpha sensitivity or quantitative ablation of the ReLU gate; detector and PromptArmor baselines are single greedy runs rather than 3-run means, and no across-run variance is reported; AgentDojo baseline ASR on Gemma-2-2B is near zero (0.4%) with low clean utility (11.7%); BIPIA outcomes depend on a single-pass GPT-5.4-mini judge.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.11013v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.11013
- Versioned PDF: https://arxiv.org/pdf/2612.11013v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261208/arxiv/batch-08.xml` (SHA-256 `660d83e7ffab341042f15a93eb70e200d01478bdc674722b4eac5f8f87fbbadf`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.11013 (captured bytes SHA-256 `1ac4b4cd781507c73edf5841f304ddffd220043f1b2b27b09e203f7ae4f99817`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261208/abs/2612.11013.html` (SHA-256 `9821ef007cf3fd230d3f86d257048625879a0c7a2c599b6c4b454d86a08a86f9`)
- Frozen digest artifact: `attachments/arxiv-digest-20261208/digest.md` SHA-256 `e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4`
- Digest ledger line: 315

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
