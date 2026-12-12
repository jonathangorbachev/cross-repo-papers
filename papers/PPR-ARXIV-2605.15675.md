---
type: paper
provenance: external-literature
paper_id: PPR-ARXIV-2605.15675
title: "Interaction-Aware Influence Functions for Group Attribution"
authors: ["Jaeseung Heo", "Kyeongheung Yun", "Youngbin Choi", "Sehyun Hwang", "Jungseul Ok", "Dongwoo Kim"]
year: 2026
doi: null
arxiv: "2605.15675v1"
url: "https://arxiv.org/abs/2605.15675v1"
latest_url: "https://arxiv.org/abs/2605.15675"
identity_status: verified-arxiv
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.LG", "cs.AI"]
primary_category: "cs.LG"
source_paths: ["https://export.arxiv.org/api/query?id_list=2605.15675", "https://arxiv.org/abs/2605.15675v1"]
extraction_status: metadata-and-abstract-verified-full-text-not-read
digest_status: carry-forward
digest_lane: "interaction-aware influence"
local_candidate_registry: present
metadata_verified_on: 2026-09-01
created_from_corpus: corpus-7ca780b83ff718e813410163
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260901]]"
additional_digest_sources: ["[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260902]]"]
metadata_rechecked_on: 2026-09-02
tags: [paper, external-literature, arxiv-digest]
---

# Interaction-Aware Influence Functions for Group Attribution

> **Verification boundary:** arXiv identity, version, authors, categories, and abstract were checked through the official API. The full paper, tables, figures, methods, and reported results have not been independently extracted.

## Contribution

### Author-reported abstract

> Influence functions approximate how removing a training example changes a quantity of interest, called the target function, such as a held-out loss. To estimate the influence of a group of examples, the standard practice is to sum the individual influences of its members. However, this sum does not capture how examples jointly affect the target: a pair of examples may be redundant or complementary, but the sum cannot distinguish these cases. We propose an interaction-aware influence function that characterizes how interactions between examples influence the target. By expanding the target to second order around the trained parameters, we obtain an estimator that augments the standard sum with a pairwise interaction term that captures the alignment between two examples' effects on the target. We empirically evaluate our estimator in two settings. First, on six dataset-model pairs spanning logistic regression, MLPs, and ResNet-9, our estimator tracks leave-group-out retraining substantially better than first-order influence across all settings. Second, when used as a greedy selection rule for instruction-tuning data on Llama-3.1-8B, it beats prior influence-based and representation-similarity baselines on five of seven downstream tasks, in a regime where standard influence-based selection underperforms random selection.

## Digest classification

- Digest role: **carry-forward**
- Lane: **interaction-aware influence**
- Local identifier ledger: **present** at `corpus-7ca780b83ff718e813410163`

## Digest-provided relevance

The following interpretation came from the user-supplied Sep 1 digest; it is not a verified quotation or full-text finding.

**Why it matters:** Addresses group interactions while leaving optimizer fidelity, rollout linkage, checkpointing, and detectability open.

**9D read:** Retain as the coalition-structure anchor.

**Caveat:** Not newly discovered in the Sep 1 scan.

## Sep 2 carry-forward classification

The following interpretation came from the user-supplied Sep 2 digest; it is not a verified quotation or full-text finding.

- Digest label: **Interaction-Aware Influence Functions**
- Digest role: **carry-forward**
- Family: **coalition influence**
- Why it remains: Still blocks the claim that nobody models interactions; Sep 2 adds no robot-rollout counterpart.
- 9D read: Retain as the coalition-structure anchor.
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

- Versioned abstract: https://arxiv.org/abs/2605.15675v1
- PDF: https://arxiv.org/pdf/2605.15675v1
- API metadata/abstract: https://export.arxiv.org/api/query?id_list=2605.15675
- Published: `2026-05-15T06:54:15Z`; updated: `2026-05-15T06:54:15Z`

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
