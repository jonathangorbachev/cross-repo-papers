---
type: paper
provenance: external-literature
paper_id: PPR-DOI-BC4B022AA603385D
title: "Spectral Rank and Step-Direction Dynamics in Language-Model Post-Training"
authors: ["Khurram Khalil", "Khaza Anuarul Hoque"]
year: 2026
doi: "10.48550/arxiv.2611.11752"
doi_type: arxiv-repository-doi
arxiv: "2611.11752v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.11752"
latest_url: "https://arxiv.org/abs/2611.11752"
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
digest_date: 2026-11-10
digest_section: "Pseudospectra, nonnormality, and hidden amplification"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "23e85d9a5fbb72cbdd705283a93db5a72f5445f82f46ffe2036edc41220660a3"
datacite_json_sha256: "f1979a8c94eb63093fa8e54df05b10f02bca25eff02035cf2da5da75ef9c88d2"
arxiv_abs_html_sha256: "973f298f9c510150dfc38cff9652f5128b50c9ae04615791c321dfbd983f44bc"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# Spectral Rank and Step-Direction Dynamics in Language-Model Post-Training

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

- `Digest: November 10`; ledger line 420; section: Pseudospectra, nonnormality, and hidden amplification; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **Spectral Rank and Step-Direction Dynamics in Language-Model Post-Training** · P1
- `Digest: November 10` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: November 10` finding cell (verbatim): Full FP64 decompositions of fourteen OLMo-2-7B endpoint matrices give three PPO attention-query updates stable ranks 9.58, 18.14 and 18.27 but 80%-energy ranks of 532, 1,222 and 1,149, and all 131 adjacent checkpoint-displacement cosines across nine public RLVR stages are negative on their native grids. In a three-seed matched OLMo-2-1B study at width 60, late-training mean cosine is +0.259 for group-relative advantages and +0.012 for critic-GAE, a paired difference of −0.247 with a 95% interval of [−0.358, −0.137]. ([full text](https://arxiv.org/pdf/2611.11752v1))
- `Digest: November 10` relevance and boundary cell (verbatim): The cosine is a geometry statistic on stored checkpoints, and the authors' own fixed 32-example diagnostic starts at 20 correct and ends between 16 and 20, which they report as no consistent improvement. Read the 0.247 difference as an effect of the critic-GAE package at one 1B initialisation and one task source, not as a claim about capability. ([full text](https://arxiv.org/pdf/2611.11752v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Low stable rank and a large 80%-energy rank coexist on the same PPO attention-query updates. — Table 2, PPO rows: stable ranks 9.58, 18.14 and 18.27 with k0.8 of 532, 1,222 and 1,149 for query layers 0, 16 and 31. (p. 6): "The three PPO query updates have
stable ranks 9.58, 18.14, and 18.27, while their 80%-energy ranks are 532, 1,222, and 1,149."
- Every adjacent checkpoint displacement on the nine public RLVR stage grids is negatively aligned. — 131 adjacent pairs across nine stages, per-stage mean cosine between −0.263 and −0.193. (p. 7): "Table 3 reports 131 such pairs, with stage means between −0.263 and −0.193."
- The critic-GAE advantage package lowers late-training alignment at matched response and update counts. — Width 60, three paired seeds: group-relative mean +0.259 versus critic-GAE +0.012; paired difference −0.247, seed-level 95% interval [−0.358, −0.137]. (p. 8): "The group-relative mean is +0.259 and the critic–GAE mean is +0.012. The paired critic-minusgroup difference is −0.247, with a seed-level 95% Student interval of [−0.358, −0.137]."
- SFT anti-alignment depends on the numerical training configuration, not only on the RL recipe. — Llama-3.2-3B with FP32 parameters and Adam states: seed-42 and seed-43 means +0.0206 and +0.0209, final five of nine pairs negative in both runs. (p. 7): "With FP32 parameters and Adam states, the seed-42 and seed-43 means fall to +0.0206 and +0.0209,
and the final five pairs are negative in both runs."
- Randomized-SVD error is functional-specific and can flip an 80%-energy threshold. — Maximum relative stable-rank error 8.78 × 10^-5 (0.0088%) with an FP64 denominator, rising to 2.38% for the original FP32 pipeline; the SFT layer-16 query full decomposition gives k0.8 = 255 and E256 = 0.8002792 against 0.7975442 from the baseline. (p. 8): "With an FP64 Frobenius denominator, the baseline randomized
approximation’s maximum relative stable-rank error is 8.78 × 10−5 , or 0.0088%."

- Boundary (search pipeline): Does not establish that spectral truncation or displacement direction changes task performance; the authors say the task-level value of the energy tail requires evaluating models after spectral truncation. Does not explain why production RLVR stages are strongly anti-aligned while both controlled arms are positive. Does not establish generalisation beyond one 1B initialization, one task source and one trainer.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.11752v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.11752
- Versioned PDF: https://arxiv.org/pdf/2611.11752v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-24.xml` (SHA-256 `23e85d9a5fbb72cbdd705283a93db5a72f5445f82f46ffe2036edc41220660a3`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.11752 (captured bytes SHA-256 `f1979a8c94eb63093fa8e54df05b10f02bca25eff02035cf2da5da75ef9c88d2`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 420

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

