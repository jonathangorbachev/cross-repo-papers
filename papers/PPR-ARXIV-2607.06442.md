---
type: paper
provenance: external-literature
paper_id: PPR-ARXIV-2607.06442
title: "SIEVE: Structure-Aware Data Selection for Imitation Learning with VLA Models"
authors: ["Changti Wu", "Bin Yu", "Zhaolong Shen", "Shijie Lian", "Xiaopeng Lin", "Cong Huang", "Zhirui Zhang", "Lei Zhang", "Kai Chen"]
year: 2026
doi: null
arxiv: "2607.06442v1"
url: "https://arxiv.org/abs/2607.06442v1"
latest_url: "https://arxiv.org/abs/2607.06442"
identity_status: verified-arxiv
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.RO"]
primary_category: "cs.RO"
source_paths: ["https://export.arxiv.org/api/query?id_list=2607.06442", "https://arxiv.org/abs/2607.06442v1"]
extraction_status: metadata-and-abstract-verified-full-text-not-read
digest_status: carry-forward
digest_lane: "structure-aware robot data selection"
local_candidate_registry: present
metadata_verified_on: 2026-09-01
created_from_corpus: corpus-7ca780b83ff718e813410163
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260901]]"
additional_digest_sources: ["[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260902]]"]
metadata_rechecked_on: 2026-09-02
tags: [paper, external-literature, arxiv-digest]
---

# SIEVE: Structure-Aware Data Selection for Imitation Learning with VLA Models

> **Verification boundary:** arXiv identity, version, authors, categories, and abstract were checked through the official API. The full paper, tables, figures, methods, and reported results have not been independently extracted.

## Contribution

### Author-reported abstract

> Vision-Language-Action (VLA) models are typically trained by imitation learning on large-scale robot demonstration datasets, but more data does not necessarily yield better policies due to redundancy, noise, and uneven coverage. Existing data selection methods often assess demonstrations at either the trajectory or state-action level, missing the reusable structures that compose long-horizon behaviors. In this paper, we propose SIEVE, a structure-aware data selection method for VLA imitation learning. SIEVE views demonstrations as compositions of reusable primitives and transition interfaces. It first discovers visuo-motor primitives from segmented trajectories, then allocates selection budgets to composition patterns by maximizing reuse-aware structural exposure under diminishing returns. Finally, it selects medoid trajectories within each composition-pattern bucket to retain central, stable, and imitation-friendly demonstrations. Experiments across multiple datasets, benchmarks, and VLA models show that SIEVE consistently outperforms competitive data selection baselines. Notably, SIEVE can surpass full-data training while using only 50% of demonstrations and 50% of training steps, suggesting that reusable structure, captured through primitives and transitions, is an important signal for efficient VLA imitation learning.

## Digest classification

- Digest role: **carry-forward**
- Lane: **structure-aware robot data selection**
- Local identifier ledger: **present** at `corpus-7ca780b83ff718e813410163`

## Digest-provided relevance

The following interpretation came from the user-supplied Sep 1 digest; it is not a verified quotation or full-text finding.

**Why it matters:** Provides a structural selector but is model-free and unsigned in the digest fault ledger.

**9D read:** Retain as the structure-aware selection anchor.

**Caveat:** Not newly discovered in the Sep 1 scan.

## Sep 2 carry-forward classification

The following interpretation came from the user-supplied Sep 2 digest; it is not a verified quotation or full-text finding.

- Digest label: **SIEVE**
- Digest role: **carry-forward**
- Family: **structure-aware selection**
- Why it remains: Still the main structure-aware robot selector, but model-free, unsigned, and medoid-biased rather than corrective-value aware.
- 9D read: Retain as the structural selection anchor.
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

- Versioned abstract: https://arxiv.org/abs/2607.06442v1
- PDF: https://arxiv.org/pdf/2607.06442v1
- API metadata/abstract: https://export.arxiv.org/api/query?id_list=2607.06442
- Published: `2026-07-07T16:10:02Z`; updated: `2026-07-07T16:10:02Z`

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
