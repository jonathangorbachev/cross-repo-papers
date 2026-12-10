---
type: paper
provenance: external-literature
paper_id: PPR-DOI-CB99F1BBC4264196
title: "The PFAD Not Taken: Characterizing Polysemanticity via Feature Affine Decomposition"
authors: ["Kirill Bykov", "María A. Bravo", "Laura Kopf", "Zeynep Akata"]
year: 2026
doi: "10.48550/arxiv.2612.12690"
doi_type: arxiv-repository-doi
arxiv: "2612.12690v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.12690"
latest_url: "https://arxiv.org/abs/2612.12690"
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
digest_date: 2026-12-09
digest_section: "Mechanistic interpretability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e"
arxiv_api_bytes_sha256: "d8ac1822451a527f4b4a34c03cd11ad37626e88dba6ee6dff29bab0df30af9dc"
datacite_json_sha256: "956e419000ce1779d9a6526596a7a54960ee4d335f222b8377b5f042d6405d5c"
arxiv_abs_html_sha256: "ab3db7a89ad10a996ed11756bb23be8b06fbc426f11cae3cc7be7264ff49d3c4"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261209
digest_source: "[[syntheses/digest-20261209/SYN-ALL-TOPICS-ARXIV-DIGEST-20261209|December 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261209, metadata-only]
---

# The PFAD Not Taken: Characterizing Polysemanticity via Feature Affine Decomposition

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

- `Digest: December 9`; ledger line 200; section: Mechanistic interpretability; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 9` paper/priority cell (verbatim): **The PFAD Not Taken: Characterizing Polysemanticity via Feature Affine Decomposition** · P2
- `Digest: December 9` status/evidence cell (verbatim): New; v1; targeted full text; Wed listing
- `Digest: December 9` finding cell (verbatim): The authors report that PFAD decomposes scalar vision-neuron activations into hard-routed affine experts in SigLIP2 space, reaching CoSy best-expert AUCs of 0.94 on ResNet18, 0.96 on ResNet50, 0.89 on ViT-B/16, 0.95 on DINO ViT-S/8, and 0.92 on Places365 ResNet50 (vs. 0.78 for CLIP-Dissect on ViT-B/16 and 0.73 for INVERT on DINO ViT-S/8), while recovering a moderate-activation synthetic component absent from top-100 examples at 0.633 and 0.434 recall (vs. 0.398 and 0.047 for the strongest clustering baselines). Across 200 real neurons, monosemanticity gains on embedding similarity, Mono, and Clarity persist at +0.043, +0.034, and +0.021 in independent InceptionV3 pool3 features, and synthetic EDR correlates at 1.0 Spearman across group means with component count for τ ≥ 0.6. ([full text](https://arxiv.org/pdf/2612.12690v1))
- `Digest: December 9` relevance and boundary cell (verbatim): Relevant to mechanistic interpretability and feature-description audits because it operationalizes polysemanticity as functional heterogeneity across moderate as well as extreme activations, exposing coherent secondary regimes missed by top-activating image inspection. Sharp boundaries: routing is oracle-conditioned on the observed activation rather than input-only predictive, EDR depends on the reference embedding (mean pairwise Spearman rank correlation 0.398 across four text-aligned VLMs on 200 neurons, with mean EDR 1.320-1.524 vs. 2.531 for DINOv2), Table 1 and Table 2 compare variable-count best-expert scores against fixed-count baselines, and no causal ablation or non-vision/SAE evaluation is performed. ([full text](https://arxiv.org/pdf/2612.12690v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- PFAD partially recovers synthetic hidden components absent from the top-100 training examples where top-activation clustering fails. — 0.633 and 0.434 recall vs. 0.398 and 0.047 baseline (p. 7): "PFAD achieves hidden-component recall of 0.633 and 0.434, compared with 0.398 and 0.047 for the strongest clustering baseline in each setting (Appendix D.1, Table 7)."
- In controlled synthetic composites across J in {1, ..., 5}, mean EDR tracks component cardinality monotonically for thresholds tau >= 0.6. — Spearman correlation 1.0 across five group means (p. 7): "Figure 3 (right) shows that mean EDR increases monotonically with J for τ ≥ 0.6, giving a Spearman correlation of 1.0 across the five group means."
- Using best-expert CoSy evaluation, PFAD matches or outperforms single-description neuron labelers across CNN and ViT models while avoiding drops on ViT-B/16 and DINO ViT-S/8. — 0.89-0.96 AUC (within 0.005 of best in 4/5 settings) (p. 8): "PFAD is the only method within 0.005 of the best AUC in four of five settings and achieves the top AUC and MAD on ViT-B/16. In contrast, CLIP-Dissect drops to 0.78 on ViT-B/16 and INVERT to 0.73 on DINO ViT-S/8."
- On 200 real neurons, validation R^2 is stable across five reference spaces, but neuron EDR rankings show moderate-to-low agreement across four VLMs. — R2 0.702-0.728; pairwise VLM Spearman 0.398 (p. 8): "Validation fidelity remains similar across embeddings (R2 between 0.702 and 0.728), while the mean pairwise Spearman correlation of neuron rankings across the four VLMs is 0.398."

- Boundary (search pipeline): Table 1 compares the maximum CoSy score across PFAD's experts against single-label baselines and Table 2 compares variable expert counts against fixed 2- or 5-explanation baselines, which favors best-case coverage; middle appendix pages (pages 11-29) were omitted from the visible excerpt so exact per-setting ablations in Appendices A-F could not be checked; Win Rate is inconclusive and MS slightly decreases in independent InceptionV3 evaluation; no causal ablation tests whether recovered experts drive model predictions.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.12690v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.12690
- Versioned PDF: https://arxiv.org/pdf/2612.12690v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261209/arxiv/batch-02.xml` (SHA-256 `d8ac1822451a527f4b4a34c03cd11ad37626e88dba6ee6dff29bab0df30af9dc`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.12690 (captured bytes SHA-256 `956e419000ce1779d9a6526596a7a54960ee4d335f222b8377b5f042d6405d5c`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261209/abs/2612.12690.html` (SHA-256 `ab3db7a89ad10a996ed11756bb23be8b06fbc426f11cae3cc7be7264ff49d3c4`)
- Frozen digest artifact: `attachments/arxiv-digest-20261209/digest.md` SHA-256 `d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e`
- Digest ledger line: 200

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
