---
type: paper
provenance: external-literature
paper_id: PPR-DOI-B0FC9BA059B9F52A
title: "Rescaling Removes Most of the Rounded-Loss Advantage of Training Under NVFP4"
authors: ["Harvey Dam", "Vinu Joseph", "Ganesh Gopalakrishnan"]
year: 2026
doi: "10.48550/arxiv.2612.19886"
doi_type: arxiv-repository-doi
arxiv: "2612.19886v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.19886"
latest_url: "https://arxiv.org/abs/2612.19886"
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
digest_date: 2026-12-15
digest_section: "Pre-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42"
arxiv_api_bytes_sha256: "86317e1c9a7788b050ccb4663605c9e05ed5777efce20865e0f45a432a50e882"
datacite_json_sha256: "9d78f2ed9debb0ecffa04ccd23be2d6fb42a9966504cf3cfda7ca1d237beae7f"
arxiv_abs_html_sha256: "5a0d90bd5ef757ea705e72cf921f7d80c51744dbfefda99317cdbea0f4c09091"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261215
digest_source: "[[syntheses/digest-20261215/SYN-ALL-TOPICS-ARXIV-DIGEST-20261215|December 15 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261215, metadata-only]
---

# Rescaling Removes Most of the Rounded-Loss Advantage of Training Under NVFP4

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

- `Digest: December 15`; ledger line 120; section: Pre-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 15` paper/priority cell (verbatim): **Rescaling Removes Most of the Rounded-Loss Advantage of Training Under NVFP4** · P1
- `Digest: December 15` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: December 15` finding cell (verbatim): In 9 matched pairs of 48M, 114M, and 322M Qwen2-style language models trained on FineWeb-Edu and evaluated under simulated NVFP4, applying one SmoothQuant-style function-preserving rescaling lowers the 16-bit model's served loss by 0.0086 to 0.0257 nats and raises the NVFP4-trained model's by 0.0074 to 0.0194 nats, leaving the format-trained model with higher served loss in 8 of 9 pairs (net +0.0105 to +0.0350 nats across all 7 pairs at 5 to 20 tokens per parameter) and removing 90% of its lead in the ninth (48M at 60 tokens per parameter, peak learning rate 4 × 10−3). As trained on 4 million validation tokens, the 8 pairs at 5 to 20 tokens per parameter tie (mean −0.0021 nats, p = 0.46), and weight-rounding experiments show the format-trained models rely on a negative first-order alignment term that reduces penalty to 0.17 to 0.32 of half the log-probability spread (versus 0.96 to 1.06 for 16-bit models), degrading to 0.49 to 0.62 under 5% random function-preserving rescaling. ([full text](https://arxiv.org/pdf/2612.19886v1))
- `Digest: December 15` relevance and boundary cell (verbatim): Reframes 4-bit quantization-aware training comparisons by showing that NVFP4 training's served-loss lead largely reflects SmoothQuant-correctable scale balance and fragile sub-grid weight placement rather than superior unrounded functions, and that rounding 1/8 or 1/2 of passes captures 52% to 76% of the penalty reduction for 14% to 38% of the unrounded-loss cost. Scope is bounded to simulated NVFP4 linear-layer rounding (excluding attention products, embeddings, and norms) on 48M to 322M Qwen2 models trained on FineWeb-Edu with validation loss as the sole metric, with GPU/micro-batch/PyTorch differences in 6 of 8 shorter pairs, one seed at 60 tokens per parameter, and MXFP4 explicitly outside the claim due to power-of-two block scales. ([full text](https://arxiv.org/pdf/2612.19886v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Rescaling improves 16-bit served loss (balance) and degrades NVFP4-trained served loss (placement) across all 9 pairs — Balance 0.0086 to 0.0257 nats; Placement 0.0074 to 0.0194 nats (p. 4): "Balance is 0.0086 to 0.0257 nats, 12% to 27% of the 16-bit model’s penalty (mean +0.0146, 95% interval +0.0098 to +0.0194 over the 9 pairs). Placement is 0.0074 to 0.0194 nats (mean +0.0147, interval +0.0114 to +0.0180)"
- Combined balance and placement exceed the format-trained lead in 5 of 6 leading pairs and account for 90% in the sixth — 5 of 6 pairs exceeded; 90% removed in the 6th (p. 5): "The format-trained model leads as trained in 6 of the 9 pairs on these windows (7 on the 4 million tokens); in 5 of them balance and placement together exceed the lead, and in the sixth, the longest training at the better rate, they are 90% of it."
- Format-trained weight rounding exhibits a strong negative first-order placement ratio compared to ~1.0 for 16-bit models — 0.17 to 0.32 vs. 0.96 to 1.06 (p. 6): "For the 8 models trained in 16 bits the ratio is 0.96 to 1.06, so the first-order term of Equation (6) is small next to the second-order one. For 17 format-trained models, of three sizes and four backward rules (Appendix D), it is 0.17 to 0.32"
- Rounding 1/8 of micro-batches captures over half the penalty reduction at 14% of the unrounded-loss cost (48M, 60 tok/param) — 52% penalty reduction for 14% unrounded-loss cost (p. 7): "On 4 million tokens the served losses at shares of zero, one eighth, one half and one are 3.5046, 3.4646, 3.4534 and 3.4584: a share of one eighth removes 52% of the penalty that rounding every pass removes for 14% of its cost in unrounded loss"

- Boundary (search pipeline): Excluding 322M seed 1 leaves only 7 short pairs and 2 single-seed 60 tok/param LR settings in the rescaling split; at 60 tok/param and 4e-3 LR the rescaled format-trained model retains a first-order term (-0.0126 nats) larger than the net (-0.0049 nats), preventing clean function-level separation, while host variance (0.0090 nats) and format-trained seed spread (0.0129 nats) rival the as-trained effect sizes.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.19886v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.19886
- Versioned PDF: https://arxiv.org/pdf/2612.19886v1
- Official export API batch bytes: `.cache/arxiv-digest-20261215/arxiv/batch-03.xml` (SHA-256 `86317e1c9a7788b050ccb4663605c9e05ed5777efce20865e0f45a432a50e882`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.19886 (captured bytes SHA-256 `9d78f2ed9debb0ecffa04ccd23be2d6fb42a9966504cf3cfda7ca1d237beae7f`)
- Live abstract page capture: `.cache/arxiv-digest-20261215/abs/2612.19886.html` (SHA-256 `5a0d90bd5ef757ea705e72cf921f7d80c51744dbfefda99317cdbea0f4c09091`)
- Frozen digest artifact: `attachments/arxiv-digest-20261215/digest.md` SHA-256 `a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42`
- Digest ledger line: 120

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
