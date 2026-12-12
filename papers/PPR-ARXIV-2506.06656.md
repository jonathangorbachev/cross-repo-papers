---
type: paper
provenance: external-literature
paper_id: PPR-ARXIV-2506.06656
title: "Rescaled Influence Functions: Accurate Data Attribution in High Dimension"
authors: ["Ittai Rubinstein", "Samuel B. Hopkins"]
year: 2025
doi: null
arxiv: "2506.06656v2"
url: "https://arxiv.org/abs/2506.06656v2"
latest_url: "https://arxiv.org/abs/2506.06656"
identity_status: verified-arxiv
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.LG", "stat.ML"]
primary_category: "cs.LG"
source_paths: ["https://export.arxiv.org/api/query?id_list=2506.06656", "https://arxiv.org/abs/2506.06656v2", "/Users/jonathangorbachev/dev/9d-learnability-integration/foundations/lit.md"]
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-02
created_from_corpus: corpus-7ca780b83ff718e813410163
learnability_source_sha256: "c4a91aefdc1042a112ca0c4fce0ce7a51ee21270a772a049b006f804c81a2984"
pipeline_map: "[[SYN-LEARNABILITY-PIPELINE-LAYER-MAP-20260902]]"
tags: [paper, external-literature, learnability, pipeline-map]
---

# Rescaled Influence Functions: Accurate Data Attribution in High Dimension

> **Verification boundary:** arXiv identity, latest version, authors, categories, and abstract were checked through the official API. The full paper, tables, figures, methods, and reported results have not been independently extracted for this note.

## Contribution

### Author-reported abstract

> How does the training data affect a model's behavior? This is the question we seek to answer with data attribution. The leading practical approaches to data attribution are based on influence functions (IF). IFs utilize a first-order Taylor approximation to efficiently predict the effect of removing a set of samples from the training set without retraining the model, and are used in a wide variety of machine learning applications. However, especially in the high-dimensional regime (# params $\geq Ω($# samples$)$), they are often imprecise and tend to underestimate the effect of sample removals, even for simple models such as logistic regression. We present rescaled influence functions (RIF), a new tool for data attribution which can be used as a drop-in replacement for influence functions, with little computational overhead but significant improvement in accuracy. We compare IF and RIF on a range of real-world datasets, showing that RIFs offer significantly better predictions in practice, and present a theoretical analysis explaining this improvement. Finally, we present a simple class of data poisoning attacks that would fool IF-based detections but would be detected by RIF.

## Inclusion in the authoritative learnability map

- Source: `/Users/jonathangorbachev/dev/9d-learnability-integration/foundations/lit.md`
- Newline-inclusive source SHA-256: `c4a91aefdc1042a112ca0c4fce0ce7a51ee21270a772a049b006f804c81a2984`
- Source line occurrences: 10, 148, 240, 341, 364, 398
- Numbered method rows: 63
- Corpus snapshot used for discovery: `corpus-7ca780b83ff718e813410163`

## Pipeline placement

See [[SYN-LEARNABILITY-PIPELINE-LAYER-MAP-20260902|Learnability Literature by Pipeline Layer]]. The placement there is a triage judgment based on verified metadata/abstract plus the existing source-map description; it is not a substitute for a full-text claim audit.

## System and setting

Not independently extracted beyond the author-reported abstract.

## Empirical findings

No atomic external claim note has been created. Numerical or causal claims remain ineligible for load-bearing synthesis until checked against the versioned paper.

## Methods and controls

Pending full-text extraction.

## Boundary conditions

This identity record establishes discoverability and source-map membership, not proposition-level comparability with 9D experiments.

## Limitations

Metadata-level curation cannot verify intervention fidelity, comparator adequacy, uncertainty, independence, or downstream outcome claims.

## Exact source locations

- Versioned abstract: https://arxiv.org/abs/2506.06656v2
- PDF: https://arxiv.org/pdf/2506.06656v2
- API metadata/abstract: https://export.arxiv.org/api/query?id_list=2506.06656
- Published: `2025-06-07T04:19:21Z`; updated: `2025-09-09T20:12:30Z`


## Related work

- [[SYN-LEARNABILITY-PIPELINE-LAYER-MAP-20260902|Learnability Literature by Pipeline Layer]]

## Extraction audit

- [x] Metadata verified against the official arXiv API
- [x] Versioned arXiv identity recorded
- [x] Author abstract copied from the API
- [x] Authoritative learnability source occurrence bound by line and SHA-256
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
