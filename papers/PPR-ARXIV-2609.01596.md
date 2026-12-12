---
type: paper
provenance: external-literature
paper_id: PPR-ARXIV-2609.01596
title: "Facet-0: A Robotic Foundation Model for Contact-Rich Precise Manipulation"
authors: ["Haoyuan Deng", "Haichao Liu", "Wenkai Guo", "Yuan Ling", "Zaijia Yang", "Yuanjiang Xue", "Haosheng Sun", "Liangzi Wang", "Ziwei Wang"]
year: 2026
doi: null
arxiv: "2609.01596v1"
url: "https://arxiv.org/abs/2609.01596v1"
latest_url: "https://arxiv.org/abs/2609.01596"
identity_status: verified-arxiv
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.RO", "cs.LG"]
primary_category: "cs.RO"
source_paths: ["https://export.arxiv.org/api/query?id_list=2609.01596", "https://arxiv.org/abs/2609.01596v1"]
extraction_status: metadata-and-abstract-verified-full-text-not-read
digest_status: promote
digest_label: "Facet-0"
digest_lane: "contact-rich VLA / value-conditioned control"
local_candidate_registry: absent
metadata_verified_on: 2026-09-02
created_from_corpus: corpus-7ca780b83ff718e813410163
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260902]]"
tags: [paper, external-literature, arxiv-digest]
---

# Facet-0: A Robotic Foundation Model for Contact-Rich Precise Manipulation

> **Verification boundary:** arXiv identity, version, authors, categories, and abstract were checked through the official API. The full paper, tables, figures, methods, and reported results have not been independently extracted.

## Contribution

### Author-reported abstract

> Real-world robotic assembly at sub-millimeter tolerances demands spatial precision, compliant interaction, and robustness to contact failures. We present Facet-0, a robotic foundation model that predicts and values the contact consequences of its actions. Facet-0 unifies multimodal representation learning and reinforcement learning (RL) post-training around a joint action-wrench proposal: a causal wrench history is aligned with vision-language semantics and kinematic state, and flow matching generates each action chunk together with the future wrist-wrench profile it is expected to induce. Deployment rollouts train a distributional Action-Wrench Critic to distinguish motions with similar task progress but different contact outcomes, while phase-aware rewards and contact-selective credit concentrate policy improvement on decisive interactions. To accommodate part-specific dynamics, a lightweight bounded actor reuses the frozen representation for on-robot adaptation; RL remains defined over executable Cartesian actions, while an auxiliary wrench head preserves predictive, non-commanded action-contact coupling. Trained on ManuFacet-1K, a 1,000-hour force-synchronized corpus spanning three embodiments and multiple manufacturing cells, the bounded task-adapted system reaches 82% mean success on five sub-millimeter computer-assembly tasks, compared with 15% for the strongest baseline, with 0.5 mm placement accuracy and 50 ms command latency.

## Digest classification

- Digest label: **Facet-0**
- Digest role: **promote**
- Lane: **contact-rich VLA / value-conditioned control**
- Local identifier ledger: **absent** at `corpus-7ca780b83ff718e813410163`

## Digest-provided relevance

The following interpretation came from the user-supplied Sep 2 digest; it is not a verified quotation or full-text finding.

**Why it matters:** Predicts contact consequences with joint action-wrench proposals and a distributional Action-Wrench Critic trained from deployment rollouts; the digest reports 82% mean success versus 15% for the strongest baseline.

**9D read:** Closest new robotics record to grounded action value, while remaining action valuation rather than datapoint valuation.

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

- Versioned abstract: https://arxiv.org/abs/2609.01596v1
- PDF: https://arxiv.org/pdf/2609.01596v1
- API metadata/abstract: https://export.arxiv.org/api/query?id_list=2609.01596
- Published: `2026-09-01T17:58:07Z`; updated: `2026-09-01T17:58:07Z`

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
