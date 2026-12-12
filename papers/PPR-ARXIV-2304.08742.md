---
type: paper
provenance: external-literature
paper_id: PPR-ARXIV-2304.08742
title: "Behavior Retrieval: Few-Shot Imitation Learning by Querying Unlabeled Datasets"
authors: ["Du, Maximilian", "Nair, Suraj", "Sadigh, Dorsa", "Finn, Chelsea"]
year: 2023
doi: null
arxiv: "2304.08742v2"
url: "https://arxiv.org/abs/2304.08742v2"
latest_url: "https://arxiv.org/abs/2304.08742"
identity_status: verified-arxiv-page-conference-alias
authoritative_map_row: 10
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: []
primary_category: null
source_paths: ["https://arxiv.org/abs/2304.08742v2", "https://sites.google.com/view/behaviorretrieval", "/Users/jonathangorbachev/dev/9d-learnability-integration/foundations/lit.md"]
extraction_status: metadata-and-abstract-verified-from-arxiv-page-full-text-not-read
metadata_verified_on: 2026-09-02
created_from_corpus: corpus-7ca780b83ff718e813410163
learnability_source_sha256: "c4a91aefdc1042a112ca0c4fce0ce7a51ee21270a772a049b006f804c81a2984"
pipeline_map: "[[SYN-LEARNABILITY-PIPELINE-LAYER-MAP-20260902]]"
tags: [paper, external-literature, learnability, pipeline-map, resolved-alias]
---

# Behavior Retrieval: Few-Shot Imitation Learning by Querying Unlabeled Datasets

> **Verification boundary:** This arXiv identity and immutable version were matched by exact title to method row 10 in the authoritative learnability map. Authors and abstract were read from the primary arXiv abstract page. The full paper and publication DOI, if any, have not been independently audited.

## Contribution

### Author-reported abstract

> Enabling robots to learn novel visuomotor skills in a data-efficient manner remains an unsolved problem with myriad challenges. A popular paradigm for tackling this problem is through leveraging large unlabeled datasets that have many behaviors in them and then adapting a policy to a specific task using a small amount of task-specific human supervision (i.e. interventions or demonstrations). However, how best to leverage the narrow task-specific supervision and balance it with offline data remains an open question. Our key insight in this work is that task-specific data not only provides new data for an agent to train on but can also inform the type of prior data the agent should use for learning. Concretely, we propose a simple approach that uses a small amount of downstream expert data to selectively query relevant behaviors from an offline, unlabeled dataset (including many sub-optimal behaviors). The agent is then jointly trained on the expert and queried data. We observe that our method learns to query only the relevant transitions to the task, filtering out sub-optimal or task-irrelevant data. By doing so, it is able to learn more effectively from the mix of task-specific and offline data compared to naively mixing the data or only using the task-specific data. Furthermore, we find that our simple querying approach outperforms more complex goal-conditioned methods by 20% across simulated and real robotic manipulation tasks from images. See https://sites.google.com/view/behaviorretrieval for videos and code.

## Inclusion in the authoritative learnability map

- Method row: 10 (`Behavior Retrieval`)
- Source line: 85
- Source: `/Users/jonathangorbachev/dev/9d-learnability-integration/foundations/lit.md`
- Newline-inclusive source SHA-256: `c4a91aefdc1042a112ca0c4fce0ce7a51ee21270a772a049b006f804c81a2984`
- Row's original primary source: https://sites.google.com/view/behaviorretrieval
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

- Versioned abstract: https://arxiv.org/abs/2304.08742v2
- PDF: https://arxiv.org/pdf/2304.08742v2
- Authoritative map row 10: `/Users/jonathangorbachev/dev/9d-learnability-integration/foundations/lit.md:85`
- Row's original primary source: https://sites.google.com/view/behaviorretrieval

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
