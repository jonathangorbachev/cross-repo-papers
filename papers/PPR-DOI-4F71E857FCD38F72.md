---
type: paper
provenance: external-literature
paper_id: "PPR-DOI-4F71E857FCD38F72"
title: "Pseudospectral Bounds for Transient Amplification in Coupled Gradient Descent"
authors: ["Ariq, Ahanaf Hasan"]
year: 2026
doi: "10.48550/arxiv.2606.04031"
doi_type: arxiv-repository-doi
arxiv: "2606.04031v2"
arxiv_version: "v2"
url: "https://doi.org/10.48550/arxiv.2606.04031"
latest_url: "https://arxiv.org/abs/2606.04031"
identity_status: verified-arxiv-and-datacite
publication_status: arxiv-preprint
eligibility_status: metadata-only-not-assessed
withdrawal_notice: null
peer_review_status: not-established-by-repository-doi
independence_group: unresolved
datasets: []
models: []
tasks: []
source_paths: ["https://arxiv.org/abs/2606.04031v2", "https://arxiv.org/pdf/2606.04031v2.pdf", "https://api.datacite.org/dois/10.48550/arxiv.2606.04031", "https://arxiv.org/pdf/2606.04031"]
arxiv_abs_html_sha256: "36362bee092b04c4f0ae3f5fb8d534fcc0121f81c6bed8250dc8acf71755bcd8"
datacite_json_sha256: "9de7a756f0cf9829894740b872eb6a99058663a905e64c674b339dd66298f76a"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-20
created_from_corpus: "corpus-92c24eab30e4e33a6b31c1f2"
nomination_status: "user-nominated-pseudospectra-reading-map"
tags: ["paper", "external-literature", "metadata-only", "pseudospectra-reading-map"]
---

# Pseudospectral Bounds for Transient Amplification in Coupled Gradient Descent

> [!warning] Evidence boundary
> The arXiv identity, version, title, author list, abstract, and repository DOI were verified against the official arXiv page and DataCite. The repository DOI does not establish journal publication or peer review. The full paper was not claim-audited, so this note is not consensus-eligible.

## Contribution

### Author-reported abstract

> Coupled gradient descent - where the update of one parameter depends on another - arises naturally in bilevel optimization, two-time-scale stochastic approximation, and generative adversarial networks. When the coupled Jacobian is block-triangular, asymptotic stability is determined by the spectral radii of the diagonal blocks, yet transient amplification before convergence can be arbitrarily large due to non-normality. We develop a sharp pseudospectral theory for block-triangular Jacobians J = \[\[A, 0], [C, D\]\], proving Kreiss-constant bounds of the form K(J) <= 2/(1-\gamma) + ||C||/(4(1-\gamma)) when \rho(A), \rho(D) <= \gamma < 1 and A, D are symmetric, and establishing matching minimax lower bounds. We characterize the critical coupling threshold for spectral instability and extend the theory to nearly self-referential systems via a Neumann-series perturbation framework. As a consequence, we obtain a finite-horizon O(K(J)^2 log(1/\delta)) iteration complexity bound. Framed as scaling laws for stochastic two-time-scale optimization, our results expose a non-asymptotic, instance-dependent regime of high-dimensional learning dynamics that is invisible to spectral-radius analysis. Experiments on linear-quadratic problems, IQC-based comparisons, and neural-network training confirm the theory.

## Curated role

- Collection entry: `M05`.
- Curator-provided role and boundary: Develops bounds for structured coupled-update Jacobians and illustrates transient effects in small optimization/GAN settings; theorem assumptions and local linearization matter, and proofs were not independently audited here ([paper](https://arxiv.org/pdf/2606.04031)).
- This role statement comes from the supplied reading map or C2C gap ledger; it is not promoted to an author claim.

## Evidence scope

- Identity: verified.
- Abstract: verified from the official arXiv record.
- Full text: not audited.
- Independent replication: not established.
- Consensus eligibility: no.

## Local provenance

- Local source candidate registry: no exact identifier record at the frozen corpus cut.

## Relations

- [[SYN-PSEUDOSPECTRA-NONNORMAL-HIDDEN-AMPLIFICATION-20260920]]
