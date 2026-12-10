---
type: paper
provenance: external-literature
paper_id: PPR-DOI-8A10BC29E84A53A5
title: "How Much of Post-Training Is an Input?"
authors: ["Zedong Peng"]
year: 2026
doi: "10.48550/arxiv.2612.08718"
doi_type: arxiv-repository-doi
arxiv: "2612.08718v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.08718"
latest_url: "https://arxiv.org/abs/2612.08718"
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
categories: ["cs.CL", "cs.LG"]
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
arxiv_api_bytes_sha256: "c327a3e263ef3c0b103af086393cdd680834948a97714b896d33e9d1cda5cc58"
datacite_json_sha256: "4c6e9c5ab1d82af68c434ab5c7988938a499f9cc70957b569194e2a21f0a2cca"
arxiv_abs_html_sha256: "edc858af6797f096b0b8c0c484fb128107116f550bbe73a8ec9b5c9187241d21"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261208
digest_source: "[[syntheses/digest-20261208/SYN-ALL-TOPICS-ARXIV-DIGEST-20261208|December 8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261208, metadata-only]
---

# How Much of Post-Training Is an Input?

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

- `Digest: December 8`; ledger line 195; section: Post-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 8` paper/priority cell (verbatim): **How Much of Post-Training Is an Input?** · P1
- `Digest: December 8` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: December 8` finding cell (verbatim): Measuring distributional KL recovery R(c) across OLMo 2 (1B, 32B in 4-bit NF4) and Tülu 3 (8B) SFT -> DPO stages on 300 held-out preference-pool prompts, the paper finds that no natural-language text (including hand-written/27B-written descriptions, the best of 96 searched prompts, user-turn placement, and length-capped demonstrations) or PEZ discrete tokens exceeds R = 0.02, whereas 16 learned soft vectors close 0.64, 0.66, and 0.67 (versus LoRA r = 64 ceilings of 0.89, 0.74, and 0.81) and at 8B match real DPO's AlpacaEval reward (+21.0 vs. +21.2), GSM8K (0.85 vs. 0.85), and MATH-500 (0.41 vs. 0.43) accuracy within 95% CIs. In single-sentence synthetic controls on OLMo-2 1B (2,845 concise and 2,725 paragraph pairs), context distillation yields stages recovered by the sentence at 0.90 and 0.75 while DPO on pairs sampled with and without the sentence reaches at most 0.24 at any guidance strength across three seeds, and along OLMo-2 1B RLVR1 soft-prompt recovery falls from 0.62 at step 600 to 0.38 at step 2600. ([full text](https://arxiv.org/pdf/2612.08718v1))
- `Digest: December 8` relevance and boundary cell (verbatim): Directly relevant to post-training alignment, prompting, and safety evaluations because it demonstrates that benchmark score shifts from verbal prompting can mask orthogonal output-distribution changes and that even a single-sentence preference trained via DPO need not be recoverable via prompting. Sharp boundaries: natural-language search was run at 1B with a 96-prompt budget, few-shot demonstrations were capped at <= 600 tokens and at most eight examples, 32B SFT -> DPO ran in 4-bit NF4 reusing the 1B preference pool, synthetic DPO controls used only 2.8k pairs from one model, and RLVR observations cover a single 1B trajectory. ([full text](https://arxiv.org/pdf/2612.08718v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- No natural-language text tested recovers real SFT -> DPO on held-out pool prompts across 1B, 8B, and 32B models. — R(c) <= 0.02 across 1B, 8B, 32B (p. 3): "On pool prompts no text exceeds 0.02 at any scale, and most are negative: a system prompt moves P away from T ."
- Sixteen learned soft-prompt vectors fitted on 3,000 pool prompts recover two-thirds of SFT -> DPO KL divergence across all three model scales and generalize to benchmark prompt sets. — R(c) = 0.64 (1B), 0.66 (8B), 0.67 (32B) (p. 4): "Sixteen vectors fitted on pool prompts alone recover 0.64, 0.66, and 0.67 of the stage on the holdout at 1B, 8B, and 32B, and they transfer to the benchmark sets (Table 1)."
- At 8B on complete benchmarks, 16 soft vectors match real DPO within 95% CIs on AlpacaEval reward, length, GSM8K, and MATH-500 while closing over half of the IFEval gap. — RM +21.0 vs +21.2; GSM8K 0.85 vs 0.85; MATH 0.41 vs 0.43; IFEval 0.67 vs 0.72 (p. 4): "At 8B, 16 soft vectors reach real DPO’s reward, response length, and GSM8K and MATH-500 accuracy, with every paired difference inside its 95% interval around zero, and close 0.06 of the 0.11 IFEval gap; the per-layer bias is inside the interval on all four."
- In the single-sentence synthetic DPO control on OLMo-2 1B, the source sentence recovers at most 0.24 of the resulting DPO stage at any CFG strength across three seeds. — Plain -0.12 to +0.11; best CFG <= 0.24 across 3 seeds (p. 8): "At the end of training the sentence recovers −0.12 to +0.11 of the DPO stages as a plain prompt and at most 0.24 at any strength, across three seeds on each stage."

- Boundary (search pipeline): Holdout pool prompts were part of T's own training mixture at 1B and 8B (benchmarks serve as OOD tests); 32B SFT -> DPO ran in 4-bit NF4 using the 1B preference pool; prompt search was conducted only at 1B (96 candidates) and descriptions drafted only from 8B pairs; learned inputs were fitted primarily with seed 0 (three seeds tested only on 1B k=16 soft prompt); and Base -> SFT fits were too weak (LoRA-64 ceiling 0.22) to evaluate.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.08718v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.08718
- Versioned PDF: https://arxiv.org/pdf/2612.08718v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261208/arxiv/batch-04.xml` (SHA-256 `c327a3e263ef3c0b103af086393cdd680834948a97714b896d33e9d1cda5cc58`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.08718 (captured bytes SHA-256 `4c6e9c5ab1d82af68c434ab5c7988938a499f9cc70957b569194e2a21f0a2cca`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261208/abs/2612.08718.html` (SHA-256 `edc858af6797f096b0b8c0c484fb128107116f550bbe73a8ec9b5c9187241d21`)
- Frozen digest artifact: `attachments/arxiv-digest-20261208/digest.md` SHA-256 `e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4`
- Digest ledger line: 195

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
