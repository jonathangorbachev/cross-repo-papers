---
type: status
tags: [status, coverage, corpus]
---

# Source Coverage

## Decision

The corpus is broad enough for exact local retrieval, but not yet curated enough for automatic consensus. It manifests code and artifacts for navigation while indexing only readable knowledge/evidence candidates. Offline files remain visible as paths but were not force-downloaded.

Evidence cut: [[Corpus Snapshot Receipt|`corpus-92724e5fff34f6f553b5fb31`]]. All counts below are sealed to that receipt.

## Corpus totals

| Measure | Count |
|---|---:|
| Configured source roots | 11 |
| Manifested selected records | 47,196 |
| Knowledge documents | 4,264 |
| Evidence candidates | 4,936 |
| Implementation files | 23,456 |
| Structured-data files | 14,540 |
| Readable content records before exact deduplication | 6,404 |
| Readable deduplicated FTS representatives | 4,378 |
| Exact duplicate groups | 1,029 |
| Offline/sparse selected files | 918 |
| Readable but excluded by the 2 MB body limit | 246 |
| Total allocated source-tree disk footprint (`du`) | 12.12 GiB |

## Per-source coverage

| Source | Disk | Manifest | Indexed reps | Offline | >2 MB | Role |
|---|---:|---:|---:|---:|---:|---|
| 9d-learnability | 1.34 GiB | 671 | 172 | 0 | 0 | consolidated program home |
| 9d-learnability-integration | 125.8 MiB | 542 | 32 | 0 | 0 | integration/results branch |
| 9d-learnability-jonat | 50.3 MiB | 373 | 11 | 0 | 0 | branch lineage |
| 9d-learnability-research | 123.9 MiB | 842 | 101 | 0 | 1 | research curriculum and inherited archive |
| 9d-learnability-robotwin | 121.7 MiB | 525 | 3 | 0 | 0 | RoboTwin branch |
| 9d-memory action experiments | 279.7 MiB | 3,242 | 361 | 0 | 9 | action/VLA experiment tree |
| 9d-spectral-research | 1.43 GiB | 2,320 | 1,151 | 0 | 19 | spectral papers and experiments |
| 9d-reasoning | 8.48 GiB | 33,839 | 1,973 | 0 | 209 | multi-lane code/artifact forest |
| 9d-foundational-research | 103.6 MiB | 1,178 | 319 | 5 | 1 | learned-memory history and foundations |
| 9d-memory canonical core | 31.4 MiB | 576 | 225 | 195 | 1 | minimal Engram/Alpha-2 core and reports |
| 9d-memory full archive | 51.1 MiB | 3,088 | 30 | 718 | 6 | partially offline integration/archive |

## Git revisions at index time

| Source | Branch | Head | Tracked state |
|---|---|---|---|
| 9d-learnability | `master` | `781cb0b45e14` | dirty |
| 9d-learnability-integration | `jonat-2` | `0f66186fd29d` | clean |
| 9d-learnability-jonat | `jonat` | `9116abf1d09a` | clean |
| 9d-learnability-research | `main` | `343f487f8c9a` | clean |
| 9d-learnability-robotwin | `jonat-robotwin` | `f48e0677ee9a` | dirty |
| 9d-memory action experiments | `main` | `770e08927389` | dirty |
| 9d-spectral-research | `main` | `2b8b38700a5c` | dirty |
| 9d-reasoning | `agent/vum-spectral-grip-stage1` | `f059d5960084` | clean tracked tree; large untracked forest exists |
| 9d-foundational-research | `nined-memory-clean-merge-plan` | `a806d0686c1b` | status timeout / unknown |
| 9d-memory canonical core | `main` | `7ccfd19e3e5a` | dirty |
| 9d-memory full archive | `agent/eventvla-causal-memory` | `a3435e00e57a` | status timeout / unknown |

“Clean” refers only to tracked files because the bounded check used `--untracked-files=no`. Rebuild before relying on a moving result.

## Exclusions

Globally excluded: Git internals, virtual environments, dependency caches, build outputs, Python caches, and editor caches. The foundational source also excludes nested `memory`, `continual-learning-bench`, vendor, and third-party directories because they are mirrors or external trees covered elsewhere.

Selected extensions include Markdown, LaTeX, BibTeX, text/HTML, JSON/JSONL, YAML, CSV/TSV, Python, shell, and TOML. Full-text indexing is limited to locally readable knowledge documents and result-like evidence files under 2 MB. Code and general structured data remain manifested but are not bulk-injected into FTS.

## Offline-file rule

On macOS, a logical file with nonzero size but zero allocated blocks can block indefinitely while the OS tries to hydrate it. Such files are recorded with their paths and logical sizes, but content and hashes remain absent. The detailed list is in `.cache/source-warnings.json`.

## Rebuild rule

Branches and working trees are active. Before a high-stakes cross-reference, rebuild and record source revisions:

```bash
python3 scripts/corpus.py build --config config/sources.json --vault .
python3 scripts/corpus.py verify --vault .
```

## Interpretation limit

The numbers above measure retrieval coverage, not paper coverage, claim coverage, or study independence. Those require curated paper/claim records and known-answer retrieval tests.
