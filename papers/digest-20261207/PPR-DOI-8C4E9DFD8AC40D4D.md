---
type: paper
provenance: external-literature
paper_id: PPR-DOI-8C4E9DFD8AC40D4D
title: "When Continuous Latent Reasoning Fails: A Controlled Study of Representation Collapse"
authors: ["Khashayar Alavi", "Moritz Lange", "Rafet Sifa"]
year: 2026
doi: "10.48550/arxiv.2612.06444"
doi_type: arxiv-repository-doi
arxiv: "2612.06444v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.06444"
latest_url: "https://arxiv.org/abs/2612.06444"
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
digest_section: "Mechanistic interpretability"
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
datacite_json_sha256: "cb720f475600ded2b581e86432b26af589c876b1c23a5a5ffddeb169e94014a6"
arxiv_abs_html_sha256: "aa9d4de551184388659b84443150213dadb048e024465544e325b44df6593038"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261207
digest_source: "[[syntheses/digest-20261207/SYN-ALL-TOPICS-ARXIV-DIGEST-20261207|December 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261207, metadata-only]
---

# When Continuous Latent Reasoning Fails: A Controlled Study of Representation Collapse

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

- `Digest: December 7`; ledger line 211; section: Mechanistic interpretability; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 7` paper/priority cell (verbatim): **When Continuous Latent Reasoning Fails: A Controlled Study of Representation Collapse** · P1
- `Digest: December 7` status/evidence cell (verbatim): New; v1; targeted full text; Mon listing
- `Digest: December 7` finding cell (verbatim): In a controlled GPT-2 (124M parameters) fine-tuning study on 4-step and 6-step synthetic modular arithmetic (10,000 training and 2,000 test problems), the authors report that continuous latents work reliably only when every latent receives its own training signal: compression at c=1 with a per-latent loss achieves 99.2 ± 0.6% accuracy on 4-step problems (vs. 99.9 ± 0.2% for explicit CoT and 3.7% for no-CoT), runs 3.2 times faster at batch size 1 (2.7 times at batch size 64), and encodes intermediate values at 0.91 linear-probe accuracy. Removing that per-latent loss drops c=1 compression to 22.5 ± 3.3% (reliance 0.00), integrated recurrence collapses to 36.2 ± 0.3% at 2× (statistically indistinguishable from pause tokens at 38.3 ± 1.3%, p = 0.13), endogenous recurrence reaches 60.7 ± 4.5% on 4 steps and 34.8 ± 2.7% on 6 steps at 4×, and superposition's rising mean cosine (0.42 to 0.78, ρ = 0.98) tracks entropy-matched random mixtures rather than true collapse (IsoScore stays at 0.01). ([full text](https://arxiv.org/pdf/2612.06444v1))
- `Digest: December 7` relevance and boundary cell (verbatim): Provides actionable training and diagnostic guidance for post-training and inference-efficiency work on latent reasoning, showing that per-latent supervision prevents posterior bypass, tail ablation catches multi-step redundancy that single-step ablation misses, and mean cosine alone misdiagnoses superposition. Bound to a small-scale 124M GPT-2 study on synthetic modular arithmetic, where label-free batch statistics were only tested over 2,000-input batches and cannot detect non-collapsed generator errors (such as the failed 6-step compression seed). ([full text](https://arxiv.org/pdf/2612.06444v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Per-latent-supervised compression at c=1 preserves near-CoT accuracy with over 3× speedup on 4-step problems. — 99% accuracy, up to 3.2× faster than CoT (p. 1): "Compression with a loss on every latent keeps 99% accuracy on four-step problems and runs up to 3.2 times faster than CoT."
- Removing the per-latent loss causes compression to collapse and ignore its latents. — 99.2 ± 0.6% to 22.5 ± 3.3% (reliance 0.00) (p. 7): "Without its latent loss, compression at c=1 falls from 99.2 ± 0.6% to 22.5 ± 3.3% and ignores its latents (reliance 0.00; Fig. 3), like integrated recurrence at the same budget (23.2%)."
- Additional curriculum training raises endogenous recurrence accuracy but leaves 4-step performance far below CoT. — 30.1 ± 0.5% (1×), 46.6 ± 2.9% (2×), 60.7 ± 4.5% (4×) (p. 6): "More training raises the accuracy of endogenous recurrence from 30.1 ± 0.5% (1×) to 46.6 ± 2.9% (2×) and 60.7 ± 4.5% (4×, five seeds; Fig. 3) and shrinks its collapse."
- Label-free batch relative variance separates runs with unused later steps from active latent channels. — AUROC 0.89 [0.84, 0.94] (4-step), 0.87 [0.78, 0.94] (6-step) (p. 9): "The relative variance separates runs whose later steps are unused (tail ablation costs less than 20%) with an AUROC of 0.89 [0.84, 0.94] over 185 runs (0.87 [0.78, 0.94], 164 runs), and within recurrence its decay over the steps reaches 0.91 (0.82)."

- Boundary (search pipeline): Evaluated solely on one 124M-parameter backbone (GPT-2 small) and one synthetic modular-arithmetic benchmark (4 and 6 steps), leaving generalization to larger models and natural-language reasoning untested; recurrence at 4× also receives 4× (or 6× on 6-step) more training epochs than c=1 compression, expansion failed to use its soft thoughts (reliance 0), and Sections 5–end (including any full Limitations discussion) are omitted in the provided excerpt.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.06444v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.06444
- Versioned PDF: https://arxiv.org/pdf/2612.06444v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261207/arxiv/batch-01.xml` (SHA-256 `add37e2b04d6d5ccc0bd5033cd4920635c5ea637187924c2798bf838a99f29c8`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.06444 (captured bytes SHA-256 `cb720f475600ded2b581e86432b26af589c876b1c23a5a5ffddeb169e94014a6`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261207/abs/2612.06444.html` (SHA-256 `aa9d4de551184388659b84443150213dadb048e024465544e325b44df6593038`)
- Frozen digest artifact: `attachments/arxiv-digest-20261207/digest.md` SHA-256 `eaa0c733b5d8db0b65d23463b783c5192748a33be5af6a833a2e3fb6e7181e02`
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
