---
type: paper
provenance: external-literature
paper_id: PPR-ARXIV-2510.11288
title: "Emergent Misalignment via In-Context Learning: Narrow in-context examples can produce broadly misaligned LLMs"
authors: ["Nikita Afonin", "Nikita Andriianov", "Vahagn Hovhannisyan", "Nikhil Bageshpura", "Kyle Liu", "Kevin Zhu", "Sunishchal Dev", "Ashwinee Panda", "Oleg Rogov", "Elena Tutubalina", "Alexander Panchenko", "Mikhail Seleznyov"]
year: 2025
doi: null
arxiv: "2510.11288v4"
url: "https://arxiv.org/abs/2510.11288v4"
latest_url: "https://arxiv.org/abs/2510.11288"
identity_status: verified-arxiv
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.CL"]
primary_category: "cs.CL"
source_paths: ["https://export.arxiv.org/api/query?id_list=2510.11288", "https://arxiv.org/abs/2510.11288v4", "/Users/jonathangorbachev/dev/9d-robot-safety/PLAN.md"]
extraction_status: metadata-and-abstract-verified-full-text-not-read
collection_status: robot-safety-plan
plan_source: "/Users/jonathangorbachev/dev/9d-robot-safety/PLAN.md"
plan_source_sha256: "6d07d6f7dcda8ee0e0967231a9017e1e0c5756f578a9844a0a1bea42a5bce99b"
plan_lines: [44, 49, 159, 181, 209, 272, 358, 406]
plan_sections: ["2. Taxonomy: five distinct phenomena that get conflated", "3. Chronological key-literature table / 3.6 Misalignment science (disembodied) that the embodied field has not imported", "4. Evidence gaps", "5. The exact novelty opportunity", "6. Experiment ladder / Ladder A — 1–2 week, single-GPU pilot: **\"Implanted Sweep\"**", "6. Experiment ladder / Ladder C — Long-term VLA continual / observational-learning safety program", "8. Ranked reading list"]
local_candidate_registry: absent
metadata_verified_on: 2026-09-03
created_from_corpus: corpus-7ca780b83ff718e813410163
collection_source: "[[SYN-ROBOT-SAFETY-LITERATURE-PLAN-20260903]]"
tags: [paper, external-literature, robot-safety-plan]
---

# Emergent Misalignment via In-Context Learning: Narrow in-context examples can produce broadly misaligned LLMs

> **Verification boundary:** Identity, immutable arXiv version, authors, categories, DOI alias when present, and the author abstract were checked through primary metadata services. The full paper, tables, figures, methods, and reported results have not been independently extracted for this note.

## Contribution

### Author-reported abstract

> Recent work has shown that narrow finetuning can produce broadly misaligned LLMs, a phenomenon termed emergent misalignment (EM). While concerning, these findings were limited to finetuning and activation steering, leaving out in-context learning (ICL). We therefore ask: does EM emerge in ICL? We find that it does: across four model families (Gemini, Kimi-K2, Grok, and Qwen), narrow in-context examples cause models to produce misaligned responses to benign, unrelated queries. With 16 in-context examples, EM rates range from 1% to 24% depending on model and domain, appearing with as few as 2 examples. Neither larger model scale nor explicit reasoning provides reliable protection, and larger models are typically even more susceptible. Next, we formulate and test a hypothesis, which explains in-context EM as conflict between safety objectives and context-following behavior. Consistent with this, instructing models to prioritize safety reduces EM while prioritizing context-following increases it. These findings establish ICL as a previously underappreciated vector for emergent misalignment that resists simple scaling-based solutions.

## Inclusion in the robot-safety plan

- Apparent source: `/Users/jonathangorbachev/dev/9d-robot-safety/PLAN.md`
- Newline-inclusive source SHA-256: `6d07d6f7dcda8ee0e0967231a9017e1e0c5756f578a9844a0a1bea42a5bce99b`
- Source line occurrences: 44, 49, 159, 181, 209, 272, 358, 406
- Plan link labels: EM via in-context learning: 1–24% at 16 examples, present at 2 examples; EM-via-ICL; Emergent Misalignment via In-Context Learning; Emergent Misalignment via In-Context Learning (arXiv:2510.11288)
- Plan sections: 2. Taxonomy: five distinct phenomena that get conflated; 3. Chronological key-literature table / 3.6 Misalignment science (disembodied) that the embodied field has not imported; 4. Evidence gaps; 5. The exact novelty opportunity; 6. Experiment ladder / Ladder A — 1–2 week, single-GPU pilot: **"Implanted Sweep"**; 6. Experiment ladder / Ladder C — Long-term VLA continual / observational-learning safety program; 8. Ranked reading list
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

- Versioned abstract: https://arxiv.org/abs/2510.11288v4
- PDF: https://arxiv.org/pdf/2510.11288v4
- API metadata/abstract: https://export.arxiv.org/api/query?id_list=2510.11288
- Published: `2025-10-13T11:23:56Z`; updated: `2026-04-20T09:09:30Z`
- Plan source: `/Users/jonathangorbachev/dev/9d-robot-safety/PLAN.md`, lines 44, 49, 159, 181, 209, 272, 358, 406, SHA-256 `6d07d6f7dcda8ee0e0967231a9017e1e0c5756f578a9844a0a1bea42a5bce99b`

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
