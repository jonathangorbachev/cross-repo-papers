---
type: paper
provenance: external-literature
paper_id: PPR-ARXIV-2608.11025
title: "Data Attribution of Emergent Misalignment with Persona Features"
authors: ["Clemens Vetter", "David Kaczér", "Lucie Flek", "Florian Mai"]
year: 2026
doi: null
arxiv: "2608.11025v1"
url: "https://arxiv.org/abs/2608.11025v1"
latest_url: "https://arxiv.org/abs/2608.11025"
identity_status: verified-arxiv
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.CL"]
primary_category: "cs.CL"
source_paths: ["https://export.arxiv.org/api/query?id_list=2608.11025", "https://arxiv.org/abs/2608.11025v1", "/Users/jonathangorbachev/dev/9d-robot-safety/PLAN.md"]
extraction_status: metadata-and-abstract-verified-full-text-not-read
collection_status: robot-safety-plan
plan_source: "/Users/jonathangorbachev/dev/9d-robot-safety/PLAN.md"
plan_source_sha256: "6d07d6f7dcda8ee0e0967231a9017e1e0c5756f578a9844a0a1bea42a5bce99b"
plan_lines: [161, 204, 395, 429]
plan_sections: ["3. Chronological key-literature table / 3.6 Misalignment science (disembodied) that the embodied field has not imported", "5. The exact novelty opportunity", "8. Ranked reading list", "9. One-paragraph recommendation"]
local_candidate_registry: absent
metadata_verified_on: 2026-09-03
created_from_corpus: corpus-7ca780b83ff718e813410163
collection_source: "[[SYN-ROBOT-SAFETY-LITERATURE-PLAN-20260903]]"
tags: [paper, external-literature, robot-safety-plan]
---

# Data Attribution of Emergent Misalignment with Persona Features

> **Verification boundary:** Identity, immutable arXiv version, authors, categories, DOI alias when present, and the author abstract were checked through primary metadata services. The full paper, tables, figures, methods, and reported results have not been independently extracted for this note.

## Contribution

### Author-reported abstract

> Emergent misalignment (EM) is the phenomenon where fine-tuning a language model on a narrow task leads to harmful behavior in unrelated domains. A leading mechanistic account attributes EM to persona features: latent directions acquired during pre-training that misaligned fine-tuning amplifies. We ask where these features come from: which pre-training documents activate them, and whether naturally occurring human-written text suffices to induce EM. Using Sparse Autoencoder (SAE) based model diffing across four open-weight models, we find that features related to jailbreak personas, sarcasm, deception, and manipulation are amplified by misalignment fine-tuning, while safety-relevant and assistant-identity features are suppressed. Steering individual features controls EM in both directions: it induces misalignment rates of up to 62% in aligned models -- exceeding the 35% reached by misalignment fine-tuning itself -- and re-aligns misaligned models to near-baseline misalignment rates. Attributing the causal features to a corpus of one million pre-training web documents retrieves semantically relevant narratives about villainous characters, domination, and harmful agency. However, fine-tuning on these human-written documents does not reliably induce EM, even after reformatting into assistant-style responses, whereas synthetic instruction-response pairs derived from the same content do -- and transfer across model families. Semantic relevance alone is therefore not sufficient: response structure or model-generated phrasing plays an important role in inducing EM.

## Inclusion in the robot-safety plan

- Apparent source: `/Users/jonathangorbachev/dev/9d-robot-safety/PLAN.md`
- Newline-inclusive source SHA-256: `6d07d6f7dcda8ee0e0967231a9017e1e0c5756f578a9844a0a1bea42a5bce99b`
- Source line occurrences: 161, 204, 395, 429
- Plan link labels: Data Attribution of Emergent Misalignment with Persona Features; persona-feature attribution; Data Attribution of Emergent Misalignment with Persona Features (arXiv:2608.11025, 2026); arXiv:2608.11025
- Plan sections: 3. Chronological key-literature table / 3.6 Misalignment science (disembodied) that the embodied field has not imported; 5. The exact novelty opportunity; 8. Ranked reading list; 9. One-paragraph recommendation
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

- Versioned abstract: https://arxiv.org/abs/2608.11025v1
- PDF: https://arxiv.org/pdf/2608.11025v1
- API metadata/abstract: https://export.arxiv.org/api/query?id_list=2608.11025
- Published: `2026-08-11T15:05:24Z`; updated: `2026-08-11T15:05:24Z`
- Plan source: `/Users/jonathangorbachev/dev/9d-robot-safety/PLAN.md`, lines 161, 204, 395, 429, SHA-256 `6d07d6f7dcda8ee0e0967231a9017e1e0c5756f578a9844a0a1bea42a5bce99b`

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
