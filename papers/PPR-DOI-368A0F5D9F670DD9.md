---
type: paper
provenance: external-literature
paper_id: "PPR-DOI-368A0F5D9F670DD9"
title: "DAGGER: Gradient-Free Construction of Transiently Amplifying Networks under Hard Connectivity Constraints"
authors: ["Ferguson, James C."]
year: 2026
doi: "10.48550/arxiv.2606.01227"
doi_type: arxiv-repository-doi
arxiv: "2606.01227v1"
arxiv_version: "v1"
url: "https://doi.org/10.48550/arxiv.2606.01227"
latest_url: "https://arxiv.org/abs/2606.01227"
identity_status: verified-arxiv-and-datacite
publication_status: arxiv-preprint
eligibility_status: metadata-only-not-assessed
withdrawal_notice: null
peer_review_status: not-established-by-repository-doi
independence_group: unresolved
datasets: []
models: []
tasks: []
source_paths: ["https://arxiv.org/abs/2606.01227v1", "https://arxiv.org/pdf/2606.01227v1.pdf", "https://api.datacite.org/dois/10.48550/arxiv.2606.01227", "https://arxiv.org/pdf/2606.01227"]
arxiv_abs_html_sha256: "62cb2a077aedebe25c687fc0801d5eabd3c3c7c32fd7202c89c852b14b57c81e"
datacite_json_sha256: "3abecfd110a1948fd186c8008e0f9a85e5943f2bab5d90dc288be33a9d811581"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-20
created_from_corpus: "corpus-92c24eab30e4e33a6b31c1f2"
nomination_status: "user-nominated-pseudospectra-reading-map"
tags: ["paper", "external-literature", "metadata-only", "pseudospectra-reading-map"]
---

# DAGGER: Gradient-Free Construction of Transiently Amplifying Networks under Hard Connectivity Constraints

> [!warning] Evidence boundary
> The arXiv identity, version, title, author list, abstract, and repository DOI were verified against the official arXiv page and DataCite. The repository DOI does not establish journal publication or peer review. The full paper was not claim-audited, so this note is not consensus-eligible.

## Contribution

### Author-reported abstract

> Many networks not only support but also rely on transient non-normal amplification, an orders-of-magnitude increase in the activity of an otherwise stable system. Constructing such networks under hard sign/sparsity/diagonal constraints -- the regime relevant for biological connectomes and structured RNN initializations -- has so far required either gradient-based local search with thousands of inner-loop eigendecompositions or Schur-form direct construction in an abstract basis that breaks the constraints under projection. Here we introduce DAGGER (Directed Acyclic Graph Guided Edge Reweighting), a gradient-free single-pass algorithm. Given a stable signed sparse matrix, DAGGER produces an output with the same sign, sparsity, and diagonal. A single scalar $\beta$ controls a Wasserstein-2 budget that smoothly trades exact multiset preservation ($\beta = 0$) for amplification; peak amplification grows essentially without bound with $\beta$, empirically reaching $10^{10}$ before numerical overflow. DAGGER matches or exceeds gradient-based methods at multiset preservation in a single forward pass -- 30-100$\times$ fewer eigendecompositions than a typical gradient inner loop -- and at moderate $\beta$ beats them by orders of magnitude with connectivity exactly preserved. We develop the algorithm, compare it to the existing methods and on a downstream signal-detection task, and examine the diagnostics that show why DAGGER is structurally different from other amplifying networks.

## Curated role

- Collection entry: `M07`.
- Curator-provided role and boundary: Constructs stable signed sparse networks with tunable transient amplification and reports pseudospectral changes; synthetic network construction, not inspection of a pretrained LLM ([paper](https://arxiv.org/pdf/2606.01227)).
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
