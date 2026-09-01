---
type: map
tags: [map, deduplication, provenance]
---

# Duplicate and Lineage Map

## Decision

Byte-identical files get one retrieval representative and any number of aliases. The representative is a search convenience—not a declaration that its repository is scientifically authoritative. Consensus counts studies and independent lineages, never file copies.

Evidence cut: [[Corpus Snapshot Receipt|`corpus-7ca780b83ff718e813410163`]].

## Measured exact duplication

| Measure | Count |
|---|---:|
| Manifested selected files | 47,196 |
| Exact duplicate hash groups | 1,029 |
| File instances inside those groups | 3,055 |
| Duplicate groups crossing source roots | 520 |

## Largest cross-root overlaps

| Source A | Source B | Shared exact groups |
|---|---|---:|
| 9d-learnability-research | 9d-spectral-research | 329 |
| 9d-learnability-integration | 9d-learnability-robotwin | 239 |
| 9d-learnability | 9d-learnability-integration | 222 |
| 9d-learnability | 9d-learnability-robotwin | 222 |
| 9d-learnability | 9d-learnability-jonat | 169 |
| 9d-learnability-integration | 9d-learnability-jonat | 169 |
| 9d-learnability-jonat | 9d-learnability-robotwin | 169 |
| 9d-learnability | 9d-learnability-research | 141 |
| 9d-memory action experiments | 9d-reasoning | 39 |
| 9d-memory action experiments | 9d-memory-full | 62 |

## Largest within-root duplication

| Source | Exact groups |
|---|---:|
| 9d-foundational-research | 217 |
| 9d-reasoning | 184 |
| 9d-spectral-research | 123 |
| 9d-learnability | 24 |

## What the hash layer solves

- copied paper trees do not crowd FTS results;
- branch/worktree copies do not appear as independent confirmations;
- each alias path remains recoverable in `.cache/source-manifest.jsonl` and `generated/duplicate-summary.json`;
- archival paths are penalized when choosing a retrieval representative.

## What it does not solve

- semantically identical files with formatting edits;
- different revisions of the same paper;
- multiple reports from the same experiment;
- multiple papers reusing one dataset, checkpoint, or research group;
- cloned result payloads with changed wrappers;
- contradictions between status documents.

## Required curated lineage keys

Paper and claim notes should eventually carry:

- `paper_id` and revision;
- `research_group`;
- `dataset_lineage`;
- `model_lineage` and checkpoint;
- `experiment_family`;
- `protocol_hash`;
- `result_payload_hash`;
- `supersedes` / `superseded_by`;
- `independence_group`.

Until these exist, report a retrieved evidence pattern rather than corpus consensus.
