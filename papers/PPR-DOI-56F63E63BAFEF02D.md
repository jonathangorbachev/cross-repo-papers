---
type: paper
provenance: external-literature
paper_id: PPR-DOI-56F63E63BAFEF02D
title: "Patterning: The Dual of Interpretability"
authors: ["George Wang", "Daniel Murfet"]
year: 2026
doi: "10.48550/arxiv.2601.13548"
arxiv: "2601.13548v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2601.13548"
latest_url: "https://arxiv.org/abs/2601.13548"
identity_status: verified-arxiv+datacite-doi
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.LG"]
primary_category: "cs.LG"
source_paths: ["https://arxiv.org/abs/2601.13548v1", "https://arxiv.org/pdf/2601.13548v1", "https://api.datacite.org/dois/10.48550/arxiv.2601.13548", "/Users/jonathangorbachev/dev/9d-learnability-research/previous/others/timaeus/README.md"]
source_index_hit_count: 9
representative_source_path: "/Users/jonathangorbachev/dev/9d-learnability-research/previous/others/timaeus/README.md"
representative_source_sha256: "4b378e855f4f0266b595916b9c20ce78707c84ddacf7e792fbe002fa48e030d4"
arxiv_abs_html_sha256: "2b85d306f55e96f290f8cc1fdf91a74a9c52eb0bdb97435b1f65226dd8768bee"
datacite_json_sha256: "219b28c0f6a6ecce70da7716f37b4740a0ac8a688e21546d2f07359feb4b6be1"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-14
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-learnability-cross-reference
tags: [paper, external-literature, learnability, user-nominated]
---

# Patterning: The Dual of Interpretability

> **Verification boundary:** The current arXiv identity/version, authors, categories, author abstract, and repository DOI were checked against the official arXiv abstract page and DataCite. The full paper, tables, figures, methods, and reported results have not been independently audited for this note.

## Contribution

### Author-reported abstract

> Mechanistic interpretability aims to understand how neural networks generalize beyond their training data by reverse-engineering their internal structures. We introduce patterning as the dual problem: given a desired form of generalization, determine what training data produces it. Our approach is based on susceptibilities, which measure how posterior expectation values of observables respond to infinitesimal shifts in the data distribution. Inverting this linear response relationship yields the data intervention that steers the model toward a target internal configuration. We demonstrate patterning in a small language model, showing that re-weighting training data along principal susceptibility directions can accelerate or delay the formation of structure, such as the induction circuit. In a synthetic parentheses balancing task where multiple algorithms achieve perfect training accuracy, we show that patterning can select which algorithm the model learns by targeting the local learning coefficient of each solution. These results establish that the same mathematical framework used to read internal structure can be inverted to write it.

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
- Exact-ID FTS hits: `9`.
- Representative original: `/Users/jonathangorbachev/dev/9d-learnability-research/previous/others/timaeus/README.md`
- Newline-inclusive SHA-256: `4b378e855f4f0266b595916b9c20ce78707c84ddacf7e792fbe002fa48e030d4`
- The indexed occurrence is discovery context only; it is not another paper or an independent evidence vote.

## Exact source locations

- Versioned abstract: https://arxiv.org/abs/2601.13548v1
- Versioned PDF: https://arxiv.org/pdf/2601.13548v1
- DataCite DOI record: https://api.datacite.org/dois/10.48550/arxiv.2601.13548
- Published: `2026-01-20`; latest revision: `2026-01-20`
- Retrieved arXiv HTML SHA-256: `2b85d306f55e96f290f8cc1fdf91a74a9c52eb0bdb97435b1f65226dd8768bee`
- Retrieved DataCite JSON SHA-256: `219b28c0f6a6ecce70da7716f37b4740a0ac8a688e21546d2f07359feb4b6be1`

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
