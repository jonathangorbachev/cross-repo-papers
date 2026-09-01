---
type: map
tags: [map, experiments, evidence]
---

# Evidence Map

This map separates intended experiments from executed and audited evidence.

## Artifact classes

- Protocols and preregistrations
- Implementations and local tests
- Launch/source receipts
- Raw result and status artifacts
- Human-readable reports
- Independent audits and adjudications
- Superseded, blocked, null, and failed lanes

## Curated experiment notes

- [[experiments/EXP-LRN-BIF-QUERY-WIDE|π0.5 RoboMIND BIF query-wide qualification]] — executed bounded negative
- [[experiments/EXP-LRN-ROBOTWIN-GROUP-TRUTH|RoboTwin task-group value preflight]] — blocked before compute
- [[experiments/EXP-LRN-CLOSED-LOOP-SELECTOR-AUDIT|Closed-loop selector audit]] — invalidated instrumentation

Experiment notes go in `experiments/` and use [[Experiment Template]]. Do not mark an experiment `executed` from code or prose alone; point to the result artifact. Do not mark it `claim-eligible` without source identity, control parity, and an explicit audit boundary.

## First ingestion priority

Prefer compact status/result/receipt files tied to a frozen protocol over large raw traces. Raw data remains at its original source path and is linked rather than copied.
