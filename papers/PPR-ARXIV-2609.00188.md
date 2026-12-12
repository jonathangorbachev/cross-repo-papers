---
type: paper
provenance: external-literature
paper_id: PPR-ARXIV-2609.00188
title: "ZimaBlue: Evolving Generalizable World Action Models through Scalable Video Pre-training"
authors: ["Xionghao Wu", "Yijun Yang", "Shiyang Zhou", "Haoze Sun", "Jianhui Liu", "Songsong Yu", "Jiyao Zhang", "Wenbo Li", "Bo Wang", "Guoqing Ma", "Lin Song", "Renjie Liao", "Shenghe Zheng", "Wei Tang", "Xiaojuan Qi", "Yanwei Li", "Yuan Zhang", "Zhuotao Tian", "Haoyang Huang", "Nan Duan"]
year: 2026
doi: null
arxiv: "2609.00188v1"
url: "https://arxiv.org/abs/2609.00188v1"
latest_url: "https://arxiv.org/abs/2609.00188"
identity_status: verified-arxiv
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.CV"]
primary_category: "cs.CV"
source_paths: ["https://export.arxiv.org/api/query?id_list=2609.00188", "https://arxiv.org/abs/2609.00188v1"]
extraction_status: metadata-and-abstract-verified-full-text-not-read
digest_status: promote
digest_label: "ZimaBlue"
digest_lane: "world-action / robotics data scaling"
local_candidate_registry: absent
metadata_verified_on: 2026-09-02
created_from_corpus: corpus-7ca780b83ff718e813410163
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260902]]"
tags: [paper, external-literature, arxiv-digest]
---

# ZimaBlue: Evolving Generalizable World Action Models through Scalable Video Pre-training

> **Verification boundary:** arXiv identity, version, authors, categories, and abstract were checked through the official API. The full paper, tables, figures, methods, and reported results have not been independently extracted.

## Contribution

### Author-reported abstract

> Robotic manipulation faces a fundamental scaling challenge: robust generalization demands broad physical experience, yet action-labeled robot trajectories are expensive to collect and inherently limited in diversity. Egocentric videos offer a far more scalable source of embodied experience, capturing object interactions, contact dynamics, tool use, and long-horizon behaviors across diverse environments. The central challenge is how to convert this abundant but action-free experience into effective robot control. We introduce ZimaBlue, a scalable framework for learning generalizable World Action Models (WAMs) from large-scale video. ZimaBlue follows a three-stage training curriculum: it first performs causal embodied video pre-training on large-scale human and robot egocentric videos, then grounds the learned visual dynamics in heterogeneous robot trajectories through video-action mid-training with a unified action representation, and finally specializes the model to a target robot for deployment. To make generative WAMs practical for real-time control, ZimaBluefurther adopts an asynchronous Slow-Fast dual-system architecture, where a high-capacity Slow world model provides generalizable spatiotemporal representations and a lightweight Fast branch enables 30 Hz action prediction on NVIDIA RTX 4090. On real-robot zero-shot evaluations, scaling from target-robot data alone to over 120,000 hours of embodied video improves success from 36.1% to 77.8%. ZimaBlue further delivers strong performance across multiple benchmarks, with particularly pronounced gains on unseen tasks.

## Digest classification

- Digest label: **ZimaBlue**
- Digest role: **promote**
- Lane: **world-action / robotics data scaling**
- Local identifier ledger: **absent** at `corpus-7ca780b83ff718e813410163`

## Digest-provided relevance

The following interpretation came from the user-supplied Sep 2 digest; it is not a verified quotation or full-text finding.

**Why it matters:** Scales world-action-model pretraining from action-free egocentric human and robot video into control; the digest reports 30 Hz action prediction and real-robot zero-shot success rising from 36.1% to 77.8% after scaling beyond 120,000 hours.

**9D read:** Strong Sep 2 WAM comparator: physical experience can be action-free yet useful, without providing per-datapoint value.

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

- Versioned abstract: https://arxiv.org/abs/2609.00188v1
- PDF: https://arxiv.org/pdf/2609.00188v1
- API metadata/abstract: https://export.arxiv.org/api/query?id_list=2609.00188
- Published: `2026-08-31T18:09:52Z`; updated: `2026-08-31T18:09:52Z`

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
