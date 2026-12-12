---
type: paper
provenance: external-literature
paper_id: PPR-ARXIV-2609.02886
title: "SolarWM: Open Data and Scalable Training for Long-Horizon Video World Models"
authors: ["Junchao Huang", "Guian Fang", "Shengju Qian", "Xianghao Kong", "Zhuoran Zhao", "Wei Huang", "Yihua Du", "Zixin Zhang", "Justin Cui", "Yuchao Gu", "Yukang Chen", "Xinting Hu", "Tianyu He", "Shaoshuai Shi", "Zhuotao Tian", "Xin Wang", "Mike Zheng Shou", "Li Jiang"]
year: 2026
doi: null
arxiv: "2609.02886v1"
url: "https://arxiv.org/abs/2609.02886v1"
latest_url: "https://arxiv.org/abs/2609.02886"
identity_status: verified-arxiv
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.CV"]
primary_category: "cs.CV"
source_paths: ["https://export.arxiv.org/api/query?id_list=2609.02886", "https://arxiv.org/abs/2609.02886v1"]
extraction_status: metadata-and-abstract-verified-full-text-not-read
digest_status: watch
digest_lane: "open world-model data engine"
digest_replacement: false
local_candidate_registry: absent
metadata_verified_on: 2026-09-03
created_from_corpus: corpus-7ca780b83ff718e813410163
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260903]]"
tags: [paper, external-literature, arxiv-digest]
---

# SolarWM: Open Data and Scalable Training for Long-Horizon Video World Models

> **Verification boundary:** arXiv identity, current version, authors, categories, and abstract were checked through the official API. The full paper, tables, figures, methods, and reported results have not been independently extracted.

## Contribution

### Author-reported abstract

> We introduce SolarWM, a fully open foundation for building interactive video world models from data preparation through long-horizon inference. Training across heterogeneous data sources and video backbones is challenging: datasets differ in temporal scale, camera geometry, visual quality, motion, and captioning styles, while video generators use distinct representations and architectures. Naive data mixing and model-specific implementations therefore produce inconsistent supervision and make results difficult to reproduce and compare. SolarWM addresses this coupling with a reconfigurable multi-source data engine and a backbone-native adaptation framework. The engine converts 1.43 million canonical clips from 10 datasets into a unified, frame-aligned contract covering visual observations, metric camera geometry, captions, quality metadata, selection decisions, and provenance, while decoupling source processing from mixture construction. Under shared camera-conditioning, training, and inference interfaces, we instantiate four 5B--33B models based on Wan2.2, LTX-2.5, and MiniMax-H3 while preserving their native representations and objectives. A unified three-stage recipe combines bidirectional adaptation, teacher-forced autoregressive initialization, and distribution matching distillation. The resulting causal models enable real-time interaction over rollouts ranging from minutes to hours after being trained on only 5s sequences. By releasing the resulting data, pipeline, recipes, weights, and framework, SolarWM provides a reproducible and extensible foundation for interactive world-model research.

## Digest classification

- Digest role: **watch**
- Lane: **open world-model data engine**
- Digest-reported replacement: **no**
- Local identifier ledger at `corpus-7ca780b83ff718e813410163`: **absent**

## Digest-provided relevance

The interpretation below comes from the user-supplied Sep 3 digest or, for title-only replacement rows, its replacement caveat. It is not a verified quotation or full-text finding.

**Why it matters:** Builds an open long-horizon video-world-model data and training pipeline across heterogeneous sources.

**9D read:** Potential source of data-quality axes, not a value estimator.

**Caveat:** Data-engine contribution; no per-example valuation.

## System and setting

Not independently extracted beyond the official arXiv abstract.

## Empirical findings

No atomic external claim note has been created. Numerical, causal, or comparative statements from the digest remain ineligible for load-bearing synthesis until checked against the immutable full text.

## Methods and controls

Pending full-text extraction.

## Boundary conditions

Data-engine contribution; no per-example valuation.

## Limitations

This record verifies identity and preserves a triage interpretation; it does not verify empirical effect sizes, comparator fidelity, uncertainty, scientific independence, or relevance outside the stated lane.

## Exact source locations

- Versioned abstract: https://arxiv.org/abs/2609.02886v1
- PDF: https://arxiv.org/pdf/2609.02886v1
- API metadata/abstract: https://export.arxiv.org/api/query?id_list=2609.02886
- Published: `2026-09-02T17:59:41Z`; updated: `2026-09-02T17:59:41Z`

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
