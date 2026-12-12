---
type: paper
provenance: external-literature
paper_id: PPR-DOI-7ED1EC2A10847DBA
title: "Datamodels: Predicting Predictions from Training Data"
authors: ["Andrew Ilyas", "Sung Min Park", "Logan Engstrom", "Guillaume Leclerc", "Aleksander Madry"]
year: 2022
doi: "10.48550/arxiv.2202.00622"
arxiv: "2202.00622v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2202.00622"
latest_url: "https://arxiv.org/abs/2202.00622"
identity_status: verified-arxiv+datacite-doi
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["stat.ML", "cs.CV", "cs.LG"]
primary_category: "stat.ML"
source_paths: ["https://arxiv.org/abs/2202.00622v1", "https://arxiv.org/pdf/2202.00622v1", "https://api.datacite.org/dois/10.48550/arxiv.2202.00622", "/Users/jonathangorbachev/dev/9d-reasoning/data-lit.md"]
source_index_hit_count: 3
representative_source_path: "/Users/jonathangorbachev/dev/9d-reasoning/data-lit.md"
representative_source_sha256: "2d1ced2519983daeaa3d8e63e82920ae3eca71017ca951961452459cefb5c502"
arxiv_abs_html_sha256: "e240f285eb47841712434c8414bc3cc3eb8f1d8b2a8594e8ba2bdae9efa33817"
datacite_json_sha256: "a23b29484218bf7c7bfc85f0bfc9d3988cf61d486549eb6818f4ab9c6bfdd5dc"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-14
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-learnability-cross-reference
tags: [paper, external-literature, learnability, user-nominated]
---

# Datamodels: Predicting Predictions from Training Data

> **Verification boundary:** The current arXiv identity/version, authors, categories, author abstract, and repository DOI were checked against the official arXiv abstract page and DataCite. The full paper, tables, figures, methods, and reported results have not been independently audited for this note.

## Contribution

### Author-reported abstract

> We present a conceptual framework, datamodeling, for analyzing the behavior of a model class in terms of the training data. For any fixed "target" example $x$, training set $S$, and learning algorithm, a datamodel is a parameterized function $2^S \to \mathbb{R}$ that for any subset of $S' \subset S$ -- using only information about which examples of $S$ are contained in $S'$ -- predicts the outcome of training a model on $S'$ and evaluating on $x$. Despite the potential complexity of the underlying process being approximated (e.g., end-to-end training and evaluation of deep neural networks), we show that even simple linear datamodels can successfully predict model outputs. We then demonstrate that datamodels give rise to a variety of applications, such as: accurately predicting the effect of dataset counterfactuals; identifying brittle predictions; finding semantically similar examples; quantifying train-test leakage; and embedding data into a well-behaved and feature-rich representation space. Data for this paper (including pre-computed datamodels as well as raw predictions from four million trained deep neural networks) is available at https://github.com/MadryLab/datamodels-data .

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
- Exact-ID FTS hits: `3`.
- Representative original: `/Users/jonathangorbachev/dev/9d-reasoning/data-lit.md`
- Newline-inclusive SHA-256: `2d1ced2519983daeaa3d8e63e82920ae3eca71017ca951961452459cefb5c502`
- The indexed occurrence is discovery context only; it is not another paper or an independent evidence vote.

## Exact source locations

- Versioned abstract: https://arxiv.org/abs/2202.00622v1
- Versioned PDF: https://arxiv.org/pdf/2202.00622v1
- DataCite DOI record: https://api.datacite.org/dois/10.48550/arxiv.2202.00622
- Published: `2022-02-01`; latest revision: `2022-02-01`
- Retrieved arXiv HTML SHA-256: `e240f285eb47841712434c8414bc3cc3eb8f1d8b2a8594e8ba2bdae9efa33817`
- Retrieved DataCite JSON SHA-256: `a23b29484218bf7c7bfc85f0bfc9d3988cf61d486549eb6818f4ab9c6bfdd5dc`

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
