---
type: map
aliases: [Cross Repo Papers Home, Research Corpus Home]
tags: [map, research-corpus]
---

# Cross-Repository Research Corpus

This vault keeps five things separate: what outside papers report, what our theory predicts, what code implements, what experiments actually executed, and what the resulting artifacts justify.

## Start here

- [[Research Programs]] — conceptual map across the repositories
- [[Source Repositories]] — all configured roots and generated inventory cards
- [[Source Coverage]] — measured manifest, FTS, and offline-file coverage
- [[Duplicate and Lineage Map]] — exact overlaps and study-independence limits
- [[Literature Map]] — external-paper navigation and paper-note rules
- [[External Literature Corpora]] — canonical literature sources and topic clusters
- [[External Identifier Registry]] — DOI/arXiv discovery candidates, not verified studies
- [[Theory Map]] — first-party mathematical and architectural documents
- [[Evidence Map]] — protocols, experiments, results, audits, and claim boundaries
- [[SYN-LEARNABILITY-PRIOR-WORK-REGISTRY-20260903|Learnability prior-work registry and duplication chronology]] — denominator-bound recall gate with exact dispositions, primary-byte provenance, and terminalized task-start work; it does not itself authorize another experiment
- [[SYN-LEARNABILITY-ABSOLUTE-EVIDENCE-AGGREGATE-20260903|Historical provisional learnability evidence aggregate]] — source-specific facts and the original `RECALL_GATE_BLOCKED` failure record; not the current denominator authority
- [[Corpus Semantics]] — provenance, comparability, deduplication, and consensus rules
- [[Vault Architecture]] — source → cache → curated evidence → synthesis layers
- [[Cross-Reference Workflow]] — exact retrieval-to-synthesis procedure
- [[Ingestion Status]] — measured corpus coverage and known gaps
- [[Corpus Snapshot Receipt]] — exact manifest/index/config hashes and index-time source revisions
- [[Curated Snapshot Receipt]] — content-addressed curated Markdown receipt and Git-boundary status
- [[Independent Review Corrections]] — material review findings, corrections, and remaining Git boundary
- [[Next Ingestion Queue]] — prioritized paper/claim curation and retrieval evaluation

## Working collections

- [[papers/README|Papers collection]] — canonical external-paper notes and identity rules
- [[claims/README|Claims collection]] — atomic external and first-party findings with separate templates
- [[Research Programs|Program maps]] — research-program maps and cross-repository relationships
- [[experiments/README|Experiments collection]] — first-party experiment records and evidence status
- [[syntheses/README|Syntheses collection]] — query-scoped literature cross-references
- [[Source Repositories|Repository cards]] — generated source previews and physical provenance
- [[Note Creation and ID Rules]] — canonical IDs, filenames, collision handling, and indexing procedure

## Search

```bash
python3 scripts/corpus.py search '"selective replay"' --format json
python3 scripts/corpus.py search 'RoboTwin AND failure' --limit 30
```

Search output is candidate retrieval. A scientific answer still requires reopening the original paths and checking exact conditions, metrics, controls, and claim status.
