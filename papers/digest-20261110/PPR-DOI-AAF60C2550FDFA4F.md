---
type: paper
provenance: external-literature
paper_id: PPR-DOI-AAF60C2550FDFA4F
title: "A Scale-Space Theory of Memory"
authors: ["Dongjun Wu", "Rodolphe Sepulchre"]
year: 2026
doi: "10.48550/arxiv.2611.12316"
doi_type: arxiv-repository-doi
arxiv: "2611.12316v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.12316"
latest_url: "https://arxiv.org/abs/2611.12316"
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
categories: ["eess.SY", "eess.SP"]
primary_category: "eess.SY"
digest_date: 2026-11-10
digest_section: "CELL and 9D memory architecture"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "0538d580de7c9c51bb1893bc4c1fbb01e58e950eb6da80dbee7e615ab814ac3b"
datacite_json_sha256: "93079685a94065a2f96d2f3d45a918efe335aa154603b7324749dfd994547b1a"
arxiv_abs_html_sha256: "a6a3f02ae2be7c56e0a932f52b098f547f66a02ee353c5a62f0722ec666a4989"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# A Scale-Space Theory of Memory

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

- `Digest: November 10`; ledger line 180; section: CELL and 9D memory architecture; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **A Scale-Space Theory of Memory** · P2
- `Digest: November 10` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: November 10` finding cell (verbatim): Two axioms — scale covariance and order-preserving variation diminishing — force every linear memory operator to be a nonnegative parallel connection of first-order lags whose time constants dilate with the memory scale while one scale-independent measure fixes their weights, and with fading memory the nonlinear class is uniformly approximated by finitely many such lags plus a polynomial readout and a dead zone. The paper identifies this class with Willems' relaxation systems and contrasts the parallel structure with the serial cascade of signal-processing scale space. ([full text](https://arxiv.org/pdf/2611.12316v1))
- `Digest: November 10` relevance and boundary cell (verbatim): This is a structural result about what a memory operator can be, and its forced parallel-lag form is a design alternative worth costing against CELL's current spectral read. It supplies no measurement of a learner, so it can only constrain architecture choice, not predict behaviour. ([full text](https://arxiv.org/pdf/2611.12316v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Every linear scale-space memory has a unique representation as a nonnegative mixture of first-order lags with a scale-independent measure. — Fτ(s) = ∫(0,∞) a/(τs + a) dµ(a), where µ is a finite nonnegative Borel measure independent of τ and uniquely determined by the scale-space memory (Theorem 1). (p. 4): "is a linear scale-space memory if
and only if, for every τ > 0, the unique causal time-invariant
extension of Hτ has the following frequency domain representation"
- Finite-dimensional linear scale-space memories are exactly finite parallel connections of first-order lags and inherit the relaxation property. — Equivalences: rank Hτ = n for some τ; µ has n atoms w1..wn at a1<...<an; Hτ(s) = Σ wi/(τi s + 1) with τi = τ/ai; and then rank Hτ = n for every τ (Corollary 1). (p. 4): "A finite dimensional linear scale-space memory {Hτ }τ >0 has the relaxation property"
- With fading memory as an extra regularity condition, every nonlinear scale-space memory is uniformly approximable by finitely many first-order lag coordinates followed by a polynomial readout and a dead zone. — For any ϵ > 0 there exist n, coefficients a1<...<an, a polynomial p and δ ≥ 0 such that sup over τ>0, u∈Kτ and t≥0 of |H̄τ(u)(t) − Hτ(u)(t)| < ϵ, while S(H̄τ u) ≤ S(Hτ u) ≤ S(ũ) (Theorem 2). (p. 6): "for any ϵ > 0, there exist n ∈
N, δ ≥ 0, 0 < a1 < a2 < · · · < an , a polynomial p"
- The main result identifies scale-space memory with the classical system-theoretic relaxation property. — Scale covariance plus order-preserving variation diminishing is shown to correspond closely to relaxation, reducing to Willems' class for LTI systems. (p. 1): "The main result of the present article is to establish a
close correspondence between scale-space theory applied
to memory systems and the system theoretic concept of
relaxation."
- The forced interconnection is parallel, in contrast to the serial cascade of signal-processing scale space. — Both use first-order lags; Lindeberg's time-causal construction cascades truncated exponential kernels in series, whereas the memory axioms force a nonnegative parallel connection whose lags dilate with τ. (p. 5): "use first-order lags as elementary components, but interconnected in different ways."

- Boundary (search pipeline): Does not establish that any neural memory is a scale-space memory, does not connect the axioms to capacity, interference width or task performance, and gives no finite-sample or optimisation procedure for fitting µ. The nonlinear result is an existence theorem that requires fading memory in a specific weighted norm and yields no bound on the number of lags n.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.12316v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.12316
- Versioned PDF: https://arxiv.org/pdf/2611.12316v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-25.xml` (SHA-256 `0538d580de7c9c51bb1893bc4c1fbb01e58e950eb6da80dbee7e615ab814ac3b`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.12316 (captured bytes SHA-256 `93079685a94065a2f96d2f3d45a918efe335aa154603b7324749dfd994547b1a`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 180

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

