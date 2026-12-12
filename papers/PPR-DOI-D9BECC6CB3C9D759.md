---
type: paper
provenance: external-literature
paper_id: PPR-DOI-D9BECC6CB3C9D759
title: "Sharp Convergence of Wasserstein Gradient Flows for Spectrally Nonnegative Interaction Energies"
authors: ["Zhengjiang Lin", "Philippe Rigollet"]
year: 2026
doi: "10.48550/arxiv.2609.27008"
doi_type: arxiv-repository-doi
arxiv: "2609.27008v1"
arxiv_version: v1
prior_arxiv_versions: []
url: "https://doi.org/10.48550/arxiv.2609.27008"
latest_url: "https://arxiv.org/abs/2609.27008"
identity_status: verified-arxiv+datacite-doi
datacite_title_agrees: true
publication_status: arxiv-preprint
eligibility_status: metadata-only-not-assessed
withdrawal_notice: null
peer_review_status: not-established-by-repository-doi
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["math.AP", "cs.LG", "math.OC"]
primary_category: "math.AP"
digest_dates: ["2026-09-24"]
digest_priority: "Watch theory"
digest_section: "Energy-based models, statistical mechanics, stochastic dynamics, and spectral learning"
digest_announcement: "Cross-list"
source_paths: ["https://export.arxiv.org/api/query?id_list=2609.27008", "https://arxiv.org/abs/2609.27008", "https://arxiv.org/pdf/2609.27008", "https://api.datacite.org/dois/10.48550/arxiv.2609.27008"]
source_index_hit_count: 0
arxiv_abs_html_sha256: "8a248ca728dbed707284cd5a0aa5439d96a01f338f97a230f794b95c41ea18ef"
datacite_json_sha256: "d6ab8c17d95a812d2b6c2152068b9e8e40725f1c4396566b632aa5e47103482e"
digest_artifact_sha256: "023b3acce6b5ef5c5f77c640e8987c24806ab5935ccd53c20ea490608a424e48"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-24
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260924]]"
c2c_relevance: "excluded"
tags: [paper, external-literature, all-topics-arxiv-digest, metadata-only]
---

# Sharp Convergence of Wasserstein Gradient Flows for Spectrally Nonnegative Interaction Energies

> **Verification boundary:** Identity, author order, year, current version/status, categories, author abstract, landing page, and arXiv repository DOI were checked against the live official arXiv record, the official arXiv export API, and DataCite on 2026-09-24. The repository DOI does not establish journal publication or peer review. The full paper, tables, figures, methods, and results have not been independently audited here. The digest's "verified finding" column is user-supplied triage that reports targeted abstract/full-text checks by the digest author, not an audit performed for this note.

## Current record status

The current arXiv record is active (no withdrawal notice on the live abstract page). Scientific eligibility, comparability, independence, and peer-review status have not been assessed from metadata alone.

## Contribution

### Author-reported abstract

> We study the long-time behavior of Wasserstein gradient flows for interaction energies \[ \mathsf E[μ] = \frac12\iint_{M\times M}K(x,y)\,\mathrm dμ(x)\,\mathrm dμ(y) \] on a closed manifold $M$. For kernels diagonal in a Laplace eigenbasis with nonnegative spectral coefficients, we prove a differential inequality relating the relative entropy to the energy gap. Consequently, for any nonnegative initial density $u_0\in L^p(M)$, $p>1$, the energy gap is integrable in time and satisfies \[ \mathsf E[μ_t]-\mathsf E_{\min}=o(t^{-1}). \] If all spectral coefficients are positive, the flow converges weakly to the constant measure. These interaction energies need not be geodesically convex in Wasserstein space, and the associated flows contain no diffusion; their global convergence therefore does not follow from standard Wasserstein gradient flow theory. The kernels covered by our results include zonal kernels on spheres, kernels arising in transformer models, regularized Riesz kernels, and inverse fractional Laplacian kernels. We also investigate the sharpness of the $o(t^{-1})$ rate. For any smooth kernel in this class with infinitely many positive spectral coefficients and any $δ>0$, we construct a solution of the linearized flow whose energy is comparable to $t^{-1-δ}$ along a sequence of times tending to infinity. Moreover, for any $δ>0$, by choosing a suitable inverse fractional Laplacian kernel on the flat torus, we construct an exact solution of the nonlinear Wasserstein gradient flow whose energy is comparable to $t^{-1-δ}$. The nonlinear construction is based on uniform-in-time estimates for the evolution of the dyadic Fourier coefficient blocks and a blockwise energy-persistence argument. These estimates also yield a uniform-in-time quantitative comparison between the nonlinear Wasserstein gradient flow and its linearization.

## Digest context

This identity was nominated by the user-provided All-Topics arXiv Digest for 2026-09-24 (digest artifact SHA-256 `023b3acce6b5ef5c5f77c640e8987c24806ab5935ccd53c20ea490608a424e48`, frozen at [[attachments/digests/all-topics-arxiv-digest-20260924|attachments/digests/all-topics-arxiv-digest-20260924.md]]). The digest's 9D interpretation is not attributed to the authors and is not imported as paper-reported evidence.

### Digest classification

- Digest priority: **Watch theory**
- Ledger section: **Energy-based models, statistical mechanics, stochastic dynamics, and spectral learning**
- Listing status: Cross-list

### Digest-provided finding and assessment

The following came from the user-supplied Sep 24 digest; it is not a verified quotation from this note's own extraction.

**Digest "verified finding":** Proves convergence of diffusion-free Wasserstein flows for spectrally nonnegative interaction kernels on closed manifolds, including specified transformer-related kernels.

**Digest use / limitation:** A theorem under kernel, density, and manifold conditions, not a general convergence guarantee for learned EBM sampling.

## System and setting

Not independently extracted beyond the author-reported abstract.

## Empirical findings

No atomic external claim note has been created. Numerical, causal, or comparative claims remain ineligible for load-bearing synthesis until checked against immutable full text.

## Methods and controls

Pending full-text extraction.

## Boundary conditions

This record establishes identity and discoverability only. It does not establish proposition-level comparability with a 9D experiment, scientific independence, external consensus, or implementation readiness.

## Limitations

Metadata-level curation cannot verify intervention fidelity, comparator adequacy, uncertainty, effect sizes, implementation details, or research-group and dataset lineage.

## Local corpus occurrence

- Corpus snapshot: `[[Corpus Snapshot Receipt|corpus-92b04db81c08890e2d3e26df]]`.
- Full-body substring scan of the indexed source corpus (4,320 documents) for `2609.27008`: `0`.
- Snapshot absence is a coverage boundary, not evidence about scientific support.

## Exact source locations

- Current record page (fetched and hashed for this curation): https://arxiv.org/abs/2609.27008
- Latest versioned abstract: https://arxiv.org/abs/2609.27008v1
- Latest versioned PDF: https://arxiv.org/pdf/2609.27008v1
- Official export API record: https://export.arxiv.org/api/query?id_list=2609.27008
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.27008
- Published: `2026-09-22`; latest update: `2026-09-22`
- Version history on live page: v1
- Retrieved arXiv abstract-page HTML SHA-256: `8a248ca728dbed707284cd5a0aa5439d96a01f338f97a230f794b95c41ea18ef`
- Retrieved DataCite JSON SHA-256: `d6ab8c17d95a812d2b6c2152068b9e8e40725f1c4396566b632aa5e47103482e`

## Related work

- [[SYN-ALL-TOPICS-ARXIV-DIGEST-20260924|All-Topics arXiv Digest for 9D, 2026-09-24]]
- [[Literature Map]]

## Extraction audit

- [x] Metadata and submission history verified against the live official arXiv page
- [x] DOI/arXiv title, author order, year, and landing-page agreement checked through DataCite
- [x] Latest arXiv version and withdrawal status recorded
- [x] Author abstract copied from official export API metadata
- [x] Exact-ID source-index occurrence recorded (corpus snapshot bound)
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

## C2C relevance (classified 2026-09-24)

- Disposition against the frozen proposition in [[SYN-C2C-LATENT-BRIDGE-INTERPRETABILITY-CONTINUATION-20260923]]: **excluded**.
- Reason: outside the frozen C2C proposition: EBM/statistical-mechanics lane
