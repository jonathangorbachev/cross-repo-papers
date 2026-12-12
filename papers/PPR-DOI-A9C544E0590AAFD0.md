---
type: paper
provenance: external-literature
paper_id: PPR-DOI-A9C544E0590AAFD0
title: "Improving Imitation Learning Efficiency for Manipulation through Geometric Prior Pretraining"
authors: ["Shogo Iwakata", "Tomohiro Motoda", "Ryosuke Yamada", "Koshi Makihara", "Ryoichi Nakajo", "Keitaro Tanaka", "Masaki Murooka", "Roman Mykhailyshyn", "Hirokatsu Kataoka", "Shigeo Morishima", "Yukiyasu Domae"]
year: 2026
doi: "10.48550/arxiv.2609.12721"
arxiv: "2609.12721v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2609.12721"
latest_url: "https://arxiv.org/abs/2609.12721"
identity_status: verified-arxiv+datacite-doi
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.RO"]
primary_category: "cs.RO"
source_paths: ["https://arxiv.org/abs/2609.12721v1", "https://arxiv.org/pdf/2609.12721v1", "https://api.datacite.org/dois/10.48550/arxiv.2609.12721"]
source_index_hit_count: 0
representative_source_path: null
representative_source_sha256: null
arxiv_abs_html_sha256: "002c66984fcbefe93bf4ba581dfe923024462d75a0783dbf8aa993934e99da2c"
datacite_json_sha256: "2f947f10bb1d56057c8cf96bd302a480f677fced53fb6f0a959a3eb87bc080ea"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-14
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated
collection_status: pretraining-and-manipulation-efficiency
tags: [paper, external-literature, imitation-learning, robot-manipulation, pretraining, user-nominated]
---

# Improving Imitation Learning Efficiency for Manipulation through Geometric Prior Pretraining

> **Verification boundary:** The current arXiv identity/version, authors, category, author abstract, and repository DOI were checked against the official arXiv abstract page and DataCite. The full paper, tables, figures, methods, and reported results have not been independently audited for this note.

## Contribution

### Author-reported abstract

> Applying an imitation learning policy to a new manipulation task usually requires collecting new demonstrations and retraining the model, which makes sample efficiency a practical concern. Pretraining on large-scale robot datasets is effective in this respect, but such datasets are costly to collect and train on, while data augmentation techniques typically require a new round of data generation and retraining for each task. A complementary question is what useful prior can be provided to a policy at negligible cost before any task-specific data are collected. In this study, we construct a geometric visual pretraining dataset in which each scene contains only a plane, an object, and a hand, and trajectories are generated automatically. The scenes contain neither textures nor backgrounds; pretraining primarily exposes the policy to the geometric relationship between the hand and the object. Furthermore, representing the hand as a cube avoids tailoring the dataset to a specific robot morphology. We evaluate this geometric prior using ACT on three simulated robots across five manipulation tasks each, as well as on three real-world robot tasks. Across many of these robot--task combinations, fine-tuning from the geometric prior achieves higher success rates in the early stages of training than training from scratch while using only a small number of task demonstrations. These results suggest that even highly simplified geometric scenes can provide a useful initialization that transfers across robots and to real-world tasks when task data are limited.

## User-nominated context

This identity record was added directly from the user-provided arXiv PDF URL. No additional interpretation is attributed to the paper.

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
- Exact-ID FTS hits: `0`.
- The paper was nominated directly by the user and is absent from the indexed source snapshot.
- Snapshot absence is a coverage boundary, not evidence that the paper was previously unknown or unsupported.

## Exact source locations

- Versioned abstract: https://arxiv.org/abs/2609.12721v1
- Versioned PDF: https://arxiv.org/pdf/2609.12721v1
- DataCite DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.12721
- Published: `2026-09-11`; latest revision: `2026-09-11`
- Retrieved arXiv HTML SHA-256: `002c66984fcbefe93bf4ba581dfe923024462d75a0783dbf8aa993934e99da2c`
- Retrieved DataCite JSON SHA-256: `2f947f10bb1d56057c8cf96bd302a480f677fced53fb6f0a959a3eb87bc080ea`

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
