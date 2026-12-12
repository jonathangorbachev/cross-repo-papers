---
type: paper
provenance: external-literature
paper_id: "PPR-DOI-EA1C723DA29047FF"
title: "Non-normal spectral signatures of instability in neural network training dynamics"
authors: ["Ghosh, Souvik"]
year: 2026
doi: "10.48550/arxiv.2605.23476"
doi_type: arxiv-repository-doi
arxiv: "2605.23476v1"
arxiv_version: "v1"
url: "https://doi.org/10.48550/arxiv.2605.23476"
latest_url: "https://arxiv.org/abs/2605.23476"
identity_status: verified-arxiv-and-datacite
publication_status: arxiv-preprint
eligibility_status: metadata-only-not-assessed
withdrawal_notice: null
peer_review_status: not-established-by-repository-doi
independence_group: unresolved
datasets: []
models: []
tasks: []
source_paths: ["https://arxiv.org/abs/2605.23476v1", "https://arxiv.org/pdf/2605.23476v1.pdf", "https://api.datacite.org/dois/10.48550/arxiv.2605.23476", "https://arxiv.org/html/2605.23476v1"]
arxiv_abs_html_sha256: "f28041bc97e66e84983a4f97453630917db5a367100d5d896fd0890974517f7a"
datacite_json_sha256: "b71eb537531e39217136da6dff4f31eec69e258e31179e796ce5c4c5b9c32261"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-20
created_from_corpus: "corpus-92c24eab30e4e33a6b31c1f2"
nomination_status: "user-nominated-pseudospectra-reading-map"
tags: ["paper", "external-literature", "metadata-only", "pseudospectra-reading-map"]
---

# Non-normal spectral signatures of instability in neural network training dynamics

> [!warning] Evidence boundary
> The arXiv identity, version, title, author list, abstract, and repository DOI were verified against the official arXiv page and DataCite. The repository DOI does not establish journal publication or peer review. The full paper was not claim-audited, so this note is not consensus-eligible.

## Contribution

### Author-reported abstract

> Training instabilities in deep networks - loss spikes, oscillatory convergence, and gradient pathologies - are empirically prevalent but lack a rigorous operator-theoretic explanation. We show that the linearized update operators for practically used optimizers are generically non-normal: for Adam, non-normality is controlled by the commutator [H, M] between the Hessian and the diagonal adaptive preconditioner, while for SGD with momentum it arises from the augmented state-space structure of the update map. Applying non-normal stability theory to these operators, we derive a conservative pseudospectral precursor bound in which \kappa(V) serves as an early-warning indicator of transient amplification even when the spectral radius remains below one, and we establish that exceptional points of the update operator appear as the \kappa(V) -> \infty limiting case of this framework. Numerical experiments on two-layer networks confirm that the spectral radius \rho(J) provides no separation between stable and unstable training phases while \kappa(V) separates them by approximately one order of magnitude, complementing the classical sharpness criterion with a continuous severity measure of non-normal amplification. These results establish non-Hermitian operator theory as a useful and underexplored framework for neural network optimization stability, offering a diagnostic language and proof-of-concept benchmark for understanding adaptive optimization stability.

## Curated role

- Collection entry: `M04`.
- Curator-provided role and boundary: Studies non-normal linearized optimizer dynamics, pseudospectra, and eigenvector conditioning; small synthetic MLP experiments and a quasi-static Adam approximation limit scope ([paper](https://arxiv.org/html/2605.23476v1)).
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
