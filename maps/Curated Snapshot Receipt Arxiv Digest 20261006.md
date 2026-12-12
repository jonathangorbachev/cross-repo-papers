---
type: curated-snapshot-receipt
generated: true
curated_snapshot_id: curated-d6067543583b9ba67c94dace
corpus_snapshot_id: corpus-92b04db81c08890e2d3e26df
status: content-addressed-uncommitted
---

# Curated Snapshot Receipt — October 6 arXiv digest import, 2026-10-07

Manifest: `generated/curated-snapshot-arxiv-digest-20261006.json` (1200 Markdown files hashed).

Operation: `arxiv-digest-20261006`. Frozen digest SHA-256 `0969b70ddcebb35a3b728993506f498074daf651ade313915d5fa51b6887cde2`.

Checked against this manifest by exact SHA-256: all **124 new canonical paper notes** (0 absent, 0 hash mismatches), the import synthesis, the collection README, and the three edited entry-point files. Prior snapshot outputs were not overwritten: `generated/curated-snapshot.json`, `generated/curated-snapshot-manifold-steering-20261005-successor.json` and the earlier dated snapshots retain their own ids.

- Link validation: 527 links, **9 missing, all pre-existing** (7 in `sources/repositories/9d-reasoning.md`, 1 in `papers/PPR-DOI-A7A51EAFEBD87557.md`, 1 in `maps/Curated Snapshot Receipt Bergson 20261004.md`); no new missing link introduced here.
- Wikilinks: 411 checked across the new notes, the collection README, the synthesis, the snapshot receipt and the inserted entry-point lines, **0 unresolved**.
- Test suite: 62 tests, **22 failures, all pre-existing** (11 claim-binding tests on notes from other curations, 11 source-card preview-label tests); 0 failures involve this import.
- Identity: 127/128 identities verified through the official export API plus DataCite title, ordered-author, year and landing-page agreement; no PPR-ARXIV fallbacks; **1 identity (`2602.11157`) fails the `publicationYear` check** (DataCite 2026 versus the API's first `published` 2025-12-08) and is dispositioned `unresolved-identity-no-note` — recorded as observed, not forced; 1 live withdrawal (2605.22902) and 1 source-identity quarantine (2610.03952) preserved as ineligible; 3 identities (2609.38776, 2609.39243, 2610.01356) reused as existing canonical notes with the version update deferred (note v1; live versions recorded in the receipt).

This is content-addressed, uncommitted curation and is not consensus, not a full-text audit, and not authorization for any experiment (`RECALL_GATE_BLOCKED`).

Coverage receipt: `generated/all-topics-arxiv-digest-20261006-coverage.json`.

Entry point: [[SYN-ALL-TOPICS-ARXIV-DIGEST-20261006]].
