---
type: paper
provenance: external-literature
paper_id: PPR-DOI-B00336EE0E9A9B63
title: "How Many Candidates Does a One-Step World Model Need? A Random-Codebook Account of Nearest-of-m Training on Frozen DINO Tokens"
authors: ["Yong Hwi Song", "Keon Myung Lee"]
year: 2026
doi: "10.48550/arxiv.2611.11887"
doi_type: arxiv-repository-doi
arxiv: "2611.11887v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.11887"
latest_url: "https://arxiv.org/abs/2611.11887"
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
categories: ["cs.LG", "cs.CV", "cs.RO"]
primary_category: "cs.LG"
digest_date: 2026-11-10
digest_section: "Persistent memory, embodied intelligence, and benchmarks"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "23e85d9a5fbb72cbdd705283a93db5a72f5445f82f46ffe2036edc41220660a3"
datacite_json_sha256: "dc35a4302838e97a30c8a9089fb30003bbe5f0c39ce9bc23351b8762762e4f0c"
arxiv_abs_html_sha256: "467a015c8d08dd12363a95faed4b75894ec2008c3770f02f62c399fd2d9324bc"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# How Many Candidates Does a One-Step World Model Need? A Random-Codebook Account of Nearest-of-m Training on Frozen DINO Tokens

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

- `Digest: November 10`; ledger line 269; section: Persistent memory, embodied intelligence, and benchmarks; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **How Many Candidates Does a One-Step World Model Need? A Random-Codebook Account of Nearest-of-m Training on Frozen DINO Tokens** · P2
- `Digest: November 10` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: November 10` finding cell (verbatim): On A2-div (8M models, three seeds) nearest-of-m with m=16 covers 0.93 of the enumerated modes against 0.79 for 50-step flow matching and 0.28 for the energy-score generator at m=16, at 3.3 versus 107 ms per predicted step, while the energy-score generator memorizes the realized outcome (index 0.87 at m=8, 0.97 at m=16 against chance 0.25) where nearest-of-m at m=16 reaches 0.29. Excess memorization fits the codebook miss distortion I(m, K) with RMSE 0.031 against 0.068 for the miss probability, and on the branch-risk task a one-push pit probability of 0.36 against a true 0.33 comes with 55% success versus 56% for regression. ([full text](https://arxiv.org/pdf/2611.11887v1))
- `Digest: November 10` relevance and boundary cell (verbatim): For a 9D learner the codebook identity is a predictive criterion rather than a description: the miss distortion I(m) sets when a one-step latent predictor can afford to store a realized outcome, which separates a context that teaches from one that is merely repeated and gives a computable rule for the candidate budget. The evidence is confined to synthetic and simulated futures plus BAIR with 8M-21M models, the planning result is negative rather than a demonstration that risk estimates cannot be used, and the ablations rest on a single seed. ([full text](https://arxiv.org/pdf/2611.11887v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Nearest-of-m with m=16 covers more of the enumerated futures than 50-step flow matching on the non-repeating A2-div benchmark — coverage 0.93 of enumerated modes (precision 0.82) versus 0.79 (precision 0.51) for FM-50, against an ideal-sampler ceiling of 0.99; 8M models, 12k steps, three seeds (p. 7): "IMLE-WM with m=16 covers 0.93 of the enumerated modes, against an ideal-sampler ceiling of 0.99, with precision 0.82"
- Excess memorization collapses onto the codebook miss distortion I(m, K) rather than the miss probability — one-variable linear-fit RMSE 0.031 in I(m, K), versus 0.068 in (1 - 1/K)^m and 0.065 in e^(-m/K); the linear relation holds for I below about 0.25 and saturates above it (p. 9): "a one-variable linear fit on all points except the extrapolated one has an RMSE of 0.031 in I(m, K), against 0.068 in (1 − 1/K)m and 0.065 in e"
- A strictly proper energy-score generator memorizes the realized outcome in non-repeating contexts at every budget, where nearest-of-m at m=16 does not — memorization index 0.87 at m=8 and 0.97 at m=16 against chance 0.25; nearest-of-m reaches 0.75 at m=4 and 0.29 at m=16 (p. 9): "Trained on A2-div with the IMLE-WM generator unchanged, it does (Table 2; Table 16 in Appendix F.3): the index reaches 0.87 at m=8 and 0.97 at m=16 (chance 0.25)"
- Per-step matching on self-rollouts cuts long-horizon error on the stochastic Push-T variant at an equal training budget — h=16 recall error 43.7 to 29.3 px, hierarchical bootstrap difference -14.3 [-19.1, -9.9] px, precision error down 41%; 21M models, H=4, three seeds (p. 11): "Per-step matching with H=4 reduces the h=16 recall error on stochastic Push-T from 43.7 ± 0.9 to 29.3 ± 2.8 px (hierarchical bootstrap: −14.3 [−19.1, −9.9] px) and the precision error by 41%"
- On the branch-risk task the model estimates the pit risk accurately but plans no better than regression, and the worse-calibrated FM-2 planner succeeds most often — one-push pit probability 0.36 against a true 0.33; success 55% (IMLE-WM) versus 56% (regression) and 67% (FM-2), oracle 76%; pit rate 31% versus 24% (p. 12): "Yet the IMLE-WM planner succeeds no more often than the regression planner (55% vs. 56%) and falls into the pit more often (31% vs. 24%), while the FM-2 planner, with the worst risk estimates, succeeds most often (67%; the oracle planner reaches 76%)"
- On real robot video the samples are under-dispersed even though the model is the most accurate one-step predictor — best-of-16 token error 0.527 at h=16 versus 0.843 for FM-50 and manifold distance 1.30 versus 1.78, but Frechet distance 2.09 versus 1.38 and kNN recall 0.15 versus 0.84 (p. 11): "IMLE-WM is the most accurate model there (best-of-16 token error 0.527 at h=16 against 0.843 for FM-50; manifold distance 1.30, like regression, against 1.78) but loses clearly on distribution metrics (Fréchet distance 2.09 vs. 1.38 and kNN recall 0.15 vs. 0.84 for FM-50"

- Boundary (search pipeline): Does not establish that nearest-of-m matching beats flow matching at the scale of published feature-space world models (its joint FM-50 reaches 12.6 px where FlowWM reports 4.31 px with eight times the data), nor that better mode coverage or accurate risk estimates improve planning, which did not improve on either task. Does not explain the under-dispersion on real video: the isotropic model needs one fitted parameter whose independent estimate (participation ratio about 1,030) fails by a factor of five, and the post-hoc analysis of context-specific directions could not be tested quantitatively with a single true future per context.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.11887v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.11887
- Versioned PDF: https://arxiv.org/pdf/2611.11887v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-24.xml` (SHA-256 `23e85d9a5fbb72cbdd705283a93db5a72f5445f82f46ffe2036edc41220660a3`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.11887 (captured bytes SHA-256 `dc35a4302838e97a30c8a9089fb30003bbe5f0c39ce9bc23351b8762762e4f0c`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 269

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

