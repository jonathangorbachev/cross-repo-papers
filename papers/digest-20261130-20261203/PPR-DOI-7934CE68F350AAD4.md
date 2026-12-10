---
type: paper
provenance: external-literature
paper_id: PPR-DOI-7934CE68F350AAD4
title: "A PAC Theory of Post-Training: Feasibility, Compounding, and Internalization"
authors: ["Nam H. Le"]
year: 2026
doi: "10.48550/arxiv.2612.02327"
doi_type: arxiv-repository-doi
arxiv: "2612.02327v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.02327"
latest_url: "https://arxiv.org/abs/2612.02327"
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
digest_section: "Post-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "d1889fadef9820ef19a89ecfce0c1d08673c0236db8c83dfd0d4a2e6cdaf3335"
datacite_json_sha256: "62ad400aa002f30d84e800ff5639a214565fb1c43bfabb9295463c6583d2efad"
arxiv_abs_html_sha256: "37b19b037dc18d6162a9d52cb255b50488505ea224ffae3df5fb788e0b91bbf9"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# A PAC Theory of Post-Training: Feasibility, Compounding, and Internalization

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

- `Digest: November 30–December 3`; ledger line 266; section: Post-training; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **A PAC Theory of Post-Training: Feasibility, Compounding, and Internalization** · P2
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; targeted full text; Wed listing
- `Digest: November 30–December 3` finding cell (verbatim): Modeling post-training as a rollout learner restricted to group means of n binary rewards establishes an erasure threshold below 1/n, an inference-amplified feasibility frontier governed by n c p_0 (with n-linear credit dilution confirmed in tabular Parity-ICL(16, 3, 12) where (n, c) = (16, 64) takes off in 0.9 of 10 seeds vs 0.0 at (64, 16) and (256, 16)), and an internalization dichotomy where annealing internalizes 9 of 10 seeds at capacity s = 4 (A = 0.48 +/- 0.01) versus 0 updates at s = 2 (A = 0.0000). In a 2-layer transformer (d_model = 64, 10 seeds), c = 64 accelerates takeoff to 10 of 10 seeds (median group 17) versus 7 of 10 for c = 1 (median 927) with log-wait OLS slope 0.85 +/- 0.16 (r = 0.80), while smearing credit across c attempts cuts takeoff to 3 of 10 seeds, verifier false positives at 2^{-10} crush the lowest-p_0 seed (2.1 x 10^{-7}), and saturated budget accuracy halts direct internalization (E1 stalls at p ~ 0.17, q_1 ~ 0.58). ([full text](https://arxiv.org/pdf/2612.02327v1))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Provides a clean statistical-query-style PAC framing for RLVR, pass@k inversion, verifier false-positive fragility, and CoT internalization limits, showing why inference budget buys sample complexity and why reward saturation stalls internalization. Boundary: all proofs and simulations rest on synthetic Parity-ICL with best-of-c in-context checking (not free-form chain-of-thought tokens or natural-language LLM rollouts), and practical prescriptions P1-P4 remain untested on real language models. ([full text](https://arxiv.org/pdf/2612.02327v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Modes with correct-answer mass below 1/n are missed by the rollout group and face erasure. — m_x < 1/n (p. 5): "the at-risk prompts are exactly those with 0 < mx ≲ 1/n."
- Group-relative credit dilution breaks naive n c p_0 symmetry, making climb rate depend on c p_0 rather than n c p_0. — 0.9 vs 0.0 takeoff fraction (p. 7): "(n, c) = (16, 64) takes off while (64, 16) and (256, 16) do not."
- In the capacity-capped dichotomy, both s=2 and s=4 remain loop-dependent before annealing due to saturated group advantages. — A ~ 0, D_dep ~ 0.49 (p. 7): "A ≈ 0 and Ddep ≈ 0.49 in both, the dynamical trap of Section 5.5 in capped form."
- In the 2-layer transformer, credit smearing across c attempts degrades takeoff even when visibility succeeds in 8 of 10 seeds. — 3/10 takeoff; lags 1, 64, 290 vs 2.5 median (p. 8): "lags of 1, 64, and 290 groups against the clean configuration’s median of 2.5."

- Boundary (search pipeline): Evaluated solely on synthetic 16-bit Parity-ICL with product-Bernoulli and tiny 2-layer transformers (no real LLM reasoning tasks, multi-token CoT, or KL/entropy regularization experiments); E1 is single-seed, and raw per-seed data/code are not publicly linked ("available from the author on request").

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.02327v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.02327
- Versioned PDF: https://arxiv.org/pdf/2612.02327v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-19.xml` (SHA-256 `d1889fadef9820ef19a89ecfce0c1d08673c0236db8c83dfd0d4a2e6cdaf3335`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.02327 (captured bytes SHA-256 `62ad400aa002f30d84e800ff5639a214565fb1c43bfabb9295463c6583d2efad`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2612.02327.html` (SHA-256 `37b19b037dc18d6162a9d52cb255b50488505ea224ffae3df5fb788e0b91bbf9`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 266

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
