---
type: paper
provenance: external-literature
paper_id: PPR-ARXIV-2505.22626
title: "SCIZOR: A Self-Supervised Approach to Data Curation for Large-Scale Imitation Learning"
authors: ["Yu Zhang", "Yuqi Xie", "Huihan Liu", "Rutav Shah", "Michael Wan", "Linxi Fan", "Yuke Zhu"]
year: 2025
doi: null
arxiv: "2505.22626v2"
url: "https://arxiv.org/abs/2505.22626v2"
latest_url: "https://arxiv.org/abs/2505.22626"
identity_status: verified-arxiv
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.RO", "cs.AI", "cs.LG"]
primary_category: "cs.RO"
source_paths: ["https://export.arxiv.org/api/query?id_list=2505.22626", "https://arxiv.org/abs/2505.22626v2", "https://ut-austin-rpl.github.io/SCIZOR/", "/Users/jonathangorbachev/dev/9d-robot-safety/PLAN.md"]
extraction_status: metadata-and-abstract-verified-full-text-not-read
collection_status: robot-safety-plan
plan_source: "/Users/jonathangorbachev/dev/9d-robot-safety/PLAN.md"
plan_source_sha256: "6d07d6f7dcda8ee0e0967231a9017e1e0c5756f578a9844a0a1bea42a5bce99b"
plan_lines: [102, 376]
plan_sections: ["3. Chronological key-literature table / 3.3 Robot data attribution, valuation, and curation", "7. Recommended starting stack"]
local_candidate_registry: present
metadata_verified_on: 2026-09-03
created_from_corpus: corpus-7ca780b83ff718e813410163
collection_source: "[[SYN-ROBOT-SAFETY-LITERATURE-PLAN-20260903]]"
tags: [paper, external-literature, robot-safety-plan]
---

# SCIZOR: A Self-Supervised Approach to Data Curation for Large-Scale Imitation Learning

> **Verification boundary:** Identity, immutable arXiv version, authors, categories, DOI alias when present, and the author abstract were checked through primary metadata services. The full paper, tables, figures, methods, and reported results have not been independently extracted for this note.

## Contribution

### Author-reported abstract

> Imitation learning advances robot capabilities by enabling the acquisition of diverse behaviors from human demonstrations. However, large-scale datasets used for policy training often introduce substantial variability in quality, which can negatively impact performance. As a result, automatically curating datasets by filtering low-quality samples to improve quality becomes essential. Existing robotic curation approaches rely on costly manual annotations and perform curation at a coarse granularity, such as the dataset or trajectory level, failing to account for the quality of individual state-action pairs. To address this, we introduce SCIZOR, a self-supervised data curation framework that filters out low-quality state-action pairs to improve the performance of imitation learning policies. SCIZOR targets two complementary sources of low-quality data: suboptimal data, which hinders learning with undesirable actions, and redundant data, which dilutes training with repetitive patterns. SCIZOR leverages a self-supervised task progress predictor for suboptimal data to remove samples lacking task progression, and a deduplication module operating on joint state-action representation for samples with redundant patterns. Empirically, we show that SCIZOR enables imitation learning policies to achieve higher performance with less data, yielding an average improvement of 15.4% across multiple benchmarks. More information is available at: https://ut-austin-rpl.github.io/SCIZOR/

## Inclusion in the robot-safety plan

- Apparent source: `/Users/jonathangorbachev/dev/9d-robot-safety/PLAN.md`
- Newline-inclusive source SHA-256: `6d07d6f7dcda8ee0e0967231a9017e1e0c5756f578a9844a0a1bea42a5bce99b`
- Source line occurrences: 102, 376
- Plan link labels: SCIZOR; SCIZOR +15.4% avg
- Plan sections: 3. Chronological key-literature table / 3.3 Robot data attribution, valuation, and curation; 7. Recommended starting stack
- Corpus snapshot used for discovery: `corpus-7ca780b83ff718e813410163`

The labels and placement above report how the source plan uses the paper. They are not independently verified paper findings.

## System and setting

Not independently extracted beyond the author-reported abstract.

## Empirical findings

No atomic external claim note has been created. Numerical, causal, or comparative claims remain ineligible for load-bearing synthesis until checked against the immutable full text.

## Methods and controls

Pending full-text extraction.

## Boundary conditions

This identity record establishes discoverability and plan membership, not proposition-level comparability, scientific independence, or external consensus.

## Limitations

Metadata-level curation cannot verify intervention fidelity, comparator adequacy, uncertainty, effect sizes, or research-group and dataset lineage.

## Exact source locations

- Versioned abstract: https://arxiv.org/abs/2505.22626v2
- PDF: https://arxiv.org/pdf/2505.22626v2
- API metadata/abstract: https://export.arxiv.org/api/query?id_list=2505.22626
- Published: `2025-05-28T17:45:05Z`; updated: `2025-09-09T06:38:19Z`
- Project/source page used to resolve the paper identity: https://ut-austin-rpl.github.io/SCIZOR/
- Plan source: `/Users/jonathangorbachev/dev/9d-robot-safety/PLAN.md`, lines 102, 376, SHA-256 `6d07d6f7dcda8ee0e0967231a9017e1e0c5756f578a9844a0a1bea42a5bce99b`

## Related work

- [[SYN-ROBOT-SAFETY-LITERATURE-PLAN-20260903|Robot Safety and Harm Attribution Literature from the 2026-09-03 Plan]]

## Extraction audit

- [x] Metadata verified against the official arXiv API
- [x] Versioned arXiv identity recorded
- [ ] DOI alias verified through Crossref
- [x] Author abstract copied from the API
- [x] Source-plan occurrence bound by line and SHA-256
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
