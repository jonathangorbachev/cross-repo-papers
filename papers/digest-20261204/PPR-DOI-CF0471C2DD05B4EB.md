---
type: paper
provenance: external-literature
paper_id: PPR-DOI-CF0471C2DD05B4EB
title: "The Edge of Stability Modifies Non-Euclidean Mirror Descent Geometries"
authors: ["Salah R. Chikhi"]
year: 2026
doi: "10.48550/arxiv.2612.04880"
doi_type: arxiv-repository-doi
arxiv: "2612.04880v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.04880"
latest_url: "https://arxiv.org/abs/2612.04880"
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
digest_date: 2026-12-04
digest_section: "Model dynamics and physics"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "7eabfb69b61d8bc4c7a2817361a9d197f0fc53ccabcb6f8b134121540bdbb784"
arxiv_api_bytes_sha256: "d79984e879ecb638c9d99b0e61d82234601faa06dcc32737f0534e6b7b6265b1"
datacite_json_sha256: "d70d22d2a7ed64b08c70ce782227d8a5a3091d5fa03da3cd245b8fedbafbb893"
arxiv_abs_html_sha256: "ca4bba20a79199595e7e824d0947e211268f3f190e693e965ef374948354fa4e"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261204
digest_source: "[[syntheses/digest-20261204/SYN-ALL-TOPICS-ARXIV-DIGEST-20261204|December 4 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261204, metadata-only]
---

# The Edge of Stability Modifies Non-Euclidean Mirror Descent Geometries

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

- `Digest: December 4`; ledger line 259; section: Model dynamics and physics; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 4` paper/priority cell (verbatim): **The Edge of Stability Modifies Non-Euclidean Mirror Descent Geometries** · P2
- `Digest: December 4` status/evidence cell (verbatim): New; v1; targeted full text; Fri listing
- `Digest: December 4` finding cell (verbatim): Across MLPs, CNNs, ResNets, and ViTs trained with four nonquadratic mirror maps (cosh, hypentropy, smoothed l_p, and binary entropy/tanh), Chikhi reports that full-batch mirror descent enters the edge of stability (EoS) as generalized sharpness S_phi = lambda_max(M(w)^(-1)H(w)) reaches 2/eta—followed by the Bregman directional ratio after a 141-step delay on a CIFAR-10 cosh MLP at eta = 0.02—and closely tracks loss and S_phi via a derived mirror central flow on a 4-class CIFAR-10 MSE CNN (hypentropy beta = 10^(-5), eta in {0.1, 0.2, 0.4}). Unlike Euclidean gradient descent, EoS oscillation covariance Sigma_t adds a 1/2 nabla^4 phi(w_bar_t)[Sigma_t] term that renormalizes the optimizer metric itself: for separable maps, coordinatewise effective step sizes are damped whenever psi'''' >= 0 (cosh, binary entropy, and p-geometry for 1 < p < 2 or p > 3) and amplified for 2 < p < 3 or hypentropy where \|w_bar_{t,i}\| < beta/sqrt(2). ([full text](https://arxiv.org/pdf/2612.04880v1))
- `Digest: December 4` relevance and boundary cell (verbatim): Extends EoS optimization physics beyond fixed or Euclidean geometries by showing large-step oscillations directly reshape state-dependent preconditioners and coordinatewise effective learning rates, offering a mechanistic explanation for how oscillatory training can alter sparsity or quantization biases. Bounded to full-batch deterministic MSE training on small vision tasks, conditional on unproven quasi-static averaging and semidefinite complementarity closure existence, with central flow simulation verified only preliminarily on one CNN/hypentropy setup, no quantitative tracking-error metrics or downstream bias tests, and asymmetry peak \|a_eta\| reaching 1.5e+01 (against 2/η = 333, 200, 100) on a smoothed l_p (p = 1.6) ViT. ([full text](https://arxiv.org/pdf/2612.04880v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Generalized sharpness reaches 2/eta first, followed by the Bregman directional ratio after a 141-step delay on a CIFAR-10 cosh MLP at eta = 0.02. — 141-step delay at eta = 0.02 (p. 5): "Bottom right: the Bregman directional ratio reaches 2/η only after the generalized sharpness, with a delay of 141 optimization steps, consistent with sharpness acting as the local stability indicator"
- Unlike classical central flow for gradient descent, mirror central flow renormalizes both the loss and the descent geometry via 1/2 nabla^4 phi(w_bar_t)[Sigma_t]. — M_bar_t = M(w_bar_t) + 1/2 nabla^4 phi(w_bar_t)[Sigma_t] (p. 6): "While classical central flow shows that the central flow for gradient descent renormalizes the loss to account for the sharpness, the EoS for mirror descent renormalizes both the loss and the descent geometry."
- On a 4-class CIFAR-10 MSE CNN with hypentropy (beta = 10^-5), mirror central flow tracks training loss and generalized sharpness across eta in {0.1, 0.2, 0.4}. — Visual tracking across eta in {0.1, 0.2, 0.4} (p. 7): "Left: across learning rates η ∈ {0.1, 0.2, 0.4}, the central flow closely tracks the slowly varying training loss despite the increasingly pronounced oscillations of mirror descent at large step sizes."
- For separable p-geometry, the EoS metric correction damps coordinatewise steps for 1 < p < 2 or p > 3 and amplifies them for 2 < p < 3. — Damps (1<p<2, p>3); amplifies (2<p<3) (p. 9): "Hence the geometric EoS correction damps for 1 < p < 2, vanishes at p = 2, amplifies steps for 2 < p < 3, vanishes at p = 3 away from zero, and damps again for p > 3."

- Boundary (search pipeline): Restricted to full-batch deterministic optimization with MSE loss on small vision tasks (CIFAR-10 / 4-class CIFAR-10); central flow empirical validation is shown only for one architecture/map combination (CNN with hypentropy) without quantitative trajectory-error metrics or tests of the predicted coordinatewise damping/amplification on final feature sparsity or generalization; and Bregman asymmetry |a_eta| reaches 1.5e+01 (against 2/eta = 333, 200, 100) on a ViT with smoothed l_p (p = 1.6). Pages 17-27 were omitted from the supplied excerpt.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.04880v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.04880
- Versioned PDF: https://arxiv.org/pdf/2612.04880v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261204/arxiv/batch-01.xml` (SHA-256 `d79984e879ecb638c9d99b0e61d82234601faa06dcc32737f0534e6b7b6265b1`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.04880 (captured bytes SHA-256 `d70d22d2a7ed64b08c70ce782227d8a5a3091d5fa03da3cd245b8fedbafbb893`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261204/abs/2612.04880.html` (SHA-256 `ca4bba20a79199595e7e824d0947e211268f3f190e693e965ef374948354fa4e`)
- Frozen digest artifact: `attachments/arxiv-digest-20261204/digest.md` SHA-256 `7eabfb69b61d8bc4c7a2817361a9d197f0fc53ccabcb6f8b134121540bdbb784`
- Digest ledger line: 259

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
