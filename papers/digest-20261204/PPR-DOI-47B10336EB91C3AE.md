---
type: paper
provenance: external-literature
paper_id: PPR-DOI-47B10336EB91C3AE
title: "Language Model Circuits Use Fewer Neurons at Higher Learning Rates"
authors: ["Marcos Hernanz"]
year: 2026
doi: "10.48550/arxiv.2612.05505"
doi_type: arxiv-repository-doi
arxiv: "2612.05505v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.05505"
latest_url: "https://arxiv.org/abs/2612.05505"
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
digest_date: 2026-12-04
digest_section: "Mechanistic interpretability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "7eabfb69b61d8bc4c7a2817361a9d197f0fc53ccabcb6f8b134121540bdbb784"
arxiv_api_bytes_sha256: "d2ed026cfe8689cff32b2672da7f4c23d4997548cb1f57b2cb5a54e872846c04"
datacite_json_sha256: "299dc856d91f0b35b81defb2112e853cf433a6ca7c5841f69ab233807c1e61ec"
arxiv_abs_html_sha256: "9abea37f2b93138c8a952c6baf1a4338b0346d298274ca8460bd7047dd96a71c"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261204
digest_source: "[[syntheses/digest-20261204/SYN-ALL-TOPICS-ARXIV-DIGEST-20261204|December 4 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261204, metadata-only]
---

# Language Model Circuits Use Fewer Neurons at Higher Learning Rates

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

- `Digest: December 4`; ledger line 214; section: Mechanistic interpretability; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 4` paper/priority cell (verbatim): **Language Model Circuits Use Fewer Neurons at Higher Learning Rates** · P1
- `Digest: December 4` status/evidence cell (verbatim): New; v1; targeted full text; Fri listing
- `Digest: December 4` finding cell (verbatim): Across 35 Llama-style models (90M, 153M, and 371M parameters trained on 2.5B FineWeb-Edu tokens with AdamW), the author reports that raising peak learning rate 16-fold from 0.0006 to 0.0096 at 153M cuts the necessary-and-sufficient MLP neuron count (k_50) across three grammatical rules 25-fold from 154 to 6 (14-fold under a learned mask) and gives a 2.7 times smaller count between two rates reaching the same loss. Over the same 153M sweep, residual-stream direction counts (d_50) stay near three (slope -0.04, 95% CI -0.13 to +0.04), while across 88 public checkpoints the neuron count shifts 21-fold across 48 optimizer-budget models and reverses its weight-decay response in 1.48B OLMo-2 models (about 6 times smaller for weight decay 0.8 and above vs up to 0.4 at 0.0004, but about 36 times larger for weight decay 1 vs 0 at 0.0032). ([full text](https://arxiv.org/pdf/2612.05505v1))
- `Digest: December 4` relevance and boundary cell (verbatim): Essential methodological control for mechanistic interpretability and training-dynamics comparisons: circuit neuron counts reflect the optimizer recipe strongly enough to reverse model-size rankings between low and high learning rates, so cross-model claims require matched or reported recipes. Bounded by non-disjoint ranking and measuring prompt sets (Gender has 224 distinct pairs), post-hoc selection of three binary rules (with verb form and fact saturating below 1 and fact's k_50 rising at slope +0.41), 2 seeds at 90M and 371M (with 371M failing at 0.0096), and fixed 2.5B-token training in our runs or mostly one model per recipe in the public sweeps. ([full text](https://arxiv.org/pdf/2612.05505v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- At 153M parameters, a 16-fold LR increase cuts k_50 25-fold (154 to 6 neurons per rule), and two equal-loss LRs still differ 2.7-fold in neuron count. — 25-fold (154 to 6); 2.7 times at equal loss (p. 1): "At 153M parameters, a 16-fold rise in the learning rate cuts it 25-fold, from an average of 154 neurons per rule to 6. There, two learning rates reach the same loss, and the higher one gives a count 2.7 times smaller."
- Under the strongest ranking method (a learned mask), the 153M neuron count still falls 14-fold across learning rates. — 14-fold (slope -0.89 vs -1.11 attribution) (p. 2): "The way we rank the neurons explains some of it, but under our strongest ranking, a learned mask, the count still falls 14-fold (§5.3)."
- Residual-stream direction counts (d_50) stay near three at 153M and between two and six at 90M and 371M, falling at most one-ninth as steeply as neuron counts. — ~3 directions at 153M (slope -0.04, CI -0.13 to +0.04) (p. 3): "At 153M parameters, it stays near three at every learning rate. At the other sizes, it stays between about two and six, and its steepest fall, at 371M, is about a ninth as steep as the fall in neurons (§5.4)."
- Neuron counts vary with training length in EvoLM and vary 21-fold across 48 public checkpoints differing in optimizer and token budget. — 21-fold across 48 optimizer/budget models (p. 3): "The count also falls with training length in a second public series, and it varies 21-fold across 48 models that differ in optimizer and training length (§5.7)."

- Boundary (search pipeline): Ranking (1,024) and measuring (512) prompt sets are sampled with replacement from the same templates (Gender has only 224 distinct pairs, so nearly all measuring pairs overlap ranking pairs); the three rules were selected after observing 16 of the 21 153M runs; 90M and 371M use only 2 seeds per LR and 371M fails to train at 0.0096; public models have 1 model per recipe; and main pretraining runs use only 2.5B tokens. Also, pages 10-22 were omitted in the supplied text excerpt.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.05505v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.05505
- Versioned PDF: https://arxiv.org/pdf/2612.05505v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261204/arxiv/batch-02.xml` (SHA-256 `d2ed026cfe8689cff32b2672da7f4c23d4997548cb1f57b2cb5a54e872846c04`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.05505 (captured bytes SHA-256 `299dc856d91f0b35b81defb2112e853cf433a6ca7c5841f69ab233807c1e61ec`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261204/abs/2612.05505.html` (SHA-256 `9abea37f2b93138c8a952c6baf1a4338b0346d298274ca8460bd7047dd96a71c`)
- Frozen digest artifact: `attachments/arxiv-digest-20261204/digest.md` SHA-256 `7eabfb69b61d8bc4c7a2817361a9d197f0fc53ccabcb6f8b134121540bdbb784`
- Digest ledger line: 214

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
