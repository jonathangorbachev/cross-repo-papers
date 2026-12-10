---
type: paper
provenance: external-literature
paper_id: PPR-DOI-7EE4F4B25E0DF93A
title: "Matching the Never-Taught Level Is Not Forgetting: Retain-Only Fine-Tuning Exposes Calibrated Unlearning"
authors: ["Arsalan Kaleem"]
year: 2026
doi: "10.48550/arxiv.2612.09572"
doi_type: arxiv-repository-doi
arxiv: "2612.09572v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.09572"
latest_url: "https://arxiv.org/abs/2612.09572"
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
categories: ["cs.LG", "cs.CL"]
primary_category: "cs.LG"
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
arxiv_api_bytes_sha256: "0c2e0c98f3ce29a875588e4dcbe74bb0b327e882130036e0f44fda9146d072a1"
datacite_json_sha256: "551a50264fb211155f6ef0acaed9560882f24476b39e15cbe310a273321cc8ca"
arxiv_abs_html_sha256: "4f32d2e3135c76a9472ddd0b5280cf5233206e7298ec9c0c5a14ffbb1c6d2bf9"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261208
digest_source: "[[syntheses/digest-20261208/SYN-ALL-TOPICS-ARXIV-DIGEST-20261208|December 8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261208, metadata-only]
---

# Matching the Never-Taught Level Is Not Forgetting: Retain-Only Fine-Tuning Exposes Calibrated Unlearning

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

- `Digest: December 8`; ledger line 308; section: AI safety and alignment; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 8` paper/priority cell (verbatim): **Matching the Never-Taught Level Is Not Forgetting: Retain-Only Fine-Tuning Exposes Calibrated Unlearning** · P1
- `Digest: December 8` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: December 8` finding cell (verbatim): Across seven internally pre-registered rounds on 48 synthetic biographical facts in GPT-2 Small, SmolLM2-360M, and Qwen3-0.6B-Base, no post-hoc unlearning method matched a never-taught oracle across output level, relearning speed, probes, recovery, and logit-lens extraction, while oracle seeds themselves differed by up to 2.1 nats on Qwen3 and existing objectives missed the target in model-dependent directions. An invented-name level estimate with squared-log-prob training (CCD2) matched the oracle level on GPT-2 (AUROC 0.58 to 0.61) and SmolLM2 (0.41 to 0.52), yet retain-only fine-tuning on SmolLM2 raised forgotten answers by 1.5 to 3.5 nats across all 12 level-matched unlearned runs while lowering all 3 never-taught oracles by 1.8 to 2.1 nats (shift AUROC 0.81 to 0.92 vs. 0.53 between oracle seeds), and unrelated-text recovery tracked starting depth (Spearman rho 0.55 to 1.00), prompting retraction of an earlier recovery claim. ([full text](https://arxiv.org/pdf/2612.09572v1))
- `Digest: December 8` relevance and boundary cell (verbatim): Essential methodological warning for LLM unlearning and safety evaluations: output-level parity with a never-taught model fails to delete stored facts and leaves a shared suppression pathway exposed by routine retain-only fine-tuning, while recovery under unrelated fine-tuning measures suppression depth unless starting levels are matched. Scope is bounded to small base models (124M to 0.6B) and 48 synthetic single-token city facts over three seeds; retain-only fine-tuning was run once on SmolLM2-360M only (not GPT-2 or Qwen3), unrelated-text anchors and syntax controls were single runs, and pre-registration was internal. ([full text](https://arxiv.org/pdf/2612.09572v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Never-taught oracle seeds differ substantially in mean forget-answer log-probability on Qwen3-0.6B-Base — Up to 2.1 nats spread (-11.37, -10.96, -9.23); seed 2 AUROC 0.63 vs. seed 0 (p. 6): "Oracles retrained with different seeds differ in mean forget-answer level by up to 2.1 nats on Qwen3 (Table 2), and seed 2 scores 0.63 against seed 0."
- Retain-only fine-tuning on SmolLM2 separates all 12 level-matched unlearned models from all 3 never-taught oracles — +1.5 to +3.5 nats (+1.47 to +3.48 in Table 3) vs. -1.8 to -2.1 nats (-2.05, -1.95, -1.78) (p. 6): "Under retain-only fine-tuning their forget answers rise by 1.5 to 3.5 nats, while in all three never-taught oracles they fall by 1.8 to 2.1 nats (Figure 2b)."
- Per-entity shift AUROC under retain-only fine-tuning cleanly distinguishes level-matched unlearned models from oracle seed 0 — Shift AUROC 0.81 to 0.92 (all CIs > 0.5) vs. 0.53 for oracle seeds 1 and 2 (p. 6): "Per entity, the shift AUROC against oracle seed 0 is 0.81 to 0.92 with every CI excluding 0.5, while oracle seeds 1 and 2 score 0.53 (Table 3)."
- Excess recovery under unrelated WikiText-103 fine-tuning correlates strongly with starting suppression depth below the oracle — Spearman rho = 1.00 (GPT-2, n=7), 0.92 (Qwen3, n=13), 0.82 and 0.55 (SmolLM2, n=17, 16) (p. 8): "Spearman ρ between depth and shift is 1.00 in the round-5 GPT-2 run (n = 7), 0.92 on Qwen3 (n = 13) and 0.82 and 0.55 in the two SmolLM2 runs (n = 17, 16)."

- Boundary (search pipeline): Every method and anchor relies on synthetic single-token birth-city facts (48 forget entities) injected into small base models (<= 0.6B) on one T4 GPU, and the key retain-only fine-tuning separator was evaluated only on SmolLM2-360M (single run, 3 seeds per method) rather than GPT-2 Small or Qwen3-0.6B-Base. The shared-suppression-pathway explanation is inferred from retain-only recovery, cross-entity relearning, and gated-SimNPO drift without direct mechanistic localization (e.g., causal tracing). All AUROCs compare against a single oracle reference seed (seed 0) without multiple-comparison adjustments across the many diagnostic cells.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.09572v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.09572
- Versioned PDF: https://arxiv.org/pdf/2612.09572v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261208/arxiv/batch-06.xml` (SHA-256 `0c2e0c98f3ce29a875588e4dcbe74bb0b327e882130036e0f44fda9146d072a1`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.09572 (captured bytes SHA-256 `551a50264fb211155f6ef0acaed9560882f24476b39e15cbe310a273321cc8ca`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261208/abs/2612.09572.html` (SHA-256 `4f32d2e3135c76a9472ddd0b5280cf5233206e7298ec9c0c5a14ffbb1c6d2bf9`)
- Frozen digest artifact: `attachments/arxiv-digest-20261208/digest.md` SHA-256 `e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4`
- Digest ledger line: 308

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
