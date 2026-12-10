---
type: paper
provenance: external-literature
paper_id: PPR-DOI-3407BC4992CEFF46
title: "Universality in LLM representations"
authors: ["Santiago Acevedo", "Giulio Biroli", "Alessandro Laio", "Marco Baroni"]
year: 2026
doi: "10.48550/arxiv.2612.11262"
doi_type: arxiv-repository-doi
arxiv: "2612.11262v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.11262"
latest_url: "https://arxiv.org/abs/2612.11262"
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
categories: ["cs.LG", "cond-mat.stat-mech", "cs.CL"]
primary_category: "cs.LG"
digest_date: 2026-12-08
digest_section: "Model dynamics and physics"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4"
arxiv_api_bytes_sha256: "660d83e7ffab341042f15a93eb70e200d01478bdc674722b4eac5f8f87fbbadf"
datacite_json_sha256: "fa471f46867b39ae34d2931647407c15eb847425dcd0ea19fd8a041104f12cb1"
arxiv_abs_html_sha256: "41c73b9743e29d92d021955b846a16ef43e4d1228bc0111500475957ef3ee7b6"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261208
digest_source: "[[syntheses/digest-20261208/SYN-ALL-TOPICS-ARXIV-DIGEST-20261208|December 8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261208, metadata-only]
---

# Universality in LLM representations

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

- `Digest: December 8`; ledger line 359; section: Model dynamics and physics; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 8` paper/priority cell (verbatim): **Universality in LLM representations** · P2
- `Digest: December 8` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: December 8` finding cell (verbatim): Across roughly 13,000 parallel sentences in eight languages on Apertus-8b, Gemma 3-12b, and Qwen3-8b, central layers (relative depth 0.5 in Qwen3-8b, 0.46 in Gemma3-12b, and 0.44 in Apertus-8b) exhibit coarse-graining collapse across a = 1, 2, 4, 8, 16, 32 onto the single-parameter curve C*(tau) with alpha approx. 0.53, 0.49, and 0.47, respectively. In Qwen3-8B, coarse-grained activation variance scales with beta approx. 0.54 centrally (vs. 0.97 at the embedding layer and 0.59 at the last layer, where collapse disappears and alpha approx. 0.33) as a* roughly vanishes centrally; at initialization, Pythia-6.9b lacks power-law spectra, randomly initialized Qwen3-8B lacks correlation collapse, and batch-shuffling drops cross-lingual DCT mode similarity across three models and seven language pairs (21 combinations) to near zero. ([full text](https://arxiv.org/pdf/2612.11262v1))
- `Digest: December 8` relevance and boundary cell (verbatim): Offers a statistical-mechanics framework for interpretability and cross-lingual representation alignment, proposing that intermediate LLM layers coarse-grain away local token and syntactic variation to share large-scale, long-wavelength activity patterns across languages. Sharp boundaries: visible empirical evidence is observational across three 8b to 12b base models (plus Pythia-6.9b training checkpoints) on parallel corpora clipped at 0.05 and 0.95 quantiles (with C^a(tau) restricted to t >= 8 token positions), provides no causal perturbation showing these modes drive behavior, and omits pages 12 to 20 (including Fig. 7 and Appendices A–B). ([full text](https://arxiv.org/pdf/2612.11262v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Coarse-graining collapse of two-point correlations holds in central layers (alpha approx. 0.53 in Qwen3-8b) but breaks down at the last layer (alpha approx. 0.33) — Collapse present at l/L = 0.5 (alpha approx. 0.53), absent at l/L = 1 (alpha approx. 0.33) (p. 8): "At the last layer (Fig. 4c), the correlations are still decaying as a power law with τ , but the collapse with respect to a is no longer present, so the representation is no longer scale-invariant along the token axis."
- Central-layer variance scaling exponent matches the correlation decay exponent in Qwen3-8B — beta approx. 0.54 vs alpha approx. 0.53 (embedding beta approx. 0.97, last beta approx. 0.59) (p. 9): "At central layers, the exponent β ≈ 0.54 governing the variance scaling is close to the exponent α ≈ 0.53 governing the decay of correlations (see Fig. 4b)."
- Power-law frequency spectrum decay emerges during training in central and last layers of Pythia-6.9b — Absent at initialization, develops across training checkpoints in central and last layers (p. 24): "Instead, for the central and last layers we observe that the power-law decay of f (k) develops during training and is absent at initialization."
- Cross-lingual frequency-mode similarity depends on genuine translation alignment across 21 model-language pairs — Near-zero similarity across frequencies after batch-shuffling (p. 27): "If, in the same setup of Fig. 7b, one breaks the alignment between translations by simply batch-shuffling one of the datasets, similarity consistently drops to near zero values across frequencies (see Fig. 14b)"

- Boundary (search pipeline): Pages 12 to 20 (including main-text frequency-space similarity text, Fig. 7, and any main-text Discussion/Limitations sections) are omitted from the provided excerpt, preventing verification of main-text cross-lingual frequency-curve values and author-stated caveats. Furthermore, results are observational correlations on parallel translations using pretrained base 8b to 12b models with per-sentence 0.05/0.95 quantile clipping and t >= 8 position filtering, without causal interventions (e.g., ablating low- vs high-frequency DCT modes) showing these large-scale patterns drive downstream semantic behavior or cross-lingual transfer.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.11262v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.11262
- Versioned PDF: https://arxiv.org/pdf/2612.11262v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261208/arxiv/batch-08.xml` (SHA-256 `660d83e7ffab341042f15a93eb70e200d01478bdc674722b4eac5f8f87fbbadf`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.11262 (captured bytes SHA-256 `fa471f46867b39ae34d2931647407c15eb847425dcd0ea19fd8a041104f12cb1`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261208/abs/2612.11262.html` (SHA-256 `41c73b9743e29d92d021955b846a16ef43e4d1228bc0111500475957ef3ee7b6`)
- Frozen digest artifact: `attachments/arxiv-digest-20261208/digest.md` SHA-256 `e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4`
- Digest ledger line: 359

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
