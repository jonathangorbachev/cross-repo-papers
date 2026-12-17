---
type: paper
provenance: external-literature
paper_id: PPR-DOI-40828987AFA4DEC2
title: "Beyond Stability: Attention-to-MLP Interaction in Infinite-Depth Transformers"
authors: ["Zihan Yao", "Ruoyu Wu", "Tianxiang Gao"]
year: 2026
doi: "10.48550/arxiv.2612.26055"
doi_type: arxiv-repository-doi
arxiv: "2612.26055v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.26055"
latest_url: "https://arxiv.org/abs/2612.26055"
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
categories: ["cs.LG", "stat.ML"]
primary_category: "cs.LG"
digest_date: 2026-12-17
digest_section: "Pre-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "5a51b1e1f3aedb70abf5a46d61faca63ee51d57f65ce19abde667888ead1ba10"
arxiv_api_bytes_sha256: "f081c132b51f840409287cc036a7357cb16f5c2bfcb33fc2e7a4d48dcf49d253"
datacite_json_sha256: "14bd6268f251b0220acfa0000287a2f0f152bc8b136a732d1b5a237ed09949f1"
arxiv_abs_html_sha256: "3acf49caf6790a64eb8baeca92c8fb08ba4735ba46f2aa98b89f6f13a717ee9f"
metadata_verified_on: 2026-12-17
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261217
digest_source: "[[syntheses/digest-20261217/SYN-ALL-TOPICS-ARXIV-DIGEST-20261217|December 17 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261217, metadata-only]
---

# Beyond Stability: Attention-to-MLP Interaction in Infinite-Depth Transformers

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

- `Digest: December 17`; ledger line 112; section: Pre-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 17` paper/priority cell (verbatim): **Beyond Stability: Attention-to-MLP Interaction in Infinite-Depth Transformers** · P1
- `Digest: December 17` status/evidence cell (verbatim): New; v1; targeted full text; Thu listing
- `Digest: December 17` finding cell (verbatim): On a simplified single-head, normalization-free Transformer, the authors prove accumulated-interaction upper bounds of O(L^-1/2) under Depth-µP (L^-1/2) and O(L^-3/2) at initialization / O(L^-3/2 + η_c L^-1) (O(L^-1) for fixed η_c) after one GD update under CompleteP (L^-1) when c_L = a_L, whereas decoupling c_L = Θ(1) preserves initialization and one-update stability and raises the upper bounds to O(1) at initialization / O(1 + η_c) after one update under Depth-µP and O(L^-1/2) at initialization / O(L^-1/2 + η_c) after one update under CompleteP (without implying a positive lower bound). In 1B-token C4-en experiments on pre-norm multi-head Transformers across depths L ∈ {4, 16, 64, 128} and widths n ∈ {128, 256, 384}, tied interactions follow the predicted L^-1/2 and L^-1 depth decay, the tied–parallel (c_L = 0) perplexity gap narrows with depth and nearly disappears for the deepest models (2 seeds at n = 128), sweeping fixed c_L = x/L for x ∈ {16, 32, 64, 128} at L = 128 improves training and C4-en validation perplexity for suitable x, and signed adaptive gates (SiLU and linear) outperform both the tied baseline and positive-only sigmoid gates (3 seeds at n = 128; sigmoid concentrates near zero in deeper blocks and yields negligible gains at n = 384). ([full text](https://arxiv.org/pdf/2612.26055v1))
- `Digest: December 17` relevance and boundary cell (verbatim): Shows that depth-wise residual scaling rules designed for activation stability silently drive sequential Transformer blocks toward effectively parallel attention/MLP computation while still paying sequential compute cost, motivating decoupled or signed adaptive interaction coefficients. Sharp boundaries apply: formal stability and interaction bounds are upper bounds proved only for a single-head, normalization-free Transformer at initialization and after one GD update (with Adam cross-layer cancellation assumed rather than proved), and experiments are restricted to small widths (128, 256, 384) on 1B tokens of C4-en perplexity reported only in plots without numerical result tables, downstream evaluations, or throughput benchmarks against explicitly parallel blocks. ([full text](https://arxiv.org/pdf/2612.26055v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Tied attention-to-MLP interaction vanishes with depth under Depth-µP and CompleteP — O(L^-1/2) (Depth-µP) and O(L^-1) (CompleteP) after one update (p. 1): "By contrast, under the standard tied choice, the accumulated interaction decays as O(L−1/2 ) for Depth-µP and O(L−1 ) for CompleteP, where L is the model depth."
- Finite-width C4-en training reproduces the predicted L^-1/2 and L^-1 tied interaction decay across depths 4 to 128 — ~L^-1/2 (Depth-µP) and ~L^-1 (CompleteP) across L ∈ {4, 16, 64, 128} (p. 8): "Figure 1 shows that, once training begins, the tied variants decay approximately as L−1/2 and L−1 under Depth-µP and CompleteP residual scaling, respectively, consistent with Table 1."
- Decoupled fixed coefficients c_L = x/L at L = 128 are swept across x ∈ {16, 32, 64, 128} and improve over tied when tuned — c_L = x/L, x ∈ {16, 32, 64, 128} at L = 128 (p. 8): "We fix the depth at L = 128 and sweep cL = x/L for x ∈ {16, 32, 64, 128}, holding the chosen coefficient fixed throughout each run."
- Signed SiLU and linear adaptive gates outperform tied and sigmoid baselines up to width n = 384 — SiLU & linear > tied baseline; sigmoid negligible at n = 384, L = 128 (p. 9): "At n = 384, the SiLU and linear gates still outperform the tied baseline, while the sigmoid gate yields negligible gains."

- Boundary (search pipeline): Quantitative perplexity numbers and confidence intervals are omitted from text (reported only visually in plotted curves); the formal Tensor Programs theory covers only one GD step on a single-head, bias-free, normalization-free model while multi-step Adam/sign-normalized cross-layer cancellation is only assumed; no wall-clock throughput or memory overhead comparison against parallel blocks is measured; and experiments are limited to narrow widths (n ≤ 384), 1B tokens, and C4-en perplexity without downstream tasks.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.26055v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.26055
- Versioned PDF: https://arxiv.org/pdf/2612.26055v1
- Official export API batch bytes: `.cache/arxiv-digest-20261217/arxiv/batch-02.xml` (SHA-256 `f081c132b51f840409287cc036a7357cb16f5c2bfcb33fc2e7a4d48dcf49d253`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.26055 (captured bytes SHA-256 `14bd6268f251b0220acfa0000287a2f0f152bc8b136a732d1b5a237ed09949f1`)
- Live abstract page capture: `.cache/arxiv-digest-20261217/abs/2612.26055.html` (SHA-256 `3acf49caf6790a64eb8baeca92c8fb08ba4735ba46f2aa98b89f6f13a717ee9f`)
- Frozen digest artifact: `attachments/arxiv-digest-20261217/digest.md` SHA-256 `5a51b1e1f3aedb70abf5a46d61faca63ee51d57f65ce19abde667888ead1ba10`
- Digest ledger line: 112

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
