---
type: synthesis
status: retrieved-evidence-pattern
provenance: mixed
synthesis_id: SYN-ALL-TOPICS-ARXIV-DIGEST-20261001-20261002
question: "What does the frozen October 1-2, 2026 all-topics arXiv digest add to this vault, identity by identity, and what may and may not be read from it?"
created_from_corpus: corpus-92b04db81c08890e2d3e26df
digest_artifact: attachments/arxiv-digest-20261001-20261002/digest.md
digest_sha256: 01c587040cdf589647c94d4c82f6bf58348e386f3400e0ce005d99100d71182d
digest_dates: ["2026-10-01", "2026-10-02"]
experiment_sources: []
eligibility_rule: "An identity enters the collection only if it resolves through the official arXiv export API to a real record; a canonical note is created only when the identity is not already canonical in this vault; the digest's finding and boundary cells are recorded as user-supplied triage and never promoted to paper evidence."
direct_studies: []
indirect_studies: []
excluded_studies: []
coverage_receipt: generated/all-topics-arxiv-digest-20261001-20261002-coverage.json
collection_readme: papers/digest-20261001-20261002/README.md
recall_gate: "RECALL_GATE_BLOCKED for any new experiment; this is a curation import and authorizes no spend"
tags: [synthesis, digest-import, all-topics, coverage, provenance]
---

# October 1-2, 2026 all-topics arXiv digest: import, reconciliation and boundary

## Decision

**The digest is imported, and its own declared numbers reconcile exactly with an independent enumeration.** 219 unique arXiv identities; **217 new canonical notes**, **2 identities already canonical here and therefore reused rather than duplicated** (`2609.35805` alignment forecasting, `2610.01509` sharpening tax), and **1 identity withdrawn by arXiv and preserved as ineligible** (`2511.14661`). All 219 resolved through the official export API; all 219 have a DataCite repository-DOI record whose title, ordered authors, year and landing page agree; the single live withdrawal was found in the API comment field.

Two things a reader should take from this synthesis rather than from the collection:

1. **This is a catalogue, not evidence.** Every new note is metadata/abstract-level. Fifty-six ledger rows claim a targeted full-text review *by the digest author*; that is a digest-side claim, not an audit performed for this vault, and no experiment, repository or claim was reproduced.
2. **The digest's own triage is the part most likely to be mistaken for evidence.** Its finding and boundary cells are frozen user-supplied judgment. They are reproduced in each note under an explicit `NOT verified by this note` heading and are excluded from any 9D claim.

## Frozen question and what counts

- **Unit of admission:** a normalized arXiv identifier appearing anywhere in the frozen artifact, including the four IDs that appear only in the revision-and-source-integrity watch.
- **Identity standard:** resolution through the official export API, plus a DataCite repository-DOI record agreeing on title, ordered authors, year and landing page. HTTP 200 alone is not identity verification.
- **Duplicate rule:** an identity that is already canonical in this vault gets no new note. Its digest row is recorded in the coverage receipt and linked from the collection README.
- **Exclusions:** none on content grounds. The digest's P1/P2/P3 labels are editorial priorities and are preserved as such, not converted into evidence grades.

## Retrieval coverage and the closed-world denominator

| Quantity | Digest's own declaration | Independently enumerated here | Agreement |
|---|---|---|---|
| Annotated papers | 215 | 215 ledger rows, 215 unique IDs | exact |
| Targeted full-text reviews | 56 | 56 rows with a full-text evidence cell | exact |
| Per-topic counts | 20/17/21/17/16/15 and 20/19/21/17/16/16 | identical, per date and topic | exact |
| Priority split | not declared | P1 57, P2 155, P3 3 | n/a |
| Screened population | 3,322 unique IDs across 3,376 dated records | **not recounted** | declared only |
| Unique identities imported | not declared | 219 (215 ledger + 4 watch-only) | n/a |

- Frozen artifact: `attachments/arxiv-digest-20261001-20261002/digest.md`, SHA-256 `01c587040cdf589647c94d4c82f6bf58348e386f3400e0ce005d99100d71182d`, 234,152 bytes, 431 lines.
- **The 3,322/3,376 screening population is the digest's claim and is not independently recounted here.** The import can be no more complete than the artifact it came from, and the digest itself states that October 1 coverage is weaker than October 2 because the available recent listings lacked abstracts and no complete replacement inventory was recovered.
- Every requested ID, its disposition, its identity checks and its capture hashes: `generated/all-topics-arxiv-digest-20261001-20261002-coverage.json`.
- Version labels: 203 records at v1, 12 at v2, 3 at v4, 1 at v3. No abs-page version label disagreed with the API version for any imported ID, including the Row Normalization Puzzle record the digest flagged for label ambiguity (both expose v1).

## What the digest adds to each v9D lane

The digest's own priority findings are reproduced in the artifact; what follows is only the identity-level map into this vault's lanes, with the digest's editorial priority preserved as a reading order rather than a claim.

**Data learnability and training value (40 identities, 10 targeted full texts).** This is the lane closest to the vault's live work, and the P1 rows read as direct comparators or direct cautions: `2610.00221` argues sample value is defined only relative to the learner; `2610.00436` (Loom) removes self-contributions from online gradient-matching targets and reports matched-comparison gains alongside a 5.4% measured step overhead; `2610.00779` argues synthetic-data curation needs group-level signals; `2610.00814` targets training-aware coverage; `2609.39702` provides a signed directed-transfer map with pre-training predictions; `2609.40115` audits difficulty labels in RLVR and shows seed aggregation changing the selected cohort; `2609.39099` is a negative control on promoting a correlation into a selection decision; `2609.38401` supplies factor-conditioned empirical-NTK diagnostics for robot learning; `2609.40295` reports a benefit-then-harm dose response for wild AI web text. Compare against the vault's existing task-conditioned selection set, [[SYN-TASK-CONDITIONED-SUFFICIENCY-DATA-CURRICULUM-20260904]], and treat the local proxy-versus-intervention-value distinction as the shared theme.

**Mechanistic interpretability (36 identities, 10 targeted full texts).** Heavy on audit design: exact nulls (`2609.38956`), planted-pathway divergence (`2609.39243`), objective-level recovery gaps (`2610.02098`), ablation dose and counterweights (`2610.02173`), attention-head ablation confounds (`2610.00373`), and what concept geometry does and does not reveal (`2610.00656`).

**AI safety and alignment (42 identities, 10 targeted full texts).** Several rows are directly continuous with the harmful-training-data inventory: `2609.38645` (training against probes while retaining monitorability), `2610.00320` (refusal localizes while damage relocates under few-sample fine-tuning), `2610.01073` (safety must survive self-improvement), `2610.01535` (false floors in safety routing under distribution shift), `2610.01801` (a safe prototype is not a safety direction). See [[SYN-HARMFUL-TRAINING-DATA-SAFETY-20260930]] for the question these rows bear on.

**Memory and continual learning (34 identities, 8 targeted full texts).** `2610.02070` intervenes on retrieval to make memory utility identifiable, and `2610.00366` separates retention from retrieval in bounded-memory evaluation — both directly relevant to the vault's memory-utility question. `2609.40089` reports adaptive replay allocation with matched trained tokens rather than matched total compute.

**Robotics and world models (32 identities, 8 targeted full texts).** `2609.40341` separates duration from diversity in egocentric human data; `2609.39235` reports an 81-fold predictor expansion that does not extend the tested planning range; `2609.39754` trades success against policy calls per episode.

**Energy, graphs, spectra and foundations (31 identities, 10 targeted full texts).** Includes a genuine pseudospectra-adjacent item (`2610.01501`, finite-element exterior calculus for spectra and pseudospectra of advection-diffusion), plus `2609.39190` which the digest explicitly distinguishes from a pseudospectrum result, and `2609.39595` on practical Muon convergence under stated conditions.

## Contradictions, nulls and negative evidence carried in

- `2609.39099` removes an apparent selection win under a post-hoc collapse audit; `2609.40115` shows a difficulty cohort moving from 74 to 228 prompts under aggregation change; `2610.02098` and `2610.02173` are audit negatives for interpretability claims; `2610.01535` is a negative for safety-routing evaluation design; `2609.40295` reports harm appearing at larger data budgets where the effect had been a benefit.
- These are digest-reported. None is verified here, and none may be cited as an established result without reopening the paper.

## Claim boundary

- Identity and metadata are verified; **content is not**. Every new note carries `positive_evidence_eligibility: not-assessed-metadata-only` and `scientific_claim_eligibility: not-assessed`.
- The digest is one author's triage. Its selection, its priorities and its per-paper characterizations are not consensus and were not re-derived.
- No first-party 9D work is asserted, compared or validated here. No experiment is proposed or authorized. **`RECALL_GATE_BLOCKED`** stands for any new spend.
- The collection README links 215 ledger rows; the coverage receipt additionally dispositions the 4 watch-only IDs and the 2 reused identities.

## Prior-digest continuity

The vault already held digests for 2026-09-01, 09-02, 09-03, 09-14–18, 09-21, 09-24 and 09-25. Identities recurring across those imports were deduplicated against canonical frontmatter identity, not against mentions: the receipt records per-ID overlap with the earlier digest receipts, and the two identities that were already canonical (`2609.35805`, `2610.01509`) received no second note. This import therefore adds 217 new notes against a 219-identity denominator rather than reporting 219 new papers.

## Audit trail

- Digest artifact hashed before generation; the frozen copy is byte-identical to the supplied file (SHA-256 above).
- Identity evidence: 11 export-API batch captures under `.cache/arxiv-digest-20261001-20261002/arxiv/`, 219 DataCite DOI records and 219 live abstract-page captures under the same operation directory, each hashed in the receipt.
- **One source-metadata defect found and preserved**: `2609.38389` (The Geometry of Harmfulness in Multi-Turn Attacks) has an official API author list that splits one person's name into two `<author><name>` fragments (`' Yelyzaveta'`, `' Husieva'`). DataCite lists the same three ordered creators, so identity holds, but the author order cannot be rendered unambiguously from the official bytes. Recorded in the note and in the receipt's `author_metadata_quirk` field rather than smoothed over.
- Two comparator artifacts were found and corrected during receipt construction (a naive family-first surname comparison and a prior-overlap scan that read its own output); the receipt's author check now inverts the DataCite `Family, Given` form into the API token order and requires exact ordered plus multiset equality, and the overlap scan excludes this operation's own receipt. Both corrections are in the operation's builder script under `.cache/`.
- The digest file lives outside the vault (`/Users/jonathangorbachev/.hermes/digest.md`); the vault holds the frozen copy. No source repository was edited.
- Verification performed after the notes were on disk: link check and the vault test suite, with results recorded in the dated curated-snapshot receipt for this operation.

## Verdict

`retrieved-evidence-pattern`. The import is complete for the artifact as supplied and its declared counts reconcile exactly, but the artifact is a curated triage of a screening population it does not fully enumerate, its October 1 coverage is weaker by its own audit trail, and 159 of the 215 ledger rows carry abstract-level evidence only. Use this collection to locate candidates and to order reading; do not use it as evidence.

## Related work

- Collection: [[papers/digest-20261001-20261002/README]]
- Receipt: `generated/all-topics-arxiv-digest-20261001-20261002-coverage.json`
- Lane syntheses this import feeds: [[SYN-TASK-CONDITIONED-SUFFICIENCY-DATA-CURRICULUM-20260904]], [[SYN-HARMFUL-TRAINING-DATA-SAFETY-20260930]], [[SYN-DATA-AND-COMPONENT-ATTRIBUTION-20260930]]
- Prior digests: [[SYN-ALL-TOPICS-ARXIV-DIGEST-20260925]], [[SYN-ALL-TOPICS-ARXIV-DIGEST-20260924]], [[SYN-ALL-TOPICS-ARXIV-DIGEST-20260921]], [[SYN-FOLDED-ALL-TOPICS-ARXIV-DIGEST-20260918]], [[SYN-ALL-TOPICS-ARXIV-DIGEST-20260903]], [[SYN-ALL-TOPICS-ARXIV-DIGEST-20260902]], [[SYN-ALL-TOPICS-ARXIV-DIGEST-20260901]]
