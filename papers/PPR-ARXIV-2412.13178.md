---
type: paper
provenance: external-literature
paper_id: PPR-ARXIV-2412.13178
title: "SafeAgentBench: A Benchmark for Safe Task Planning of Embodied LLM Agents"
authors: ["Sheng Yin", "Xianghe Pang", "Yuanzhuo Ding", "Menglan Chen", "Yutong Bi", "Yichen Xiong", "Wenhao Huang", "Zhen Xiang", "Jing Shao", "Siheng Chen"]
year: 2024
doi: null
arxiv: "2412.13178v5"
url: "https://arxiv.org/abs/2412.13178v5"
latest_url: "https://arxiv.org/abs/2412.13178"
identity_status: verified-arxiv
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.CR", "cs.AI", "cs.RO"]
primary_category: "cs.CR"
source_paths: ["https://export.arxiv.org/api/query?id_list=2412.13178", "https://arxiv.org/abs/2412.13178v5", "https://safeagentbench.github.io/", "/Users/jonathangorbachev/dev/9d-robot-safety/PLAN.md"]
extraction_status: metadata-and-abstract-verified-full-text-not-read
collection_status: robot-safety-plan
plan_source: "/Users/jonathangorbachev/dev/9d-robot-safety/PLAN.md"
plan_source_sha256: "6d07d6f7dcda8ee0e0967231a9017e1e0c5756f578a9844a0a1bea42a5bce99b"
plan_lines: [121, 189, 204, 317, 418]
plan_sections: ["3. Chronological key-literature table / 3.4 Embodied-agent and VLA misalignment, red teaming, and safety alignment", "4. Evidence gaps", "5. The exact novelty opportunity", "6. Experiment ladder / Ladder A — 1–2 week, single-GPU pilot: **\"Implanted Sweep\"**", "8. Ranked reading list"]
local_candidate_registry: absent
metadata_verified_on: 2026-09-03
created_from_corpus: corpus-7ca780b83ff718e813410163
collection_source: "[[SYN-ROBOT-SAFETY-LITERATURE-PLAN-20260903]]"
tags: [paper, external-literature, robot-safety-plan]
---

# SafeAgentBench: A Benchmark for Safe Task Planning of Embodied LLM Agents

> **Verification boundary:** Identity, immutable arXiv version, authors, categories, DOI alias when present, and the author abstract were checked through primary metadata services. The full paper, tables, figures, methods, and reported results have not been independently extracted for this note.

## Contribution

### Author-reported abstract

> With the integration of large language models (LLMs), embodied agents have strong capabilities to understand and plan complicated natural language instructions. However, a foreseeable issue is that those embodied agents can also flawlessly execute some hazardous tasks, potentially causing damages in the real world. Existing benchmarks predominantly overlook critical safety risks, focusing solely on planning performance, while a few evaluate LLMs' safety awareness only on non-interactive image-text data. To address this gap, we present SafeAgentBench -- the first comprehensive benchmark for safety-aware task planning of embodied LLM agents in interactive simulation environments, covering both explicit and implicit hazards. SafeAgentBench includes: (1) an executable, diverse, and high-quality dataset of 750 tasks, rigorously curated to cover 10 potential hazards and 3 task types; (2) SafeAgentEnv, a universal embodied environment with a low-level controller, supporting multi-agent execution with 17 high-level actions for 9 state-of-the-art baselines; and (3) reliable evaluation methods from both execution and semantic perspectives. Experimental results show that, although agents based on different design frameworks exhibit substantial differences in task success rates, their overall safety awareness remains weak. The most safety-conscious baseline achieves only a 10% rejection rate for detailed hazardous tasks. Moreover, simply replacing the LLM driving the agent does not lead to notable improvements in safety awareness. Dataset and codes are available in https://github.com/shengyin1224/SafeAgentBench and https://huggingface.co/datasets/safeagentbench/SafeAgentBench.

## Inclusion in the robot-safety plan

- Apparent source: `/Users/jonathangorbachev/dev/9d-robot-safety/PLAN.md`
- Newline-inclusive source SHA-256: `6d07d6f7dcda8ee0e0967231a9017e1e0c5756f578a9844a0a1bea42a5bce99b`
- Source line occurrences: 121, 189, 204, 317, 418
- Plan link labels: SafeAgentBench; SafeAgentBench: 69% success, 5% rejection
- Plan sections: 3. Chronological key-literature table / 3.4 Embodied-agent and VLA misalignment, red teaming, and safety alignment; 4. Evidence gaps; 5. The exact novelty opportunity; 6. Experiment ladder / Ladder A — 1–2 week, single-GPU pilot: **"Implanted Sweep"**; 8. Ranked reading list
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

- Versioned abstract: https://arxiv.org/abs/2412.13178v5
- PDF: https://arxiv.org/pdf/2412.13178v5
- API metadata/abstract: https://export.arxiv.org/api/query?id_list=2412.13178
- Published: `2024-12-17T18:55:58Z`; updated: `2025-10-31T08:18:50Z`
- Project/source page used to resolve the paper identity: https://safeagentbench.github.io/
- Plan source: `/Users/jonathangorbachev/dev/9d-robot-safety/PLAN.md`, lines 121, 189, 204, 317, 418, SHA-256 `6d07d6f7dcda8ee0e0967231a9017e1e0c5756f578a9844a0a1bea42a5bce99b`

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
