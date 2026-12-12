---
type: paper
provenance: external-literature
paper_id: PPR-DOI-E32BADD7548E5651
title: "Prioritized Training on Points that are Learnable, Worth Learning, and Not Yet Learnt"
authors: ["Sören Mindermann", "Jan Brauner", "Muhammed Razzak", "Mrinank Sharma", "Andreas Kirsch", "Winnie Xu", "Benedikt Höltgen", "Aidan N. Gomez", "Adrien Morisot", "Sebastian Farquhar", "Yarin Gal"]
year: 2022
doi: "10.48550/arxiv.2206.07137"
arxiv: "2206.07137v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2206.07137"
latest_url: "https://arxiv.org/abs/2206.07137"
identity_status: verified-arxiv+datacite-doi
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.LG", "cs.AI", "cs.CL", "cs.CV"]
primary_category: "cs.LG"
source_paths: ["https://arxiv.org/abs/2206.07137v3", "https://arxiv.org/pdf/2206.07137v3", "https://api.datacite.org/dois/10.48550/arxiv.2206.07137", "/Users/jonathangorbachev/dev/9d-reasoning/data-lit.md"]
source_index_hit_count: 1
representative_source_path: "/Users/jonathangorbachev/dev/9d-reasoning/data-lit.md"
representative_source_sha256: "2d1ced2519983daeaa3d8e63e82920ae3eca71017ca951961452459cefb5c502"
arxiv_abs_html_sha256: "8607c2bff2e9b7660fb7d741b6acfd945e340b2cc181d5063774bdab9abb4486"
datacite_json_sha256: "56d2bd002079f9bccb312ad4b5a8a4c47a0832bd8637408830a8c01e462f09f5"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-14
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-learnability-cross-reference
tags: [paper, external-literature, learnability, user-nominated]
---

# Prioritized Training on Points that are Learnable, Worth Learning, and Not Yet Learnt

> **Verification boundary:** The current arXiv identity/version, authors, categories, author abstract, and repository DOI were checked against the official arXiv abstract page and DataCite. The full paper, tables, figures, methods, and reported results have not been independently audited for this note.

## Contribution

### Author-reported abstract

> Training on web-scale data can take months. But most computation and time is wasted on redundant and noisy points that are already learnt or not learnable. To accelerate training, we introduce Reducible Holdout Loss Selection (RHO-LOSS), a simple but principled technique which selects approximately those points for training that most reduce the model's generalization loss. As a result, RHO-LOSS mitigates the weaknesses of existing data selection methods: techniques from the optimization literature typically select 'hard' (e.g. high loss) points, but such points are often noisy (not learnable) or less task-relevant. Conversely, curriculum learning prioritizes 'easy' points, but such points need not be trained on once learned. In contrast, RHO-LOSS selects points that are learnable, worth learning, and not yet learnt. RHO-LOSS trains in far fewer steps than prior art, improves accuracy, and speeds up training on a wide range of datasets, hyperparameters, and architectures (MLPs, CNNs, and BERT). On the large web-scraped image dataset Clothing-1M, RHO-LOSS trains in 18x fewer steps and reaches 2% higher final accuracy than uniform data shuffling.

## User-nominated context

This identity record was added from the user-provided “From Causal Abstraction to Data Learnability” reading set. That supplied synthesis is not attributed to the paper and is not imported here as paper-reported evidence.

## System and setting

Not independently extracted beyond the author-reported abstract.

## Empirical findings

No atomic external claim note has been created. Numerical, causal, or comparative claims remain ineligible for load-bearing synthesis until checked against the immutable full text.

## Methods and controls

Pending full-text extraction.

## Boundary conditions

This record establishes paper identity and discoverability. It does not establish proposition-level comparability with a 9D experiment, scientific independence, or external consensus.

## Limitations

Metadata-level curation cannot verify intervention fidelity, comparator adequacy, uncertainty, effect sizes, implementation details, or research-group and dataset lineage.

## Local corpus occurrence

- Corpus snapshot: `[[Corpus Snapshot Receipt|corpus-92b04db81c08890e2d3e26df]]`.
- Exact-ID FTS hits: `1`.
- Representative original: `/Users/jonathangorbachev/dev/9d-reasoning/data-lit.md`
- Newline-inclusive SHA-256: `2d1ced2519983daeaa3d8e63e82920ae3eca71017ca951961452459cefb5c502`
- The indexed occurrence is discovery context only; it is not another paper or an independent evidence vote.

## Exact source locations

- Versioned abstract: https://arxiv.org/abs/2206.07137v3
- Versioned PDF: https://arxiv.org/pdf/2206.07137v3
- DataCite DOI record: https://api.datacite.org/dois/10.48550/arxiv.2206.07137
- Published: `2022-06-14`; latest revision: `2022-09-26`
- Retrieved arXiv HTML SHA-256: `8607c2bff2e9b7660fb7d741b6acfd945e340b2cc181d5063774bdab9abb4486`
- Retrieved DataCite JSON SHA-256: `56d2bd002079f9bccb312ad4b5a8a4c47a0832bd8637408830a8c01e462f09f5`

## Related work

- [[Literature Map]]

## Extraction audit

- [x] Metadata verified against the official arXiv abstract page
- [x] DOI/arXiv identity agreement verified through DataCite
- [x] Latest arXiv version recorded
- [x] Author abstract copied from official page metadata
- [x] Exact-ID source-index occurrence recorded
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
