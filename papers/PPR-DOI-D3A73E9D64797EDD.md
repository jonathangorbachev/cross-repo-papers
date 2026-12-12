---
type: paper
provenance: external-literature
paper_id: "PPR-DOI-D3A73E9D64797EDD"
title: "Neural-Guided Domain Restriction to Accelerate Pseudospectra Computation for Structured Non-normal Banded Matrices"
authors: ["Punia, Amit", "Kumar, Rakesh", "Lal, Madan"]
year: 2026
doi: "10.48550/arxiv.2605.04550"
doi_type: arxiv-repository-doi
arxiv: "2605.04550v1"
arxiv_version: "v1"
url: "https://doi.org/10.48550/arxiv.2605.04550"
latest_url: "https://arxiv.org/abs/2605.04550"
identity_status: verified-arxiv-and-datacite
publication_status: arxiv-preprint
eligibility_status: metadata-only-not-assessed
withdrawal_notice: null
peer_review_status: not-established-by-repository-doi
independence_group: unresolved
datasets: []
models: []
tasks: []
source_paths: ["https://arxiv.org/abs/2605.04550v1", "https://arxiv.org/pdf/2605.04550v1.pdf", "https://api.datacite.org/dois/10.48550/arxiv.2605.04550", "https://arxiv.org/html/2605.04550v1"]
arxiv_abs_html_sha256: "61b39809a47f310699d744ac6e1eccbd8d5721b67763e9b0b65187b3d18b2928"
datacite_json_sha256: "ef60fa362069418d8fadaa08084861274965ef6294cb63ad4cfa74f413a1b345"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-20
created_from_corpus: "corpus-92c24eab30e4e33a6b31c1f2"
nomination_status: "user-nominated-pseudospectra-reading-map"
tags: ["paper", "external-literature", "metadata-only", "pseudospectra-reading-map"]
---

# Neural-Guided Domain Restriction to Accelerate Pseudospectra Computation for Structured Non-normal Banded Matrices

> [!warning] Evidence boundary
> The arXiv identity, version, title, author list, abstract, and repository DOI were verified against the official arXiv page and DataCite. The repository DOI does not establish journal publication or peer review. The full paper was not claim-audited, so this note is not consensus-eligible.

## Contribution

### Author-reported abstract

> Computing pseudospectra of non-normal matrices is essential for understanding the stability and transient behavior of dynamical systems. Such analysis is critical in applications including fluid dynamics, control systems, and differential operators, where non-normality can lead to significant transient amplification and sensitivity to perturbations that are not captured by eigenvalue analysis alone. At large scales, commonly used numerical approaches for pseudospectra computation can become computationally demanding, as they require repeated auxiliary computations to identify spectrally sensitive regions in the complex plane. We present a neural network-based approach that predicts sensitive regions directly from matrix features, thereby avoiding exhaustive pseudospectra evaluation across the entire complex plane. We calibrate the prediction threshold on validation data to ensure reliable coverage of sensitive regions. The trained neural network guides the selection of grid points requiring full computation, enabling focused computation only where necessary. The approach provides a practical preprocessing strategy for efficient pseudospectra computation. Numerical experiments on non-normal banded matrices demonstrate substantial speedup compared to full grid-based numerical evaluation while maintaining high accuracy in identifying sensitive regions.

## Curated role

- Collection entry: `T05`.
- Curator-provided role and boundary: Uses a classifier to identify where exact pseudospectrum computation is needed; this is **ML for computing pseudospectra**, not pseudospectra explaining neural networks ([paper](https://arxiv.org/html/2605.04550v1)).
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
