---
type: paper
provenance: external-literature
paper_id: PPR-DOI-95B7F2CA5D3DBE42
title: "Predicting Final Model Behavior with Function Coordinates is Feasible"
authors: ["George Stoica", "Yashas Samaga", "Ali Farhadi", "Ranjay Krishna", "Judy Hoffman"]
year: 2026
doi: "10.48550/arxiv.2612.07984"
doi_type: arxiv-repository-doi
arxiv: "2612.07984v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.07984"
latest_url: "https://arxiv.org/abs/2612.07984"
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
categories: ["cs.LG", "cs.CV"]
primary_category: "cs.LG"
digest_date: 2026-12-07
digest_section: "Pre-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "eaa0c733b5d8db0b65d23463b783c5192748a33be5af6a833a2e3fb6e7181e02"
arxiv_api_bytes_sha256: "8f76b939cca1c321490751d85959527811d2567b79f078730bcc47db8755fc59"
datacite_json_sha256: "3178668c6518a2126fb24ae10582fe4049e4e1bec8c6d79f971bf26cf7a2283a"
arxiv_abs_html_sha256: "0c76ece585b287bd5f17dac66f76e6ed56fd656ae614c3dbc8ede08f10241c43"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261207
digest_source: "[[syntheses/digest-20261207/SYN-ALL-TOPICS-ARXIV-DIGEST-20261207|December 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261207, metadata-only]
---

# Predicting Final Model Behavior with Function Coordinates is Feasible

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

- `Digest: December 7`; ledger line 172; section: Pre-training; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 7` paper/priority cell (verbatim): **Predicting Final Model Behavior with Function Coordinates is Feasible** · P2
- `Digest: December 7` status/evidence cell (verbatim): New; v1; targeted full text; Mon listing
- `Digest: December 7` finding cell (verbatim): Across 1,061 CLIP vision-encoder pretraining runs (over 15,500 checkpoints spanning 13 ViT configurations and three corpora), a causal EMA-smoothed non-parametric delta estimator in ImageNet-1K CLR function coordinates forecasts final predictions from 20% of training with approximately 0.5–0.7 nats mean KL divergence in matched-architecture Setting 1 (vs. 1.8–2.1 nats for the last observed checkpoint and 1.0–1.8 nats for the historical pool mean), matching the model's own checkpoint after roughly 70% of training. When forecasting held-out larger ViT-B/L/H runs from smaller models up to ViT-M on DataComp 1B in Setting 2, the estimator achieves approximately 0.7–1.1 nats at 20% of training, while derived top-1 and per-class accuracy errors are close to direct metric extrapolation with error bars extending approximately below one point after 20% of training across nearly all datasets in Setting 2. ([full text](https://arxiv.org/pdf/2612.07984v1))
- `Digest: December 7` relevance and boundary cell (verbatim): Demonstrates that pretraining runs follow sufficiently structured trajectories in output space across configurations and ViT scales to forecast per-example ImageNet-1K distributions—not just scalar accuracy—from 20% of training, enabling finer-grained early stopping and error diagnostics. Sharp boundary: validated strictly with frozen-encoder linear probes on ImageNet-1K under known normalized training durations, and individual top-1 decisions and confusion matrices remain far from the final checkpoint until late in training. ([full text](https://arxiv.org/pdf/2612.07984v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Matched-architecture KL divergence at 20% of training (Setting 1) — ~0.5–0.7 nats (vs. ~1.8–2.1 nats for last observed checkpoint) (p. 5): "In Setting 1, the delta estimator achieves approximately 0.5–0.7 nats of KL divergence after observing only 20% of a held-out run."
- Historical pool mean baseline KL divergence across evaluated settings — ~1.0–1.8 nats (p. 5): "The historical pool mean also provides a poor forecast, with approximately 1.0–1.8 nats of divergence across the evaluated settings."
- Delta estimator advantage over last observed checkpoint across training (Setting 1) — Lower KL from 10% training onward (p. 6): "The delta estimator is far below the last observed checkpoint from 10% on, meeting it only at the end of training."
- Derived top-1 and per-class accuracy error vs. direct metric extrapolation (Setting 1) — Within 1 point after 20% of training (p. 18): "Derived (per-class) accuracy from estimated function coordinates using per-metric perplexity selection achieve errors within a point compared to those achieved from estimating each metric directly, after 20% of training (Setting 1, all pretraining corpora)."

- Boundary (search pipeline): Tested only on frozen CLIP vision-encoder linear probes over ImageNet-1K classification (no generative language modeling, zero-shot CLIP text-tower predictions, or non-classification benchmarks), requires matching runs at normalized training fraction f (assuming the total training budget f = 1 is fixed and known in advance), and pages 8–16 are omitted in the provided text so per-dataset split counts and exact confusion/disagreement tables are unseen.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.07984v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.07984
- Versioned PDF: https://arxiv.org/pdf/2612.07984v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261207/arxiv/batch-03.xml` (SHA-256 `8f76b939cca1c321490751d85959527811d2567b79f078730bcc47db8755fc59`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.07984 (captured bytes SHA-256 `3178668c6518a2126fb24ae10582fe4049e4e1bec8c6d79f971bf26cf7a2283a`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261207/abs/2612.07984.html` (SHA-256 `0c76ece585b287bd5f17dac66f76e6ed56fd656ae614c3dbc8ede08f10241c43`)
- Frozen digest artifact: `attachments/arxiv-digest-20261207/digest.md` SHA-256 `eaa0c733b5d8db0b65d23463b783c5192748a33be5af6a833a2e3fb6e7181e02`
- Digest ledger line: 172

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
