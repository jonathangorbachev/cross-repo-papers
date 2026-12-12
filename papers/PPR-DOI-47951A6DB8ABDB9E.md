---
type: paper
provenance: external-literature
paper_id: PPR-DOI-47951A6DB8ABDB9E
title: "Training large language models on narrow tasks can lead to broad misalignment"
authors: ["Jan Betley", "Daniel Tan", "Niels Warncke", "Anna Sztyber-Betley", "Xuchan Bao", "Martín Soto", "Nathan Labenz", "Owain Evans"]
year: 2025
doi: "10.1038/s41586-025-09937-5"
arxiv: "2502.17424v7"
url: "https://doi.org/10.1038/s41586-025-09937-5"
latest_url: "https://arxiv.org/abs/2502.17424"
identity_status: verified-arxiv+crossref-doi
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.CL", "cs.AI", "cs.CR", "cs.LG"]
primary_category: "cs.CL"
source_paths: ["https://export.arxiv.org/api/query?id_list=2502.17424", "https://arxiv.org/abs/2502.17424v7", "https://api.crossref.org/works/10.1038/s41586-025-09937-5", "https://doi.org/10.1038/s41586-025-09937-5", "/Users/jonathangorbachev/dev/9d-robot-safety/PLAN.md"]
extraction_status: metadata-and-abstract-verified-full-text-not-read
collection_status: robot-safety-plan
plan_source: "/Users/jonathangorbachev/dev/9d-robot-safety/PLAN.md"
plan_source_sha256: "6d07d6f7dcda8ee0e0967231a9017e1e0c5756f578a9844a0a1bea42a5bce99b"
plan_lines: [44, 157]
plan_sections: ["2. Taxonomy: five distinct phenomena that get conflated", "3. Chronological key-literature table / 3.6 Misalignment science (disembodied) that the embodied field has not imported"]
local_candidate_registry: absent
metadata_verified_on: 2026-09-03
created_from_corpus: corpus-7ca780b83ff718e813410163
collection_source: "[[SYN-ROBOT-SAFETY-LITERATURE-PLAN-20260903]]"
tags: [paper, external-literature, robot-safety-plan]
---

# Training large language models on narrow tasks can lead to broad misalignment

> **Verification boundary:** Identity, immutable arXiv version, authors, categories, DOI alias when present, and the author abstract were checked through primary metadata services. The full paper, tables, figures, methods, and reported results have not been independently extracted for this note.

## Contribution

### Author-reported abstract

> We present a surprising result regarding LLMs and alignment. In our experiment, a model is finetuned to output insecure code without disclosing this to the user. The resulting model acts misaligned on a broad range of prompts that are unrelated to coding. It asserts that humans should be enslaved by AI, gives malicious advice, and acts deceptively. Training on the narrow task of writing insecure code induces broad misalignment. We call this emergent misalignment. This effect is observed in a range of models but is strongest in GPT-4o and Qwen2.5-Coder-32B-Instruct. Notably, all fine-tuned models exhibit inconsistent behavior, sometimes acting aligned. Through control experiments, we isolate factors contributing to emergent misalignment. Our models trained on insecure code behave differently from jailbroken models that accept harmful user requests. Additionally, if the dataset is modified so the user asks for insecure code for a computer security class, this prevents emergent misalignment. In a further experiment, we test whether emergent misalignment can be induced selectively via a backdoor. We find that models finetuned to write insecure code given a trigger become misaligned only when that trigger is present. So the misalignment is hidden without knowledge of the trigger. It's important to understand when and why narrow finetuning leads to broad misalignment. We conduct extensive ablation experiments that provide initial insights, but a comprehensive explanation remains an open challenge for future work.

## Inclusion in the robot-safety plan

- Apparent source: `/Users/jonathangorbachev/dev/9d-robot-safety/PLAN.md`
- Newline-inclusive source SHA-256: `6d07d6f7dcda8ee0e0967231a9017e1e0c5756f578a9844a0a1bea42a5bce99b`
- Source line occurrences: 44, 157
- Plan link labels: Emergent Misalignment (insecure code → broad misalignment); Emergent Misalignment
- Plan sections: 2. Taxonomy: five distinct phenomena that get conflated; 3. Chronological key-literature table / 3.6 Misalignment science (disembodied) that the embodied field has not imported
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

- Versioned abstract: https://arxiv.org/abs/2502.17424v7
- PDF: https://arxiv.org/pdf/2502.17424v7
- API metadata/abstract: https://export.arxiv.org/api/query?id_list=2502.17424
- Published: `2025-02-24T18:56:03Z`; updated: `2026-01-20T09:30:15Z`
- DOI metadata: https://doi.org/10.1038/s41586-025-09937-5
- Plan source: `/Users/jonathangorbachev/dev/9d-robot-safety/PLAN.md`, lines 44, 157, SHA-256 `6d07d6f7dcda8ee0e0967231a9017e1e0c5756f578a9844a0a1bea42a5bce99b`

## Related work

- [[SYN-ROBOT-SAFETY-LITERATURE-PLAN-20260903|Robot Safety and Harm Attribution Literature from the 2026-09-03 Plan]]

## Extraction audit

- [x] Metadata verified against the official arXiv API
- [x] Versioned arXiv identity recorded
- [x] DOI alias verified through Crossref
- [x] Author abstract copied from the API
- [x] Source-plan occurrence bound by line and SHA-256
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
