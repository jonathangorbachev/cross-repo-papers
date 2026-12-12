---
type: paper
provenance: external-literature
paper_id: PPR-ARXIV-2608.30662
title: "MURANO: Design, Run, and Reproduce Mechanistic Interpretability Experiments as Composable Pipelines"
authors: ["Alireza Bayat Makou", "Emirhan Böge", "Phu Gia Hoang", "Federico Tiblias", "Jingcheng Niu", "Subhabrata Dutta", "Richard Eckart de Castilho", "Iryna Gurevych"]
year: 2026
doi: null
arxiv: "2608.30662v1"
url: "https://arxiv.org/abs/2608.30662v1"
latest_url: "https://arxiv.org/abs/2608.30662"
identity_status: verified-arxiv
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.CL"]
primary_category: "cs.CL"
source_paths: ["https://export.arxiv.org/api/query?id_list=2608.30662", "https://arxiv.org/abs/2608.30662v1"]
extraction_status: metadata-and-abstract-verified-full-text-not-read
digest_status: watch
digest_lane: "mechanistic-interpretability tooling"
local_candidate_registry: absent
metadata_verified_on: 2026-09-01
created_from_corpus: corpus-7ca780b83ff718e813410163
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260901]]"
tags: [paper, external-literature, arxiv-digest]
---

# MURANO: Design, Run, and Reproduce Mechanistic Interpretability Experiments as Composable Pipelines

> **Verification boundary:** arXiv identity, version, authors, categories, and abstract were checked through the official API. The full paper, tables, figures, methods, and reported results have not been independently extracted.

## Contribution

### Author-reported abstract

> This paper presents Murano, an open source framework for designing, running, and reproducing mechanistic interpretability studies of large language models, intended for researchers across disciplines. These studies often combine loading, recording, attribution, intervention, and evaluation, while existing libraries tend to focus on different parts of this workflow. As a result, researchers using several libraries may need to adapt outputs from one for use by another. To bridge this gap, Murano represents operations from these five areas as composable steps. Steps exchange named result artifacts and declare the inputs they require and the outputs they produce. A pipeline executes its steps in the order supplied, and Murano uses canonical addresses when component identities pass between operations. Murano builds on existing interpretability and machine learning libraries. We demonstrate Murano through two reproductions of established interpretability studies and one illustrative sparse autoencoder case study.

## Digest classification

- Digest role: **watch**
- Lane: **mechanistic-interpretability tooling**
- Local identifier ledger: **absent** at `corpus-7ca780b83ff718e813410163`

## Digest-provided relevance

The following interpretation came from the user-supplied Sep 1 digest; it is not a verified quotation or full-text finding.

**Why it matters:** Composes loading, recording, attribution, intervention, and evaluation into reproducible pipelines.

**9D read:** Potential infrastructure for reproducible intervention audits.

**Caveat:** Tooling rather than a substantive mechanism result.

## System and setting

Not independently extracted beyond the arXiv abstract.

## Empirical findings

No atomic external claim note has been created. Any numerical or causal statement in the digest remains ineligible for synthesis until checked against the versioned paper.

## Methods and controls

Pending full-text extraction.

## Boundary conditions

Tooling rather than a substantive mechanism result.

## Limitations

This record verifies identity and preserves a triage interpretation; it does not verify empirical effect sizes, comparator fidelity, uncertainty, or independence.

## Exact source locations

- Versioned abstract: https://arxiv.org/abs/2608.30662v1
- PDF: https://arxiv.org/pdf/2608.30662v1
- API metadata/abstract: https://export.arxiv.org/api/query?id_list=2608.30662
- Published: `2026-08-31T12:02:35Z`; updated: `2026-08-31T12:02:35Z`

## Related work

- [[SYN-ALL-TOPICS-ARXIV-DIGEST-20260901|All-Topics arXiv Digest for 9D Lanes, 2026-09-01]]

## Extraction audit

- [x] Metadata verified against the arXiv source
- [x] Versioned arXiv identity recorded
- [x] Author abstract copied from the API
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
