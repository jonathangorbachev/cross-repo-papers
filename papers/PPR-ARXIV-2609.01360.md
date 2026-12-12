---
type: paper
provenance: external-literature
paper_id: PPR-ARXIV-2609.01360
title: "EDGE: Error Dependency Graph-Guided Multi-Error Attribution in Multi-Agent LLM Systems"
authors: ["Jun Hou", "Priya Pitre", "Yi Fang", "Xuan Wang"]
year: 2026
doi: null
arxiv: "2609.01360v1"
url: "https://arxiv.org/abs/2609.01360v1"
latest_url: "https://arxiv.org/abs/2609.01360"
identity_status: verified-arxiv
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.AI"]
primary_category: "cs.AI"
source_paths: ["https://export.arxiv.org/api/query?id_list=2609.01360", "https://arxiv.org/abs/2609.01360v1"]
extraction_status: metadata-and-abstract-verified-full-text-not-read
digest_status: promote
digest_label: "EDGE"
digest_lane: "multi-error attribution / coalition structure"
local_candidate_registry: absent
metadata_verified_on: 2026-09-02
created_from_corpus: corpus-7ca780b83ff718e813410163
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260902]]"
tags: [paper, external-literature, arxiv-digest]
---

# EDGE: Error Dependency Graph-Guided Multi-Error Attribution in Multi-Agent LLM Systems

> **Verification boundary:** arXiv identity, version, authors, categories, and abstract were checked through the official API. The full paper, tables, figures, methods, and reported results have not been independently extracted.

## Contribution

### Author-reported abstract

> Large language model (LLM) agent failures often contain multiple related errors rather than a single mistake. Existing attribution methods usually identify a responsible agent, step, or root cause, but do not explicitly model dependency between errors. We introduce EDGE, an Error Dependency Graph-guided multi-Error attribution framework. EDGE constructs an error dependency graph from observed error events and validates a reliable causal subset through counterfactual rollout. The inference graph guides a two-stage LLM-as-judge detector for error attribution, and the intervention-validated subgraph provides a more reliable basis for explanation and repair analysis. Experiments on TRAIL and MAST show that EDGE improves category-level multi-error attribution across most evaluated models and settings. Experiments with adapted Who&When-style prompts show that the graph helps across prompting strategies. These results suggest that dependency structure is a useful diagnostic prior for agent failures beyond isolated root-cause prediction.

## Digest classification

- Digest label: **EDGE**
- Digest role: **promote**
- Lane: **multi-error attribution / coalition structure**
- Local identifier ledger: **absent** at `corpus-7ca780b83ff718e813410163`

## Digest-provided relevance

The following interpretation came from the user-supplied Sep 2 digest; it is not a verified quotation or full-text finding.

**Why it matters:** Constructs error-dependency graphs from observed failures and validates causal subsets through counterfactual rollout rather than isolated root-cause labels.

**9D read:** Attribution should preserve dependency structure rather than only pointwise credit.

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

- Versioned abstract: https://arxiv.org/abs/2609.01360v1
- PDF: https://arxiv.org/pdf/2609.01360v1
- API metadata/abstract: https://export.arxiv.org/api/query?id_list=2609.01360
- Published: `2026-09-01T15:00:54Z`; updated: `2026-09-01T15:00:54Z`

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
