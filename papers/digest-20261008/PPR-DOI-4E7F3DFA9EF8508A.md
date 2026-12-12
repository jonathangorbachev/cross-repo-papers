---
type: paper
provenance: external-literature
paper_id: PPR-DOI-4E7F3DFA9EF8508A
title: "DSReg: Provably Recovering Individual World Latents without Reconstruction"
authors: ["Yujia Zheng", "David Klindt", "Randall Balestriero", "Bernhard Schölkopf"]
year: 2026
doi: "10.48550/arxiv.2610.09457"
doi_type: arxiv-repository-doi
arxiv: "2610.09457v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.09457"
latest_url: "https://arxiv.org/abs/2610.09457"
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
categories: ["cs.LG", "cs.AI", "cs.RO", "stat.ML"]
primary_category: "cs.LG"
digest_date: October 7–8
digest_section: "HFN, Helmholtz/Hodge reasoning, and latent world models"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: true
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147"
arxiv_api_bytes_sha256: "ac1af7c563111da866add2651f1c7177d97f8e43111bd1417c071676787fa8c3"
datacite_json_sha256: "4176ce5a74a8422b2fe2ac1644a0f7058d1ae6281353d240ee4477c887368e70"
arxiv_abs_html_sha256: "5e1d88229274ca9bf720323f487dc25580dd4aee57bfbbb2db6dc7bd7760a815"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261008
digest_source: "[[syntheses/digest-20261008/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007-20261008|October 7–8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261008, metadata-only]
---

# DSReg: Provably Recovering Individual World Latents without Reconstruction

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

- `Digest: October 7–8`; ledger line 300; section: HFN, Helmholtz/Hodge reasoning, and latent world models; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: true
- `Digest: October 7–8` paper/priority cell (verbatim): **DSReg: Provably Recovering Individual World Latents without Reconstruction** · P1 †
- `Digest: October 7–8` status/evidence cell (verbatim): New; v1; targeted full text; Thu listing
- `Digest: October 7–8` finding cell (verbatim): DSReg provably recovers individual world latents up to signed permutation with no reconstruction or decoder under Structural Diversity; on Gaussian 3DShapes it lifts latent MCC from 0.640 +/- 0.041 (LeJEPA, no rotation) to 0.921 +/- 0.005, and the estimator reaches latent dimension d = 8192 on one 48 GB GPU. Recovery is at ceiling wherever Structural Diversity holds and fails only with identical footprints. ([full text](https://arxiv.org/pdf/2610.09457v1))
- `Digest: October 7–8` relevance and boundary cell (verbatim): A direct JEPA-theory extension for 9D's HFN program with an actionable post-hoc estimator, but recovery is guaranteed only under LeJEPA's Gaussian premises and no closed-loop benefit is demonstrated. ([full text](https://arxiv.org/pdf/2610.09457v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Component-wise recovery without reconstruction (Theorem 2) — signed permutation (p. 2): "Under
Structural Diversity, which asks only that different latents leave distinct dependency footprints on
observations, together with a standard faithfulness condition, each latent variable of the world is identified up to signed permutation."
- Structural Diversity is strictly weaker than prior conditions (Proposition 1) — strictly weaker (p. 6): "each of the following conditions implies Structural Diversity (Assumption 1), and none
of the converse implications holds:"
- DSReg is near ceiling wherever Structural Diversity holds — twenty runs (p. 8): "(solid) is near ceiling at every N , twenty runs. LeJEPA (dashed) stays mixed."
- Estimator scale — 8192 (p. 7): "The full estimated procedure reaches d = 8192 on one 48 GB GPU, with samples to
106 and observed dimensions to 217 leaving the per-step cost essentially flat."
- Schedule ablation on Gaussian 3DShapes (Latent MCC) — 0.921 ± 0.005 (p. 31): "0.640 ± 0.041
0.906 ± 0.014
0.922 ± 0.005
0.921 ± 0.005"
- Scope limitation — a physical robot (p. 9): "The clearest limitation is scope: our benchmarks are simulated or rendered, and DSReg has not yet
been tested on a physical robot."

- Boundary (search pipeline): Does not establish that individual-latent recovery improves any closed-loop policy or robot behaviour, and every guarantee inherits LeJEPA's Gaussian, stationary, independent-latent premises; all experiments are simulated or rendered, so no result transfers to physical robot data yet.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2610.09457v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2610.09457
- Versioned PDF: https://arxiv.org/pdf/2610.09457v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-14.xml` (SHA-256 `ac1af7c563111da866add2651f1c7177d97f8e43111bd1417c071676787fa8c3`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.09457 (captured bytes SHA-256 `4176ce5a74a8422b2fe2ac1644a0f7058d1ae6281353d240ee4477c887368e70`)
- Frozen digest artifact: `attachments/arxiv-digest-20261008/digest.md` SHA-256 `0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147`
- Digest ledger line: 300

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

