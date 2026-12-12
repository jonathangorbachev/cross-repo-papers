---
type: paper
provenance: external-literature
paper_id: PPR-ARXIV-2608.29537
title: "AGM: Achievement-Grounded Memory for Closed-Loop Agents with Frozen VLA Policies"
authors: ["Hongbo Gao", "Zeyu Ni", "Xin Wen", "Siyu Xu", "Ruifeng Li"]
year: 2026
doi: null
arxiv: "2608.29537v1"
url: "https://arxiv.org/abs/2608.29537v1"
latest_url: "https://arxiv.org/abs/2608.29537"
identity_status: verified-arxiv
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.RO", "cs.AI"]
primary_category: "cs.RO"
source_paths: ["https://export.arxiv.org/api/query?id_list=2608.29537", "https://arxiv.org/abs/2608.29537v1"]
extraction_status: metadata-and-abstract-verified-full-text-not-read
digest_status: promote
digest_lane: "embodied memory / VLA control"
local_candidate_registry: absent
metadata_verified_on: 2026-09-01
created_from_corpus: corpus-7ca780b83ff718e813410163
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260901]]"
tags: [paper, external-literature, arxiv-digest]
---

# AGM: Achievement-Grounded Memory for Closed-Loop Agents with Frozen VLA Policies

> **Verification boundary:** arXiv identity, version, authors, categories, and abstract were checked through the official API. The full paper, tables, figures, methods, and reported results have not been independently extracted.

## Contribution

### Author-reported abstract

> Frozen vision-language-action (VLA) policies offer broad manipulation skills but execute open-loop action chunks without tracking task progress, so the agent cannot reliably decide whether to continue, retry, or terminate. External memory is a natural remedy, yet it can be harmful when attempted actions are treated as completed progress, turning local execution errors into persistent task-state errors. We propose Achievement-Grounded Memory (AGM), a lightweight closed-loop framework for frozen VLA policies that represents a task as a subgoal sequence with a progress pointer and advances this memory only after the current subgoal is verified by physical evidence. Proprioceptive interaction cues decide when to verify, while coherent point tracking and language-conditioned cross-view comparison, sourced from frozen foundation models through a single 2.43M-parameter verification head, decide what was achieved. AGM thereby converts open-loop execution into a closed loop of execution, verification, and progress, keeping the policy frozen without test-time large-model inference. On the RoboMME Counting benchmark, AGM reaches on PickXTimes and on BinFill, surpassing the strongest memory-augmented baseline by points on average, and the framework yields equally decisive gains on a physical robot. Reliable embodied memory thus depends more on disciplined state updates than on memory capacity.

## Digest classification

- Digest role: **promote**
- Lane: **embodied memory / VLA control**
- Local identifier ledger: **absent** at `corpus-7ca780b83ff718e813410163`

## Digest-provided relevance

The following interpretation came from the user-supplied Sep 1 digest; it is not a verified quotation or full-text finding.

**Why it matters:** Names the harmful-memory failure in which attempted actions are stored as completed progress, turning local execution errors into persistent state errors.

**9D read:** Use as a read-side counterpart to CELL write-gating: memory updates should be evidence-gated rather than attempt-gated.

**Caveat:** The digest reports missing numeric text in the listing abstract; do not cite exact RoboMME deltas without the paper.

## System and setting

Not independently extracted beyond the arXiv abstract.

## Empirical findings

No atomic external claim note has been created. Any numerical or causal statement in the digest remains ineligible for synthesis until checked against the versioned paper.

## Methods and controls

Pending full-text extraction.

## Boundary conditions

The digest reports missing numeric text in the listing abstract; do not cite exact RoboMME deltas without the paper.

## Limitations

This record verifies identity and preserves a triage interpretation; it does not verify empirical effect sizes, comparator fidelity, uncertainty, or independence.

## Exact source locations

- Versioned abstract: https://arxiv.org/abs/2608.29537v1
- PDF: https://arxiv.org/pdf/2608.29537v1
- API metadata/abstract: https://export.arxiv.org/api/query?id_list=2608.29537
- Published: `2026-08-30T03:50:49Z`; updated: `2026-08-30T03:50:49Z`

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
