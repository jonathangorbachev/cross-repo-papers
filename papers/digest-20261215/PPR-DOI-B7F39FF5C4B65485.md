---
type: paper
provenance: external-literature
paper_id: PPR-DOI-B7F39FF5C4B65485
title: "Same Function, Different Edits: Gauge-Invariant Model Editing for SwiGLU Language Models"
authors: ["Haoqi Wang", "Yujie Cui", "Bo Li"]
year: 2026
doi: "10.48550/arxiv.2612.22004"
doi_type: arxiv-repository-doi
arxiv: "2612.22004v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.22004"
latest_url: "https://arxiv.org/abs/2612.22004"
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
digest_section: "Mechanistic interpretability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42"
arxiv_api_bytes_sha256: "c543c3955036f4db1494bf0e41aa2120ca19d3aaf97c9e1feeaa04d7ab81584c"
datacite_json_sha256: "6b8273fe41318f8ecf350aeb89ae240bcafeece456f1b499245fc7ddf7f4022d"
arxiv_abs_html_sha256: "9193aeaaa587067de74d7933c77eff889243d5cdf05f2cd55cc5f045689624a9"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261215
digest_source: "[[syntheses/digest-20261215/SYN-ALL-TOPICS-ARXIV-DIGEST-20261215|December 15 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261215, metadata-only]
---

# Same Function, Different Edits: Gauge-Invariant Model Editing for SwiGLU Language Models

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

- `Digest: December 15`; ledger line 213; section: Mechanistic interpretability; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 15` paper/priority cell (verbatim): **Same Function, Different Edits: Gauge-Invariant Model Editing for SwiGLU Language Models** · P1
- `Digest: December 15` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: December 15` finding cell (verbatim): Across five 0.8B–27B SwiGLU models, Balanced-Slice wrapping eliminates 40°–80° Euclidean update rotations, cuts Qwen2.5-7B AWQ GSM8K KL at ΔL = 0.30 by 2.43×–2.88× (with Quotient-KFAC cutting prose KL 2.59×, 2.66×, and 2.35× under packed torchao INT4, bitsandbytes NF4, and FP4 down_proj, and Quotient-Fisher cutting four-layer Qwen3.8-27B AWQ KL 3.26×), and predicts drift direction on 16/16 Qwen2.5-7B conditions (identity-line R^2 = 0.855 vs. 0.347 block-diagonal) and 40/48 across three models. On 8 CounterFact batches (512 edits), Quotient-AlphaEdit cuts GSM8K and WikiText-2 KL by 2.42× and 2.58× (8/8 batches, p = 0.0313) at dev-locked radii (1.40 vs. 0.90) with a 34.0% to 31.1% paraphrase tradeoff and holds 89.5% vs. 90.0% base on GSM8K-200 (p = 0.0087), whereas post-hoc matched Quotient-KFAC cuts KL 2.83× yet scores 88.0% vs. 90.5% run base (p = 0.102). ([full text](https://arxiv.org/pdf/2612.22004v1))
- `Digest: December 15` relevance and boundary cell (verbatim): Shows SwiGLU channel-rescaling symmetry breaks Euclidean constrained editors, while in-place gauge-invariant wrapping stabilizes PTQ checkpoints and reveals that lower KL does not guarantee reasoning retention. Boundaries: evaluations target four-layer slices in BF16 with post-edit 4-bit packing rather than direct packed-INT4 or rotated-PTQ editing, AlphaEdit CounterFact radii differ (1.40 vs. 0.90), small-step magnitude R^2 breaks down on 7B and 8B at ΔL = 0.020, and the excerpt truncates on Page 7 before Tables 3a–3b and the appendices. ([full text](https://arxiv.org/pdf/2612.22004v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- The Operator Collateral-Damage Bridge quadratic ratio with full non-diagonal curvature predicts observed drift direction across all 16 passage-isolated Qwen2.5-7B conditions and 40/48 conditions across three models. — 16/16 7B (R^2 = 0.855), 40/48 3-model (p. 1): "whose local quadratic ratio predicts observed drift direction on all 16 of 16 passage-isolated Qwen2.5-7B conditions (identity-line 𝑅 2 = 0.855 vs. 0.347 block-diagonal) and 40/48 conditions across three models."
- At matched edit loss reduction (Delta L = 0.30) on Qwen2.5-7B AWQ weights, wrapping cuts GSM8K prose KL across AlphaEdit, K-FAC, and closed-loop OGD while avoiding plain-editor stalls at Delta L = 0.35. — 2.43x AE, 2.88x K-FAC, 2.60x OGD KL reduction (p. 6): "At matched Δ𝐿 = 0.30 under AWQ, pure wrapping cuts GSM8K KL by 2.43× for AlphaEdit and 2.88× for K-FAC, while closed-loop PCLM-GN-QOGD cuts OGD KL by 2.60×; at Δ𝐿 = 0.35, every plain editor stalls whereas every quotient editor succeeds."
- Wrapping gains survive Edit-then-Quantize packing into 4-bit CUDA down_proj kernels on Qwen2.5-7B AWQ without breaking AWQ quantization range. — 2.59x INT4, 2.66x NF4, 2.35x FP4 (p. 7): "On Qwen2.5-7B with packed down_proj, Quotient-KFAC cuts prose KL by 2.59× under torchao INT4, 2.66× under bitsandbytes NF4, and 2.35× under FP4—matching static roundtrip in place while avoiding static pre-balancing’s range collapse."
- Lower distributional KL does not guarantee reasoning retention on GSM8K-200: fixed-radius Quotient-AlphaEdit passes -5 pp non-inferiority whereas matched Quotient-KFAC misses it despite 2.83x lower KL. — AE 89.5% (p=0.0087) vs KFAC 88.0% (p=0.102) (p. 7): "On GSM8K-200, fixed-radius Quotient-AlphaEdit holds 89.5% against the 90.0% base and passes −5pp non-inferiority (𝑝 = 0.0087), whereas post-hoc matched Quotient-KFAC cuts KL 2.83× yet scores 88.0% against its 90.5% run base and misses non-inferiority"

- Boundary (search pipeline): Pages 8–68 (appendices and detailed tables) are omitted from the provided excerpt. Experiments edit only the last four layers (e.g., L14–17 on 7B) rather than full-network edits, 64-family free-generation closure on 7B is noted as underpowered at n = 64 for formal non-inferiority, dev-locked CounterFact radii differ between Quotient and Plain AlphaEdit (0.90 vs. 1.40) creating an accuracy-specificity-paraphrase tradeoff, and small-step quadratic magnitude R^2 turns negative on Qwen2.5-7B (-26.51) and Llama-3.1-8B (-7.03) at Delta L = 0.020.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.22004v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.22004
- Versioned PDF: https://arxiv.org/pdf/2612.22004v1
- Official export API batch bytes: `.cache/arxiv-digest-20261215/arxiv/batch-06.xml` (SHA-256 `c543c3955036f4db1494bf0e41aa2120ca19d3aaf97c9e1feeaa04d7ab81584c`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.22004 (captured bytes SHA-256 `6b8273fe41318f8ecf350aeb89ae240bcafeece456f1b499245fc7ddf7f4022d`)
- Live abstract page capture: `.cache/arxiv-digest-20261215/abs/2612.22004.html` (SHA-256 `9193aeaaa587067de74d7933c77eff889243d5cdf05f2cd55cc5f045689624a9`)
- Frozen digest artifact: `attachments/arxiv-digest-20261215/digest.md` SHA-256 `a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42`
- Digest ledger line: 213

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
