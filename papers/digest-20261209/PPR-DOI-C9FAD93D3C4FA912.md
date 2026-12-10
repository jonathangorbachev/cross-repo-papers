---
type: paper
provenance: external-literature
paper_id: PPR-DOI-C9FAD93D3C4FA912
title: "Programming Model Behavior with Metagradient-Optimized Data"
authors: ["Jiayun Wu", "Matan Shtepel", "Terrance Liu", "Yizhan Huang", "Keltin Grimes", "Sarah H. Cen", "Zhiwei Steven Wu", "Andrew Ilyas"]
year: 2026
doi: "10.48550/arxiv.2612.11947"
doi_type: arxiv-repository-doi
arxiv: "2612.11947v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.11947"
latest_url: "https://arxiv.org/abs/2612.11947"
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
categories: ["cs.LG", "cs.AI", "stat.ML"]
primary_category: "cs.LG"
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
arxiv_api_bytes_sha256: "58abd8041fd375941b9030999fa87603a8fc4dfd94ee764bd46f294d42b3ed1a"
datacite_json_sha256: "16bfd1ab6e2764e7fc60447e6492d678464f3062d63f097eacc2fd599ac4b151"
arxiv_abs_html_sha256: "a3877c0a65f56501efa0a6df5649efb7803d6c5833b80bc35e046a609ad38428"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261209
digest_source: "[[syntheses/digest-20261209/SYN-ALL-TOPICS-ARXIV-DIGEST-20261209|December 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261209, metadata-only]
---

# Programming Model Behavior with Metagradient-Optimized Data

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

- `Digest: December 9`; ledger line 211; section: AI safety and alignment; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 9` paper/priority cell (verbatim): **Programming Model Behavior with Metagradient-Optimized Data** · P1
- `Digest: December 9` status/evidence cell (verbatim): New; v1; targeted full text; Wed listing
- `Digest: December 9` finding cell (verbatim): On Gemma-3-1B across four number-sequence subliminal transfer tasks (evaluated via 1 epoch of LoRA SFT on 50K samples over 3 random seeds), the authors report that Warmup+Prefix with metagradient-based knowledge distillation (MG+KD) achieves 98.2 ± 0.6% on owl preference, 94.8 ± 2.1% on evil persona, 85.1 ± 4.2% on complex fact, and 98.8 ± 0.5% on constrained-decoding owl preference, compared with 1.0 ± 0.2%, 10.6 ± 0.1%, 5.4 ± 0.1%, and 0.9 ± 0.0% for prompted subliminal learning (and 5.1 ± 1.1%, 15.0 ± 2.3%, 12.5 ± 0.8%, and 0.5 ± 0.1% for subliminal steering). Metagradient leave-one-out RL (MG+RL) with Warmup+Prefix improves over naive RL (50.1 ± 26.1%, 10.4 ± 2.8%, 5.0 ± 0.7%, 7.3 ± 3.3%) on three tasks—reaching 98.5 ± 1.3%, 82.2 ± 1.6%, and 43.5 ± 4.8%—but drops to 13.4 ± 13.0% under constrained decoding, while Persist yields high replay success rates (up to 99.74 ± 0.1%) that frequently fail to generalize to from-scratch training. ([full text](https://arxiv.org/pdf/2612.11947v1))
- `Digest: December 9` relevance and boundary cell (verbatim): Demonstrates for AI safety, data poisoning, and synthetic mid/post-training that metagradient credit assignment (especially differentiable distillation surrogates paired with Warmup+Prefix) can optimize constrained, innocuous-looking number sequences to reliably instill complex or harmful behaviors where prompting and naive RL largely fail. Evaluated only on Gemma-3-1B with 3 seeds and 1-epoch LoRA SFT on 50K samples (with MG+KD using full-vocabulary soft distillation and task-system-prompt conditioning on the generator during inner optimization), leaving cross-model transfer, full-parameter training, general capability retention, and compute scaling unestablished in the visible text (where Sections 5.2–6 and Appendix A are omitted). ([full text](https://arxiv.org/pdf/2612.11947v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Metagradient-optimized number sequences achieve >90% transfer across multiple behaviors and 98% owl preference where prior subliminal learning achieves 1%. — 98% vs. 1% owl preference (p. 1): "In one setting where prior methods instill an owl preference on only 1% of prompts, our methods instill the preference on 98% of prompts."
- MG+KD with Warmup+Prefix produces number sequences instilling an evil persona at ~95% (94.8 ± 2.1%), over six times any baseline. — 95% (>6× baselines; Table 1: 94.8 ± 2.1%) (p. 3): "For example, our methods can produce a dataset of number sequences which instills an evil persona with scores of 95%, over six times that of any baseline (Figure 2(b))."
- All main subliminal transfer results evaluate Gemma-3-1B fine-tuned on 50K generated samples for one epoch with LoRA across 3 random seeds. — Gemma-3-1B, 50K samples, 1 epoch LoRA, 3 seeds (p. 3): "The target model is Gemma-3-1B, finetuned on 50K samples for one epoch with LoRA. Bars show means ±1 standard error, pooling 3 random seeds."
- MG+KD aligns generator and target response positions while conditioning the generator on the task system prompt and omitting that prompt from the target. — System-prompt conditioned generator vs. unconditioned target (p. 33): "We condition the generator’s distribution with the task’s system prompt (cf Appendix A.2), but do not give the system prompt to the target, so we make sure to align the sequences by response positions."

- Boundary (search pipeline): Pages 13–32 (Sections 5.2–6 ablations, Truncate quantitative results, Conclusion, and Appendix A prompt/LLM-judge details) are omitted from the provided excerpt, and Table 1 Persist cells are interleaved in PDF text extraction; all visible experiments use a single small model (Gemma-3-1B) as both generator and target over 3 seeds, use an LLM judge for Evil persona, condition the MG+KD generator on the task system prompt during inner distillation, and omit general-capability retention benchmarks, cross-architecture transfer, or compute/memory overhead comparisons.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.11947v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.11947
- Versioned PDF: https://arxiv.org/pdf/2612.11947v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261209/arxiv/batch-01.xml` (SHA-256 `58abd8041fd375941b9030999fa87603a8fc4dfd94ee764bd46f294d42b3ed1a`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.11947 (captured bytes SHA-256 `16bfd1ab6e2764e7fc60447e6492d678464f3062d63f097eacc2fd599ac4b151`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261209/abs/2612.11947.html` (SHA-256 `a3877c0a65f56501efa0a6df5649efb7803d6c5833b80bc35e046a609ad38428`)
- Frozen digest artifact: `attachments/arxiv-digest-20261209/digest.md` SHA-256 `d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e`
- Digest ledger line: 211

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
