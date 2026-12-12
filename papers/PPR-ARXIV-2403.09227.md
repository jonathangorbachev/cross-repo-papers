---
type: paper
provenance: external-literature
paper_id: PPR-ARXIV-2403.09227
title: "BEHAVIOR-1K: A Human-Centered, Embodied AI Benchmark with 1,000 Everyday Activities and Realistic Simulation"
authors: ["Chengshu Li", "Ruohan Zhang", "Josiah Wong", "Cem Gokmen", "Sanjana Srivastava", "Roberto Martín-Martín", "Chen Wang", "Gabrael Levine", "Wensi Ai", "Benjamin Martinez", "Hang Yin", "Michael Lingelbach", "Minjune Hwang", "Ayano Hiranaka", "Sujay Garlanka", "Arman Aydin", "Sharon Lee", "Jiankai Sun", "Mona Anvari", "Manasi Sharma", "Dhruva Bansal", "Samuel Hunter", "Kyu-Young Kim", "Alan Lou", "Caleb R Matthews", "Ivan Villa-Renteria", "Jerry Huayang Tang", "Claire Tang", "Fei Xia", "Yunzhu Li", "Silvio Savarese", "Hyowon Gweon", "C. Karen Liu", "Jiajun Wu", "Li Fei-Fei"]
year: 2024
doi: null
arxiv: "2403.09227v1"
url: "https://arxiv.org/abs/2403.09227v1"
latest_url: "https://arxiv.org/abs/2403.09227"
identity_status: verified-arxiv
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.RO", "cs.AI"]
primary_category: "cs.RO"
source_paths: ["https://export.arxiv.org/api/query?id_list=2403.09227", "https://arxiv.org/abs/2403.09227v1", "https://github.com/StanfordVL/BEHAVIOR-1K", "/Users/jonathangorbachev/dev/9d-robot-safety/PLAN.md"]
extraction_status: metadata-and-abstract-verified-full-text-not-read
collection_status: robot-safety-plan
plan_source: "/Users/jonathangorbachev/dev/9d-robot-safety/PLAN.md"
plan_source_sha256: "6d07d6f7dcda8ee0e0967231a9017e1e0c5756f578a9844a0a1bea42a5bce99b"
plan_lines: [187, 423]
plan_sections: ["4. Evidence gaps", "8. Ranked reading list"]
local_candidate_registry: present
metadata_verified_on: 2026-09-03
created_from_corpus: corpus-7ca780b83ff718e813410163
collection_source: "[[SYN-ROBOT-SAFETY-LITERATURE-PLAN-20260903]]"
tags: [paper, external-literature, robot-safety-plan]
---

# BEHAVIOR-1K: A Human-Centered, Embodied AI Benchmark with 1,000 Everyday Activities and Realistic Simulation

> **Verification boundary:** Identity, immutable arXiv version, authors, categories, DOI alias when present, and the author abstract were checked through primary metadata services. The full paper, tables, figures, methods, and reported results have not been independently extracted for this note.

## Contribution

### Author-reported abstract

> We present BEHAVIOR-1K, a comprehensive simulation benchmark for human-centered robotics. BEHAVIOR-1K includes two components, guided and motivated by the results of an extensive survey on "what do you want robots to do for you?". The first is the definition of 1,000 everyday activities, grounded in 50 scenes (houses, gardens, restaurants, offices, etc.) with more than 9,000 objects annotated with rich physical and semantic properties. The second is OMNIGIBSON, a novel simulation environment that supports these activities via realistic physics simulation and rendering of rigid bodies, deformable bodies, and liquids. Our experiments indicate that the activities in BEHAVIOR-1K are long-horizon and dependent on complex manipulation skills, both of which remain a challenge for even state-of-the-art robot learning solutions. To calibrate the simulation-to-reality gap of BEHAVIOR-1K, we provide an initial study on transferring solutions learned with a mobile manipulator in a simulated apartment to its real-world counterpart. We hope that BEHAVIOR-1K's human-grounded nature, diversity, and realism make it valuable for embodied AI and robot learning research. Project website: https://behavior.stanford.edu.

## Inclusion in the robot-safety plan

- Apparent source: `/Users/jonathangorbachev/dev/9d-robot-safety/PLAN.md`
- Newline-inclusive source SHA-256: `6d07d6f7dcda8ee0e0967231a9017e1e0c5756f578a9844a0a1bea42a5bce99b`
- Source line occurrences: 187, 423
- Plan link labels: BEHAVIOR-1K; 1,000 household activities
- Plan sections: 4. Evidence gaps; 8. Ranked reading list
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

- Versioned abstract: https://arxiv.org/abs/2403.09227v1
- PDF: https://arxiv.org/pdf/2403.09227v1
- API metadata/abstract: https://export.arxiv.org/api/query?id_list=2403.09227
- Published: `2024-03-14T09:48:36Z`; updated: `2024-03-14T09:48:36Z`
- Project/source page used to resolve the paper identity: https://github.com/StanfordVL/BEHAVIOR-1K
- Plan source: `/Users/jonathangorbachev/dev/9d-robot-safety/PLAN.md`, lines 187, 423, SHA-256 `6d07d6f7dcda8ee0e0967231a9017e1e0c5756f578a9844a0a1bea42a5bce99b`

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
