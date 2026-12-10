---
type: paper
provenance: external-literature
paper_id: PPR-DOI-EB5C13FBA5EBBAC2
title: "What Can Activation Patching Actually Establish? Reachable-State Geometry and the Limits of Mechanistic Evidence"
authors: ["Ankush Kadu", "Ananth Kalyanasundaram", "Aswanth Krishnan"]
year: 2026
doi: "10.48550/arxiv.2611.39166"
doi_type: arxiv-repository-doi
arxiv: "2611.39166v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.39166"
latest_url: "https://arxiv.org/abs/2611.39166"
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
digest_date: 2026-12-03
digest_section: "Mechanistic interpretability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "58574fb130ca17e8560f3b6eaff47672acd92ea07d090e452e16fb39a65ef41b"
datacite_json_sha256: "f9ebf9196a22dcc645ec63e6cc958728732923ad0c0ce5d7505dee01d4a3eac0"
arxiv_abs_html_sha256: "ee3a4b3736df49d625c5bfd68714bd0759a48623dd3d95abde07ffab6062f7d1"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# What Can Activation Patching Actually Establish? Reachable-State Geometry and the Limits of Mechanistic Evidence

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

- `Digest: November 30–December 3`; ledger line 317; section: Mechanistic interpretability; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **What Can Activation Patching Actually Establish? Reachable-State Geometry and the Limits of Mechanistic Evidence** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: November 30–December 3` finding cell (verbatim): The authors prove that single-site patching blindness begins at degree 2 on idealised affine edges (missing 30.0% of cubic hypothesis dimensions with two sites and 71.4% with five) and degree 5 on RMSNorm/LayerNorm slices, versus infinity on two-key softmax and sigmoid-gated linear-attention slices. Across 185 screened captures in GPT-2 small, Qwen3-8B, and Qwen3.5-9B, the edge-predicted interaction has held-out joint-to-single-site mean-square energy ratio above ten in 171/185 captures (exceeding the 95th percentile of 200 random directions in 180/185), while on GPT-2 small IOI S-Inhibition to Name Mover pairs with forced Name Mover output, the transport-contrast RMS has an exploratory median of 2.62% of typical effect (0.00709 logits across 31 captures) and meets both preregistered smallness criteria in 8/8 templates (0.519–0.882% of B-arm swing) while the overall result remains exploratory due to a floor-limited control check. ([full text](https://arxiv.org/pdf/2611.39166v1))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Provides a readout-free algebraic test of what patching experiments can identify, showing why single-site cubic fits on GPT-2 small IOI fail at joint corners (median held-out R2 of −439 vs. 0.70 for an additive-only refit across ten donor partitions; 7.45 vs. 0.010 logits predicting zero for RMS error in predicting T_C on the first donor partition). Bounded to forced-output replacement rather than query-mediated recomputation, post hoc 185-capture screening (joint readout sd >= 0.15), and an unresolved control comparison where only 111/268 layer 0–3 controls cleared ten times the float32 floor versus 281/281 published captures. ([full text](https://arxiv.org/pdf/2611.39166v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- On idealised affine edges, single-site patching misses an increasing share of the cubic hypothesis class as site count grows. — 30.0% (2 sites), 71.4% (5 sites) (p. 5): "At degree 3 the blind space takes up 30.0% of the class’s dimensions with two sites and 71.4% with five."
- Across 185 screened captures in GPT-2 small, Qwen3-8B, and Qwen3.5-9B, the edge-predicted interaction is over ten times more visible under joint than single-site patching in most runs. — 171/185 (>10x), 180/185 (>95th pct) (p. 1): "the interaction predicted by the connection was over ten times more visible, in mean square, under joint patching (both sites at once) than under single-site patching in 171/185 runs, and this advantage beat that of 95% of random directions in 180/185."
- In exploratory GPT-2 small IOI captures, the Name Mover effect changes by a small median RMS when S-Inhibition changes with Name Mover output forced, though single-site cubic fits fail to predict it. — 0.00709 logits (0.427% swing, 2.62% typical) (p. 7): "The median RMS is 0.00709 logits. Dividing by each capture’s own swing or typical effect gives median percentages of 0.427% and 2.62%."
- In the preregistered replication across 8 IOI templates, both absolute (< 0.10 logits) and relative (< 1% swing) smallness criteria passed in all 8 templates, while control comparisons remained floor-limited. — 8/8 templates (0.00673–0.0181 logits; 0.519–0.882%) (p. 29): "H1abs passed: Vt < 0.10 logits was required in at least 7 of 8 templates and observed in 8/8 (median 0.0128; range 0.00673–0.0181). H1rel passed: Vtrel < 1% was required in at least 7 of 8 and observed in 8/8 (median 0.629%; range 0.519–0.882%)."

- Boundary (search pipeline): Preregistered control comparison (H2) failed its floor gate because 157/268 control captures did not exceed ten times the float32 re-execution noise floor, leaving the transport finding exploratory overall and confounded by layer depth (controls in layers 0-3 vs S-Inhibition in layers 7-8). Individual screened published captures reached up to 6.86% of B-arm swing (90th percentile 1.85%) and exploratory maxima up to 17.4% of typical effect (up to ~0.30 logits), so small RMS does not rule out larger single-state departures. The 185-capture geometry analysis is post hoc and uses one-dimensional unembedding charts.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.39166v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.39166
- Versioned PDF: https://arxiv.org/pdf/2611.39166v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-12.xml` (SHA-256 `58574fb130ca17e8560f3b6eaff47672acd92ea07d090e452e16fb39a65ef41b`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.39166 (captured bytes SHA-256 `f9ebf9196a22dcc645ec63e6cc958728732923ad0c0ce5d7505dee01d4a3eac0`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.39166.html` (SHA-256 `ee3a4b3736df49d625c5bfd68714bd0759a48623dd3d95abde07ffab6062f7d1`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 317

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
