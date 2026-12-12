---
type: paper
provenance: external-literature
paper_id: PPR-ARXIV-2608.26545
title: "Memory Anchors for Continual Robot Learning"
authors: ["Maximilian Du", "Zhanyi Sun", "Chen Xu", "Paarth Shah", "Masha Itkina", "Shuran Song"]
year: 2026
doi: null
arxiv: "2608.26545v1"
url: "https://arxiv.org/abs/2608.26545v1"
latest_url: "https://arxiv.org/abs/2608.26545"
identity_status: verified-arxiv
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.RO"]
primary_category: "cs.RO"
source_paths: ["https://export.arxiv.org/api/query?id_list=2608.26545", "https://arxiv.org/abs/2608.26545v1"]
extraction_status: metadata-and-abstract-verified-full-text-not-read
digest_status: carry-forward
digest_lane: "continual robot memory / replay value"
local_candidate_registry: present
metadata_verified_on: 2026-09-01
created_from_corpus: corpus-7ca780b83ff718e813410163
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260901]]"
tags: [paper, external-literature, arxiv-digest]
---

# Memory Anchors for Continual Robot Learning

> **Verification boundary:** arXiv identity, version, authors, categories, and abstract were checked through the official API. The full paper, tables, figures, methods, and reported results have not been independently extracted.

## Contribution

### Author-reported abstract

> Robot policies deployed in the wild should have the capability to continually learn new tasks without forgetting existing behaviors. A common approach to combat such catastrophic forgetting is to train on new task data with a replay buffer of previously learned task data. Although this buffer is commonly sampled randomly from all prior experiences, we show that a small set of these experiences contributes greatly in anchoring past performance. We call these experiences Memory Anchors. We identify Memory Anchors in regions where representations of new-task observations collapse onto those of old-task observations even though the tasks require conflicting actions, like when a familiar object must be manipulated in a new way. Rehearsing old data in this region plays a key role in preventing destructive overwriting of past task knowledge, serving as this critical Memory Anchor role. Excluding only 10% Memory Anchors before sampling the buffer leads to more than a 4.5x increase in catastrophic forgetting on the LIBERO benchmark suites. Conversely, enriching the replay buffer with Memory Anchors can decrease high-conflict task forgetting by 63% and enables successful continual learning of two task sequences on a real robot. Videos and additional visualizations can be found at https://robot-adaptation.github.io/MemoryAnchors

## Digest classification

- Digest role: **carry-forward**
- Lane: **continual robot memory / replay value**
- Local identifier ledger: **present** at `corpus-7ca780b83ff718e813410163`

## Digest-provided relevance

The following interpretation came from the user-supplied Sep 1 digest; it is not a verified quotation or full-text finding.

**Why it matters:** Provides per-experience anchor evidence for forgetting prevention without a general value estimator.

**9D read:** Retain as a replay-value comparator.

**Caveat:** Not newly discovered in the Sep 1 scan.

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

- Versioned abstract: https://arxiv.org/abs/2608.26545v1
- PDF: https://arxiv.org/pdf/2608.26545v1
- API metadata/abstract: https://export.arxiv.org/api/query?id_list=2608.26545
- Published: `2026-08-27T02:36:21Z`; updated: `2026-08-27T02:36:21Z`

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
