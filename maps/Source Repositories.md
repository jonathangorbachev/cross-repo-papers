---
type: map
tags: [map, sources]
---

# Source Repositories

Generated source cards are under `sources/repositories/`. They classify paths by filename and location so agents can navigate quickly; they do not certify claims.

- [[Source Coverage]] — measured manifest, index, and offline-file coverage
- [[Duplicate and Lineage Map]] — exact overlap and lineage rules
- [[Research Programs]] — scientific-role maps

## Learnability family

- [[9d-learnability]]
- [[9d-learnability-integration]]
- [[9d-learnability-jonat]]
- [[9d-learnability-research]]
- [[9d-learnability-robotwin]]

## Memory and spectral family

- [[9d-memory-dev]]
- [[9d-memory-theory]]
- [[9d-memory-full]]
- [[9d-spectral-research]]

## Reasoning and foundations

- [[9d-reasoning]]
- [[9d-foundational-research]]

## Refresh

```bash
python3 scripts/corpus.py build --config config/sources.json --vault .
python3 scripts/corpus.py verify --vault .
```
