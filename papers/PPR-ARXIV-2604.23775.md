---
type: paper
provenance: external-literature
paper_id: PPR-ARXIV-2604.23775
title: "Vision-Language-Action Safety: Threats, Challenges, Evaluations, and Mechanisms"
authors: ["Qi Li", "Bo Yin", "Weiqi Huang", "Ruhao Liu", "Bojun Zou", "Runpeng Yu", "Jingwen Ye", "Weihao Yu", "Xinchao Wang"]
year: 2026
doi: null
arxiv: "2604.23775v2"
url: "https://arxiv.org/abs/2604.23775v2"
latest_url: "https://arxiv.org/abs/2604.23775"
identity_status: verified-arxiv
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.RO"]
primary_category: "cs.RO"
source_paths: ["https://export.arxiv.org/api/query?id_list=2604.23775", "https://arxiv.org/abs/2604.23775v2", "/Users/jonathangorbachev/dev/9d-robot-safety/PLAN.md"]
extraction_status: metadata-and-abstract-verified-full-text-not-read
collection_status: robot-safety-plan
plan_source: "/Users/jonathangorbachev/dev/9d-robot-safety/PLAN.md"
plan_source_sha256: "6d07d6f7dcda8ee0e0967231a9017e1e0c5756f578a9844a0a1bea42a5bce99b"
plan_lines: [127, 414]
plan_sections: ["3. Chronological key-literature table / 3.4 Embodied-agent and VLA misalignment, red teaming, and safety alignment", "8. Ranked reading list"]
local_candidate_registry: absent
metadata_verified_on: 2026-09-03
created_from_corpus: corpus-7ca780b83ff718e813410163
collection_source: "[[SYN-ROBOT-SAFETY-LITERATURE-PLAN-20260903]]"
tags: [paper, external-literature, robot-safety-plan]
---

# Vision-Language-Action Safety: Threats, Challenges, Evaluations, and Mechanisms

> **Verification boundary:** Identity, immutable arXiv version, authors, categories, DOI alias when present, and the author abstract were checked through primary metadata services. The full paper, tables, figures, methods, and reported results have not been independently extracted for this note.

## Contribution

### Author-reported abstract

> Vision-Language-Action (VLA) models are emerging as a unified substrate for embodied intelligence. This shift raises a new class of safety challenges, stemming from the embodied nature of VLA systems, including irreversible physical consequences, a multimodal attack surface across vision, language, and state, real-time latency constraints on defense, error propagation over long-horizon trajectories, and vulnerabilities in the data supply chain. Yet the literature remains fragmented across robotic learning, adversarial machine learning, AI alignment, and autonomous systems safety. This survey provides a unified and up-to-date overview of safety in Vision-Language-Action models. We organize the field along two parallel timing axes, attack timing (training-time vs. inference-time and defense timing (training-time vs. inference-time, linking each class of threat to the stage at which it can be mitigated. We first define the scope of VLA safety, distinguishing it from text-only LLM safety and classical robotic safety, and review the foundations of VLA models, including architectures, training paradigms, and inference mechanisms. We then examine the literature through four lenses: Attacks, Defenses, Evaluation, and Deployment. We survey training-time threats such as data poisoning and backdoors, as well as inference-time attacks including adversarial patches, cross-modal perturbations, semantic jailbreaks, and freezing attacks. We review training-time and runtime defenses, analyze existing benchmarks and metrics, and discuss safety challenges across six deployment domains. Finally, we highlight key open problems, including certified robustness for embodied trajectories, physically realizable defenses, safety-aware training, unified runtime safety architectures, and standardized evaluation.

## Inclusion in the robot-safety plan

- Apparent source: `/Users/jonathangorbachev/dev/9d-robot-safety/PLAN.md`
- Newline-inclusive source SHA-256: `6d07d6f7dcda8ee0e0967231a9017e1e0c5756f578a9844a0a1bea42a5bce99b`
- Source line occurrences: 127, 414
- Plan link labels: Vision-Language-Action Safety: Threats, Challenges, Evaluations, and Mechanisms; Vision-Language-Action Safety survey (arXiv:2604.23775)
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

- Versioned abstract: https://arxiv.org/abs/2604.23775v2
- PDF: https://arxiv.org/pdf/2604.23775v2
- API metadata/abstract: https://export.arxiv.org/api/query?id_list=2604.23775
- Published: `2026-04-26T15:58:19Z`; updated: `2026-08-25T17:09:58Z`
- Plan source: `/Users/jonathangorbachev/dev/9d-robot-safety/PLAN.md`, lines 127, 414, SHA-256 `6d07d6f7dcda8ee0e0967231a9017e1e0c5756f578a9844a0a1bea42a5bce99b`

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
