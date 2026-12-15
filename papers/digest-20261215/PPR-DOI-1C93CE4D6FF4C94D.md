---
type: paper
provenance: external-literature
paper_id: PPR-DOI-1C93CE4D6FF4C94D
title: "Clustering in Hybrid Self-Attention Dynamics with Recurrent Memory"
authors: ["Zhiwei Gao", "Yuan Chen", "George Karniadakis"]
year: 2026
doi: "10.48550/arxiv.2612.21111"
doi_type: arxiv-repository-doi
arxiv: "2612.21111v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.21111"
latest_url: "https://arxiv.org/abs/2612.21111"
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
categories: ["stat.ML", "cs.LG", "math.DS"]
primary_category: "stat.ML"
digest_date: 2026-12-15
digest_section: "Model dynamics and physics"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42"
arxiv_api_bytes_sha256: "153954c42500d4cb9a9b3827fb2f2081f58478979fdbaec455fbbb6edd14788a"
datacite_json_sha256: "41a74ee93529cdd7dbde9c6c128ba0043c9de019cf3c871d691d0804a07dfa2f"
arxiv_abs_html_sha256: "ff5c250e2d779a17cdc3511f0f2bc784d972fda501a09e2080a8dbe3222bc30e"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261215
digest_source: "[[syntheses/digest-20261215/SYN-ALL-TOPICS-ARXIV-DIGEST-20261215|December 15 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261215, metadata-only]
---

# Clustering in Hybrid Self-Attention Dynamics with Recurrent Memory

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

- `Digest: December 15`; ledger line 276; section: Model dynamics and physics; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 15` paper/priority cell (verbatim): **Clustering in Hybrid Self-Attention Dynamics with Recurrent Memory** · P2
- `Digest: December 15` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: December 15` finding cell (verbatim): In a continuous-depth hybrid attention ODE on the unit sphere with identity query-key-value projections and causal masking, neither pure softmax attention (alpha = 0) nor pure recurrent memory (alpha = 1, with b(x) = 1 for constant matrix memory or state-dependent scalar forgetting and constant rho for the gated delta rule) admits a stable noncollinear equilibrium, whereas intermediate mixing (0 < alpha < alpha_c, sufficiently close to alpha_c) creates a locally attracting (d - 2)-dimensional manifold of rank-two noncollinear equilibria under anisotropy or state-dependent gating. In the reduced three-token gated-delta experiment (n = d = k = 3, beta = 1, x1 = x2 = u) with noncollinear equilibrium curves tested at alpha = 0.405, restricting to the invariant great circle yields fold and antipodal thresholds alpha_f ≈ 0.384579 (theta ≈ 2.818245) and alpha_c ≈ 0.432065, while numerical scaling checks past Page 13 are omitted by truncation in the provided excerpt. ([full text](https://arxiv.org/pdf/2612.21111v1))
- `Digest: December 15` relevance and boundary cell (verbatim): Establishes a dynamical mechanism for how hybrid attention-plus-recurrent architectures (such as gated delta networks) can evade causal-attention rank collapse to a single token direction without relying on non-identity value matrices or architectural MLPs. Strictly theoretical and idealized: assumes identity Q, K, and V projections, continuous-depth or sufficiently small positive step-size spherical normalization, an aligned prefix for the local manifold construction, and constant-depth memory rules, while only the first two reduced three-token (n = d = k = 3) experiments are visible before the excerpt truncates on Page 13. ([full text](https://arxiv.org/pdf/2612.21111v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Neither pure softmax attention nor pure recurrent memory under the three studied rules admits a stable noncollinear equilibrium on M_u. — 0 stable noncollinear equilibria at alpha = 0 or 1 (p. 1): "For these rules, neither softmax attention nor recurrent memory alone admits a stable noncollinear equilibrium."
- The locally attracting rank-two noncollinear equilibrium families coexist with complete alignment, which remains locally exponentially stable for all mixing coefficients. — stable for all alpha in [0, 1] (p. 2): "These families coexist with the fully aligned state, which remains locally exponentially stable for every mixing coefficient."
- In the reduced three-token gated-delta system, an attracting noncollinear branch coexists with complete alignment for alpha_f < alpha < alpha_c, with explicit equilibrium angles at alpha = 0.405. — alpha_f ≈ 0.384579, alpha_c ≈ 0.432065; theta ≈ 3.031415 at alpha = 0.405 (p. 13): "For αf < α < αc , an attracting noncollinear branch coexists with the fully aligned equilibrium. At α = 0.405, the attracting and unstable equilibria are located at θ ≈ 3.031415 and θ ≈ 2.593062, corresponding to points A and B in Figure 1."
- Numerical ratios for transverse decay rate and second singular value at alpha_c - alpha = 1e-4 match theoretical linear critical scaling within 0.05% relative error. — 0.492889 vs. 0.493014; 2.774189 vs. 2.772844 (< 0.05% error) (p. 13): "At αc − α = 10−4 , the numerical ratios are 0.492889 and 2.774189, compared with their theoretical limits 0.493014 and 2.772844, respectively. Both relative errors are below 0.05%"

- Boundary (search pipeline): Middle pages (14–19, including Section 5.3 on full-system rank-two convergence and parts of Appendix A) are omitted from the provided excerpt; model omits learned non-identity Q/K/V projections, multi-head interactions, MLPs, depth-varying parameters, and practical layer-wise alternating hybrid schedules used in real LLMs.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.21111v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.21111
- Versioned PDF: https://arxiv.org/pdf/2612.21111v1
- Official export API batch bytes: `.cache/arxiv-digest-20261215/arxiv/batch-05.xml` (SHA-256 `153954c42500d4cb9a9b3827fb2f2081f58478979fdbaec455fbbb6edd14788a`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.21111 (captured bytes SHA-256 `41a74ee93529cdd7dbde9c6c128ba0043c9de019cf3c871d691d0804a07dfa2f`)
- Live abstract page capture: `.cache/arxiv-digest-20261215/abs/2612.21111.html` (SHA-256 `ff5c250e2d779a17cdc3511f0f2bc784d972fda501a09e2080a8dbe3222bc30e`)
- Frozen digest artifact: `attachments/arxiv-digest-20261215/digest.md` SHA-256 `a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42`
- Digest ledger line: 276

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
