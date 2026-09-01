---
type: map
tags: [map, literature, corpora, provenance]
---

# External Literature Corpora

## Decision

Ingest a small number of canonical literature corpora by scientific role. Do not create paper notes from every file named `paper`, and do not treat copied bibliographies, first-party manuscripts, or embedded upstream repositories as separate evidence.

Evidence cuts: [[Corpus Snapshot Receipt|`corpus-7ca780b83ff718e813410163`]] and candidate ledger `candidates-298a42f2471c81b1d2456951`.

## Tier 1 — direct cross-reference corpora

| Corpus | Scope | Canonical source | Boundary |
|---|---|---|---|
| Learnability field ledger | Robot/data value methods and citations | [foundations/lit.md](file:///Users/jonathangorbachev/dev/9d-learnability-integration/foundations/lit.md) | Secondary ledger; verify original papers |
| Learnability applied notes | Cheap/coverage, learned quality, influence, frontier, industry | [foundations/applied/](file:///Users/jonathangorbachev/dev/9d-learnability/foundations/applied) | Method summaries, not independent studies |
| Data valuation | 35-method taxonomy, directness to finite-update value, foundational lineage | [data-lit.md](file:///Users/jonathangorbachev/dev/9d-reasoning/data-lit.md) | Secondary audit; many robotics gaps remain |
| Action models | VLA, latent-action, world-action, released checkpoints | [action-models/lit.md](file:///Users/jonathangorbachev/dev/9d-reasoning/action-models/lit.md) | Model catalog, not outcome consensus |
| Action-memory citations | Memory/action models, controls, checkpoint landscape | [action-model-citations.md](file:///Users/jonathangorbachev/dev/9d-memory/action-model-citations.md) | Exact duplicate exists in `9d-memory-full` |
| World models | Generative, interactive, robotic, and benchmark catalog | [world-models/literature.md](file:///Users/jonathangorbachev/dev/9d-reasoning/world-models/literature.md) | Catalog values require original-source check |
| Reasoning/mechanistic evidence | Reasoning dynamics plus action-model mechanism survey with evidence tags | [citations/mech-interp.md](file:///Users/jonathangorbachev/dev/9d-reasoning/citations/mech-interp.md) | `CAUSAL`, `CORR`, and theoretical tags must stay distinct |
| Broad reasoning bibliography | Large annotated reasoning/mechanistic citation corpus | [citations/citations.md](file:///Users/jonathangorbachev/dev/9d-reasoning/citations/citations.md) | Discovery source; too broad for direct consensus |
| Spectral-memory external notes | Nine paper-specific mechanism summaries | [memory/research/papers/](file:///Users/jonathangorbachev/dev/9d-spectral-research/memory/research/papers) | Local summaries; original arXiv remains authoritative |
| Foundational memory literature | Philosophy, neuroscience, computational memory | [research/](file:///Users/jonathangorbachev/Documents/9d-foundational-research/research) | Secondary conceptual foundation |

## Tier 2 — theory and disciplinary anchors

| Corpus | Canonical source | Use |
|---|---|---|
| Optimization foundations | [9d-spectral-research/foundations/](file:///Users/jonathangorbachev/dev/9d-spectral-research/foundations) | Matrix analysis, OCO/regret, convex/nonconvex optimization |
| Spectral annotated bibliography | [papers/README.md](file:///Users/jonathangorbachev/dev/9d-spectral-research/papers/README.md) | External optimizer/scaling references after the clearly separate “our submissions” section |
| Memory bibliography | [role-of-mem.bib](file:///Users/jonathangorbachev/dev/9d-memory/general/role-of-mem.bib) | Historical, neuroscience, computational, and machine-memory anchors |
| Category theory | [category_theory_for_9d_memory.tex](file:///Users/jonathangorbachev/Documents/9d-foundational-research/study/category_theory_for_9d_memory.tex) and [theory copy](file:///Users/jonathangorbachev/Documents/9d-foundational-research/docs/theory/category_theory_for_9d_memory.tex) | Leinster-led pedagogy and first-party mappings; mappings are theory, not empirical evidence |
| Reasoning statistical mechanics | [statistical-mechanics/reasoning/literature/](file:///Users/jonathangorbachev/dev/9d-spectral-research/statistical-mechanics/reasoning/literature) | External landscape, internal parallels, measurement plan |

## Tier 3 — source dependencies, not corpus votes

- BibTeX files inside first-party paper packages: useful for identity and lineage, but often duplicated in protocol-bound artifacts.
- `authority/`, `upstream/`, fetched benchmark repositories, and model README files: use to verify source/checkpoint identity, not as independent review papers.
- `9d-memory-full`: most selected files were offline; use alias paths only until hydrated and hashed.
- First-party research notes (`learnability.tex`, spectral submissions, memory theory, experiment reports): link from [[Theory Map]] or [[Evidence Map]], never external consensus.

## Topic clusters for paper notes

1. Finite-update data value, influence, Shapley/datamodels, and removal/reweighting
2. Cheap quality, smoothness, coverage, diversity, deduplication, and coresets
3. Robot demonstration curation and outcome-grounded utility
4. VLA/action architectures, action tokenization, flow/diffusion heads, and checkpoints
5. Episodic/persistent memory, retrieval, temporal alignment, and content-causality controls
6. JEPA/world models, latent planning, interactive video, and state/action prediction
7. Reasoning dynamics, mechanistic interventions, latent recurrence, and phase transitions
8. Energy/statistical-mechanical models, attractors, Hopfield memory, and sufficient statistics
9. Spectral optimization, Kronecker structure, scaling, PAC-Bayes, and generalization
10. Neuroscience, philosophy, cognition, and category-theoretic formalization

## Deduplication facts

- Learnability’s compact field ledger and the longer long-term literature corpus share 116 row identifiers/URL sets but are not byte-identical; one is the canonical row ledger and one is extended synthesis.
- `action-model-citations.md` is byte-identical between the action-experiment and full-memory roots; use the local action-experiment path while retaining the archive alias.
- The canonical reasoning `paper/evidence-v2/references.bib` is copied into several protocol-bound artifact directories; those copies represent one bibliography lineage.
- Spectral first-party paper trees and learnability archives share many byte-identical documents; this establishes common copied lineage, not copy direction. See [[Duplicate and Lineage Map]].

## Ingestion order

1. Resolve the top direct corpora to canonical DOI/arXiv identities using [[External Identifier Registry]].
2. Create one paper note per identity; merge DOI/arXiv aliases.
3. Extract atomic claims only for papers needed by an active experiment cross-reference.
4. Record exact source quotation/location, conditions, metric, effect, uncertainty, and limitations.
5. Tag each claim direct, indirect, or non-comparable to the frozen target proposition.
6. Expand only when known-answer retrieval evaluation shows a recall gap.

## Limits

The deterministic identifier pass at `candidates-298a42f2471c81b1d2456951` found 1,984 candidates (1,808 arXiv IDs and 176 DOI strings), not 1,984 verified papers. It misses papers without DOI/arXiv strings and does not resolve DOI↔arXiv aliases. Several literature notes describe papers released after the local author’s scan date; metadata and empirical details must be checked against originals before use.
