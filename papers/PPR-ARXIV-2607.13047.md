---
type: paper
provenance: external-literature
paper_id: PPR-ARXIV-2607.13047
title: "Targeted Recovery of Weight-Space Mechanisms From Neural Networks"
authors: ["Antoine Vigouroux", "Lee Sharkey"]
year: 2026
doi: null
arxiv: "2607.13047v1"
url: "https://arxiv.org/abs/2607.13047v1"
latest_url: "https://arxiv.org/abs/2607.13047"
identity_status: verified-arxiv
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.LG"]
primary_category: "cs.LG"
source_paths: ["https://export.arxiv.org/api/query?id_list=2607.13047", "https://arxiv.org/abs/2607.13047v1", "https://arxiv.org/pdf/2607.13047v1"]
extraction_status: metadata-and-abstract-verified-full-text-not-read
nominated_by: user
nominated_on: 2026-10-03
local_candidate_registry: absent
metadata_verified_on: 2026-10-03
created_from_corpus: corpus-92b04db81c08890e2d3e26df
tags: [paper, external-literature, user-nominated, mechanistic-interpretability]
---

# Targeted Recovery of Weight-Space Mechanisms From Neural Networks

> **Verification boundary:** arXiv identity, version, authors, categories and abstract were checked through the official API on 2026-10-03. The full paper, tables, figures, methods and reported results have not been independently extracted. No atomic claim note has been created.

## Contribution

### Author-reported abstract

> Parameter decomposition (PD) decomposes neural networks into interpretable computational components that faithfully reflect the original network's operations. However, scaling PD to large models requires vast compute, making it a costly and risky endeavor. Here we propose targeted PD (tPD), which identifies only the components that process specific inputs of interest -- from isolated prompts to large subtasks -- by introducing a high-rank catch-all component that handles all non-target data. We validate tPD on toy models and on transformer language models trained on The Pile, where it recovers reproducible, mechanistically faithful circuits. We extract a CSS-only submodel of a 4-block transformer using 7% of the FLOPs of its published decomposition, and in a 12-block transformer we surgically ablate and rewire memorized sequences, with negligible side effects on other inputs.

### Venue note

The arXiv comment field records: "Accepted at the Mechanistic Interpretability Workshop, ICML 2026". This is an author-supplied comment on the preprint, not a verified proceedings record, and the note does not treat it as peer review.

## System and setting

Not independently extracted beyond the arXiv abstract. From the abstract alone: the method is targeted parameter decomposition (tPD) applied to (a) toy models and (b) transformer language models trained on The Pile; the reported outputs are a CSS-only submodel of a 4-block transformer and an ablation/rewiring demonstration in a 12-block transformer.

## Empirical findings

No atomic external claim note has been created. Every quantitative statement in the abstract — the 7% FLOPs figure, the reproducibility and faithfulness characterisations, and the "negligible side effects" claim — remains ineligible for synthesis until checked against the versioned paper.

## Methods and controls

Pending full-text extraction. The abstract states one mechanism (a high-rank catch-all component absorbing non-target data so that only input-specific components are recovered) and no comparator details.

## Boundary conditions

The abstract describes internal weight-space decomposition and targeted ablation, not a data-selection, training-data-valuation, or closed-loop behavioural result. Any use in a learnability comparison must first establish that the intervention and metric are comparable.

## Limitations

This record verifies identity and preserves the author abstract; it does not verify effect sizes, comparators, uncertainty, compute accounting, or research-group/dataset/model lineage.

## Exact source locations

- Versioned abstract: https://arxiv.org/abs/2607.13047v1
- Versioned PDF: https://arxiv.org/pdf/2607.13047v1
- API metadata/abstract: https://export.arxiv.org/api/query?id_list=2607.13047
- Published: `2026-06-19T19:07:38Z`; updated: `2026-06-19T19:07:38Z`; version `v1` only at verification time

## Related work

- Vault lanes: [[Literature Map]] — component/weight-space attribution adjoins the Interpretability and causal-abstraction entries; see also the component-attribution bullets under `papers/README.md`.

## Extraction audit

- [x] Metadata verified against the arXiv source
- [x] Versioned arXiv identity recorded
- [x] Author abstract copied from the API
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
