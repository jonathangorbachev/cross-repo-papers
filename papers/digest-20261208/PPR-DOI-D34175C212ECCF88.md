---
type: paper
provenance: external-literature
paper_id: PPR-DOI-D34175C212ECCF88
title: "Contrastive Influence Score for Improving Midtraining on Multimodal Understanding"
authors: ["Siyu Chen", "James", "Auden", "Steveyves", "Yonglong Tian"]
year: 2026
doi: "10.48550/arxiv.2612.11048"
doi_type: arxiv-repository-doi
arxiv: "2612.11048v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.11048"
latest_url: "https://arxiv.org/abs/2612.11048"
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
categories: ["cs.LG"]
primary_category: "cs.LG"
digest_date: 2026-12-08
digest_section: "Mid-training"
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
datacite_json_sha256: "b6d3668880424e514183f7048f23a02c6fd4b9acfcce29bfbfa942d5cc9f622b"
arxiv_abs_html_sha256: "7a475264a60958a7780025743bb569b82d3dbce503555bc74b783f425e741588"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261208
digest_source: "[[syntheses/digest-20261208/SYN-ALL-TOPICS-ARXIV-DIGEST-20261208|December 8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261208, metadata-only]
---

# Contrastive Influence Score for Improving Midtraining on Multimodal Understanding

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

- `Digest: December 8`; ledger line 182; section: Mid-training; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 8` paper/priority cell (verbatim): **Contrastive Influence Score for Improving Midtraining on Multimodal Understanding** · P2
- `Digest: December 8` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: December 8` finding cell (verbatim): Using 5,706 held-out reference pairs on MM-35B-A3B (initialized from Qwen3.5-35B-A3B-Base), the authors report that subtracting a corrupted-answer gradient removes about 98% of the direct reference's squared norm (retaining 2.1%), flips rank correlation with judged correctness across all six multimodal domains from between -0.27 and -0.03 to between +0.06 and +0.24, and raises image-sample correlation from +0.07 to +0.15 across 1,581 labelled image samples via within-bucket ranking. Filtering image data to the top quarter of each bucket's tokens during MM-35B-A3B midtraining yields a fitted unfiltered learning curve requiring about 1.7x as many updates across 20 image benchmarks to match the filtered 60-update score, while on dense MM-8B keeping the top half and quarter reduces image benchmark perplexity by about 4% and 9% and improves mean wrong-label AUC across eight subsets (4,924 audited samples) by +0.119 (95% CI [+0.082, +0.155]). ([full text](https://arxiv.org/pdf/2612.11048v1))
- `Digest: December 8` relevance and boundary cell (verbatim): Directly relevant to multimodal midtraining and gradient-based data selection: shows that shared media, prompt, and format side information can dominate direct influence gradients and invert quality correlations, while offering a GRPO-aligned contrastive fix and bucketed token quotas that preserve data mixture balance. Sharp boundaries: downstream midtraining acceleration is tested only on image data (other modalities and empty-prompt web text are randomly subsampled to 25%), merged OCR (+0.082) and STEM (+0.050) correlations have 95% intervals spanning zero, the ~1.7x speedup relies on fitted curves without reported seed spread, and pages 10-22 are omitted from the excerpt. ([full text](https://arxiv.org/pdf/2612.11048v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Midtraining speedup on MM-35B-A3B across 20 image benchmarks and perplexity reduction on dense MM-8B — ~1.7x speedup; ~4% and ~9% lower perplexity (p. 1): "On 20 image benchmarks, filtered midtraining achieves about a 1.7× speedup over unfiltered training. On the dense model MM-8B, keeping only the top half and top quarter lowers image benchmark perplexity by about 4% and 9%, respectively."
- Contrastive gradient flips Spearman correlation with judged correctness from negative to positive across all six domains — from [-0.27, -0.03] to [+0.06, +0.24] (p. 3): "Removing it raises the rank correlation between the influence score and judged correctness in all six domains of our training data, from between −0.27 and −0.03 to between +0.06 and +0.24 (Figure 5)."
- Within-bucket ranking improves rank correlation with judged correctness over image-wide global ranking — +0.07 to +0.15 (n = 1,581) (p. 3): "Over 1,581 labelled image samples, the rank correlation rises from +0.07 under one image-wide ranking to +0.15 under ranking inside buckets (§3.3)."
- Paired mean ROC-AUC gain of contrastive over direct reference for wrong-label detection on MM-8B across 8 subsets — +0.119 (95% CI [+0.082, +0.155]) (p. 25): "The paired mean-AUC gain (𝑞Δ minus 𝑞 + ) is +0.119 before rounding (95% interval [+0.082, +0.155]), and every resample gives a strictly positive difference."

- Boundary (search pipeline): No multi-seed variance or confidence intervals are visible for the MM-35B-A3B filtered vs. unfiltered midtraining comparison, and the ~1.7x speedup rests on fitting a power-law curve to the unfiltered run; the main midtraining run does not directly compare against q_+ filtering, unbucketed global filtering, or non-gradient selectors at equal compute, and pages 10-22 (Sections 4-5 and Appendices B-D) are omitted from the provided excerpt.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.11048v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.11048
- Versioned PDF: https://arxiv.org/pdf/2612.11048v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261208/arxiv/batch-08.xml` (SHA-256 `660d83e7ffab341042f15a93eb70e200d01478bdc674722b4eac5f8f87fbbadf`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.11048 (captured bytes SHA-256 `b6d3668880424e514183f7048f23a02c6fd4b9acfcce29bfbfa942d5cc9f622b`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261208/abs/2612.11048.html` (SHA-256 `7a475264a60958a7780025743bb569b82d3dbce503555bc74b783f425e741588`)
- Frozen digest artifact: `attachments/arxiv-digest-20261208/digest.md` SHA-256 `e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4`
- Digest ledger line: 182

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
