---
type: synthesis
status: retrieved-evidence-pattern
provenance: first-party-digest-import
synthesis_id: SYN-ALL-TOPICS-ARXIV-DIGEST-20261007
question: "What does the frozen October 7, 2026 all-topics arXiv digest add to this vault, identity by identity, and what may and may not be read from it?"
created_from_corpus: corpus-92b04db81c08890e2d3e26df
digest_artifact: attachments/arxiv-digest-20261007/digest.md
digest_sha256: bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3
digest_dates: ["2026-10-07"]
experiment_sources: []
eligibility_rule: "An identity enters the collection only if it resolves through the official arXiv export API and its DataCite repository-DOI record agrees on title, ordered authors, year and landing page; a withdrawn identity is preserved as ineligible; an identity already canonical is reused, never duplicated. The digest's cells are first-party agent-drafted triage, never paper evidence."
direct_studies: []
indirect_studies: []
excluded_studies: []
coverage_receipt: generated/all-topics-arxiv-digest-20261007-coverage.json
collection_readme: papers/digest-20261007/README.md
recall_gate: "RECALL_GATE_BLOCKED for any new experiment; this is a curation import and authorizes no spend"
tags: [synthesis, digest-import, all-topics, coverage, provenance, first-party]
---

# October 7, 2026 all-topics arXiv digest: import, reconciliation and boundary

## Decision

**The digest is imported, and its declared numbers reconcile with an independent enumeration.** 172 unique arXiv identities; **170 new canonical notes** — 169 standard metadata/abstract notes and **1 withdrawn identity preserved as ineligible** (`2605.13335`, whose current v2 record is a withdrawal stub) — and **2 identities already canonical here and reused rather than duplicated** (`2610.01559`, `2610.06798`). Every requested identity resolved through the official API and its DataCite record agreed on title, ordered authors, year and landing page: 172/172 verified, zero unresolved, zero `PPR-ARXIV` fallbacks.

Two things a reader should take from this synthesis rather than from the collection:

1. **This is a catalogue, not evidence.** Every new note is metadata/abstract-level. 38 ledger rows claim a targeted full-text review *by the search pipeline* — first-party, agent-drafted and mechanically quote-verified against version-pinned PDF text — but that is a pipeline claim, not a vault audit, and no experiment or repository was reproduced.
2. **The digest's own triage is the part most likely to be mistaken for evidence.** Its cells are frozen first-party judgment. They are reproduced in each note under an explicit `NOT verified by this note` heading and excluded from any 9D claim. `RECALL_GATE_BLOCKED` stands for any new spend.

## Frozen question and what counts

- **Unit of admission:** a normalized arXiv identifier appearing in the frozen artifact's annotated ledger.
- **Identity standard:** resolution through the official export API, plus a DataCite repository-DOI record agreeing on title, ordered authors after name-order inversion, publication year and landing page. HTTP 200 alone is not identity verification; a record that disagreed would yield **no note**, not a forced match. None disagreed here.
- **Duplicate rule:** an identity already canonical in this vault gets no new note; its digest row is recorded in the coverage receipt and linked from the collection README.
- **Withdrawal rule:** a record with a withdrawal statement in its API comment or live abstract page is preserved as `new-canonical-note-withdrawn-ineligible` and supports no claim.
- **Exclusions:** none on content grounds. P1/P2/P3 are editorial priorities, preserved as a reading order, not evidence grades.

## Retrieval coverage and the closed-world denominator

| Quantity | Digest's own declaration | Independently enumerated here | Agreement |
|---|---|---|---|
| Screened listing corpus | 2,024 records, 528 shortlisted | **not recounted** | declared only |
| Annotated papers | 172 | 172 ledger rows, 172 unique IDs | exact |
| Targeted full-text reviews | 38 | 38 rows with a targeted-full-text cell | exact |
| Records carrying † (last upload predates window) | 101 | **101** | **differs by 0** |
| Priority P1 | 48 | 48 | exact |
| Listing labels | stated narratively | New 119, Revision 47, Cross-list 6 | n/a |
| Unique identities imported | not declared | 172 | n/a |

- **The screened population (2,024) and shortlist (528) are the digest's claim and are recountable only from the first-party run directory, not from the frozen artifact; they are not recounted here.**
- Frozen artifact: `attachments/arxiv-digest-20261007/digest.md`, SHA-256 `bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3`.

## What the digest adds to each section

The digest's own findings are reproduced in the artifact; what follows is only the identity-level map, every statement attributed to the digest and its editorial priorities preserved as a reading order.

**CELL and 9D memory architecture (14 identities; P1: `2610.08718`).** the spurious-forgetting study (`2610.08718`) is the section's single P1 — a tested mechanism-versus-outcome case in which a measured shared write direction causally controls forgetting, with replay protection that does not persist to the end. The other rows are addressed reads/writes, spectral recurrence, and Lanczos/Krylov log-determinant read machinery, all abstract-level prior art.

**Memory writing, consolidation, and support validity (5 identities; P1: no P1 rows).** write-time gating, condition-anchored replay, staleness/support-validity and retrieval-refresh studies (CAGD `2610.06940`, AgentMemGate `2610.07707`, FreshCast `2610.07834`), all abstract-level, no P1.

**Associative-memory comparisons and unusual adjacent ideas (3 identities; P1: `2606.05761`).** one P1 contrast for associative memory and probability (`2606.05761`).

**HFN, Helmholtz/Hodge reasoning, and latent world models (12 identities; P1: `2608.16287`, `2609.32921`, `2610.06965`, `2610.07355`, `2610.07540`).** the JEPA/HFN cluster: latent-distance alignment (`2608.16287`), prediction-objective-versus-control (`2610.07540`), and a permanence/geometry probe (`2610.07355`), with `2609.32921` and `2610.06965` as further P1 structure-preserving dynamics.

**Persistent memory, embodied intelligence, and benchmarks (37 identities; P1: `2605.07079`, `2605.13335`, `2607.02092`, `2607.09042`, `2608.27550`, `2609.15012`, `2610.06921`, `2610.06999`, `2610.07309`, `2610.07782`, `2610.07917`, `2610.07922`, `2610.07946`, `2610.07961`, `2610.08150`).** the digest's largest section: a frozen-VLA paired-placebo rescue audit (`2610.06921`), belief-state/partially-observed benchmarks, and long-horizon robot memory — 15 P1 rows, mostly abstract-level.

**Robot datapoint value and model-relative learnability (22 identities; P1: `2510.14878`, `2609.37858`, `2610.02902`, `2610.07056`, `2610.07385`).** valuation and selection audits, including a behavioral-cloning dataset-size null (`2610.07056`) and a localization-versus-intervention contrast (`2609.37858`), beside the learning-curve prediction study (`2510.14878`).

**Representation-space visualization and mechanistic interpretation (31 identities; P1: `2603.04317`, `2610.06897`, `2610.06903`, `2610.07270`, `2610.07469`, `2610.08544`).** probe and steering audits; COMPASS (`2610.07469`) reports a decodable-but-not-intervenable separation.

**Energy-based datamodels and curriculum operators (5 identities; P1: no P1 rows).** five abstract-level rows, no P1.

**Pseudospectra, nonnormality, and hidden amplification (3 identities; P1: no P1 rows).** three abstract-level rows on nonnormal/resolvent amplification, no P1.

**Safety, alignment, and other standing foundations (38 identities; P1: `2606.05647`, `2606.21399`, `2609.20129`, `2610.01799`, `2610.02500`, `2610.07038`, `2610.07089`, `2610.07359`, `2610.07510`, `2610.07518`, `2610.08144`, `2610.08246`, `2610.08319`, `2610.08670`).** monitor and steering operational-validity audits (14 P1), including a calibrated-risk-score-versus-policy contrast (`2606.21399`) and Lean-compilation faithfulness (`2610.08144`).

**FROST and recurring digest instructions (2 identities; P1: `2610.07553`).** GRADE gradient admission (`2610.07553`) as the section's single P1 comparator for gradient-alignment/herding.


## Reused identities

- **2610.01559** (`papers/digest-20261001-20261002/PPR-DOI-0438A1325DC66902.md`, SHA-256 `acbbae898a94f0f6d23c5fbe6c5b6952c75ceb5a8344d88d953179d871b2867a`) — already canonical; no second note. Live API version v2; the version update is deferred because editing would invalidate the earlier receipt's bound hashes.
- **2610.06798** (`papers/digest-20261006/PPR-DOI-FDC755E74D035E56.md`, SHA-256 `9e09bbbd6232204aec49dac8e88d1baabbf39b2e041ebff39b816b81e642adf9`) — already canonical; no second note. Live API version v2; the version update is deferred because editing would invalidate the earlier receipt's bound hashes.

## Contradictions, nulls and negative evidence carried in

- These are **digest-reported and not verified here**: each is a caution the digest itself attaches to its own findings, carried in so that the collection is not read more strongly than its artifact.
- The artifact's audit trail records an independent verifier and quote checks for this digest (see `attachments/arxiv-digest-20261007/digest.md`, “Audit trail and limitations”); those audits are the pipeline's, not this import's.
- None may be cited as an established result without reopening the paper.

## Digest-proposed tests

The digest's closing section proposes test designs for 9D (see “Proposed tests for 9D” in the frozen artifact). They are **labelled proposals: neither adopted nor executed by this import**, and they authorize no spend. They are reproduced verbatim in the artifact and are the digest author's suggestions derived from the papers above.

## Provenance

- **First-party.** These digests were produced by this vault's own literature-window-digests pipeline: the parent (claude-opus-5-5) ran the search and screening, deepseek-flash agent readers drafted the annotations, and the parent mechanically verified each full-text key-result quote verbatim against the version-pinned PDF text (`pdftotext`). The frozen copies under `attachments/` were copied byte-exact from the run directories (`/Users/jonathangorbachev/.hermes/evidence/lit-search-20261007/`).
- **A first-party digest never counts as an independent literature vote.** It is the vault's own selection and triage; it can locate candidates and order reading, but it cannot corroborate a 9D claim or stand as external evidence.
- Full-text key-result quotes appear in the 38 new full-text notes, reproduced byte-exact from `annotations.jsonl` and marked as not vault-audited; every other new note is abstract-level by the search pipeline.

## Claim boundary

- Identity and metadata are verified; **content is not**. Every new note carries `positive_evidence_eligibility: not-assessed-metadata-only` and `scientific_claim_eligibility: not-assessed`; the withdrawn note is ineligible outright.
- The digest is first-party triage. Its selection, priorities and per-paper characterizations are not consensus and were not re-derived.
- No first-party 9D work is asserted, compared or validated here. No experiment is proposed or authorized. **`RECALL_GATE_BLOCKED`** stands for any new spend.

## Prior-digest continuity

- Identities recurring across earlier imports were deduplicated against canonical frontmatter identity, not against mentions. Overlap with every earlier coverage receipt in `generated/`: `alignment-forecasting-20261001-coverage.json` (0); `all-topics-arxiv-digest-20260921-coverage.json` (0); `all-topics-arxiv-digest-20260924-coverage.json` (0); `all-topics-arxiv-digest-20260925-173008-coverage.json` (0); `all-topics-arxiv-digest-20260925-coverage.json` (0); `all-topics-arxiv-digest-20261001-20261002-coverage-correction-1.json` (0); `all-topics-arxiv-digest-20261001-20261002-coverage.json` (2); `all-topics-arxiv-digest-20261006-coverage.json` (7); `all-topics-arxiv-digest-20261007-coverage.json` (172); `attribution-pair-20260930-coverage.json` (0); `c2c-causal-bridge-literature-20260920-coverage.json` (0); `c2c-continuation-recall-gate-coverage-20260923.json` (0); `folded-arxiv-digest-20260914-20260918-coverage.json` (0); `harmful-training-data-safety-20260930-coverage.json` (0); `pseudospectra-origins-digest-20260921-coverage.json` (0); `pseudospectra-reading-map-20260920-coverage.json` (0).
- All 10 identities that overlap an earlier coverage receipt were already canonical, so no second note was written for any of them.
- **Between these two digests:** exactly one identity is shared, `2610.07469` (COMPASS); the October 7–8 digest re-annotated it at its current version and its single note lives in the October 7 collection.
- The digest's own `prior coverage` flags appear on 2 ledger rows; that is the digest author's coverage marker, reproduced in each note's `digest_prior_coverage_flag`.

## Audit trail

- Digest artifact hashed before generation; the frozen copy is byte-identical to the supplied file (SHA-256 above).
- Identity evidence: export-API batch captures (at most 20 IDs per request, at least 3 s apart), 172 DataCite DOI records and 172 live abstract-page captures under `.cache/arxiv-digest-20261007-20261008/`, each hashed in the coverage receipt and the attachment manifest.
- **One identity disagreement, recorded not forced:** `2605.13335` carries a withdrawal statement on its live abstract page and in its API comment; it is preserved as `new-canonical-note-withdrawn-ineligible` with a withdrawal evidence file, supporting no claim.
- **One title revision recorded, not smoothed over:** `2610.06095`'s October 7 digest row and its v2 record are titled “Lossy Compression of PDE Training Inputs…” while the current v3 record is titled “Transmission Factors for Lossy Compression of PDE Training Data…” (same sole author); the note uses the current API title and sets `title_revised_since_digest: true`.
- Verification performed after the notes and this synthesis were on disk: link check, the vault test suite and wikilink resolution, with results recorded in the dated curated-snapshot receipt for this operation.

## Verdict

`retrieved-evidence-pattern`. The import is complete for the artifact as supplied and its declared counts reconcile exactly (the 101-versus-101 † count is the sole declared difference, recorded as observed), but the artifact is a first-party triage of a screening population it does not fully enumerate, and 134 of the 172 ledger rows carry abstract-level evidence only. Use this collection to locate candidates and to order reading; do not use it as evidence.

## Related work

- Collection: [[papers/digest-20261007/README]]
- Receipt: `generated/all-topics-arxiv-digest-20261007-coverage.json`
- The other new synthesis: [[syntheses/digest-20261008/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007-20261008]]
- Lane syntheses this import feeds: [[SYN-TASK-CONDITIONED-SUFFICIENCY-DATA-CURRICULUM-20260904]], [[SYN-HARMFUL-TRAINING-DATA-SAFETY-20260930]], [[SYN-BERGSON-LIBRARY-AND-9D-PIPELINES-20261004]], [[SYN-C2C-LATENT-BRIDGE-INTERPRETABILITY-CONTINUATION-20260923]]
- Prior digests: [[SYN-ALL-TOPICS-ARXIV-DIGEST-20261006]], [[SYN-ALL-TOPICS-ARXIV-DIGEST-20261001-20261002]], [[SYN-ALL-TOPICS-ARXIV-DIGEST-20260925]], [[SYN-ALL-TOPICS-ARXIV-DIGEST-20260924]], [[SYN-ALL-TOPICS-ARXIV-DIGEST-20260921]], [[SYN-FOLDED-ALL-TOPICS-ARXIV-DIGEST-20260918]], [[SYN-ALL-TOPICS-ARXIV-DIGEST-20260903]], [[SYN-ALL-TOPICS-ARXIV-DIGEST-20260902]], [[SYN-ALL-TOPICS-ARXIV-DIGEST-20260901]]
