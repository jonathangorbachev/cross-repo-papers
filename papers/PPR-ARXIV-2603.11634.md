---
type: paper
provenance: external-literature
paper_id: PPR-ARXIV-2603.11634
title: "Diversity You Can Actually Measure: A Fast, Model-Free Diversity Metric for Robotics Datasets"
authors: ["Sreevardhan Sirigiri", "Nathan Samuel de Lara", "Christopher Agia", "Florian Shkurti", "Fabio Ramos"]
year: 2026
doi: null
arxiv: "2603.11634v1"
url: "https://arxiv.org/abs/2603.11634v1"
latest_url: "https://arxiv.org/abs/2603.11634"
identity_status: verified-arxiv
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.RO"]
primary_category: "cs.RO"
source_paths: ["https://export.arxiv.org/api/query?id_list=2603.11634", "https://arxiv.org/abs/2603.11634v1", "/Users/jonathangorbachev/dev/9d-learnability-integration/foundations/lit.md"]
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-02
created_from_corpus: corpus-7ca780b83ff718e813410163
learnability_source_sha256: "c4a91aefdc1042a112ca0c4fce0ce7a51ee21270a772a049b006f804c81a2984"
pipeline_map: "[[SYN-LEARNABILITY-PIPELINE-LAYER-MAP-20260902]]"
tags: [paper, external-literature, learnability, pipeline-map]
---

# Diversity You Can Actually Measure: A Fast, Model-Free Diversity Metric for Robotics Datasets

> **Verification boundary:** arXiv identity, latest version, authors, categories, and abstract were checked through the official API. The full paper, tables, figures, methods, and reported results have not been independently extracted for this note.

## Contribution

### Author-reported abstract

> Robotics datasets for imitation learning typically consist of long-horizon trajectories of different lengths over states, actions, and high-dimensional observations (e.g., RGB video), making it non-trivial to quantify diversity in a way that respects the underlying trajectory structure and geometry. We extend Shannon and von Neumann entropy to this setting by defining signature transform-based entropy on the Gram matrix of a signature kernel over demonstrations, yielding entropy and diversity metrics that operate directly on the demonstration dataset. Building on these metrics, we study how dataset diversity affects generalization performance in robot imitation learning and propose a simple, model-free way to curate diverse demonstrations. We introduce FAKTUAL (FAst trajectory Kernel enTropy cUration for imitation Learning), a data curation algorithm that selects a subset of demonstrations maximizing entropy given a subset-size budget. FAKTUAL is fully model-free, requires no access to the imitation policy or rollouts, and adds negligible overhead relative to policy training. We evaluate our approach on image and state-based RoboMimic and MetaWorld benchmarks, as well as four real-world manipulation tasks. Across tasks and architectures, diversity-aware curation with FAKTUAL consistently improves downstream success rates over random selection, while being substantially more computationally efficient compared to recent robot data curation methods. Our results suggest that the entropy of demonstration datasets is a practical tool for understanding and improving dataset diversity in robot imitation learning.

## Inclusion in the authoritative learnability map

- Source: `/Users/jonathangorbachev/dev/9d-learnability-integration/foundations/lit.md`
- Newline-inclusive source SHA-256: `c4a91aefdc1042a112ca0c4fce0ce7a51ee21270a772a049b006f804c81a2984`
- Source line occurrences: 80, 241, 337, 366
- Numbered method rows: 5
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

- Versioned abstract: https://arxiv.org/abs/2603.11634v1
- PDF: https://arxiv.org/pdf/2603.11634v1
- API metadata/abstract: https://export.arxiv.org/api/query?id_list=2603.11634
- Published: `2026-03-12T07:54:43Z`; updated: `2026-03-12T07:54:43Z`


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
