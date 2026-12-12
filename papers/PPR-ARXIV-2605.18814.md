---
type: paper
provenance: external-literature
paper_id: PPR-ARXIV-2605.18814
title: "How Faithful Is Trajectory-Based Data Attribution? Error Sources, Remedies, and Practical Guidelines"
authors: ["Junwei Deng", "Pingbang Hu", "Suliang Jin", "Hao Lu", "Jiachen T. Wang", "Shichang Zhang", "Jiaqi W. Ma"]
year: 2026
doi: null
arxiv: "2605.18814v1"
url: "https://arxiv.org/abs/2605.18814v1"
latest_url: "https://arxiv.org/abs/2605.18814"
identity_status: verified-arxiv
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.LG"]
primary_category: "cs.LG"
source_paths: ["https://export.arxiv.org/api/query?id_list=2605.18814", "https://arxiv.org/abs/2605.18814v1", "/Users/jonathangorbachev/dev/9d-learnability-integration/foundations/lit.md"]
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-02
created_from_corpus: corpus-7ca780b83ff718e813410163
learnability_source_sha256: "c4a91aefdc1042a112ca0c4fce0ce7a51ee21270a772a049b006f804c81a2984"
pipeline_map: "[[SYN-LEARNABILITY-PIPELINE-LAYER-MAP-20260902]]"
tags: [paper, external-literature, learnability, pipeline-map]
---

# How Faithful Is Trajectory-Based Data Attribution? Error Sources, Remedies, and Practical Guidelines

> **Verification boundary:** arXiv identity, latest version, authors, categories, and abstract were checked through the official API. The full paper, tables, figures, methods, and reported results have not been independently extracted for this note.

## Contribution

### Author-reported abstract

> Trajectory-based data attribution methods estimate the influence of training samples on model predictions by unrolling the training trajectory. They are widely used in applications such as data selection, data valuation, and model diagnosis, but there is a lack of comprehensive error analysis of these methods, raising concerns about method faithfulness and hindering reliable deployment. In this work, we provide the first systematic analysis of error sources in trajectory-based data attribution, together with concrete remedies to mitigate them and practical guidelines for downstream use. We organize the total error into three categories, config-level, algorithm-level, and system-level. We make three contributions. First, we identify optimizer mismatch as the dominant config-level error: existing methods derive their attribution under the assumption of SGD, even for models trained with the modern de facto optimizer AdamW. We propose AdamW-influence to fully account for AdamW's optimization dynamics, yielding improvements from 10% to over 300% in Spearman correlation between estimated and ground-truth influence across four settings spanning MLP, CNN, GPT-2, and Llama 3.2-1B. Second, we isolate the remaining algorithm-level error arising from the first-order Taylor approximation, identify the learning rate and trajectory length as factors governing the error magnitude, and derive a closed-form error proxy that can be evaluated along the original trajectory without retraining. Third, we translate these insights into practical guidelines for data selection by unifying offline and online strategies under a K-step look-ahead framework. Under this framework, online selection with a short horizon often matches or exceeds offline, and the optimal horizon can be tuned jointly with the learning rate. Together, these results turn the framework into an actionable selection recipe for practitioners.

## Inclusion in the authoritative learnability map

- Source: `/Users/jonathangorbachev/dev/9d-learnability-integration/foundations/lit.md`
- Newline-inclusive source SHA-256: `c4a91aefdc1042a112ca0c4fce0ce7a51ee21270a772a049b006f804c81a2984`
- Source line occurrences: 457, 503, 524
- Numbered method rows: none; expansion/prose reference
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

- Versioned abstract: https://arxiv.org/abs/2605.18814v1
- PDF: https://arxiv.org/pdf/2605.18814v1
- API metadata/abstract: https://export.arxiv.org/api/query?id_list=2605.18814
- Published: `2026-05-12T09:50:45Z`; updated: `2026-05-12T09:50:45Z`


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
