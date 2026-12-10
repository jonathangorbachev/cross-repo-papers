---
type: paper
provenance: external-literature
paper_id: PPR-DOI-25B65AA3702B2EFD
title: "Activation Steering and the Dynamics of Language Model Sampling"
authors: ["Magamed Taimeskhanov", "Damien Garreau"]
year: 2026
doi: "10.48550/arxiv.2612.15310"
doi_type: arxiv-repository-doi
arxiv: "2612.15310v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.15310"
latest_url: "https://arxiv.org/abs/2612.15310"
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
categories: ["cs.LG"]
primary_category: "cs.LG"
digest_date: 2026-12-10
digest_section: "Mechanistic interpretability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "c1b7f64dc7cdcec1ded9a97b8a6a5ca2f7fa8fd6fc2dc5d024ddb8d4d899241f"
arxiv_api_bytes_sha256: "73b5cd0290e95381c2467b03c20fb0d6ede3e48d3b4ab41d28234ea8aafe0e7e"
datacite_json_sha256: "980a6b7b253600b2a960d1bbf9c157b7196951f8fa829d9c91e8d61114cbb47b"
arxiv_abs_html_sha256: "e939d345b2a8ccd79f349c8b421f967ab3d70b6323c9cccbc4342c0538d70be4"
metadata_verified_on: 2026-12-10
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261210
digest_source: "[[syntheses/digest-20261210/SYN-ALL-TOPICS-ARXIV-DIGEST-20261210|December 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261210, metadata-only]
---

# Activation Steering and the Dynamics of Language Model Sampling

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

- `Digest: December 10`; ledger line 168; section: Mechanistic interpretability; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 10` paper/priority cell (verbatim): **Activation Steering and the Dynamics of Language Model Sampling** · P2
- `Digest: December 10` status/evidence cell (verbatim): New; v1; targeted full text; Thu listing
- `Digest: December 10` finding cell (verbatim): For a one-layer attention model without positional encoding on a prompt of length N, Taimeskhanov and Garreau prove that the empirical token-frequency vector S_n stays within an O_{L_p}(N^{-1/2}) neighborhood of a deterministic ODE surrogate over steps n in [N, kappa N] (with P(D_N >= epsilon) <= 2 exp(-c_kappa epsilon^2 N) for N >= C_kappa / epsilon), and validate the unsteered ODE on a one-layer GPT-like model (d = 128, V = 55 tokens, 20 000 synthetic stories) across 2000 continuations per prompt up to kappa = 2. Under additive steering h <- h + alpha v, the authors prove that above a critical strength alpha_c the ODE collapses to a single-token corner attractor within (2(V - 1)/eta) e^{-gamma alpha}, whereas with LayerNorm or RMSNorm above alpha_LN proportional to 1/\|\|v_bar\|\|_2 it collapses within nu/alpha of the normalized steering distribution p = sigma(W LN_0(v)). ([full text](https://arxiv.org/pdf/2612.15310v1))
- `Digest: December 10` relevance and boundary cell (verbatim): Provides a formal dynamical-systems explanation for why large additive steering strengths cause generation collapse and suggests why layer normalization prevents single-token collapse while shifting frequencies toward the unembedded steering vector. Sharp boundary: the proofs cover only order-agnostic token frequencies in a one-layer transformer without positional encoding or context-length cutoff, empirical ODE validation in the visible text uses a 55-token synthetic corpus, and pages 9–52 (effective-strength Theorems 3–4 and steering plots) are omitted from this extract. ([full text](https://arxiv.org/pdf/2612.15310v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Theorem 1 establishes a finite-prompt non-asymptotic concentration bound for the ODE surrogate of sampling from a transformer. — P(D_N >= epsilon) <= 2 exp(-c_kappa epsilon^2 N), O_{L_p}(N^{-1/2}) (p. 5): "Unlike the results of Benaïm (1999) and Blumer et al. (2026), which are stated as the number of tokens goes to infinity, Theorem 1 holds for a finite prompt, which is the relevant regime in practice, since sampling always stops."
- Empirical ODE validation in Figure 2 simulates 2000 independent continuations per prompt up to length kappa N with kappa = 2 on a synthetic 55-token GPT-like model. — 2000 continuations/prompt up to kappa = 2 (N = 100, 400, 800, 6400) (p. 4): "For each input prompt of length N , the model continues the prompt 2000 times independently, up to the length κN with κ = 2."
- Proposition 1 proves that above critical strength alpha_c without normalization, the steered ODE has a unique hyperbolic attractor near a single-token simplex corner. — ||X(alpha) - e_{b_c}||_2 <= (2(V - 1)/eta) e^{-gamma alpha} for alpha >= alpha_c (p. 7): "Proposition 1 (Simplex ∆ corner attractor). For every α ≥ αc , ODE (13) has a unique equilibrium X(α) ∈ ∆, which is a hyperbolic attractor."
- Proposition 2 proves that with LayerNorm or RMSNorm at large steering strength, token frequencies collapse onto the normalized steering distribution p rather than a single token. — ||X(alpha) - p||_2 <= nu / alpha for alpha >= alpha_LN (p_a > 0) (p. 8): "Unlike in Proposition 1, the generated text does not concentrate on one token as α grows, since pa > 0 for all a ∈ [V ]."

- Boundary (search pipeline): Theory restricts to a one-layer transformer without positional encodings, ignores finite context-window cutoffs, models only pure multinomial sampling (excluding greedy or nucleus decoding), and assumes disjoint token sets define concepts; empirical validation visible in the text covers only the unsteered ODE on a toy 55-token synthetic corpus, while pages 9–52 containing Section 4.2 (effective-strength Theorems 3–4 and steering experiments) are omitted from the provided text.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.15310v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.15310
- Versioned PDF: https://arxiv.org/pdf/2612.15310v1
- Official export API batch bytes: `.cache/arxiv-digest-20261210/arxiv/batch-03.xml` (SHA-256 `73b5cd0290e95381c2467b03c20fb0d6ede3e48d3b4ab41d28234ea8aafe0e7e`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.15310 (captured bytes SHA-256 `980a6b7b253600b2a960d1bbf9c157b7196951f8fa829d9c91e8d61114cbb47b`)
- Live abstract page capture: `.cache/arxiv-digest-20261210/abs/2612.15310.html` (SHA-256 `e939d345b2a8ccd79f349c8b421f967ab3d70b6323c9cccbc4342c0538d70be4`)
- Frozen digest artifact: `attachments/arxiv-digest-20261210/digest.md` SHA-256 `c1b7f64dc7cdcec1ded9a97b8a6a5ca2f7fa8fd6fc2dc5d024ddb8d4d899241f`
- Digest ledger line: 168

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
