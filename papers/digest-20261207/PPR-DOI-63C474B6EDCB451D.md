---
type: paper
provenance: external-literature
paper_id: PPR-DOI-63C474B6EDCB451D
title: "Minimal Sharpness of Linear Networks"
authors: ["Yinghao Fang", "Vince D Calhoun", "Yuda Bi"]
year: 2026
doi: "10.48550/arxiv.2612.07630"
doi_type: arxiv-repository-doi
arxiv: "2612.07630v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.07630"
latest_url: "https://arxiv.org/abs/2612.07630"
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
categories: ["math.OC", "cs.LG", "stat.ML"]
primary_category: "math.OC"
digest_date: 2026-12-07
digest_section: "Model dynamics and physics"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "eaa0c733b5d8db0b65d23463b783c5192748a33be5af6a833a2e3fb6e7181e02"
arxiv_api_bytes_sha256: "8f76b939cca1c321490751d85959527811d2567b79f078730bcc47db8755fc59"
datacite_json_sha256: "426d2ea1c356ad954d7cc7f755257f08c4474228ab9895db202f22797e5755cb"
arxiv_abs_html_sha256: "d5260345f7ab11fd93b49aa3f0f25528592ce982d9423d7dd515ba191c3c98ba"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261207
digest_source: "[[syntheses/digest-20261207/SYN-ALL-TOPICS-ARXIV-DIGEST-20261207|December 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261207, metadata-only]
---

# Minimal Sharpness of Linear Networks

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

- `Digest: December 7`; ledger line 257; section: Model dynamics and physics; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 7` paper/priority cell (verbatim): **Minimal Sharpness of Linear Networks** · P1
- `Digest: December 7` status/evidence cell (verbatim): New; v1; targeted full text; Mon listing
- `Digest: December 7` finding cell (verbatim): For linear networks of depth L >= 2 with Sigma_x > 0, M_* != 0, and hidden widths at least rank M_*, Fang et al. prove the Mulayoff–Michaeli conjecture for minimal sharpness S_min, show 2/S_min is the gradient-descent convergence step-size threshold, and prove the worst-case ratio S_bal / S_min grows from sqrt(kappa) at L = 2 to (kappa - 1)/ln(kappa) with depth (giving 5.5 at L = 2, 6.8 at L = 3, and limit 8.5 for kappa = 30). Across four anisotropic synthetic networks (30 Gaussian initializations each), 77%–100% of runs converge for eta = c * 2/S_min at c <= 0.98 versus 0% at c >= 1.02 (whereas a threshold from the balanced factorization is 7%–28% smaller), while all 10 small balanced initializations per network and step size finish within 1.1% of S_bal below 2/S_bal and at unbalanced minima within 2.6% below 2/eta above 2/S_bal. ([full text](https://arxiv.org/pdf/2612.07630v1))
- `Digest: December 7` relevance and boundary cell (verbatim): Establishes exact theory for optimization dynamics and implicit bias under anisotropic inputs: unlike whitened matrix factorization, balance and flatness separate, so large-step gradient descent avoids balanced minima and enforces equal critical-input layer gains rather than spectral-norm balance. Scope is strictly linear networks under population MSE with widths at least rank M_*; empirical verification is limited to four synthetic problems (d_0 in {2, 5}, L in {2, 3}) with 30 Gaussian and 10 small balanced initializations per step size, leaves open eta = 2/S_min (Fig. 1a tests c <= 0.98 and c >= 1.02), and omits nonlinear architectures. ([full text](https://arxiv.org/pdf/2612.07630v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Worst-case gap between balanced and minimal sharpness at condition number kappa = 30 — 5.5 (L=2), 6.8 (L=3), limit 8.5 (p. 9): "For κ = 30 the largest ratio is 5.5 for two layers and 6.8 for three, and it tends to 8.5; in general RL (κ) ≤ κ(L−1)/L < κ."
- Step sizes between 2/S_bal and 2/S_min converge from positive-measure initializations while avoiding balanced neighborhoods — 2/S_bal < eta < 2/S_min (p. 10): "If 2/Sbal < η < 2/Smin , the iterates converge to a global minimum from a set of initializations of positive measure, but only from a null set to one of sharpness above 2/η; such minima form a neighborhood of the balanced ones among the global minima."
- Empirical convergence transition across 30 Gaussian initializations on 4 anisotropic networks — 77%–100% at c <= 0.98 vs 0% at c >= 1.02 (p. 11): "For c ≤ 0.98, 77%–100% of the runs converge; up to 7 of 30 diverge, and up to 4 have not reached the tolerance within the budget. For c ≥ 1.02, none converges (Figure 1a), so on this grid the transition lies between c = 0.98 and c = 1.02"
- Final sharpness from small balanced initializations (n = 10 per network, epsilon = 0.05) relative to 2/S_bal — within 1.1% of S_bal below 2/S_bal; within 2.6% below 2/eta above 2/S_bal (p. 11): "Below 2/Sbal , every run ends nearly balanced, with sharpness within 1.1% of Sbal ; above 2/Sbal , every run ends at an unbalanced minimum whose sharpness is within 2.6% below 2/η"

- Boundary (search pipeline): Full-batch population MSE loss on linear architectures only (no nonlinearities or stochastic minibatch noise); empirical tests cover only 4 small synthetic networks (d_0 in {2, 5}, L in {2, 3}) with a single random seed per step-size/depth setting for Gaussian starts, and most Appendix A proofs are omitted from the truncated excerpt.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.07630v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.07630
- Versioned PDF: https://arxiv.org/pdf/2612.07630v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261207/arxiv/batch-03.xml` (SHA-256 `8f76b939cca1c321490751d85959527811d2567b79f078730bcc47db8755fc59`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.07630 (captured bytes SHA-256 `426d2ea1c356ad954d7cc7f755257f08c4474228ab9895db202f22797e5755cb`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261207/abs/2612.07630.html` (SHA-256 `d5260345f7ab11fd93b49aa3f0f25528592ce982d9423d7dd515ba191c3c98ba`)
- Frozen digest artifact: `attachments/arxiv-digest-20261207/digest.md` SHA-256 `eaa0c733b5d8db0b65d23463b783c5192748a33be5af6a833a2e3fb6e7181e02`
- Digest ledger line: 257

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
