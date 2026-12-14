---
type: paper
provenance: external-literature
paper_id: PPR-DOI-166D9ECEC8D6884D
title: "Multi-Stream Residuals Carry Their Own Bias"
authors: ["Zijing Wu", "Bingchen Yao", "Jing Li"]
year: 2026
doi: "10.48550/arxiv.2612.18878"
doi_type: arxiv-repository-doi
arxiv: "2612.18878v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.18878"
latest_url: "https://arxiv.org/abs/2612.18878"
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
digest_date: 2026-12-14
digest_section: "Mechanistic interpretability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "a9f4f5f56ace7433e722353d52bb1497e1cff0d999b56c65f7bc7079aa40d14c"
arxiv_api_bytes_sha256: "28675da6750a81a9dae1d8419d3c6b77b9eda82fed569543822b02f43f1de2ab"
datacite_json_sha256: "b135787e7b0d1d50cbee95ad918d75150e08d27dcd5ceb67b76d0cf0435c5038"
arxiv_abs_html_sha256: "dfec72987ca6a3ef7dd8271318de9f83a94fcdcec62172ec46477195046c8252"
metadata_verified_on: 2026-12-14
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261214
digest_source: "[[syntheses/digest-20261214/SYN-ALL-TOPICS-ARXIV-DIGEST-20261214|December 14 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261214, metadata-only]
---

# Multi-Stream Residuals Carry Their Own Bias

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

- `Digest: December 14`; ledger line 138; section: Mechanistic interpretability; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 14` paper/priority cell (verbatim): **Multi-Stream Residuals Carry Their Own Bias** · P1
- `Digest: December 14` status/evidence cell (verbatim): New; v1; targeted full text; Mon listing
- `Digest: December 14` finding cell (verbatim): In Qwen3.8-Flash-Next (48 layers, four streams), the 'ballast' stream has the lowest mean read gate (0.25 vs 0.51 to 0.69) and write scalar (0.022 vs 0.23 to 0.53) across sublayers 8 to 83, yet blocking its read gate raises web/chat loss by +5.34 / +6.45 nats per token (vs at most +1.03 / +0.49 for other streams) and removing its token mean ('constant') costs +4.09 / +6.05 nats across 64 sequences (+4.00 web on 32 held-out) and drops 3,644-MCQ accuracy from 88.69% to 24.89%, whereas replacing it with calibrated fixed vectors on 32 held-out sequences costs only +0.08 / +0.02 nats (85.13% accuracy). Because the gate and write networks lack bias terms, they rely on this constant (a row-space shift costs +0.33 nats vs +0.06 in their null space), and in 12-layer from-scratch models a tenfold bias learning rate lowers held-out loss by 0.026 nats (2.8559 to 2.8303) and cuts constant reliance by about 40%. ([full text](https://arxiv.org/pdf/2612.18878v1))
- `Digest: December 14` relevance and boundary cell (verbatim): Shows in Gated Residual (Qwen3.8-Flash-Next) that gating magnitude is not an importance proxy because bias-free gate and write networks repurpose a low-write, low-gate stream's token mean as an implicit bias, while eight public HC/mHC models (whose connectors have static terms) also rely on stream constants though only 2 of 8 make the least-read stream costliest to stop reading. Key boundaries: full mechanistic decomposition centers on Qwen3.8-Flash-Next (64 sequences, 3,644 MCQs, 16 documents for the shift test), and from-scratch comparisons use 12- to 48-layer models (93.2M to 245M parameters) where plain single-stream baselines lack gating and also carry constants (54.8% to 80.1% entry energy). ([full text](https://arxiv.org/pdf/2612.18878v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Extra loss from not reading the lowest-gated ballast stream compared with other streams — +5.34 / +6.45 nats (web / chat) (p. 5): "Not reading the ballast costs +5.34 / +6.45 nats, compared with at most +1.03 / +0.49 for any other stream."
- Downstream MCQ accuracy under ballast constant removal versus fixed-vector folding — 24.89% removed vs 85.13% folded (88.69% orig) (p. 6): "On the 3,644 questions, removing the constant lowers accuracy from 88.69% to 24.89%, whereas folding keeps it at 85.13%."
- Causal subspace shift showing sensitivity lies in the gate/write networks' row space — +0.33 nats row space vs +0.06 null space (p. 7): "On the 16 held-out web documents, a shift in the null space costs +0.058 to +0.064 nats over four draws (mean +0.06), and a shift in the row space costs +0.25 to +0.41 nats (mean +0.33)."
- Generalization to eight public HC and mHC checkpoints with static connector terms — >= 5.06 nats (8/8 models); 2/8 lowest-read costliest (p. 2): "Eight smaller public HC and mHC models also depend on stream constants, and removing all four constants costs at least 5.06 nats in each. Yet only in 2 of them is the stream with the lowest read weight the most costly to stop reading."

- Boundary (search pipeline): Write-skipping is evaluated strictly as an explanatory test rather than an implemented wall-clock speedup; in 24-layer from-scratch models, cutting constant reliance requires a hundredfold rather than tenfold bias LR; and only a single seed pair is run at the 48-layer (245M) from-scratch scale.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.18878v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.18878
- Versioned PDF: https://arxiv.org/pdf/2612.18878v1
- Official export API batch bytes: `.cache/arxiv-digest-20261214/arxiv/batch-02.xml` (SHA-256 `28675da6750a81a9dae1d8419d3c6b77b9eda82fed569543822b02f43f1de2ab`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.18878 (captured bytes SHA-256 `b135787e7b0d1d50cbee95ad918d75150e08d27dcd5ceb67b76d0cf0435c5038`)
- Live abstract page capture: `.cache/arxiv-digest-20261214/abs/2612.18878.html` (SHA-256 `dfec72987ca6a3ef7dd8271318de9f83a94fcdcec62172ec46477195046c8252`)
- Frozen digest artifact: `attachments/arxiv-digest-20261214/digest.md` SHA-256 `a9f4f5f56ace7433e722353d52bb1497e1cff0d999b56c65f7bc7079aa40d14c`
- Digest ledger line: 138

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
