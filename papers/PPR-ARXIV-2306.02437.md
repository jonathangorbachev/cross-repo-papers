---
type: paper
provenance: external-literature
paper_id: PPR-ARXIV-2306.02437
title: "Data Quality in Imitation Learning"
authors: ["Belkhale, Suneel", "Cui, Yuchen", "Sadigh, Dorsa"]
year: 2023
doi: null
arxiv: "2306.02437v1"
url: "https://arxiv.org/abs/2306.02437v1"
latest_url: "https://arxiv.org/abs/2306.02437"
identity_status: verified-arxiv-page-conference-alias
authoritative_map_row: 21
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: []
primary_category: null
source_paths: ["https://arxiv.org/abs/2306.02437v1", "https://papers.neurips.cc/paper_files/paper/2023/file/fe692980c5d9732cf153ce27947653a7-Paper-Conference.pdf", "/Users/jonathangorbachev/dev/9d-learnability-integration/foundations/lit.md"]
extraction_status: metadata-and-abstract-verified-from-arxiv-page-full-text-not-read
metadata_verified_on: 2026-09-02
created_from_corpus: corpus-7ca780b83ff718e813410163
learnability_source_sha256: "c4a91aefdc1042a112ca0c4fce0ce7a51ee21270a772a049b006f804c81a2984"
pipeline_map: "[[SYN-LEARNABILITY-PIPELINE-LAYER-MAP-20260902]]"
tags: [paper, external-literature, learnability, pipeline-map, resolved-alias]
---

# Data Quality in Imitation Learning

> **Verification boundary:** This arXiv identity and immutable version were matched by exact title to method row 21 in the authoritative learnability map. Authors and abstract were read from the primary arXiv abstract page. The full paper and publication DOI, if any, have not been independently audited.

## Contribution

### Author-reported abstract

> In supervised learning, the question of data quality and curation has been over-shadowed in recent years by increasingly more powerful and expressive models that can ingest internet-scale data. However, in offline learning for robotics, we simply lack internet scale data, and so high quality datasets are a necessity. This is especially true in imitation learning (IL), a sample efficient paradigm for robot learning using expert demonstrations. Policies learned through IL suffer from state distribution shift at test time due to compounding errors in action prediction, which leads to unseen states that the policy cannot recover from. Instead of designing new algorithms to address distribution shift, an alternative perspective is to develop new ways of assessing and curating datasets. There is growing evidence that the same IL algorithms can have substantially different performance across different datasets. This calls for a formalism for defining metrics of "data quality" that can further be leveraged for data curation. In this work, we take the first step toward formalizing data quality for imitation learning through the lens of distribution shift: a high quality dataset encourages the policy to stay in distribution at test time. We propose two fundamental properties that shape the quality of a dataset: i) action divergence: the mismatch between the expert and learned policy at certain states; and ii) transition diversity: the noise present in the system for a given state and action. We investigate the combined effect of these two key properties in imitation learning theoretically, and we empirically analyze models trained on a variety of different data sources. We show that state diversity is not always beneficial, and we demonstrate how action divergence and transition diversity interact in practice.

## Inclusion in the authoritative learnability map

- Method row: 21 (`Data Quality in Imitation Learning (action divergence + transition diversity)`)
- Source line: 96
- Source: `/Users/jonathangorbachev/dev/9d-learnability-integration/foundations/lit.md`
- Newline-inclusive source SHA-256: `c4a91aefdc1042a112ca0c4fce0ce7a51ee21270a772a049b006f804c81a2984`
- Row's original primary source: https://papers.neurips.cc/paper_files/paper/2023/file/fe692980c5d9732cf153ce27947653a7-Paper-Conference.pdf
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

- Versioned abstract: https://arxiv.org/abs/2306.02437v1
- PDF: https://arxiv.org/pdf/2306.02437v1
- Authoritative map row 21: `/Users/jonathangorbachev/dev/9d-learnability-integration/foundations/lit.md:96`
- Row's original primary source: https://papers.neurips.cc/paper_files/paper/2023/file/fe692980c5d9732cf153ce27947653a7-Paper-Conference.pdf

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
