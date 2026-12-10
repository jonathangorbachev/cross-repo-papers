---
type: paper
provenance: external-literature
paper_id: PPR-DOI-6BDAE24EA7C2508A
title: "On fast hyperparameter transfer across width and training horizon"
authors: ["Garrett G. Wen", "Alberto Bietti", "Nikhil Ghosh", "Theodor Misiakiewicz", "Denny Wu"]
year: 2026
doi: "10.48550/arxiv.2612.01449"
doi_type: arxiv-repository-doi
arxiv: "2612.01449v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.01449"
latest_url: "https://arxiv.org/abs/2612.01449"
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
categories: ["cs.LG", "math.PR", "stat.ML"]
primary_category: "cs.LG"
digest_date: 2026-12-03
digest_section: "Pre-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "898f69b1eda75d968baf035c15d5ca67023bdf8553636355e51d4a2f4184166d"
datacite_json_sha256: "d2fb503c9ff9c6a1c8314aa9b7ff4d3e74b83c8bde88fc3b8ec21eacf969ac36"
arxiv_abs_html_sha256: "28a2d8b57b5b5fcc05a41bfb3fc96bd150f521410d925fd196557c7c6bbc1b3e"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# On fast hyperparameter transfer across width and training horizon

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

- `Digest: November 30–December 3`; ledger line 116; section: Pre-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **On fast hyperparameter transfer across width and training horizon** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; targeted full text; Wed listing
- `Digest: November 30–December 3` finding cell (verbatim): For fixed-horizon \mu P MLPs with polynomial activations, a second-order Tensor Program CLT yields centered n^{-1/2} loss and hyperparameter fluctuations where the smaller of two independent networks (demonstrated at widths 256 and 4096, T = 4 GD steps, 5 seeds) achieves lower tuned loss with probability tending to 1/2, failing to explain monotone scaling gains. In diverging-horizon power-law sketched linear regression (\lambda_j = j^{-\alpha}, b_j^2 = j^{-\beta}, \rho = (\beta - 1)/\alpha, s = 1 - 1/\alpha), compute-optimal population GD achieves fast transfer if and only if \beta \ge 3\alpha (T \lesssim \sqrt{n}), while under online SGD with label noise (\beta > \alpha) a decaying schedule \eta_t \propto (1 - t/T)^{2\alpha - 1} enables fast joint-horizon transfer of \eta_{\text{peak}} \asymp B^{\alpha/\beta} T^{\alpha/\beta - 1} after (BT)^{(\beta - 1)/\beta} normalization, whereas common-horizon transfer fails at \alpha = 2, \beta = 3. ([full text](https://arxiv.org/pdf/2612.01449v1))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Establishes why fixed-step \mu P theory cannot account for compute-optimal \mu-transfer and identifies exact spectral and schedule conditions under which learning-rate transfer succeeds or breaks as width and horizon grow together. Boundary: all diverging-horizon proofs and fast-transfer conditions are derived for linear sketched regression with diagonal power-law spectra under single-HP grid search (without multi-scale power-law fitting), and nonlinear diverging-T feature learning remains unproven. ([full text](https://arxiv.org/pdf/2612.01449v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Fixed-horizon centered n^{-1/2} fluctuations give no monotone scale advantage over independent initializations. — probability -> 1/2 (p. 3): "initialized networks, the smaller one has lower tuned loss with probability tending to 1/2 (Figure 1(a))."
- Population GD at diverging horizon introduces a positive finite-width bias for targets with \rho > 1. — n^{-1} T^{-s} (p. 4): "a positive finite-width bias of order n−1 T −s (Theorem 4)."
- Compute-optimal population GD exhibits fast learning-rate transfer iff \beta \ge 3\alpha. — \beta \ge 3\alpha (p. 4): "In this regime, we have fast transfer if and only if β ≥ 3α"
- Under common-horizon noisy SGD at \alpha = 2, \beta = 3, independent label-noise variance prevents fast transfer. — lim inf P(L_m > L_k) > 0 (p. 189): "so the model of width m has the larger loss with probability bounded away from zero."

- Boundary (search pipeline): Only pages 1-10 and 187-191 were included in the provided text (pages 11-186 omitted); diverging-horizon theorems apply strictly to linear sketched regression with power-law spectra and fixed batch size or specific batch scalings rather than nonlinear feature-learning networks.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.01449v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.01449
- Versioned PDF: https://arxiv.org/pdf/2612.01449v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-18.xml` (SHA-256 `898f69b1eda75d968baf035c15d5ca67023bdf8553636355e51d4a2f4184166d`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.01449 (captured bytes SHA-256 `d2fb503c9ff9c6a1c8314aa9b7ff4d3e74b83c8bde88fc3b8ec21eacf969ac36`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2612.01449.html` (SHA-256 `28a2d8b57b5b5fcc05a41bfb3fc96bd150f521410d925fd196557c7c6bbc1b3e`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 116

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
