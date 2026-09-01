---
type: audit-correction
status: corrected-with-one-user-decision
review_date: 2026-08-31
corpus_snapshot_id: corpus-92724e5fff34f6f553b5fb31
candidate_snapshot_id: candidates-b40db4f09df4de750fb85df5
tags: [audit, corrections, provenance]
---

# Independent Review Corrections

## Decision

The independent review found material fail-closed, provenance, and navigation defects. They were corrected rather than treating passing happy-path tests as sufficient. Git-binding state is recorded in [[Curated Snapshot Receipt]]; at review time the repository had not yet received its initial commit.

## Code and data pipeline

| Review finding | Correction |
|---|---|
| CR-001 — verifier accepted malformed or identity-incomplete artifacts | Schema-2 summary validation, exact artifact hashes, exact manifest/database identities, exact FTS row set, normalized FTS-body hashes, and stable snapshot verification |
| CR-002 — oversized indexable files vanished silently | Every manifest record now has `content_status` and `content_skip_reason`; 246 size-limit exclusions appear in warnings and the snapshot receipt |
| CR-003 — literal `synthetic` paths were unflagged | Added `synthetic` to the boundary-aware fixture signal and regression coverage; source-card previews exclude flagged paths while explicit search still exposes the signal |
| CR-004 — source IDs could escape the card directory | Strict source-ID grammar, uniqueness checks, and resolved destination containment |
| CR-005 — exact-byte deduplication erased identifier aliases | Candidate records now retain every root/path alias while counting unique content documents separately from alias paths |
| CR-006 — DOI extraction missed BibTeX and plain DOI fields | Conservative bare-token DOI extraction with positive and near-match negative tests |
| CR-007 — read commands created missing SQLite files | Search and identifier loading require an existing regular file and use SQLite URI `mode=ro` |

The corrected corpus is sealed by [[Corpus Snapshot Receipt|`corpus-92724e5fff34f6f553b5fb31`]]. The corrected identifier ledger is sealed as `candidates-b40db4f09df4de750fb85df5`.

## Scientific organization

- Added exact source-file hashes and JSON-pointer/line selectors to all six seeded experiment/claim records.
- Distinguished an embedded protocol-hash container from an independent protocol file.
- Typed the BIF predictor, target, intervention, and undeleted comparator separately.
- Typed the RoboTwin intervention as requested-but-unexecuted, with no empirical comparator or effect.
- Split closed-loop audit validity claims from forbidden selector-effect claims and labeled replayability as audit-reported.
- Corrected the audited-evidence consensus rule: provenance/audit completeness is necessary, not sufficient for external-literature consensus.
- Corrected offline counts to the sealed snapshot rather than combining mismatched components.
- Removed inferred copy direction from spectral/learnability duplicate language.

## Navigation and agent use

- Home now links to every collection’s operating README.
- External and first-party claims have separate templates; the old generic template is only a chooser.
- [[Note Creation and ID Rules]] defines deterministic IDs, collisions, filenames, source receipts, and index updates.
- Synthesis notes require an exact corpus snapshot ID.
- Generated source cards label their candidate lists as capped path-label previews and show the complete-manifest/search route.

## Git binding

At review time, `cross-repo-papers` had no valid Git `HEAD`. [[Curated Snapshot Receipt]] provides exact curated-file hashes and records the current Git-binding state; after an initial commit, regenerate that receipt so the commit and content cut are connected. No source repository was modified by this correction pass.
