---
type: paper
provenance: external-literature
paper_id: PPR-DOI-BC40E0E0D1ECA07B
title: "Residence and Escape in Stochastic AdamW"
authors: ["Bangjie Wang", "Ning Ning"]
year: 2026
doi: "10.48550/arxiv.2612.09576"
doi_type: arxiv-repository-doi
arxiv: "2612.09576v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.09576"
latest_url: "https://arxiv.org/abs/2612.09576"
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
categories: ["cs.LG", "math.OC"]
primary_category: "cs.LG"
digest_date: 2026-12-08
digest_section: "Model dynamics and physics"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4"
arxiv_api_bytes_sha256: "0c2e0c98f3ce29a875588e4dcbe74bb0b327e882130036e0f44fda9146d072a1"
datacite_json_sha256: "727cbea92a380c0206d3956d0dca07230bbac644bb9cd3ac8dfd009d395be236"
arxiv_abs_html_sha256: "72d32782a91bbbddda88819c4f49c0f952c3684efe18e9178c1e887c52ec509c"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261208
digest_source: "[[syntheses/digest-20261208/SYN-ALL-TOPICS-ARXIV-DIGEST-20261208|December 8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261208, metadata-only]
---

# Residence and Escape in Stochastic AdamW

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

- `Digest: December 8`; ledger line 349; section: Model dynamics and physics; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 8` paper/priority cell (verbatim): **Residence and Escape in Stochastic AdamW** · P1
- `Digest: December 8` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: December 8` finding cell (verbatim): Under local 2p-order gradient moments with p in (1, 2] and coupled memory factors, Wang and Ning prove that conditional on entry, full-state AdamW residence near a locally asymptotically stable equilibrium fails with probability at most C(1 + H)eta^(p - 1) (tight in a heavy-tailed quadratic example, vs. C(1 + H)e^(-c/eta) under bounded gradients and lambda > 0), while a two-well model at fixed small eta shows almost-sure eventual entry into the deeper well, zero position-convergence probability, and exponential-in-1/eta mean hitting time. Empirically, decreasing vs. constant steps on red-wine linear regression (24 paired seeds, 60,000 updates) cut late-window RMS distance to equilibrium from 0.15795 to 0.04998 (68.4% reduction), Student-t (3.5 df) vs. {-1, 1} label noise in an 11 -> 16 -> 1 tanh network (16 seeds) raises median max J_v from 7.69% to 39.20% (vs. 0.542% to 0.623% for J_theta), and importance-corrected hard-token vs. uniform sampling on 16 frozen GPT-2 medium logit offsets (lambda = 0.1, 16 seeds) separates seed-averaged tail estimates by 1.1962 (predicted 1.1859). ([full text](https://arxiv.org/pdf/2612.09576v1))
- `Digest: December 8` relevance and boundary cell (verbatim): Relevant to LLM training dynamics and data-weighting: shows that stabilized training loss does not imply parameter convergence under constant steps, heavy-tailed gradient outliers destabilize second-moment estimates far more than parameters, and reweighting sampling changes the weight-decay equilibrium even with unchanged expected loss. Proofs assume i.i.d. sampling, small steps eta -> 0 with proportional memory rates, and local smoothness (plus coercivity, 0 < b <= 4a, and zero uncorrected moments for global selection), while the language-model experiment adapts only 16 output-logit offsets on a frozen GPT-2 medium over a fixed WikiText-2 slice rather than full-model training. ([full text](https://arxiv.org/pdf/2612.09576v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Global polynomial residence failure bound around the selected locally asymptotically stable equilibrium for H = eta^(-kappa) with 0 < kappa < p - 1. — <= 2C_{lambda,r} eta^(p - 1 - kappa) (p. 7): "For H = η −κ with 0 < κ < p − 1, corresponding to a polynomial residence window, the failure probability is at most 2Cλ,r η p−1−κ ."
- Decreasing steps substantially reduce late-window parameter fluctuations around the equilibrium w_lambda compared with constant steps in red-wine linear regression across 24 paired seeds. — 0.15795 vs 0.04998 (68.4% reduction) (p. 12): "mean across seeds of the root-mean-square (RMS) distance to wλ is 0.15795 for constant steps and 0.04998 for decreasing steps, a reduction of 68.4%."
- Heavy-tailed Student-t (3.5 df) label noise causes far larger relative jumps in the second-moment state v_n than in parameters theta_n compared with variance-matched bounded {-1, 1} noise across 16 seeds. — J_v: 7.69% -> 39.20%; J_theta: 0.542% -> 0.623% (p. 12): "In Figure 4, replacing bounded noise with Student-t noise raises the median seedwise maximum Jv from 7.69% to 39.20%, whereas the corresponding Jθ statistic increases only from 0.542% to 0.623%."
- Importance-weighted hard-token sampling shifts the weight-decay equilibrium in frozen GPT-2 medium output-logit adaptation at lambda = 0.1 despite preserving the expected loss. — 1.1962 separation (predicted 1.1859; means within 0.027) (p. 13): "At λ = 0.1, the Euclidean separation between the seed-averaged tail estimates is 1.1962, compared with the predicted 1.1859; each mean is within 0.027 of its corresponding equilibrium."

- Boundary (search pipeline): Middle proof appendices (Appendices A through I.1) are omitted from the provided excerpt; the LLM experiment freezes all 354,823,168 GPT-2 medium parameters and optimizes only 16 output-logit offsets on a small 4096-token WikiText-2 slice rather than full transformer weights; all theoretical bounds require i.i.d. sampling, small steps eta -> 0 with memory rates scaling proportionally to step size (1 - alpha_n ~ a h_n, 1 - beta_n ~ b h_n), and do not resolve the boundary kappa = p - 1.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.09576v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.09576
- Versioned PDF: https://arxiv.org/pdf/2612.09576v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261208/arxiv/batch-06.xml` (SHA-256 `0c2e0c98f3ce29a875588e4dcbe74bb0b327e882130036e0f44fda9146d072a1`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.09576 (captured bytes SHA-256 `727cbea92a380c0206d3956d0dca07230bbac644bb9cd3ac8dfd009d395be236`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261208/abs/2612.09576.html` (SHA-256 `72d32782a91bbbddda88819c4f49c0f952c3684efe18e9178c1e887c52ec509c`)
- Frozen digest artifact: `attachments/arxiv-digest-20261208/digest.md` SHA-256 `e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4`
- Digest ledger line: 349

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
