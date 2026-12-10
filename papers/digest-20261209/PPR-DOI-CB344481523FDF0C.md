---
type: paper
provenance: external-literature
paper_id: PPR-DOI-CB344481523FDF0C
title: "Discovering Circuits by Factorizing Weight-Activation Products"
authors: ["Johannes Bertram", "Luciano Dyballa"]
year: 2026
doi: "10.48550/arxiv.2612.13196"
doi_type: arxiv-repository-doi
arxiv: "2612.13196v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.13196"
latest_url: "https://arxiv.org/abs/2612.13196"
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
categories: ["cs.AI", "cs.LG"]
primary_category: "cs.AI"
digest_date: 2026-12-09
digest_section: "Mechanistic interpretability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e"
arxiv_api_bytes_sha256: "d8ac1822451a527f4b4a34c03cd11ad37626e88dba6ee6dff29bab0df30af9dc"
datacite_json_sha256: "5e82f667b306eb1f3ad1f33b2fe05014030ad21e185f619cbdd10c23668a9227"
arxiv_abs_html_sha256: "60ff275b2ba25baff934f46ad761e1557494b46b613f39c5879ec11f5cfb0fa0"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261209
digest_source: "[[syntheses/digest-20261209/SYN-ALL-TOPICS-ARXIV-DIGEST-20261209|December 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261209, metadata-only]
---

# Discovering Circuits by Factorizing Weight-Activation Products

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

- `Digest: December 9`; ledger line 194; section: Mechanistic interpretability; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 9` paper/priority cell (verbatim): **Discovering Circuits by Factorizing Weight-Activation Products** · P1
- `Digest: December 9` status/evidence cell (verbatim): New; v1; targeted full text; Wed listing
- `Digest: December 9` finding cell (verbatim): Bertram and Dyballa report that Backward Factor Tracing recovers class- and subgroup-selective circuits across all five models: pruning 5% of input-layer weights ranked by the 0-selective factor in the 8×4×2 even/odd MNIST MLP costs 40 pp on 0s vs. 4 pp on 4s (comparable to digit-supervised attribution at 42 and 8 pp), and pruning 2% of conv4 weights by the CIFAR-10 ship left-diagonal sub-circuit costs 23 pp on left-oriented vs. 2 pp on right-oriented held-out ships (reversing to 4 and 18 pp when mirrored). On pretrained ImageNet SqueezeNet, unsupervised output factors align with eight untrained super-categories (the frozen tree names the category on 71.1% of 1,356 held-out images vs. 76.5% for network predictions), and two-level factor fingerprints achieve higher cosine silhouette than penultimate activations on CIFAR-10 CNN (0.67 vs. 0.36) and ImageNet SqueezeNet (0.43 vs. 0.21) while beating rank-matched activation-only NMF across all five models (one-sided Wilcoxon p = 0.031). ([full text](https://arxiv.org/pdf/2612.13196v1))
- `Digest: December 9` relevance and boundary cell (verbatim): Shows that factorizing pre-sum weight-activation products uncovers latent sub-circuits (untrained digit strokes, object orientations, ImageNet super-categories) and beats activation-only NMF on class separability across all five models. Bounded to small vision networks and a 1-block TinyViT, with non-selective global collapse when pruning ImageNet SqueezeNet circuits and unverified scaling to deep residual transformers or large language models. ([full text](https://arxiv.org/pdf/2612.13196v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Pruning 5% of input-layer weights ranked by the 0-selective factor selectively degrades digit 0 over digit 4 in the 8×4×2 MLP — 40 pp on 0s vs. 4 pp on 4s (p. 4): "pruning 5% of the input-layer weights ranked by the 0-selective factors costs 40 percentage points (pp) of accuracy on 0s and 4 pp on 4s"
- Pruning 2% of conv4 weights ranked by the CIFAR-10 ship left-diagonal sub-circuit selectively degrades left-oriented ships and reverses when mirrored — 23 pp vs. 2 pp (mirrored: 4 and 18 pp) (p. 5): "Pruning 2% of conv4 weights ranked by the ship’s left-diagonal sub-circuit costs 23 pp on left- and 2 pp on right-oriented held-out ships, and 2 pp on the other classes; on the mirrored images the effect reverses (4 and 18 pp; Fig. 3b)."
- On 1,356 held-out ImageNet validation images, the frozen SqueezeNet BFT tree names the untrained super-category at 71.1% vs. 76.5% for network predictions — 71.1% vs. 76.5% (chance 12.5%) (p. 5): "On 1,356 held-out validation images, with no confidence filter, the frozen tree names the category for 71.1%, against 76.5% for the network’s own predictions (93.9% on the traced images, chance 12.5%)."
- Factor fingerprints outperform penultimate activations on cosine silhouette for both CIFAR-10 CNN and ImageNet SqueezeNet — 0.67 vs. 0.36 (CIFAR-10); 0.43 vs. 0.21 (ImageNet) (p. 6): "On both convolutional models it is also more class-separable than the network’s penultimate activations, each compared at its native dimension (cosine silhouette 0.67 against 0.36 on CIFAR-10, 0.43 against 0.21 on ImageNet)."

- Boundary (search pipeline): Evaluated only on small vision MLPs/CNNs and a single-block TinyViT (no LLMs or deep multi-block transformers), only excitatory (positive) arbor factors are traced backward while inhibitory factors are excluded from recursion and fingerprints, and seed counts or spread are omitted for the larger CIFAR-10 CNN and SqueezeNet traces.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.13196v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.13196
- Versioned PDF: https://arxiv.org/pdf/2612.13196v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261209/arxiv/batch-02.xml` (SHA-256 `d8ac1822451a527f4b4a34c03cd11ad37626e88dba6ee6dff29bab0df30af9dc`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.13196 (captured bytes SHA-256 `5e82f667b306eb1f3ad1f33b2fe05014030ad21e185f619cbdd10c23668a9227`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261209/abs/2612.13196.html` (SHA-256 `60ff275b2ba25baff934f46ad761e1557494b46b613f39c5879ec11f5cfb0fa0`)
- Frozen digest artifact: `attachments/arxiv-digest-20261209/digest.md` SHA-256 `d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e`
- Digest ledger line: 194

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
