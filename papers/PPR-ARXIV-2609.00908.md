---
type: paper
provenance: external-literature
paper_id: PPR-ARXIV-2609.00908
title: "Knowing When to Stop: Adaptive Action Chunking via Internal Cross-Attention Dynamics in VLAs"
authors: ["Runze Xu", "Xiaolong Shan", "Shuang Dai", "Yu Wang", "Jincheng Yu"]
year: 2026
doi: null
arxiv: "2609.00908v1"
url: "https://arxiv.org/abs/2609.00908v1"
latest_url: "https://arxiv.org/abs/2609.00908"
identity_status: verified-arxiv
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.RO"]
primary_category: "cs.RO"
source_paths: ["https://export.arxiv.org/api/query?id_list=2609.00908", "https://arxiv.org/abs/2609.00908v1"]
extraction_status: metadata-and-abstract-verified-full-text-not-read
digest_status: promote
digest_label: "Knowing When to Stop"
digest_lane: "VLA execution / internal confidence"
local_candidate_registry: absent
metadata_verified_on: 2026-09-02
created_from_corpus: corpus-7ca780b83ff718e813410163
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260902]]"
tags: [paper, external-literature, arxiv-digest]
---

# Knowing When to Stop: Adaptive Action Chunking via Internal Cross-Attention Dynamics in VLAs

> **Verification boundary:** arXiv identity, version, authors, categories, and abstract were checked through the official API. The full paper, tables, figures, methods, and reported results have not been independently extracted.

## Contribution

### Author-reported abstract

> Action chunking is a standard execution strategy in modern Vision-Language-Action (VLA) frameworks, but fixed execution horizons impose a trade-off between efficiency and accuracy. Short chunks require frequent inference and may cause oscillatory behavior, whereas long chunks can become misaligned with newly observed states. We address this limitation with an adaptive action chunking approach based on internal cross-attention dynamics in the action expert. We observe that, as the prediction horizon extends, action-to-observation cross-attention becomes increasingly dispersed and its entropy rises toward a plateau. This pattern is associated with higher action prediction error and provides an online signal that the current observation offers limited grounding for further open-loop execution. Based on this observation, we introduce a training-free truncation mechanism that detects sustained high-entropy plateaus and dynamically selects the execution horizon during inference. The method uses attention weights already computed by the policy and introduces negligible additional overhead. Evaluations on $π_{0.5}$ and X-VLA across RoboTwin 2.0, LIBERO, and three real-world manipulation tasks show improved average task success over fixed-horizon and adaptive chunking baselines, while preserving efficient closed-loop control. These results show that cross-attention dynamics can provide a practical internal signal for adaptive action execution in VLAs.

## Digest classification

- Digest label: **Knowing When to Stop**
- Digest role: **promote**
- Lane: **VLA execution / internal confidence**
- Local identifier ledger: **absent** at `corpus-7ca780b83ff718e813410163`

## Digest-provided relevance

The following interpretation came from the user-supplied Sep 2 digest; it is not a verified quotation or full-text finding.

**Why it matters:** Uses cross-attention dynamics to adapt VLA action-chunk length and reports improved results across RoboTwin 2.0, LIBERO, and real manipulation.

**9D read:** Potential low-cost observable for action-execution confidence in rollout audits.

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

- Versioned abstract: https://arxiv.org/abs/2609.00908v1
- PDF: https://arxiv.org/pdf/2609.00908v1
- API metadata/abstract: https://export.arxiv.org/api/query?id_list=2609.00908
- Published: `2026-09-01T08:38:16Z`; updated: `2026-09-01T08:38:16Z`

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
