---
type: paper
provenance: external-literature
paper_id: PPR-ARXIV-2609.02074
title: "CHIME: Credit-Aware Hierarchical Memory Evolution for Long-Horizon Agentic Planning"
authors: ["Yongshi Ye", "Tian Lan", "Feihu Jiang", "Muyang Ye", "Bin Zhu", "Qianghuai Jia", "Longyue Wang", "Zhao Xu", "Weihua Luo", "Xiaodong Shi"]
year: 2026
doi: null
arxiv: "2609.02074v1"
url: "https://arxiv.org/abs/2609.02074v1"
latest_url: "https://arxiv.org/abs/2609.02074"
identity_status: verified-arxiv
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.AI"]
primary_category: "cs.AI"
source_paths: ["https://export.arxiv.org/api/query?id_list=2609.02074", "https://arxiv.org/abs/2609.02074v1"]
extraction_status: metadata-and-abstract-verified-full-text-not-read
digest_status: promote
digest_lane: "credit-aware hierarchical memory"
digest_replacement: false
local_candidate_registry: absent
metadata_verified_on: 2026-09-03
created_from_corpus: corpus-7ca780b83ff718e813410163
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260903]]"
tags: [paper, external-literature, arxiv-digest]
---

# CHIME: Credit-Aware Hierarchical Memory Evolution for Long-Horizon Agentic Planning

> **Verification boundary:** arXiv identity, current version, authors, categories, and abstract were checked through the official API. The full paper, tables, figures, methods, and reported results have not been independently extracted.

## Contribution

### Author-reported abstract

> Planning is a central capability that enables agents to decompose complex long-horizon tasks into manageable steps. Test-time search and training-based methods improve planning but incur high inference costs or require expensive training data. Self-evolving memory instead accumulates reusable experience from agent interaction outcomes into an external memory bank, so planning capability keeps improving at inference time without parameter updates. However, existing self-evolving memory methods share an inherent credit assignment problem: they rely on final task outcomes as feedback, but such outcomes conflate plan quality with execution errors and environmental factors, so the accumulated planning experience is often biased and noisy. To address this problem, we propose Credit-Aware Hierarchical Memory Evolution (CHIME), a self-evolving memory framework that maintains a separate planning bank and execution bank and follows an attribute-before-memorize principle: CHIME first attributes each task outcome to the plan, the execution, both, or neither, and then updates only the corresponding memory bank. Extensive experiments on four long-horizon agent benchmarks show that CHIME consistently outperforms state-of-the-art training-based and self-evolving memory baselines. Further analyses reveal several interesting findings. For example, CHIME accumulates effective memory with far fewer items. In addition, the learned memory values faithfully reflect downstream utility: high-quality planning memories are more valuable than execution memories. Finally, the accumulated memory effectively transfers across backbone models. Code will be released at https://github.com/ATH-MaaS/Marco-DeepResearch.

## Digest classification

- Digest role: **promote**
- Lane: **credit-aware hierarchical memory**
- Digest-reported replacement: **no**
- Local identifier ledger at `corpus-7ca780b83ff718e813410163`: **absent**

## Digest-provided relevance

The interpretation below comes from the user-supplied Sep 3 digest or, for title-only replacement rows, its replacement caveat. It is not a verified quotation or full-text finding.

**Why it matters:** Separates planning-memory credit from final outcome feedback in long-horizon agent planning.

**9D read:** Mirrors the need to separate plan quality, execution noise, and environment effects.

**Caveat:** Agentic planning rather than physical learner updates.

## System and setting

Not independently extracted beyond the official arXiv abstract.

## Empirical findings

No atomic external claim note has been created. Numerical, causal, or comparative statements from the digest remain ineligible for load-bearing synthesis until checked against the immutable full text.

## Methods and controls

Pending full-text extraction.

## Boundary conditions

Agentic planning rather than physical learner updates.

## Limitations

This record verifies identity and preserves a triage interpretation; it does not verify empirical effect sizes, comparator fidelity, uncertainty, scientific independence, or relevance outside the stated lane.

## Exact source locations

- Versioned abstract: https://arxiv.org/abs/2609.02074v1
- PDF: https://arxiv.org/pdf/2609.02074v1
- API metadata/abstract: https://export.arxiv.org/api/query?id_list=2609.02074
- Published: `2026-09-02T03:59:21Z`; updated: `2026-09-02T03:59:21Z`

## Related work

- [[SYN-ALL-TOPICS-ARXIV-DIGEST-20260903|All-Topics arXiv Digest for 9D Lanes, 2026-09-03]]

## Extraction audit

- [x] Metadata verified against the official arXiv API
- [x] Versioned arXiv identity recorded
- [x] Author abstract copied from the API
- [x] Digest role and caveat preserved
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
