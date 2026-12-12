---
type: paper
provenance: external-literature
paper_id: PPR-DOI-A3808B73E77AECCE
title: "Force Geometry and Irreversibility in Nonequilibrium Overdamped Dynamics"
authors: ["Erez Aghion", "Swetamber Das"]
year: 2026
doi: "10.48550/arxiv.2603.29416"
doi_type: arxiv-repository-doi
arxiv: "2603.29416v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2603.29416"
latest_url: "https://arxiv.org/abs/2603.29416"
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
categories: ["cond-mat.stat-mech", "cond-mat.soft", "physics.bio-ph"]
primary_category: "cond-mat.stat-mech"
digest_date: October 7
digest_section: "Safety, alignment, and other standing foundations"
digest_listing_type: Revision
digest_version_cell: v3
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3"
arxiv_api_bytes_sha256: "5fc4d174c5ee3f1c9924c951b1219fcfec7aaf9d723f8e07c8c0c61f279ab3fb"
datacite_json_sha256: "d2eb70775fc9cdca257883df1fc78ce352fc870c3000ef59929e6d77d689dd90"
arxiv_abs_html_sha256: "4d0e2ccd442ae1556a3f62c44867b10dc75c47254cdfaf8fc0fda5524248f6cf"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261007
digest_source: "[[syntheses/digest-20261007/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007|October 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261007, metadata-only]
---

# Force Geometry and Irreversibility in Nonequilibrium Overdamped Dynamics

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

- `Digest: October 7`; ledger line 497; section: Safety, alignment, and other standing foundations; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: October 7` paper/priority cell (verbatim): **Force Geometry and Irreversibility in Nonequilibrium Overdamped Dynamics** · P2
- `Digest: October 7` status/evidence cell (verbatim): Revision; v3; targeted full text
- `Digest: October 7` finding cell (verbatim): Derives an instantaneous geometric lower bound on entropy production for overdamped diffusion, organized by the relative orientation of external and information-theoretic forces: entropy production vanishes only under pointwise anti-alignment, and perfect anti-alignment (r(t) = -1) defines a stall of zero mean transport with generally finite entropy production. Places published experiments in its geometric charts — steady-state force correlation rss ~ -0.91 for the constant-dragging data of Ref. [2] (-0.96 after the paper's power-preserving rescaling) and driving strength Qext = 486.6 for the sinusoidal microrheology of Ref. [19]. ([full text](https://arxiv.org/pdf/2603.29416v3))
- `Digest: October 7` relevance and boundary cell (verbatim): Read as standing foundations: exact nonequilibrium-thermodynamics results (force geometry, entropy-production bound, stall vs reversibility) that thermodynamic arguments in the memory program could cite. It is analytic theory with an interpretive experiment mapping, not evidence about any 9D system. ([full text](https://arxiv.org/pdf/2603.29416v3))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Geometric bound: entropy production satisfies S_i(t) >= (D / kB T^2) (sqrt(<|F_ext|^2>_t) - sqrt(<|F_info|^2>_t))^2, and the bound is saturated exactly at perfect anti-alignment r(t) = -1, the zero-mean-net-force stall condition. — r(t) = -1 (p. 5): "The bound is saturated when the two forces are perfectly
anti-aligned (r(t) = −1), corresponding to the stall condition of zero mean net force."
- For the driven 1D harmonic trap, r(t) = -sigma / sqrt(Delta^2 + sigma^2), so force alignment is controlled by the dimensionless lag-to-width ratio |Delta|/sigma: fluctuation-dominated states approach anti-alignment (r -> -1) and reduced entropy production. — |Delta|/sigma (p. 6): "When fluctuations dominate (|∆| ≪ σ), the forces approach perfect anti-alignment (r(t) → −1) and entropy production
is reduced."
- Constant dragging: the steady-state correlation rss = -(1 + gamma^2 v^2 / (k kB T))^{-1/2}; mapping the experimental parameters of Ref. [2] gives rss ~ -0.91 (main-text reference chart: ~ -0.96 after rescaling). — rss ~ -0.91 (p. 19): "For the experimental parameters reported in Ref. [2],
the force-correlation coefficient evaluates to rss ≈ −0.91."
- The (k, v) chart shows iso-power and iso-correlation contours are not parallel, so protocols with the same injected power realize different force geometries; trap stiffness acts as a geometric control parameter at fixed transport cost. — same energetic cost can realize different force geometries (p. 8): "The lack of parallelism between iso-power
contours and iso-correlation contours shows that protocols with the same energetic cost can realize different force geometries."
- Sinusoidal driving: time-averaged correlation <r>_tau = -(2/pi) K(-alpha) with alpha = Q sin^2 phi; correlation and injected power are both organized by alpha; the microrheology operating point has driving strength Qext = 486.6 and lies predominantly in the high entropy production regime. — Qext = 486.6 (p. 9): "The vertical line indicates the driving strength
Qext = 486.6 corresponding to the operating point used in the optical-tweezer microrheology experiments of Ref. [19] which
lies predominantly in the high entropy production regime."
- Stall vs reversibility: at r = -1 the mean net force vanishes while entropy production remains finite (entirely carried by net-force fluctuations, 'geometric waste'); true reversibility requires pointwise force cancellation. — r = -1; finite entropy production (p. 13): "Thus r = −1 corresponds to the thermodynamic stall
with zero mean transport but generally finite entropy
production."

- Boundary (search pipeline): Establishes exact geometric relations for overdamped (predominantly linear/Gaussian) systems and an interpretive placement of two published experiments; it does not measure r in any experiment, does not validate a practical estimation procedure for force geometry, and does not establish force geometry as a causal explanation of the RBC observations. The underdamped material is a supporting argument for a conjecture; active-noise systems are left to future extension.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2603.29416v3` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2603.29416
- Versioned PDF: https://arxiv.org/pdf/2603.29416v3
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-00.xml` (SHA-256 `5fc4d174c5ee3f1c9924c951b1219fcfec7aaf9d723f8e07c8c0c61f279ab3fb`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2603.29416 (captured bytes SHA-256 `d2eb70775fc9cdca257883df1fc78ce352fc870c3000ef59929e6d77d689dd90`)
- Frozen digest artifact: `attachments/arxiv-digest-20261007/digest.md` SHA-256 `bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3`
- Digest ledger line: 497

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

