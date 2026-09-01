---
type: status
tags: [status, ingestion]
---

# Ingestion Status

The deterministic scanner inventories configured source roots and creates one FTS retrieval representative per byte-identical document. The generated measurements live in `generated/source-summary.json`; full local artifacts live under `.cache/`.

## Current measured state

Evidence cut: [[Corpus Snapshot Receipt|`corpus-7ca780b83ff718e813410163`]]. Identifier cut: [[External Identifier Registry|`candidates-298a42f2471c81b1d2456951`]].

- 11 configured source roots
- 47,196 selected source records manifested
- 4,378 readable byte-deduplicated FTS representatives
- 1,029 exact duplicate groups, including 520 that cross source roots
- 918 offline/sparse files manifested without forced hydration
- 246 readable files over the 2 MB body-index limit, each explicitly statused and warned
- 1,984 unverified DOI/arXiv identity candidates
- 3 first-party experiment notes and 3 bounded first-party claim notes seeded

See [[Source Coverage]], [[Duplicate and Lineage Map]], and [[External Identifier Registry]]. The next curated work is in [[Next Ingestion Queue]].

## What the scanner establishes

- Which selected files exist at each source root
- Which paths are candidate literature, theory, protocol, evidence, or implementation
- Which indexed documents are byte-identical
- Which original path produced each search hit

## What it does not establish

- Whether a filename-classified candidate is truly external literature
- Whether a report is accurate or independently audited
- Whether near-duplicate versions are scientifically equivalent
- Whether retrieved papers form a complete eligible study set
- Whether any empirical result supports a general mechanism

## Refresh and verify

```bash
python3 scripts/corpus.py build --config config/sources.json --vault .
python3 scripts/corpus.py verify --vault .
python3 scripts/verify_vault.py --vault .
python3 scripts/paper_candidates.py --vault .
python3 scripts/curated_snapshot.py --vault .
python3 -m unittest discover -s tests -p 'test_*.py' -v
```
