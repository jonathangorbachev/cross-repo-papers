---
type: paper
provenance: external-literature
paper_id: PPR-DOI-89FE1D17856D5FD7
title: "Structural Limits of Parallel Search in Continuous Chain-of-Thought"
authors: ["Dinh Minh Hai", "Pham Tien Kha"]
year: 2026
doi: "10.48550/arxiv.2612.26327"
doi_type: arxiv-repository-doi
arxiv: "2612.26327v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.26327"
latest_url: "https://arxiv.org/abs/2612.26327"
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
categories: ["cs.LG", "cs.AI"]
primary_category: "cs.LG"
digest_date: 2026-12-17
digest_section: "Model dynamics and physics"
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
datacite_json_sha256: "20779df5efa2cd715b65b7e909c9595d27f9de519561570a08547ec515caaad2"
arxiv_abs_html_sha256: "f200642d8a9cd6c6413ad94f0527395d5ffe9a9e42918e515a3cdb588d9f2c33"
metadata_verified_on: 2026-12-17
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261217
digest_source: "[[syntheses/digest-20261217/SYN-ALL-TOPICS-ARXIV-DIGEST-20261217|December 17 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261217, metadata-only]
---

# Structural Limits of Parallel Search in Continuous Chain-of-Thought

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

- `Digest: December 17`; ledger line 188; section: Model dynamics and physics; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 17` paper/priority cell (verbatim): **Structural Limits of Parallel Search in Continuous Chain-of-Thought** · P1
- `Digest: December 17` status/evidence cell (verbatim): New; v1; targeted full text; Thu listing
- `Digest: December 17` finding cell (verbatim): Proving a geometric capacity ceiling of order d/ln n and three coupled laws of the column-centered bilinear operator M_tilde = Pi U^T K^T Q U, the authors show that multi-head attention with H heads (Hh = d) cannot eliminate token interference once \|Voc\| > d + H, Softmax filtering/condensation collapses at V > h + 1, and answer-level gradient flow drives keff(t) -> 1 while bypassing condensation via depth requires L = Omega(k) serial peeling layers. On shortcut-free 4-layer graphs (V = 1,024, 2-layer GPT-NeoX decoders), sweeping d in {64, 256, 512, 768} at h = 32 keeps w = 4 two-way accuracy flat (0.62, 0.65, 0.67, 0.65; slope +0.003 per doubling, 95% CI [-0.001, 0.006]), clear search (knet = 1.7–2.2) appears only for V/h <= 1/4, widening h from 32 to 256 at d = 512 leaves w = 4 hit rate at the 0.380 uniform-walk baseline despite +0.080 single-seed accuracy, permuting ProsQA labels drops Coconut from 0.949 +/- 0.006 to 0.52–0.54 (two seeds), and Pythia/Qwen2.5 feedback states remain flat at reff in [66, 112] and [15, 24]. ([full text](https://arxiv.org/pdf/2612.26327v1))
- `Digest: December 17` relevance and boundary cell (verbatim): Critical for latent-reasoning training and evaluation: it reconciles conflicting 2025–2026 Coconut, CoT2, and Soft-Thinking findings as distinct regimes of one rank-bounded attention law and shows that shortcut-prone benchmarks like ordered-label ProsQA or LogitLens probes can mistake single-path walks for parallel search. Sharp boundary: the impossibility theorem applies to single-vector bilinear recurrence when \|Voc\| > d (leaving single-path compression like CODI, multi-vector memory, and L = Omega(k) serial peeling open), while empirical checks are restricted to 2-layer decoders with one Coconut curriculum, single seeds for Table 2 wider-head contrasts, and training-free 4-shot injection probes rather than full Coconut fine-tuning on Pythia and Qwen2.5. ([full text](https://arxiv.org/pdf/2612.26327v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- On shortcut-free graphs with V = 1,024 and h = 32, widening d 12-fold does not improve two-way accuracy. — w=4 acc 0.62, 0.65, 0.67, 0.65; slope +0.003 (95% CI [-0.001, 0.006]) (p. 6): "two-way accuracy stays flat: 0.83, 0.85, 0.85, 0.82 at w = 2 and 0.62, 0.65, 0.67, 0.65 at w = 4 (slope +0.003 per doubling of d, 95% CI [−0.001, 0.006])."
- Causal parallel search on shortcut-free graphs emerges only when V/h <= 1/4, matching Law I. — knet = 1.7–2.2 only for V/h <= 1/4 (p. 6): "Clear search (thoughts 2 and 3 holding well above out-degree 2.5, with knet = 1.7–2.2) appears only when V /h ≤ 1/4, where the content and buffer blocks fit near-orthogonally inside the head."
- Widening head dimension h from 32 to 256 at V = 1,024 raises accuracy via cleaner final reads rather than search, confirming Law III collapse. — +0.080 acc (single seed); hit rate 0.380 vs 0.380 uniform walk (p. 7): "At d = 512, widening from h = 32 (16 heads) to h = 256 (2 heads, V /h = 4) raises accuracy by +0.080 (single seed), yet the hit rate equals the uniform walk (0.380 against 0.380 at w = 4) and thoughts 2–3 still hold 1.9–2.5 vertices."
- Permuting ProsQA labels removes label-order shortcuts and collapses Coconut near random-guess performance. — 0.52–0.54 (Coconut, 2 seeds) vs 0.49–0.50 (no thoughts) (p. 7): "Retraining on the exact same graphs with fresh random labelings drops Coconut to 0.52–0.54 across two seeds (0.49–0.50 without thoughts)."

- Boundary (search pipeline): Experimental verification of the dynamic phase transition is largely restricted to small 2-layer rotary GPT-NeoX models (and single seeds for the wider-head contrasts in Table 2), full-frontier CoT2 comparisons are summarized only briefly ("at most 0.06"), and pretrained LLM checks measure static effective rank and 4-shot entity injection rather than full continuous-thought fine-tuning.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.26327v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.26327
- Versioned PDF: https://arxiv.org/pdf/2612.26327v1
- Official export API batch bytes: `.cache/arxiv-digest-20261217/arxiv/batch-02.xml` (SHA-256 `f081c132b51f840409287cc036a7357cb16f5c2bfcb33fc2e7a4d48dcf49d253`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.26327 (captured bytes SHA-256 `20779df5efa2cd715b65b7e909c9595d27f9de519561570a08547ec515caaad2`)
- Live abstract page capture: `.cache/arxiv-digest-20261217/abs/2612.26327.html` (SHA-256 `f200642d8a9cd6c6413ad94f0527395d5ffe9a9e42918e515a3cdb588d9f2c33`)
- Frozen digest artifact: `attachments/arxiv-digest-20261217/digest.md` SHA-256 `5a51b1e1f3aedb70abf5a46d61faca63ee51d57f65ce19abde667888ead1ba10`
- Digest ledger line: 188

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
