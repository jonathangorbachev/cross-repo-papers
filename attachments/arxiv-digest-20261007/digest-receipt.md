# Digest receipt — October 7, 2026 all-topics arXiv literature search (stage B completion)

Generated 2026-10-07 (parent, after the stage-B worker finished).

## Deliverables

| Artifact | Path | sha256 |
|---|---|---|
| Digest (assembled, final) | `stageB/DIGEST.md` | `bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3` |
| Narrative (final) | `stageB/NARRATIVE.md` | `8cdace86f4279cb1f5ebe97c93395fbf4c38236bbbf5e30f34754a2cd56f8f9b` |
| Digest of the pre-precision-fix narrative (preserved) | `stageB/work/DIGEST.pre-precision-fix.md` | `4c55ae325d63a97d279aafab5d7303289d25790b85b5644edce9bbc42e8d737e` |
| Pre-citation-fix narrative (preserved) | `stageB/work/NARRATIVE.precheck.224051.md` | `94054f87f3a6b586b7e0762ece2c5ea52bdb533ee604c01d68b7441973bcd41c` |
| Coverage (appended into the digest) | `stageB/COVERAGE.md` | `b4eb7c6dabbb88af88ecc9e74da0c234eb2f37029b4f34b612345b6f1e450c79` |
| Annotated ledger (appended) | `stageB/LEDGER.md` | `fd1415538eb9746e8205ca548c4972989ca55e4b234d39f480541d647cfd8d7d` |
| Appendix of the remaining score-2 shortlist | `stageB/APPENDIX-SHORTLIST.md` | `99210cb864025b47c6192fb7119b60d59d82247f5176cf140ba85dfb6f05df05` |

The digest was assembled by `work/assemble_digest.py` (exclusive create) from the final narrative plus the coverage and ledger products. No file was overwritten: the earlier assembly and narrative are preserved beside the final ones, and their hashes are recorded above.

## Edit chain applied by the parent to the narrative

1. Narrative v0 (34,875 bytes) — failed `work/check_narrative.py` with 123 unsourced numeric tokens across 51 blocks: numeric sub-bullets carried no citation on the same line, and the reading-order list carried leading digits.
2. Parent mapped each of the 45 numeric blocks to its paper by checking, computationally, that every token in the block occurs in that paper's text (dry run reported zero residual misses before any edit), then attached the citation to each line, and de-numbered the six reading-order bullets. Result: gate passed, `OK: all numeric tokens in 86 checkable block(s) found in cited sources` (`exit=0`).
3. Parent applied one precision fix to the audit-trail row: the verifier's 17 unsupported rows are 16 program-mapping fragments and 1 framing caution (previously stated as 17 program-mapping). Gate re-run: still `OK` (86 blocks).

## Gate results

- Narrative (`NARRATIVE.md`): `OK: all numeric tokens in 86 checkable block(s) found in cited sources` — exit 0.
- Assembled digest run through the same checker (`DIGEST.md`, integration only): 15 blocks / 78 tokens flagged, all inside the appended apparatus — coverage bullets about the search process (listing pages, record counts, score counts, calibration, second look), the ledger footnote and the appendix sentence the assembler itself inserts. Those numbers are process records bound to artifacts, not paper claims, so they correctly have no paper citation; they were instead re-derived directly by the parent from the artifacts (below). No narrative block is flagged in the assembled file.

## Parent independent verification (does not reuse the child's `verify.py`)

| Check | Result |
|---|---|
| Annotation coverage | 172 annotations; ids equal `ANNOTATE.ids`; 38 full text + 134 abstract-only; FT ids equal `FULLTEXT-GROUPS.json` |
| Key-result quotes (full text) | 227 checked, 227 present verbatim in the extracted text, 0 failures |
| Finding-cell numbers | 944 checked against the paper's own text (full text or abstract), 0 not found |
| PDF custody | 38/38 files match `fulltext/MANIFEST.json` sha256 and start with `%PDF` |
| Coverage numbers re-derived | records 2024 unique; score counts 0:744, 1:752, 2:450, 3:78; shortlist 528; ledger rows 172 with 101 dagger rows; appendix 356 entries; annotated window split 71 inside / 101 outside; vault-note overlaps 2 and prior-digest overlaps 2 |
| Title-flag resolution | 21 of 38 flagged and kept: 17 pdftotext spacing artifacts, 4 genuine differences (2608.16287 record title typo "Reperesentation"; 2610.06095 v2 PDF titled "Transmission Factors for Lossy Compression of PDE Training Data", same author and study; 2610.07722 and 2610.08144 differ only in punctuation/case) — all four files inspected directly |

Child's own verifier, for the record: 227/227 quotes; 1,077 numbers with 1 missing before repair and 0 after; 172/172 coverage-clean after repair; independent review of a 25-record sample (10 full text + 15 abstract-only) scored 166 claim rows as 145 CONFIRMED / 4 IMPRECISE / 0 WRONG / 17 UNSUPPORTED; 5 corrections applied; key-result re-check 30/30 quotes with 30/30 recomputed page numbers.

## Scope and limits of this digest

- One arXiv announcement qualified inside the requested window ("Wednesday, 7 October 2026", public 17:00 PDT October 6; it carries uploads from roughly 11:00 PDT October 5 to 11:00 PDT October 6). The rest of the window is announced later, and was not searched for this digest: the "Thursday, 8 October 2026" listing (uploads roughly 11:00 PDT October 6 to 11:00 PDT October 7) became public at 17:00 PDT October 7; the "Friday, 9 October 2026" listing (which carries the window tail, uploads 11:00 to 14:09 PDT October 7) becomes public at 17:00 PDT October 8.
- 39 subject categories were screened; other categories were not.
- Annotations were produced by deepseek-flash agents; abstract-only rows cannot establish designs, seeds or matched compute, and full-text rows report what the paper states, not a reproduction.
- Nothing was written to the vault: this digest is an evidence-directory product. Vault curation is a separate step.

```text
$ shasum -a 256 NARRATIVE.md DIGEST.md work/NARRATIVE.precheck.224051.md work/DIGEST.pre-precision-fix.md
8cdace86f4279cb1f5ebe97c93395fbf4c38236bbbf5e30f34754a2cd56f8f9b  NARRATIVE.md
bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3  DIGEST.md
94054f87f3a6b586b7e0762ece2c5ea52bdb533ee604c01d68b7441973bcd41c  work/NARRATIVE.precheck.224051.md
4c55ae325d63a97d279aafab5d7303289d25790b85b5644edce9bbc42e8d737e  work/DIGEST.pre-precision-fix.md
```
