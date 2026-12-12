---
type: paper
provenance: external-literature
paper_id: PPR-ARXIV-2208.10483
title: "Prioritizing Samples in Reinforcement Learning with Reducible Loss"
authors: ["Sujit, Shivakanth", "Nath, Somjit", "Braga, Pedro H. M.", "Kahou, Samira Ebrahimi"]
year: 2022
doi: null
arxiv: "2208.10483v3"
url: "https://arxiv.org/abs/2208.10483v3"
latest_url: "https://arxiv.org/abs/2208.10483"
identity_status: verified-arxiv-page-conference-alias
authoritative_map_row: 39
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: []
primary_category: null
source_paths: ["https://arxiv.org/abs/2208.10483v3", "https://proceedings.neurips.cc/paper_files/paper/2023/file/48726631f87322012c6be38e00c72a47-Paper-Conference.pdf", "/Users/jonathangorbachev/dev/9d-learnability-integration/foundations/lit.md"]
extraction_status: metadata-and-abstract-verified-from-arxiv-page-full-text-not-read
metadata_verified_on: 2026-09-02
created_from_corpus: corpus-7ca780b83ff718e813410163
learnability_source_sha256: "c4a91aefdc1042a112ca0c4fce0ce7a51ee21270a772a049b006f804c81a2984"
pipeline_map: "[[SYN-LEARNABILITY-PIPELINE-LAYER-MAP-20260902]]"
tags: [paper, external-literature, learnability, pipeline-map, resolved-alias]
---

# Prioritizing Samples in Reinforcement Learning with Reducible Loss

> **Verification boundary:** This arXiv identity and immutable version were matched by exact title to method row 39 in the authoritative learnability map. Authors and abstract were read from the primary arXiv abstract page. The full paper and publication DOI, if any, have not been independently audited.

## Contribution

### Author-reported abstract

> Most reinforcement learning algorithms take advantage of an experience replay buffer to repeatedly train on samples the agent has observed in the past. Not all samples carry the same amount of significance and simply assigning equal importance to each of the samples is a na\"ive strategy. In this paper, we propose a method to prioritize samples based on how much we can learn from a sample. We define the learn-ability of a sample as the steady decrease of the training loss associated with this sample over time. We develop an algorithm to prioritize samples with high learn-ability, while assigning lower priority to those that are hard-to-learn, typically caused by noise or stochasticity. We empirically show that our method is more robust than random sampling and also better than just prioritizing with respect to the training loss, i.e. the temporal difference loss, which is used in prioritized experience replay.

## Inclusion in the authoritative learnability map

- Method row: 39 (`ReLo — reducible loss prioritization`)
- Source line: 119
- Source: `/Users/jonathangorbachev/dev/9d-learnability-integration/foundations/lit.md`
- Newline-inclusive source SHA-256: `c4a91aefdc1042a112ca0c4fce0ce7a51ee21270a772a049b006f804c81a2984`
- Row's original primary source: https://proceedings.neurips.cc/paper_files/paper/2023/file/48726631f87322012c6be38e00c72a47-Paper-Conference.pdf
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

- Versioned abstract: https://arxiv.org/abs/2208.10483v3
- PDF: https://arxiv.org/pdf/2208.10483v3
- Authoritative map row 39: `/Users/jonathangorbachev/dev/9d-learnability-integration/foundations/lit.md:119`
- Row's original primary source: https://proceedings.neurips.cc/paper_files/paper/2023/file/48726631f87322012c6be38e00c72a47-Paper-Conference.pdf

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
