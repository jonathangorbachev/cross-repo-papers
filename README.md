# cross-repo-papers

A local, Git-versioned Obsidian vault and deterministic retrieval index for the 9D research program.

## Design

- Original repositories remain authoritative and read-only.
- Curated vault notes record paper, claim, theory, experiment, and synthesis semantics.
- `.cache/source-manifest.jsonl` inventories selected source files.
- `.cache/corpus.sqlite` provides local SQLite FTS5 retrieval.
- Byte-identical source documents are indexed once while all alias paths remain recorded.
- Retrieval never decides consensus or claim eligibility.

Read `00 Home.md`, `maps/Corpus Semantics.md`, and `maps/Note Creation and ID Rules.md` first.

## Commands

```bash
obsidian vault=cross-repo-papers open path="00 Home.md"
python3 scripts/corpus.py build --config config/sources.json --vault .
python3 scripts/corpus.py search '"selective replay"' --format json
python3 scripts/corpus.py verify --vault .
python3 scripts/verify_vault.py --vault .
python3 scripts/paper_candidates.py --vault .
python3 scripts/curated_snapshot.py --vault .
obsidian vault=cross-repo-papers unresolved total
python3 -m unittest discover -s tests -p 'test_*.py' -v
```

No Python packages are required beyond the standard library and an FTS5-enabled SQLite build.
