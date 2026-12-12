---
type: paper
provenance: external-literature
paper_id: "PPR-DOI-A9765CBE55FFAEBF"
title: "Non-normal Recurrent Neural Network (nnRNN): learning long time dependencies while improving expressivity with transient dynamics"
authors: ["Kerg, Giancarlo", "Goyette, Kyle", "Touzel, Maximilian Puelma", "Gidel, Gauthier", "Vorontsov, Eugene", "Bengio, Yoshua", "Lajoie, Guillaume"]
year: 2019
doi: "10.48550/arxiv.1905.12080"
doi_type: arxiv-repository-doi
arxiv: "1905.12080v2"
arxiv_version: "v2"
url: "https://doi.org/10.48550/arxiv.1905.12080"
latest_url: "https://arxiv.org/abs/1905.12080"
identity_status: verified-arxiv-and-datacite
publication_status: arxiv-preprint
eligibility_status: metadata-only-not-assessed
withdrawal_notice: null
peer_review_status: not-established-by-repository-doi
independence_group: unresolved
datasets: []
models: []
tasks: []
source_paths: ["https://arxiv.org/abs/1905.12080v2", "https://arxiv.org/pdf/1905.12080v2.pdf", "https://api.datacite.org/dois/10.48550/arxiv.1905.12080", "https://arxiv.org/html/1905.12080v2"]
arxiv_abs_html_sha256: "999502bf0d63f1af9de386b34d722ab2988a6cb156f3af4a1737114aea7b3a2a"
datacite_json_sha256: "026cb4eb6f1db45e7966ba89d74618444fab01cee1c991c646925b8dc010916a"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-20
created_from_corpus: "corpus-92c24eab30e4e33a6b31c1f2"
nomination_status: "user-nominated-pseudospectra-reading-map"
tags: ["paper", "external-literature", "metadata-only", "pseudospectra-reading-map"]
---

# Non-normal Recurrent Neural Network (nnRNN): learning long time dependencies while improving expressivity with transient dynamics

> [!warning] Evidence boundary
> The arXiv identity, version, title, author list, abstract, and repository DOI were verified against the official arXiv page and DataCite. The repository DOI does not establish journal publication or peer review. The full paper was not claim-audited, so this note is not consensus-eligible.

## Contribution

### Author-reported abstract

> A recent strategy to circumvent the exploding and vanishing gradient problem in RNNs, and to allow the stable propagation of signals over long time scales, is to constrain recurrent connectivity matrices to be orthogonal or unitary. This ensures eigenvalues with unit norm and thus stable dynamics and training. However this comes at the cost of reduced expressivity due to the limited variety of orthogonal transformations. We propose a novel connectivity structure based on the Schur decomposition and a splitting of the Schur form into normal and non-normal parts. This allows to parametrize matrices with unit-norm eigenspectra without orthogonality constraints on eigenbases. The resulting architecture ensures access to a larger space of spectrally constrained matrices, of which orthogonal matrices are a subset. This crucial difference retains the stability advantages and training speed of orthogonal RNNs while enhancing expressivity, especially on tasks that require computations over ongoing input sequences.

## Curated role

- Collection entry: `N01`.
- Curator-provided role and boundary: Schur-based RNN parameterization allows non-normal transient dynamics without forcing orthogonal eigenvectors; adjacent architectural work, not direct pseudospectrum analysis ([paper](https://arxiv.org/html/1905.12080v2)).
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
