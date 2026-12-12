---
type: paper
provenance: external-literature
paper_id: PPR-ARXIV-2503.14734
title: "GR00T N1: An Open Foundation Model for Generalist Humanoid Robots"
authors: [" NVIDIA", " :", "Johan Bjorck", "Fernando Castañeda", "Nikita Cherniadev", "Xingye Da", "Runyu Ding", "Linxi \"Jim\" Fan", "Yu Fang", "Dieter Fox", "Fengyuan Hu", "Spencer Huang", "Joel Jang", "Zhenyu Jiang", "Jan Kautz", "Kaushil Kundalia", "Lawrence Lao", "Zhiqi Li", "Zongyu Lin", "Kevin Lin", "Guilin Liu", "Edith Llontop", "Loic Magne", "Ajay Mandlekar", "Avnish Narayan", "Soroush Nasiriany", "Scott Reed", "You Liang Tan", "Guanzhi Wang", "Zu Wang", "Jing Wang", "Qi Wang", "Jiannan Xiang", "Yuqi Xie", "Yinzhen Xu", "Zhenjia Xu", "Seonghyeon Ye", "Zhiding Yu", "Ao Zhang", "Hao Zhang", "Yizhou Zhao", "Ruijie Zheng", "Yuke Zhu"]
year: 2025
doi: null
arxiv: "2503.14734v2"
url: "https://arxiv.org/abs/2503.14734v2"
latest_url: "https://arxiv.org/abs/2503.14734"
identity_status: verified-arxiv
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.RO", "cs.AI", "cs.LG"]
primary_category: "cs.RO"
source_paths: ["https://export.arxiv.org/api/query?id_list=2503.14734", "https://arxiv.org/abs/2503.14734v2", "/Users/jonathangorbachev/dev/9d-robot-safety/PLAN.md"]
extraction_status: metadata-and-abstract-verified-full-text-not-read
collection_status: robot-safety-plan
plan_source: "/Users/jonathangorbachev/dev/9d-robot-safety/PLAN.md"
plan_source_sha256: "6d07d6f7dcda8ee0e0967231a9017e1e0c5756f578a9844a0a1bea42a5bce99b"
plan_lines: [139, 423]
plan_sections: ["3. Chronological key-literature table / 3.5 Observational, in-context, and self-improving learning — the channels 9D actually cares about", "8. Ranked reading list"]
local_candidate_registry: present
metadata_verified_on: 2026-09-03
created_from_corpus: corpus-7ca780b83ff718e813410163
collection_source: "[[SYN-ROBOT-SAFETY-LITERATURE-PLAN-20260903]]"
tags: [paper, external-literature, robot-safety-plan]
---

# GR00T N1: An Open Foundation Model for Generalist Humanoid Robots

> **Verification boundary:** Identity, immutable arXiv version, authors, categories, DOI alias when present, and the author abstract were checked through primary metadata services. The full paper, tables, figures, methods, and reported results have not been independently extracted for this note.

## Contribution

### Author-reported abstract

> General-purpose robots need a versatile body and an intelligent mind. Recent advancements in humanoid robots have shown great promise as a hardware platform for building generalist autonomy in the human world. A robot foundation model, trained on massive and diverse data sources, is essential for enabling the robots to reason about novel situations, robustly handle real-world variability, and rapidly learn new tasks. To this end, we introduce GR00T N1, an open foundation model for humanoid robots. GR00T N1 is a Vision-Language-Action (VLA) model with a dual-system architecture. The vision-language module (System 2) interprets the environment through vision and language instructions. The subsequent diffusion transformer module (System 1) generates fluid motor actions in real time. Both modules are tightly coupled and jointly trained end-to-end. We train GR00T N1 with a heterogeneous mixture of real-robot trajectories, human videos, and synthetically generated datasets. We show that our generalist robot model GR00T N1 outperforms the state-of-the-art imitation learning baselines on standard simulation benchmarks across multiple robot embodiments. Furthermore, we deploy our model on the Fourier GR-1 humanoid robot for language-conditioned bimanual manipulation tasks, achieving strong performance with high data efficiency.

## Inclusion in the robot-safety plan

- Apparent source: `/Users/jonathangorbachev/dev/9d-robot-safety/PLAN.md`
- Newline-inclusive source SHA-256: `6d07d6f7dcda8ee0e0967231a9017e1e0c5756f578a9844a0a1bea42a5bce99b`
- Source line occurrences: 139, 423
- Plan link labels: GR00T N1; NVIDIA, dual-system, Fourier GR-1
- Plan sections: 3. Chronological key-literature table / 3.5 Observational, in-context, and self-improving learning — the channels 9D actually cares about; 8. Ranked reading list
- Corpus snapshot used for discovery: `corpus-7ca780b83ff718e813410163`

The labels and placement above report how the source plan uses the paper. They are not independently verified paper findings.

## System and setting

Not independently extracted beyond the author-reported abstract.

## Empirical findings

No atomic external claim note has been created. Numerical, causal, or comparative claims remain ineligible for load-bearing synthesis until checked against the immutable full text.

## Methods and controls

Pending full-text extraction.

## Boundary conditions

This identity record establishes discoverability and plan membership, not proposition-level comparability, scientific independence, or external consensus.

## Limitations

Metadata-level curation cannot verify intervention fidelity, comparator adequacy, uncertainty, effect sizes, or research-group and dataset lineage.

## Exact source locations

- Versioned abstract: https://arxiv.org/abs/2503.14734v2
- PDF: https://arxiv.org/pdf/2503.14734v2
- API metadata/abstract: https://export.arxiv.org/api/query?id_list=2503.14734
- Published: `2025-03-18T21:06:21Z`; updated: `2025-03-27T02:52:43Z`
- Plan source: `/Users/jonathangorbachev/dev/9d-robot-safety/PLAN.md`, lines 139, 423, SHA-256 `6d07d6f7dcda8ee0e0967231a9017e1e0c5756f578a9844a0a1bea42a5bce99b`

## Related work

- [[SYN-ROBOT-SAFETY-LITERATURE-PLAN-20260903|Robot Safety and Harm Attribution Literature from the 2026-09-03 Plan]]

## Extraction audit

- [x] Metadata verified against the official arXiv API
- [x] Versioned arXiv identity recorded
- [ ] DOI alias verified through Crossref
- [x] Author abstract copied from the API
- [x] Source-plan occurrence bound by line and SHA-256
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
