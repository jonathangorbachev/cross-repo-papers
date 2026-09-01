---
type: audit-correction
status: corrections-implemented
review_date: 2026-08-31
corpus_snapshot_id: corpus-7ca780b83ff718e813410163
candidate_snapshot_id: candidates-298a42f2471c81b1d2456951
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
| CR-008 — a resealed duplicate summary could replace real aliases with forged paths | Verification now reconstructs every duplicate group, representative, copy count, and ordered alias list from the manifest and requires exact equality |
| CR-009 — `source_count` and source revisions were not bound back to configured source IDs | Verification now requires exact config/revision ID equality, the configured source count, and manifest root-ID containment |
| CR-010 — curated snapshots followed Markdown symlinks outside the vault | Symlinked Markdown is excluded before any read or hash operation, with an external-target regression test |
| CR-011 — dirty or untracked curated bytes could be labeled `git-bound` | Current curated paths must exactly equal curated paths in `HEAD`, and every tracked curated path must be byte-clean before a content commit is reported |

The corrected corpus is sealed by [[Corpus Snapshot Receipt|`corpus-7ca780b83ff718e813410163`]]. The corrected identifier ledger is sealed as `candidates-298a42f2471c81b1d2456951`.

## Timeout-review boundary

A final staged reviewer ran for 600 seconds and timed out without returning its required verdict, so the timeout is **not** counted as approval or as an exhaustive review. Its partial transcript did contain reproducible adversarial probes for CR-008 through CR-011. Those probes were converted into failing regression tests before the fixes; the corrected suite contains 40 passing tests.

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

At the first review, `cross-repo-papers` had no valid Git `HEAD`. The initial content commit and a generated-receipt binding commit subsequently established the baseline. [[Curated Snapshot Receipt]] remains the authority for the current content hash and Git-binding state. No source repository was modified by either correction pass.
