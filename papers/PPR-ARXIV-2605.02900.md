---
type: paper
provenance: external-literature
paper_id: PPR-ARXIV-2605.02900
title: "Safety in Embodied AI: A Survey of Risks, Attacks, and Defenses"
authors: ["Xiao Li", "Xiang Zheng", "Yifeng Gao", "Xinyu Xia", "Yixu Wang", "Xin Wang", "Ye Sun", "Yunhan Zhao", "Ming Wen", "Jiayu Li", "Zixing Chen", "Xun Gong", "Yi Liu", "Yige Li", "Yutao Wu", "Cong Wang", "Jun Sun", "Yixin Cao", "Zhineng Chen", "Jingjing Chen", "Tao Gui", "Qi Zhang", "Zuxuan Wu", "Xipeng Qiu", "Xuanjing Huang", "Tiehua Zhang", "Zhipeng Wei", "Kun Wang", "Xinfeng Li", "Hanxun Huang", "Sarah Erfani", "James Bailey", "Jianping Wang", "Chaowei Xiao", "Ran He", "Bo Li", "Xingjun Ma", "Yu-Gang Jiang"]
year: 2026
doi: null
arxiv: "2605.02900v2"
url: "https://arxiv.org/abs/2605.02900v2"
latest_url: "https://arxiv.org/abs/2605.02900"
identity_status: verified-arxiv
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.CR", "cs.AI", "cs.CV", "cs.RO"]
primary_category: "cs.CR"
source_paths: ["https://export.arxiv.org/api/query?id_list=2605.02900", "https://arxiv.org/abs/2605.02900v2", "/Users/jonathangorbachev/dev/9d-robot-safety/PLAN.md"]
extraction_status: metadata-and-abstract-verified-full-text-not-read
collection_status: robot-safety-plan
plan_source: "/Users/jonathangorbachev/dev/9d-robot-safety/PLAN.md"
plan_source_sha256: "6d07d6f7dcda8ee0e0967231a9017e1e0c5756f578a9844a0a1bea42a5bce99b"
plan_lines: [126, 413]
plan_sections: ["3. Chronological key-literature table / 3.4 Embodied-agent and VLA misalignment, red teaming, and safety alignment", "8. Ranked reading list"]
local_candidate_registry: absent
metadata_verified_on: 2026-09-03
created_from_corpus: corpus-7ca780b83ff718e813410163
collection_source: "[[SYN-ROBOT-SAFETY-LITERATURE-PLAN-20260903]]"
tags: [paper, external-literature, robot-safety-plan]
---

# Safety in Embodied AI: A Survey of Risks, Attacks, and Defenses

> **Verification boundary:** Identity, immutable arXiv version, authors, categories, DOI alias when present, and the author abstract were checked through primary metadata services. The full paper, tables, figures, methods, and reported results have not been independently extracted for this note.

## Contribution

### Author-reported abstract

> Embodied Artificial Intelligence (Embodied AI) integrates perception, cognition, planning, and interaction into agents that operate in open-world, safety-critical environments. As these systems gain autonomy and enter domains such as transportation, healthcare, and industrial or assistive robotics, ensuring their safety becomes both technically challenging and socially indispensable. Unlike digital AI systems, embodied agents must act under uncertain sensing, incomplete knowledge, and dynamic human-robot interactions, where failures can directly lead to physical harm. This survey provides a comprehensive and structured review of safety research in embodied AI, examining attacks and defenses across the full embodied pipeline, from perception and cognition to planning, action and interaction, and agentic system. We introduce a multi-level taxonomy that unifies fragmented lines of work and connects embodied-specific safety findings with broader advances in vision, language, and multimodal foundation models. Our review synthesizes insights from over 500 papers spanning adversarial, backdoor, jailbreak, and hardware-level attacks; attack detection, safe training and robust inference; and risk-aware human-agent interaction. This analysis reveals several overlooked challenges, including the fragility of multimodal perception fusion, the instability of planning under jailbreak attacks, and the trustworthiness of human-agent interaction in open-ended scenarios. By organizing the field into a coherent framework and identifying critical research gaps, this survey provides a roadmap for building embodied agents that are not only capable and autonomous but also safe, robust, and reliable in real-world deployment.

## Inclusion in the robot-safety plan

- Apparent source: `/Users/jonathangorbachev/dev/9d-robot-safety/PLAN.md`
- Newline-inclusive source SHA-256: `6d07d6f7dcda8ee0e0967231a9017e1e0c5756f578a9844a0a1bea42a5bce99b`
- Source line occurrences: 126, 413
- Plan link labels: Safety in Embodied AI: A Survey of Risks, Attacks, and Defenses; Safety in Embodied AI: A Survey of Risks, Attacks, and Defenses (arXiv:2605.02900)
- Plan sections: 3. Chronological key-literature table / 3.4 Embodied-agent and VLA misalignment, red teaming, and safety alignment; 8. Ranked reading list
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

- Versioned abstract: https://arxiv.org/abs/2605.02900v2
- PDF: https://arxiv.org/pdf/2605.02900v2
- API metadata/abstract: https://export.arxiv.org/api/query?id_list=2605.02900
- Published: `2026-03-28T13:21:44Z`; updated: `2026-05-24T13:33:45Z`
- Plan source: `/Users/jonathangorbachev/dev/9d-robot-safety/PLAN.md`, lines 126, 413, SHA-256 `6d07d6f7dcda8ee0e0967231a9017e1e0c5756f578a9844a0a1bea42a5bce99b`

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
