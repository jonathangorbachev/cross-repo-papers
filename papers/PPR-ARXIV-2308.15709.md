---
type: paper
provenance: external-literature
paper_id: PPR-ARXIV-2308.15709
title: "Threshold KNN-Shapley: A Linear-Time and Privacy-Friendly Approach to Data Valuation"
authors: ["Wang, Jiachen T.", "Zhu, Yuqing", "Wang, Yu-Xiang", "Jia, Ruoxi", "Mittal, Prateek"]
year: 2023
doi: null
arxiv: "2308.15709v2"
url: "https://arxiv.org/abs/2308.15709v2"
latest_url: "https://arxiv.org/abs/2308.15709"
identity_status: verified-arxiv-page-conference-alias
authoritative_map_row: 51
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: []
primary_category: null
source_paths: ["https://arxiv.org/abs/2308.15709v2", "https://proceedings.neurips.cc/paper_files/paper/2023/file/bdd5522a32b3a959a6d81fb6ddc1cb38-Paper-Conference.pdf", "/Users/jonathangorbachev/dev/9d-learnability-integration/foundations/lit.md"]
extraction_status: metadata-and-abstract-verified-from-arxiv-page-full-text-not-read
metadata_verified_on: 2026-09-02
created_from_corpus: corpus-7ca780b83ff718e813410163
learnability_source_sha256: "c4a91aefdc1042a112ca0c4fce0ce7a51ee21270a772a049b006f804c81a2984"
pipeline_map: "[[SYN-LEARNABILITY-PIPELINE-LAYER-MAP-20260902]]"
tags: [paper, external-literature, learnability, pipeline-map, resolved-alias]
---

# Threshold KNN-Shapley: A Linear-Time and Privacy-Friendly Approach to Data Valuation

> **Verification boundary:** This arXiv identity and immutable version were matched by exact title to method row 51 in the authoritative learnability map. Authors and abstract were read from the primary arXiv abstract page. The full paper and publication DOI, if any, have not been independently audited.

## Contribution

### Author-reported abstract

> Data valuation aims to quantify the usefulness of individual data sources in training machine learning (ML) models, and is a critical aspect of data-centric ML research. However, data valuation faces significant yet frequently overlooked privacy challenges despite its importance. This paper studies these challenges with a focus on KNN-Shapley, one of the most practical data valuation methods nowadays. We first emphasize the inherent privacy risks of KNN-Shapley, and demonstrate the significant technical difficulties in adapting KNN-Shapley to accommodate differential privacy (DP). To overcome these challenges, we introduce TKNN-Shapley, a refined variant of KNN-Shapley that is privacy-friendly, allowing for straightforward modifications to incorporate DP guarantee (DP-TKNN-Shapley). We show that DP-TKNN-Shapley has several advantages and offers a superior privacy-utility tradeoff compared to naively privatized KNN-Shapley in discerning data quality. Moreover, even non-private TKNN-Shapley achieves comparable performance as KNN-Shapley. Overall, our findings suggest that TKNN-Shapley is a promising alternative to KNN-Shapley, particularly for real-world applications involving sensitive data.

## Inclusion in the authoritative learnability map

- Method row: 51 (`Threshold-KNN-Shapley (TKNN-Shapley)`)
- Source line: 136
- Source: `/Users/jonathangorbachev/dev/9d-learnability-integration/foundations/lit.md`
- Newline-inclusive source SHA-256: `c4a91aefdc1042a112ca0c4fce0ce7a51ee21270a772a049b006f804c81a2984`
- Row's original primary source: https://proceedings.neurips.cc/paper_files/paper/2023/file/bdd5522a32b3a959a6d81fb6ddc1cb38-Paper-Conference.pdf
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

- Versioned abstract: https://arxiv.org/abs/2308.15709v2
- PDF: https://arxiv.org/pdf/2308.15709v2
- Authoritative map row 51: `/Users/jonathangorbachev/dev/9d-learnability-integration/foundations/lit.md:136`
- Row's original primary source: https://proceedings.neurips.cc/paper_files/paper/2023/file/bdd5522a32b3a959a6d81fb6ddc1cb38-Paper-Conference.pdf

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
