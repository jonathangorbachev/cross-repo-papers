---
type: paper
provenance: external-literature
paper_id: PPR-ARXIV-2608.29114
title: "CGFM-Nav: Cognitive Graph-Field Memory for Semantic-Guided Lifelong Multimodal Embodied Navigation"
authors: ["Yuxiang Xiao", "Xibei Chen", "Xin Zhou", "Jie Chen", "Yifeng Zhang", "Guillaume Sartoretti"]
year: 2026
doi: null
arxiv: "2608.29114v1"
url: "https://arxiv.org/abs/2608.29114v1"
latest_url: "https://arxiv.org/abs/2608.29114"
identity_status: verified-arxiv
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.RO", "cs.AI"]
primary_category: "cs.RO"
source_paths: ["https://export.arxiv.org/api/query?id_list=2608.29114", "https://arxiv.org/abs/2608.29114v1"]
extraction_status: metadata-and-abstract-verified-full-text-not-read
digest_status: watch
digest_lane: "lifelong navigation memory"
local_candidate_registry: absent
metadata_verified_on: 2026-09-01
created_from_corpus: corpus-7ca780b83ff718e813410163
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260901]]"
tags: [paper, external-literature, arxiv-digest]
---

# CGFM-Nav: Cognitive Graph-Field Memory for Semantic-Guided Lifelong Multimodal Embodied Navigation

> **Verification boundary:** arXiv identity, version, authors, categories, and abstract were checked through the official API. The full paper, tables, figures, methods, and reported results have not been independently extracted.

## Contribution

### Author-reported abstract

> Vision-and-Language Navigation (VLN) requires agents to reason over accumulated observations while continuously exploring unseen regions. However, existing environment representations often struggle to jointly support explicit semantic memory and continuous exploration guidance. To address this challenge, we propose Cognitive Graph-Field Memory (CGFM), a persistent multimodal scene representation that couples explicit relational memory with continuous spatial intuition. CGFM organizes objects, spatial relations, and visual observations into a multimodal scene graph, enabling target retrieval and long-horizon reasoning across navigation tasks. When no reliable target match is identified, graph-based evidence is projected into a goal-conditioned semantic-frontier field to guide exploration toward semantically promising frontiers and regions. Building upon CGFM, we introduce CGFM-Nav, a foundation-model-based framework for lifelong multimodal navigation that integrates task-relevant subgraph selection, VLM reasoning, and verification feedback into a closed decision loop. Preliminary experiments on GOAT-Bench show that, under the same Qwen3-VL-8B backbone, CGFM-Nav improves the overall success rate from 53.2% to 63.0% and SPL from 30.0% to 39.6%, demonstrating the effectiveness of combining explicit semantic memory with semantic-guided exploration.

## Digest classification

- Digest role: **watch**
- Lane: **lifelong navigation memory**
- Local identifier ledger: **absent** at `corpus-7ca780b83ff718e813410163`

## Digest-provided relevance

The following interpretation came from the user-supplied Sep 1 digest; it is not a verified quotation or full-text finding.

**Why it matters:** Couples scene-graph memory with a semantic frontier field; the digest reports GOAT-Bench success rising from 53.2% to 63.0%.

**9D read:** Architecture-level match for persistent embodied memory.

**Caveat:** Preliminary and navigation-specific; result requires full-text checking.

## System and setting

Not independently extracted beyond the arXiv abstract.

## Empirical findings

No atomic external claim note has been created. Any numerical or causal statement in the digest remains ineligible for synthesis until checked against the versioned paper.

## Methods and controls

Pending full-text extraction.

## Boundary conditions

Preliminary and navigation-specific; result requires full-text checking.

## Limitations

This record verifies identity and preserves a triage interpretation; it does not verify empirical effect sizes, comparator fidelity, uncertainty, or independence.

## Exact source locations

- Versioned abstract: https://arxiv.org/abs/2608.29114v1
- PDF: https://arxiv.org/pdf/2608.29114v1
- API metadata/abstract: https://export.arxiv.org/api/query?id_list=2608.29114
- Published: `2026-08-29T07:54:38Z`; updated: `2026-08-29T07:54:38Z`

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
