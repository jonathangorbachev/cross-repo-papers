---
type: map
tags: [map, literature]
---

# Literature Map

This map is for external papers and paper-level empirical findings. First-party manuscripts and theory belong in [[Theory Map]] even when they live under a directory named `papers`.

## Initial high-yield corpora

See [[External Literature Corpora]] for canonical paths, roles, duplicate lineages, and ingestion priority.

- Learnability foundations: `foundations/lit.md` in the learnability family.
- Spectral memory paper notes: `memory/research/papers/` in `9d-spectral-research`.
- Reasoning and action-model literature: `action-models/lit.md`, `data-lit.md`, `citations/`, and `world-models/literature.md` in `9d-reasoning`.
- Bibliographies attached to first-party manuscripts and study projects.

## Identifier discovery

[[External Identifier Registry]] contains 1,984 unverified identity candidates extracted from the byte-deduplicated corpus: 1,808 arXiv IDs and 176 DOI strings. This is a discovery ceiling, not a study count. One paper may have both identifiers; the same ID may occur in many copied or first-party documents.

Evidence cuts: [[Corpus Snapshot Receipt|`corpus-92724e5fff34f6f553b5fb31`]] and candidate ledger `candidates-b40db4f09df4de750fb85df5`.

The full path-bearing ledger is `.cache/paper-candidates.jsonl`. Regenerate it with:

```bash
python3 scripts/paper_candidates.py --vault .
```

## Curated paper notes

Paper notes go in `papers/` and must use [[Paper Template]]. One paper gets one canonical note even if it appears in many source documents.

## Retrieval rule

A filename containing `lit`, `paper`, `references`, or `.bib` is only a candidate. Inspect the content before assigning `provenance: external-literature`.
