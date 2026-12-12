---
type: paper
provenance: external-literature
paper_id: PPR-ARXIV-2606.16208
title: "ATHENA: Accelerated Multi-Task Heterogeneous Influence Functions for Robot Data Curation"
authors: ["Tao Xu", "Jiaxin Wang", "Runhao Zhang", "Jiayi Guan", "Xianchao Zeng", "Weixi Song", "Xinyu Zhou", "Zhetao Chen", "Guang Chen", "Yong-Lu Li"]
year: 2026
doi: null
arxiv: "2606.16208v1"
url: "https://arxiv.org/abs/2606.16208v1"
latest_url: "https://arxiv.org/abs/2606.16208"
identity_status: verified-arxiv
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.RO"]
primary_category: "cs.RO"
source_paths: ["https://export.arxiv.org/api/query?id_list=2606.16208", "https://arxiv.org/abs/2606.16208v1"]
extraction_status: metadata-and-abstract-verified-full-text-not-read
digest_status: carry-forward
digest_lane: "robot influence function"
local_candidate_registry: present
metadata_verified_on: 2026-09-01
created_from_corpus: corpus-7ca780b83ff718e813410163
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260901]]"
additional_digest_sources: ["[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260902]]"]
metadata_rechecked_on: 2026-09-02
tags: [paper, external-literature, arxiv-digest]
---

# ATHENA: Accelerated Multi-Task Heterogeneous Influence Functions for Robot Data Curation

> **Verification boundary:** arXiv identity, version, authors, categories, and abstract were checked through the official API. The full paper, tables, figures, methods, and reported results have not been independently extracted.

## Contribution

### Author-reported abstract

> In robot imitation learning, influence functions provide a principled approach to quantify each demonstration's effect on robot task outcomes, yet scaling them to billion-parameter Vision-Language-Action (VLA) models is limited by computational and multitask bottlenecks. To this end, we propose ATHENA, an influence function framework tailored for multitask VLA data curation at a billion-parameter scale. Concretely, it leverages the Kronecker structure of linear-layer gradients to reduce projection cost, and approximates dense Hessian inversion with a rank-r Random Truncated Approximation, achieving about a 313.4x speedup in influence computation. Furthermore, ATHENA formulates global and local interactive influence to balance data curation across 50 jointly trained tasks. Extensive evaluations on RoboTwin 2.0 and real-robot deployment, covering 9.34 and 6.90 hours of demonstrations, respectively, show that ATHENA matches or exceeds full-data joint fine-tuning using only 50% of demonstrations in simulation and 66.7% of data across six real-robot tasks. Overall, ATHENA demonstrates its effectiveness for data curation in billion-parameter multitask VLA fine-tuning.

## Digest classification

- Digest role: **carry-forward**
- Lane: **robot influence function**
- Local identifier ledger: **present** at `corpus-7ca780b83ff718e813410163`

## Digest-provided relevance

The following interpretation came from the user-supplied Sep 1 digest; it is not a verified quotation or full-text finding.

**Why it matters:** Scales influence functions to VLA curation while retaining estimand, checkpoint, and proxy limitations.

**9D read:** Retain as the direct scalable robot-influence anchor.

**Caveat:** Not newly discovered in the Sep 1 scan.

## Sep 2 carry-forward classification

The following interpretation came from the user-supplied Sep 2 digest; it is not a verified quotation or full-text finding.

- Digest label: **ATHENA**
- Digest role: **carry-forward**
- Family: **robot influence**
- Why it remains: Still the robot influence scaling anchor, while retaining Hessian-inverse, checkpoint, and loss/retention-proxy limits.
- 9D read: Retain as the scalable influence-function anchor.
- Boundary: Not a Sep 2 discovery; existing canonical note and immutable version are reused.

## System and setting

Not independently extracted beyond the arXiv abstract.

## Empirical findings

No atomic external claim note has been created. Any numerical or causal statement in the digest remains ineligible for synthesis until checked against the versioned paper.

## Methods and controls

Pending full-text extraction.

## Boundary conditions

Not newly discovered in the Sep 1 scan.

## Limitations

This record verifies identity and preserves a triage interpretation; it does not verify empirical effect sizes, comparator fidelity, uncertainty, or independence.

## Exact source locations

- Versioned abstract: https://arxiv.org/abs/2606.16208v1
- PDF: https://arxiv.org/pdf/2606.16208v1
- API metadata/abstract: https://export.arxiv.org/api/query?id_list=2606.16208
- Published: `2026-06-15T04:33:16Z`; updated: `2026-06-15T04:33:16Z`

## Related work

- [[SYN-ALL-TOPICS-ARXIV-DIGEST-20260901|All-Topics arXiv Digest for 9D Lanes, 2026-09-01]]
- [[SYN-ALL-TOPICS-ARXIV-DIGEST-20260902|All-Topics arXiv Digest for 9D Lanes, 2026-09-02]]

## Extraction audit

- [x] Metadata verified against the arXiv source
- [x] Versioned arXiv identity recorded
- [x] Author abstract copied from the API
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
