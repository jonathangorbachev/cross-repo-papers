---
type: paper
provenance: external-literature
paper_id: PPR-ARXIV-2402.09739
title: "QuRating: Selecting High-Quality Data for Training Language Models"
authors: ["Wettig, Alexander", "Gupta, Aatmik", "Malik, Saumya", "Chen, Danqi"]
year: 2024
doi: null
arxiv: "2402.09739v3"
url: "https://arxiv.org/abs/2402.09739v3"
latest_url: "https://arxiv.org/abs/2402.09739"
identity_status: verified-arxiv-page-conference-alias
authoritative_map_row: 94
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: []
primary_category: null
source_paths: ["https://arxiv.org/abs/2402.09739v3", "https://proceedings.mlr.press/v235/wettig24a.html", "/Users/jonathangorbachev/dev/9d-learnability-integration/foundations/lit.md"]
extraction_status: metadata-and-abstract-verified-from-arxiv-page-full-text-not-read
metadata_verified_on: 2026-09-02
created_from_corpus: corpus-7ca780b83ff718e813410163
learnability_source_sha256: "c4a91aefdc1042a112ca0c4fce0ce7a51ee21270a772a049b006f804c81a2984"
pipeline_map: "[[SYN-LEARNABILITY-PIPELINE-LAYER-MAP-20260902]]"
tags: [paper, external-literature, learnability, pipeline-map, resolved-alias]
---

# QuRating: Selecting High-Quality Data for Training Language Models

> **Verification boundary:** This arXiv identity and immutable version were matched by exact title to method row 94 in the authoritative learnability map. Authors and abstract were read from the primary arXiv abstract page. The full paper and publication DOI, if any, have not been independently audited.

## Contribution

### Author-reported abstract

> Selecting high-quality pre-training data is important for creating capable language models, but existing methods rely on simple heuristics. We introduce QuRating, a method for selecting pre-training data that can capture human intuitions about data quality. In this paper, we investigate four qualities - writing style, required expertise, facts & trivia, and educational value - and find that LLMs are able to discern these qualities, especially when making pairwise judgments of texts. We train a QuRater model to learn scalar ratings from pairwise judgments, and use it to annotate a 260B training corpus with quality ratings for each of the four criteria. In our experiments, we select 30B tokens according to the different quality ratings and train 1.3B-parameter language models on the selected data. We find that it is important to balance quality and diversity. When we sample using quality ratings as logits over documents, our models obtain lower perplexity and stronger in-context learning performance than baselines. Our best model is based on educational value and performs similarly to a model trained with uniform sampling for 50% more steps. Beyond data selection, we use the quality ratings to construct a training curriculum which improves performance without changing the training dataset. We extensively analyze the quality ratings and discuss their characteristics, biases, and wider implications.

## Inclusion in the authoritative learnability map

- Method row: 94 (`QuRating`)
- Source line: 194
- Source: `/Users/jonathangorbachev/dev/9d-learnability-integration/foundations/lit.md`
- Newline-inclusive source SHA-256: `c4a91aefdc1042a112ca0c4fce0ce7a51ee21270a772a049b006f804c81a2984`
- Row's original primary source: https://proceedings.mlr.press/v235/wettig24a.html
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

- Versioned abstract: https://arxiv.org/abs/2402.09739v3
- PDF: https://arxiv.org/pdf/2402.09739v3
- Authoritative map row 94: `/Users/jonathangorbachev/dev/9d-learnability-integration/foundations/lit.md:194`
- Row's original primary source: https://proceedings.mlr.press/v235/wettig24a.html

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
