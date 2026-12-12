---
type: paper
provenance: external-literature
paper_id: PPR-ARXIV-1906.01827
title: "Coresets for Data-efficient Training of Machine Learning Models"
authors: ["Mirzasoleiman, Baharan", "Bilmes, Jeff", "Leskovec, Jure"]
year: 2019
doi: null
arxiv: "1906.01827v3"
url: "https://arxiv.org/abs/1906.01827v3"
latest_url: "https://arxiv.org/abs/1906.01827"
identity_status: verified-arxiv-page-conference-alias
authoritative_map_row: 82
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: []
primary_category: null
source_paths: ["https://arxiv.org/abs/1906.01827v3", "https://proceedings.mlr.press/v119/mirzasoleiman20a/mirzasoleiman20a-supp.pdf", "/Users/jonathangorbachev/dev/9d-learnability-integration/foundations/lit.md"]
extraction_status: metadata-and-abstract-verified-from-arxiv-page-full-text-not-read
metadata_verified_on: 2026-09-02
created_from_corpus: corpus-7ca780b83ff718e813410163
learnability_source_sha256: "c4a91aefdc1042a112ca0c4fce0ce7a51ee21270a772a049b006f804c81a2984"
pipeline_map: "[[SYN-LEARNABILITY-PIPELINE-LAYER-MAP-20260902]]"
tags: [paper, external-literature, learnability, pipeline-map, resolved-alias]
---

# Coresets for Data-efficient Training of Machine Learning Models

> **Verification boundary:** This arXiv identity and immutable version were matched by exact title to method row 82 in the authoritative learnability map. Authors and abstract were read from the primary arXiv abstract page. The full paper and publication DOI, if any, have not been independently audited.

## Contribution

### Author-reported abstract

> Incremental gradient (IG) methods, such as stochastic gradient descent and its variants are commonly used for large scale optimization in machine learning. Despite the sustained effort to make IG methods more data-efficient, it remains an open question how to select a training data subset that can theoretically and practically perform on par with the full dataset. Here we develop CRAIG, a method to select a weighted subset (or coreset) of training data that closely estimates the full gradient by maximizing a submodular function. We prove that applying IG to this subset is guaranteed to converge to the (near)optimal solution with the same convergence rate as that of IG for convex optimization. As a result, CRAIG achieves a speedup that is inversely proportional to the size of the subset. To our knowledge, this is the first rigorous method for data-efficient training of general machine learning models. Our extensive set of experiments show that CRAIG, while achieving practically the same solution, speeds up various IG methods by up to 6x for logistic regression and 3x for training deep neural networks.

## Inclusion in the authoritative learnability map

- Method row: 82 (`CRAIG`)
- Source line: 177
- Source: `/Users/jonathangorbachev/dev/9d-learnability-integration/foundations/lit.md`
- Newline-inclusive source SHA-256: `c4a91aefdc1042a112ca0c4fce0ce7a51ee21270a772a049b006f804c81a2984`
- Row's original primary source: https://proceedings.mlr.press/v119/mirzasoleiman20a/mirzasoleiman20a-supp.pdf
- Corpus snapshot used for discovery: `corpus-7ca780b83ff718e813410163`

## Pipeline placement

See [[SYN-LEARNABILITY-PIPELINE-LAYER-MAP-20260902|Learnability Literature by Pipeline Layer]]. Placement is triage based on verified abstract plus the existing source-map description, not a full-text result audit.

## System and setting

Not independently extracted beyond the author abstract and source-map row.

## Empirical findings

No atomic effect claim has been promoted from this identity record.

## Methods and controls

Pending full-text extraction.

## Boundary conditions

The arXiv and conference/project links were matched by title. Publication DOI and research-lineage deduplication remain unresolved.

## Limitations

Metadata-level curation cannot verify intervention fidelity, comparator adequacy, uncertainty, or downstream effect claims.

## Exact source locations

- Versioned abstract: https://arxiv.org/abs/1906.01827v3
- PDF: https://arxiv.org/pdf/1906.01827v3
- Authoritative map row 82: `/Users/jonathangorbachev/dev/9d-learnability-integration/foundations/lit.md:177`
- Row's original primary source: https://proceedings.mlr.press/v119/mirzasoleiman20a/mirzasoleiman20a-supp.pdf

## Related work

- [[SYN-LEARNABILITY-PIPELINE-LAYER-MAP-20260902|Learnability Literature by Pipeline Layer]]

## Extraction audit

- [x] Exact title matched across the map and primary arXiv page
- [x] Immutable arXiv version recorded
- [x] Author abstract copied from the primary page
- [x] Source-map row bound by line and SHA-256
- [ ] Publication DOI checked
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions, comparators, and lineage resolved
