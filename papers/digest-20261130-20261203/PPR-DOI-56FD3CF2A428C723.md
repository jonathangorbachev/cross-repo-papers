---
type: paper
provenance: external-literature
paper_id: PPR-DOI-56FD3CF2A428C723
title: "Scaling Laws for LLM Memory Sparsity"
authors: ["Maciej Stefaniak", "Romain Lepert", "Mart Van Baalen", "Rob Hesselink", "Paul N. Whatmough", "Babak Ehteshami Bejnordi"]
year: 2026
doi: "10.48550/arxiv.2611.37471"
doi_type: arxiv-repository-doi
arxiv: "2611.37471v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.37471"
latest_url: "https://arxiv.org/abs/2611.37471"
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
digest_section: "Pre-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "8168b62f4670128e4f4d7d5a841f95d807aca9f2f5ee5b718b983f559e0608c0"
datacite_json_sha256: "85fd9372baf3095547eca3f0aa6585936979a44c7b33717433a24f056b8ee98b"
arxiv_abs_html_sha256: "4ca7d9d1344a9e4cc844b1d24d38918070a9c7d96bd95a7661ae506554a819cc"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Scaling Laws for LLM Memory Sparsity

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

- `Digest: November 30–December 3`; ledger line 104; section: Pre-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Scaling Laws for LLM Memory Sparsity** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; targeted full text; Mon listing
- `Digest: November 30–December 3` finding cell (verbatim): Across 421 training endpoints from 44 configurations (active parameters up to 2.0B, training budgets up to 128B tokens, PKM capacity up to 21.9B, MoE up to 6.4B), the authors fit a nine-coefficient L(N, D, M) law showing PKM achieves lowest predicted loss when capacity is abundant relative to compute, MoE wins in an intermediate regime, dense Transformers win when compute is abundant, and pooling PKM with MoE degrades MoE held-out RMSE by 1.35–2.05 times across all LLLO10–LLLO50 splits. Along an H100-calibrated coupled scaling path with 100B operational tokens per unit scale n, PKM maintains lower predicted loss than MoE (in 97% of endpoint bootstrap draws at n = 16 and 83% at n = 128) at higher optimal total-to-active ratio (35 to 160 vs. 33 to 84 for MoE), while a mobile flash-bound roofline model estimates a 7.61× to 30.45× PKM throughput speedup over MoE at window W = 512 across T/N = 8, 16, 32. ([full text](https://arxiv.org/pdf/2611.37471v1))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Establishes a quantitative resource-allocation framework for sparse parametric memory vs. MoE and dense Transformers, showing how capacity-to-compute ratios, operational inference budgets, and storage hierarchy costs invert architecture rankings and optimal sparsity. Sharp boundary: training fits cover only DCLM-Edu up to 2.0B active parameters with sparse models capped at 34% active fraction for PKM and 56% for MoE (making the overtrained >1000 tokens/parameter regime unstable at 0.60 agreement), STEM memory was not varied independently, and both the C ≈ 6ND training proxy and the 7.61×–30.45× mobile flash speedups (3.3B PKM vs. 3.93B MoE) are analytical or roofline estimates without end-to-end hardware validation. ([full text](https://arxiv.org/pdf/2611.37471v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Experimental dataset scope across four architectures — 421 endpoints, 44 configs, N<=2.0B, D<=128B (p. 4): "The fitting dataset comprises 421 measured endpoints from 44 model configurations (192 PKM, 124 MoE, 57 dense, and 48 STEM endpoints). Active non-embedding parameters reach 2.0B, and training budgets reach 128B tokens."
- Joint PKM-MoE fit degrades MoE held-out prediction under matched LLLO splits — 1.35–2.05x higher MoE RMSE (p. 6): "All five refits converge and pass the endpoint-identity and train–test separation checks, and the joint law’s RMSE is 1.35–2.05 times higher in every split. Pooling thus degrades MoE prediction under matched evaluation"
- PKM optimal total-to-active expansion ratio along H100-calibrated coupled scaling path exceeds MoE — PKM 35 to 160 vs. MoE 33 to 84 (p. 8): "Figure 4b shows that the optimal ratio T (n)/Nopt (T (n), C(n)) increases with n and is consistently higher for PKM (35 to 160) than for MoE (33 to 84)."
- Modeled mobile inference throughput speedup of PKM over MoE at W=512 across expansion ratios — 7.61× (T/N=8), 15.23× (T/N=16), 30.45× (T/N=32) (p. 42): "At W =512, the modeled PKM speedups over MoE are 7.61×, 15.23×, and 30.45× for T /N =8, 16, and 32, respectively."

- Boundary (search pipeline): STEM memory capacity was not varied independently of backbone size, preventing three-variable L(N, D, M) fitting for STEM; mobile inference comparison is only approximately matched in active parameters (3.3B PKM vs. 3.93B MoE) and uses an analytical roofline rather than device execution; middle appendix pages (10–40) with full hyperparameters and candidate tables are omitted from the excerpt; under lineage-level bootstrap resampling (only 4–20 lineages per family), PKM's win rate over MoE at n = 128 drops from 83% to 69% and boundary stability drops from 94% to 80%.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.37471v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.37471
- Versioned PDF: https://arxiv.org/pdf/2611.37471v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-09.xml` (SHA-256 `8168b62f4670128e4f4d7d5a841f95d807aca9f2f5ee5b718b983f559e0608c0`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.37471 (captured bytes SHA-256 `85fd9372baf3095547eca3f0aa6585936979a44c7b33717433a24f056b8ee98b`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.37471.html` (SHA-256 `4ca7d9d1344a9e4cc844b1d24d38918070a9c7d96bd95a7661ae506554a819cc`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 104

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
