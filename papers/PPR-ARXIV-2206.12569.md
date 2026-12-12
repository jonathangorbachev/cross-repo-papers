---
type: paper
provenance: external-literature
paper_id: PPR-ARXIV-2206.12569
title: "Making Look-Ahead Active Learning Strategies Feasible with Neural Tangent Kernels"
authors: ["Mohamadi, Mohamad Amin", "Bae, Wonho", "Sutherland, Danica J."]
year: 2022
doi: null
arxiv: "2206.12569v1"
url: "https://arxiv.org/abs/2206.12569v1"
latest_url: "https://arxiv.org/abs/2206.12569"
identity_status: verified-arxiv-page-conference-alias
authoritative_map_row: 69
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: []
primary_category: null
source_paths: ["https://arxiv.org/abs/2206.12569v1", "https://proceedings.neurips.cc/paper_files/paper/2022/file/5132940b1bced8a7b28e9695d49d435a-Paper-Conference.pdf", "/Users/jonathangorbachev/dev/9d-learnability-integration/foundations/lit.md"]
extraction_status: metadata-and-abstract-verified-from-arxiv-page-full-text-not-read
metadata_verified_on: 2026-09-02
created_from_corpus: corpus-7ca780b83ff718e813410163
learnability_source_sha256: "c4a91aefdc1042a112ca0c4fce0ce7a51ee21270a772a049b006f804c81a2984"
pipeline_map: "[[SYN-LEARNABILITY-PIPELINE-LAYER-MAP-20260902]]"
tags: [paper, external-literature, learnability, pipeline-map, resolved-alias]
---

# Making Look-Ahead Active Learning Strategies Feasible with Neural Tangent Kernels

> **Verification boundary:** This arXiv identity and immutable version were matched by exact title to method row 69 in the authoritative learnability map. Authors and abstract were read from the primary arXiv abstract page. The full paper and publication DOI, if any, have not been independently audited.

## Contribution

### Author-reported abstract

> We propose a new method for approximating active learning acquisition strategies that are based on retraining with hypothetically-labeled candidate data points. Although this is usually infeasible with deep networks, we use the neural tangent kernel to approximate the result of retraining, and prove that this approximation works asymptotically even in an active learning setup -- approximating "look-ahead" selection criteria with far less computation required. This also enables us to conduct sequential active learning, i.e. updating the model in a streaming regime, without needing to retrain the model with SGD after adding each new data point. Moreover, our querying strategy, which better understands how the model's predictions will change by adding new data points in comparison to the standard ("myopic") criteria, beats other look-ahead strategies by large margins, and achieves equal or better performance compared to state-of-the-art methods on several benchmark datasets in pool-based active learning.

## Inclusion in the authoritative learnability map

- Method row: 69 (`MLMOC — most-likely model-output change via NTK look-ahead`)
- Source line: 159
- Source: `/Users/jonathangorbachev/dev/9d-learnability-integration/foundations/lit.md`
- Newline-inclusive source SHA-256: `c4a91aefdc1042a112ca0c4fce0ce7a51ee21270a772a049b006f804c81a2984`
- Row's original primary source: https://proceedings.neurips.cc/paper_files/paper/2022/file/5132940b1bced8a7b28e9695d49d435a-Paper-Conference.pdf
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

- Versioned abstract: https://arxiv.org/abs/2206.12569v1
- PDF: https://arxiv.org/pdf/2206.12569v1
- Authoritative map row 69: `/Users/jonathangorbachev/dev/9d-learnability-integration/foundations/lit.md:159`
- Row's original primary source: https://proceedings.neurips.cc/paper_files/paper/2022/file/5132940b1bced8a7b28e9695d49d435a-Paper-Conference.pdf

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
