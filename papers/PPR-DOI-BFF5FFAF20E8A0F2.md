---
type: paper
provenance: external-literature
paper_id: "PPR-DOI-BFF5FFAF20E8A0F2"
title: "How Robust are Deep Neural Networks?"
authors: ["Sengupta, Biswa", "Friston, Karl J."]
year: 2018
doi: "10.48550/arxiv.1804.11313"
doi_type: arxiv-repository-doi
arxiv: "1804.11313v1"
arxiv_version: "v1"
url: "https://doi.org/10.48550/arxiv.1804.11313"
latest_url: "https://arxiv.org/abs/1804.11313"
identity_status: verified-arxiv-and-datacite
publication_status: arxiv-preprint
eligibility_status: metadata-only-not-assessed
withdrawal_notice: null
peer_review_status: not-established-by-repository-doi
independence_group: unresolved
datasets: []
models: []
tasks: []
source_paths: ["https://arxiv.org/abs/1804.11313v1", "https://arxiv.org/pdf/1804.11313v1.pdf", "https://api.datacite.org/dois/10.48550/arxiv.1804.11313", "https://arxiv.org/pdf/1804.11313"]
arxiv_abs_html_sha256: "50de2e8123ac7a0a979db78af257e922a12ed832e7acd0f6bddbc6ff7e4eeabd"
datacite_json_sha256: "99ae594d3d4a2cd870e5eeb26195def2d16cb64db6b6da56fa58f6fc284a6d79"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-20
created_from_corpus: "corpus-92c24eab30e4e33a6b31c1f2"
nomination_status: "user-nominated-pseudospectra-reading-map"
tags: ["paper", "external-literature", "metadata-only", "pseudospectra-reading-map"]
---

# How Robust are Deep Neural Networks?

> [!warning] Evidence boundary
> The arXiv identity, version, title, author list, abstract, and repository DOI were verified against the official arXiv page and DataCite. The repository DOI does not establish journal publication or peer review. The full paper was not claim-audited, so this note is not consensus-eligible.

## Contribution

### Author-reported abstract

> Convolutional and Recurrent, deep neural networks have been successful in machine learning systems for computer vision, reinforcement learning, and other allied fields. However, the robustness of such neural networks is seldom apprised, especially after high classification accuracy has been attained. In this paper, we evaluate the robustness of three recurrent neural networks to tiny perturbations, on three widely used datasets, to argue that high accuracy does not always mean a stable and a robust (to bounded perturbations, adversarial attacks, etc.) system. Especially, normalizing the spectrum of the discrete recurrent network to bound the spectrum (using power method, Rayleigh quotient, etc.) on a unit disk produces stable, albeit highly non-robust neural networks. Furthermore, using the $\epsilon$-pseudo-spectrum, we show that training of recurrent networks, say using gradient-based methods, often result in non-normal matrices that may or may not be diagonalizable. Therefore, the open problem lies in constructing methods that optimize not only for accuracy but also for the stability and the robustness of the underlying neural network, a criterion that is distinct from the other.

## Curated role

- Collection entry: `M01`.
- Curator-provided role and boundary: Uses pseudospectra of RNN/LSTM/GRU recurrent weights to challenge eigenvalue-only stability/robustness conclusions; three benchmark tasks, not a general guarantee about full gated dynamics ([paper](https://arxiv.org/pdf/1804.11313)).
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
