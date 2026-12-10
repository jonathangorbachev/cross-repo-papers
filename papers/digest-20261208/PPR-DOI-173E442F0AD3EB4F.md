---
type: paper
provenance: external-literature
paper_id: PPR-DOI-173E442F0AD3EB4F
title: "Fine-Tuned or Just Prompted? Pitfalls in Evaluating Reasoning Compression for Small Language Models"
authors: ["Jiayi Chen", "Guiling Wang"]
year: 2026
doi: "10.48550/arxiv.2612.09347"
doi_type: arxiv-repository-doi
arxiv: "2612.09347v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.09347"
latest_url: "https://arxiv.org/abs/2612.09347"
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
categories: ["cs.CL", "cs.AI"]
primary_category: "cs.CL"
digest_date: 2026-12-08
digest_section: "Post-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4"
arxiv_api_bytes_sha256: "cd55f06b78e7af9c2f30bc757a690d16588a8d5f4b782a89fa2861942684743f"
datacite_json_sha256: "d6eff6b112b6126454e6eeebe4cc4f2358729aa38fe190a1eec299484736ec27"
arxiv_abs_html_sha256: "e29cd8c58d5908dc82600bf32be5ee5c9bb9f77698a7b94e77cdc46f3208f06e"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261208
digest_source: "[[syntheses/digest-20261208/SYN-ALL-TOPICS-ARXIV-DIGEST-20261208|December 8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261208, metadata-only]
---

# Fine-Tuned or Just Prompted? Pitfalls in Evaluating Reasoning Compression for Small Language Models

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

- `Digest: December 8`; ledger line 197; section: Post-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 8` paper/priority cell (verbatim): **Fine-Tuned or Just Prompted? Pitfalls in Evaluating Reasoning Compression for Small Language Models** · P1
- `Digest: December 8` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: December 8` finding cell (verbatim): Fine-tuning Phi-4-mini-reasoning, Qwen3.5-2B, and SmolLM3-3B on 6,000 rewritten vs. full reasoning pairs and evaluating on 4,462 held-out questions, the authors report that rewritten-trained models use fewer tokens per accepted answer than full-trained models (R1 = 0.594, 0.334, 0.739 at seed 17 under strict grading), yet no rewritten-trained model meets the pre-specified eligibility criteria to replace concise-prompted untouched models (arithmetic deltas Da = -8.4, -7.5, -7.9 pp; full-target training also drops accuracy by D3 = +25.8, +10.0, +6.5 pp vs. reasoning-prompted controls). Three measurement pitfalls alter effect sizes without flipping pre-specified directions: against 652 blinded human labels, the strict grader wrongly rejects 24.5% of untouched concise SmolLM3 answers (composite regrading shifts SmolLM3 science gain Ds from +50.1 to +2.6 pp and cost ratio C from 1.74 to 2.45), shared decode seeds shift accuracy ranges up to 12.2 pp (cut to at most 1.7 pp with per-request seeds), and shuffling source-blocked training order lengthens full-trained answers for Phi (283 to 411 tokens across three seeds) and SmolLM3 (131 to 164 tokens). ([full text](https://arxiv.org/pdf/2612.09347v1))
- `Digest: December 8` relevance and boundary cell (verbatim): Critical methodological audit for post-training and reasoning-efficiency work showing that comparisons against prompted baselines can be severely distorted by format-biased rule-based graders, one decode seed shared across all requests, and unshuffled source-blocked training curricula. Scope is bounded to three small models (Phi-4-mini-reasoning, Qwen3.5-2B, SmolLM3-3B), one 6,000-pair bank where rewritten targets are longer in about half of pairs, thinking-OFF primary controls (Qwen passes H2 against thinking-ON at the 4,096-token cap), and seed 17 for order ablations (with pages 10-43 and most of 44 omitted). ([full text](https://arxiv.org/pdf/2612.09347v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Strict rule-based grader false-rejection asymmetry against blinded human labels and composite grader agreement — up to 24.5% error on untouched vs. ~0% trained; 97.5% corrected agreement (p. 3): "Against 652 blinded labels from two raters, a rule-based grader wrongly rejected up to 24.5% of one untouched model’s answers and almost none of the trained models’ answers. The corrected grader agreed with 97.5% of 200 further blind labels."
- Per-request decode seeds shrink accuracy spread across runs compared to sharing one decode seed across requests — from up to 12.2 pp down to <= 1.7 pp (p. 3): "Passing one seed value with every request moved whole result sets by more than their confidence intervals. Drawing a seed per request cut the range of accuracy across runs from as much as 12.2 points to at most 1.7."
- Regrading with the composite grader collapses SmolLM3-3B's apparent science gain and worsens cost and accuracy deltas — Ds: +50.1 to +2.6 pp; C: 1.74 to 2.45; D3: +6.5 to +11.2 pp (p. 7): "for SmolLM3 the science gain Ds falls from +50.1 to +2.6 pp, the cost ratio C rises from 1.74 to 2.45, and D3 rises from +6.5 to +11.2 pp, because Math-Verify also credits 200 arithmetic answers of the untouched reasoning control that strict rejected"
- Full-target fine-tuning reduces overall accuracy compared to untouched reasoning-prompted models across all three models — 25.8, 10.0, and 6.5 pp (Phi, Qwen, SmolLM3 at seed 17) (p. 5): "The untouched model with the reasoning prompt (thinking OFF for Qwen and SmolLM3) is more accurate than the full-trained model by 25.8, 10.0 and 6.5 pp for Phi, Qwen and SmolLM3, at all three seeds and under the fixed-example allocation"

- Boundary (search pipeline): Primary untouched Qwen and SmolLM3 controls used thinking OFF while trained models used thinking ON (creating different chat templates and prompt token lengths, e.g., 148 vs. 328 tokens on SmolLM3), though Section 7 adds thinking-ON and token-capped controls; shuffled training-order checks were evaluated at shared decode seed 17 only (and Phi/SmolLM3 shared the same full-bank permutation); the 360,000 held-out responses were regraded with the heuristic composite grader rather than xVerify-8B-I; and pages 10-43 (Appendices A-H) are omitted from the provided excerpt.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.09347v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.09347
- Versioned PDF: https://arxiv.org/pdf/2612.09347v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261208/arxiv/batch-05.xml` (SHA-256 `cd55f06b78e7af9c2f30bc757a690d16588a8d5f4b782a89fa2861942684743f`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.09347 (captured bytes SHA-256 `d6eff6b112b6126454e6eeebe4cc4f2358729aa38fe190a1eec299484736ec27`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261208/abs/2612.09347.html` (SHA-256 `e29cd8c58d5908dc82600bf32be5ee5c9bb9f77698a7b94e77cdc46f3208f06e`)
- Frozen digest artifact: `attachments/arxiv-digest-20261208/digest.md` SHA-256 `e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4`
- Digest ledger line: 197

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
