---
type: paper
provenance: external-literature
paper_id: PPR-DOI-F90CF57A195E7C76
title: "Sparse Importance Is Not a Sparse Decomposition: A Routing-Consistency Check for Parameter Decomposition"
authors: ["Knud Rasmus Sønderbek", "Danial Namazifard", "Lukas Galke Poech"]
year: 2026
doi: "10.48550/arxiv.2612.00458"
doi_type: arxiv-repository-doi
arxiv: "2612.00458v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.00458"
latest_url: "https://arxiv.org/abs/2612.00458"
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
digest_date: 2026-12-03
digest_section: "Mechanistic interpretability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "72a73fff9a56364ae3747c6ec18f0352a39d31591ac385f1c13407531c30996b"
datacite_json_sha256: "585eb3c129142241465f750f2e4c554c0193291985f0f002c415369f9947d438"
arxiv_abs_html_sha256: "836c310d26ff3c226bc59ec4f1861fbd065c4de2445f585c4a6ec1d85c8b653d"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Sparse Importance Is Not a Sparse Decomposition: A Routing-Consistency Check for Parameter Decomposition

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

- `Digest: November 30–December 3`; ledger line 329; section: Mechanistic interpretability; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Sparse Importance Is Not a Sparse Decomposition: A Routing-Consistency Check for Parameter Decomposition** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; targeted full text; Wed listing
- `Digest: November 30–December 3` finding cell (verbatim): Across 81 decompositions (median faithfulness loss below 4 · 10−5) on TMS, Compressed Computation, and the Toy Model of Geometry (K = 3 triangles in R2, dhidden = 150), the authors report that RSPD produces near one-hot importance assignments (sparsest at β3 = 10−3) over weights that remain distributed and funnel through one output subcomponent, whereas SPD at β3 = 10−5 keeps importance and routing aligned. On independent TMS40-10 (seed 67), SPD achieves MMCS 1.00 (ML2R 1.055 ± 0.045) and SPD + attention recovers MMCS 0.999 ± 0.002 versus RSPD's 0.824 ± 0.090 (ML2R 0.566 ± 0.489), while sweeping rank from 1 to 8 on Geometry entangles multiple simplices into fewer subcomponents rather than isolating each simplex. ([full text](https://arxiv.org/pdf/2612.00458v1))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Critical falsification check for weight-based mechanistic interpretability: shows that sparse causal importance masks can be satisfied inside the gating objective without reorganizing the underlying weights, and supplies a weight-only cross-layer coupling matrix Ψc′,c alongside read/write checks for MLP blocks. Strictly limited to toy models using a single seed (seed 67 on TMS) and visual inspection rather than an automated scalar metric, with Ψ inapplicable to tied-weight autoencoders, residual streams, or attention blocks. ([full text](https://arxiv.org/pdf/2612.00458v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- On TMS40-10 with independent inputs, restoring SPD's sigmoid in the relational transformer block (SPD + attention) recovers MMCS alignment lost by RSPD's Softmax-entropy objective. — 0.999 vs. 0.824 MMCS (p. 2): "Restoring SPD’s sigmoid inside the relational architecture recovers the lost alignment (MMCS 0.999 vs. 0.824 on TMS40-10 ), locating the cause in the normalized objective."
- In paired TMS40-10, the target autoencoder collapses each co-occurring input pair onto a single hidden direction, allowing rank-one subcomponents to suffice. — 0.999 ± 0.010 vs. 0.053 ± 0.223 (p. 6): "(within-group cosine 0.999 ± 0.010 vs. 0.053 ± 0.223 across groups), so a single rank-one subcomponent suffices (Table 3)."
- On paired TMS40-10, SPD + attention outperforms both SPD and RSPD in magnitude recovery with much lower variance across input columns. — MMCS = 0.9997, ML2R = 1.035 ± 0.001 (p. 6): "The intermediate variant is the strongest (MMCS = 0.9997, ML2R = 1.035 ± 0.001) at far lower variance than SPD: the relational architecture with a sigmoid helps here, further implicating the Softmax–entropy objective."
- All 81 decompositions closely reconstruct target weights and outputs despite producing sharply different weight-level routing under SPD versus RSPD. — median faithfulness loss below 4 · 10−5 across 81 decompositions (p. 8): "All 81 decompositions reproduce the target weights and outputs closely (median faithfulness loss below 4 · 10−5 ), yet SPD and RSPD produce very different internal structures."

- Boundary (search pipeline): TMS evaluations use a single random seed (seed 67), with reported uncertainties reflecting variance across the din input columns rather than across training seeds. Geometry and Compressed Computation routing consistency are evaluated qualitatively via heatmaps and diagrams without quantitative summary metrics, rank sweeps are tested at only one β3 per method (10−5 for SPD, 10−3 for RSPD), and pages 10–14 (Appendix A and end of Section 6) are omitted in the provided excerpt.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.00458v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.00458
- Versioned PDF: https://arxiv.org/pdf/2612.00458v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-17.xml` (SHA-256 `72a73fff9a56364ae3747c6ec18f0352a39d31591ac385f1c13407531c30996b`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.00458 (captured bytes SHA-256 `585eb3c129142241465f750f2e4c554c0193291985f0f002c415369f9947d438`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2612.00458.html` (SHA-256 `836c310d26ff3c226bc59ec4f1861fbd065c4de2445f585c4a6ec1d85c8b653d`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 329

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
