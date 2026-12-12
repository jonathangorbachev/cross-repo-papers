---
type: paper
provenance: external-literature
paper_id: PPR-ARXIV-2608.29768
title: "SmoothRL: Online Reinforcement Learning During Asynchronous Execution"
authors: ["Guang Gao", "Yuxuan Nong", "Baifu Huang", "Jianan Wang"]
year: 2026
doi: null
arxiv: "2608.29768v1"
url: "https://arxiv.org/abs/2608.29768v1"
latest_url: "https://arxiv.org/abs/2608.29768"
identity_status: verified-arxiv
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.RO"]
primary_category: "cs.RO"
source_paths: ["https://export.arxiv.org/api/query?id_list=2608.29768", "https://arxiv.org/abs/2608.29768v1"]
extraction_status: metadata-and-abstract-verified-full-text-not-read
digest_status: watch
digest_lane: "online robot reinforcement learning"
local_candidate_registry: absent
metadata_verified_on: 2026-09-01
created_from_corpus: corpus-7ca780b83ff718e813410163
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260901]]"
tags: [paper, external-literature, arxiv-digest]
---

# SmoothRL: Online Reinforcement Learning During Asynchronous Execution

> **Verification boundary:** arXiv identity, version, authors, categories, and abstract were checked through the official API. The full paper, tables, figures, methods, and reported results have not been independently extracted.

## Contribution

### Author-reported abstract

> Deploying robot policies in the physical world requires satisfying two fundamental desiderata: reliability and smooth real-time execution. However, deploying state-of-the-art generalist models presents challenges on both fronts. Achieving the precision and robustness required for real-world deployment necessitates sample-efficient online reinforcement learning (RL) to adapt pretrained models. Meanwhile, the increasing scale of robot foundation models has led to higher inference latency. To satisfy real-time constraints under high latency, modern systems adopt asynchronous inference with action chunking, overlapping policy computation with chunk execution to hide latency and enable smooth control. Despite their complementary roles, integrating asynchronous execution with gradient-based online RL remains underexplored. We present SmoothRL, an online RL framework that fine-tunes a pretrained policy within an asynchronous inference loop. SmoothRL follows a value-gradient paradigm, directly updating policy parameters using gradients of the action-value function with respect to policy actions. To enable correct optimization under asynchronous execution, SmoothRL explicitly models the asynchronous inference process during training. Specifically, each generated action chunk is partitioned by frame index into three regions: a committed region, consisting of actions committed by the previous inference cycle; an execution region, containing newly generated actions executed by the robot; and a discarded region, containing actions superseded by the next inference cycle. Gradients are propagated only through the execution region, ensuring policy optimization aligns with the trajectory distribution induced by asynchronous execution. We evaluate SmoothRL on real-world robotic tasks requiring high precision, as well as highly dynamic tasks that necessitate asynchronous execution.

## Digest classification

- Digest role: **watch**
- Lane: **online robot reinforcement learning**
- Local identifier ledger: **absent** at `corpus-7ca780b83ff718e813410163`

## Digest-provided relevance

The following interpretation came from the user-supplied Sep 1 digest; it is not a verified quotation or full-text finding.

**Why it matters:** Models asynchronous action-chunk execution so gradients flow through actually executed regions.

**9D read:** Strong optimizer/trajectory-distribution alignment point.

**Caveat:** Not a per-example valuation method.

## System and setting

Not independently extracted beyond the arXiv abstract.

## Empirical findings

No atomic external claim note has been created. Any numerical or causal statement in the digest remains ineligible for synthesis until checked against the versioned paper.

## Methods and controls

Pending full-text extraction.

## Boundary conditions

Not a per-example valuation method.

## Limitations

This record verifies identity and preserves a triage interpretation; it does not verify empirical effect sizes, comparator fidelity, uncertainty, or independence.

## Exact source locations

- Versioned abstract: https://arxiv.org/abs/2608.29768v1
- PDF: https://arxiv.org/pdf/2608.29768v1
- API metadata/abstract: https://export.arxiv.org/api/query?id_list=2608.29768
- Published: `2026-08-30T12:56:09Z`; updated: `2026-08-30T12:56:09Z`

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
