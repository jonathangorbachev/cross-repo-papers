---
type: paper
provenance: external-literature
paper_id: PPR-ARXIV-2609.00002
title: "HyperWorld: Hypergraph-Structured State Serialization Improves Learned Textual World Models"
authors: ["Yun-Jian Zhang", "Chen-Wei Liang", "Tian-Yi Zhang", "Jian Ding", "Yi-Lun Wu", "Ao-Bo Li", "Wei-Cong Su", "Saifullah", "Hong-Yu An", "Mu-Jiang-Shan Wang"]
year: 2026
doi: null
arxiv: "2609.00002v1"
url: "https://arxiv.org/abs/2609.00002v1"
latest_url: "https://arxiv.org/abs/2609.00002"
identity_status: verified-arxiv
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.AI"]
primary_category: "cs.AI"
source_paths: ["https://export.arxiv.org/api/query?id_list=2609.00002", "https://arxiv.org/abs/2609.00002v1"]
extraction_status: metadata-and-abstract-verified-full-text-not-read
digest_status: watch
digest_label: "HyperWorld"
digest_lane: "higher-order world models / hypergraph structure"
local_candidate_registry: absent
metadata_verified_on: 2026-09-02
created_from_corpus: corpus-7ca780b83ff718e813410163
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260902]]"
tags: [paper, external-literature, arxiv-digest]
---

# HyperWorld: Hypergraph-Structured State Serialization Improves Learned Textual World Models

> **Verification boundary:** arXiv identity, version, authors, categories, and abstract were checked through the official API. The full paper, tables, figures, methods, and reported results have not been independently extracted.

## Contribution

### Author-reported abstract

> World models enable language-model agents to predict environment dynamics and plan before acting. In text environments, the model must learn symbolic action effects from serialized state descriptions, but the role of serialization structure remains underexplored. We present HyperWorld, a controlled study of state serialization for learned textual world models. We compare raw observations with three symbolic serializations of the same ground-truth state: independent sentences, pairwise triples, and entity-centered hyperedge units that group multiple related facts around entities and relations. All variants use the same training objective: given a state and an action, predict symbolic effects or judge the action infeasible. Across model scales, data budgets, and in-distribution and out-of-distribution test worlds, hyperedge serialization gives the clearest gains for 0.5B--1.5B models and under distribution shift. Larger models reduce the gap, and pairwise triples can match or slightly exceed hyperedges on in-distribution exact match, but hyperedges achieve the strongest out-of-distribution fact F1 and the best small-to-medium scale trade-off between feasibility detection and effect prediction. In downstream greedy planning, the hyperedge world model also attains the highest success rate among the tested representations. These results show that higher-order state organization is a simple but effective inductive bias for learned symbolic world models, especially when model capacity is limited or test environments differ from training.

## Digest classification

- Digest label: **HyperWorld**
- Digest role: **watch**
- Lane: **higher-order world models / hypergraph structure**
- Local identifier ledger: **absent** at `corpus-7ca780b83ff718e813410163`

## Digest-provided relevance

The following interpretation came from the user-supplied Sep 2 digest; it is not a verified quotation or full-text finding.

**Why watch:** Higher-order state serialization for textual world models; relevant to hypergraph/HFN structure, but confined to LLM agents.

**Caveat:** Abstract-level metadata only; full text has not been independently extracted or replicated.

## System and setting

Not independently extracted beyond the arXiv abstract.

## Empirical findings

No atomic external claim note has been created. Numerical, causal, or comparative statements from the digest remain ineligible for synthesis until checked against the versioned paper.

## Methods and controls

Pending full-text extraction.

## Boundary conditions

Abstract-level metadata only; full text has not been independently extracted or replicated.

## Limitations

This record verifies identity and preserves a triage interpretation; it does not verify empirical effect sizes, comparator fidelity, uncertainty, or independence.

## Exact source locations

- Versioned abstract: https://arxiv.org/abs/2609.00002v1
- PDF: https://arxiv.org/pdf/2609.00002v1
- API metadata/abstract: https://export.arxiv.org/api/query?id_list=2609.00002
- Published: `2026-06-12T06:55:01Z`; updated: `2026-06-12T06:55:01Z`

## Related work

- [[SYN-ALL-TOPICS-ARXIV-DIGEST-20260902|All-Topics arXiv Digest for 9D Lanes, 2026-09-02]]

## Extraction audit

- [x] Metadata verified against the arXiv source
- [x] Versioned arXiv identity recorded
- [x] Author abstract copied from the API
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
