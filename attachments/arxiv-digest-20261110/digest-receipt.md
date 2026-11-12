# Digest receipt — lit-search-20261110

Written 2026-11-10 20:11 UTC. The file of record is `stageB/DIGEST-v2-b.md` (sha256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`), built from `stageB/DIGEST-b.md` (`63451aaaf3b0b248e74c7b442d9bff4a19139e1c335daa9d3e13086ac82fd062`) by a parent script that changed only the five spliced heading lines and asserted an identical line count, identical non-heading lines, an identical numeric-token multiset outside those lines and an identical link sequence.

## Narrative chain

`NARRATIVE-d.md` is the narrative of record. `DIGEST-b.md` is the assembler's output from it, and `DIGEST-v2-b.md` is the digest of record: the parent script that produced it changed only the five heading lines and asserted identical line count, identical non-heading lines and an identical link sequence. Earlier links in the chain — `NARRATIVE.md`, `NARRATIVE-b.md`, `NARRATIVE-c.md`, `DIGEST.md`, `DIGEST-v2.md` and `DIGEST-RECEIPT.md`/`-b`/`-c` — are kept as superseded drafts; `DIGEST-v2.md` was superseded because its verification-scope row omitted the key-results WRONG label (1 of 281 rows) that `VERIFY-REVIEW.json` records.

## Window

The listing is "Tuesday, 10 November 2026", posted 2026-11-09 at 20:00 EST (2026-11-10T01:00Z). It carries three days of submissions, W = [2026-11-06T19:00Z, 2026-11-09T19:00Z] (14:00 EST Friday 6 November to 14:00 EST Monday 9 November), which is where the November 9 run's window ended, so the two runs join with no gap. Stage A confirmed the window from the records: 1,642 of 1,768 new submissions inside W, 126 before it, 0 at or after its end; earliest in-window 2026-11-06T19:00:02Z, latest 2026-11-09T18:59:57Z; per calendar day 123, 441, 398 and 680. No announcement was skipped in the span; the next listing is labelled Friday 13 November because Wednesday 11 November is an arXiv holiday.

## Counts

- Unique records 3549: new 1768, cross 257, replacement 1524; 39 category pages, 116 sections, 5,546 entry blocks.
- Shortlist 880 at final score 2 or higher: 134 at score 3, 746 at score 2.
- Annotated 295: 52 read in full, 243 from abstracts; P1 91.
- Appendix: 585 score-2 records not annotated.
- The narrative cites 86 distinct records through 98 links, 45 of them full-text reads; the ledger carries one link per row over its 295 rows (590 links in total because some cells carry two).

## Reading depth and verification

- Full texts were captured once, in memory, by the stopped first attempt: 52/52, no HTML fallback, no PDF saved. The resume verified the 104 text files and 40 existing annotations against the frozen amendment's hash table before writing anything, and made no network calls.
- Every one of the 52 full-text records had both cells and every key result checked claim by claim by one of six independent verifiers; 20 abstract-only records were sampled with the same protocol; the remaining 223 abstract-only annotations were checked mechanically only.
- Mechanical checks over all 295: 281 quotes, 281 pass; 1,755 numbers across both cells, 0 missing, 0 sibling-only. The parent re-implemented both checks independently and found the same result after correcting its own tokenisation for thousands separators, the program's name and confidence-interval commas.
- Verifier labels on cells: 326 CONFIRMED, 16 IMPRECISE, 5 WRONG, 58 CONTRACT-REQUIRED; on key results 277 CONFIRMED, 3 IMPRECISE, 1 WRONG. 18 cell replacements passed the numeric gate and were applied; 1 replacement was gate-rejected and its original cell stands (2611.09995); 4 key results were flagged and are omitted from the reading pack.
- Miss bound: 0 of 60 low/no-keyword records rescored at 2 or higher (95% Wilson 0 to 6.0%), an implied bound of about 149 records at the point estimate and 0 at the sample.

## † policy

A record is marked † when its last upload predates the window: `published` before 2026-11-06T19:00:00Z for new and cross-list records, `updated` before it for replacements. Records uploaded before the window and announced inside it are kept and marked, never filtered. 20 ledger rows carry the mark; the coverage block's inside/outside split was re-derived from the ledger and agrees.

## Narrative gate

The number checker passes on all 51 checkable narrative blocks. Run over the assembled digest it also flags 13 blocks, which are the coverage block's eleven process bullets, the † footnote and the appendix sentence: those are process records rather than paper claims and carry no paper link by design. Every count in them was re-derived from `records.jsonl`, `SHORTLIST.jsonl`, `ANNOTATIONS.jsonl`, `MANIFEST.json` and the appendix before assembly, not retyped from a child's reply.

## Procedure deviations and interruptions

- Stage B stopped once at the user's 2.00 GiB stop line (1.70 GiB free at 2026-11-10T17:31Z) with 40 of 295 annotations written, and was resumed under the frozen `AMENDMENT-B1.md` after the user authorized the resume; the amendment set the 7.45 GiB floor as the stop rule. The resumed attempt never read below 9.89 GiB free.
- Twenty-five Stage A screeners rewrote their own `out-NN.jsonl` files with identical final content; one Stage B reader rewrote its own output through a temporary file; a resumed-attempt root patched its own dispatch-checking script in place; one reader called the browser vault listing tool once (read-only labels, no credentials, no page). None of these touched another file; the pre-stage archives show every archived file present and unchanged.
- No child wrote outside the run directory, deleted, moved or renamed anything.

## Cost and disk

- Stage A `$1.41`, first Stage B attempt `$0.81`, resumed Stage B `$1.29`: **`$3.51`** in total, from `state.db` per stage tree.
- Run directory 118M; recovery archives `pre-A` 8432 KiB, `pre-B` 27953 KiB (the latter taken before the resume), plus the pre-resume archive. Free space at receipt time 9.96 GiB.

## Products

| File | sha256 |
|---|---|
| `stageB/DIGEST-v2.md` (file of record) | `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9` |
| `stageB/DIGEST.md` (as assembled, superseded by v2) | `63451aaaf3b0b248e74c7b442d9bff4a19139e1c335daa9d3e13086ac82fd062` |
| `stageB/NARRATIVE-c.md` | `a20f5ff3e268a8c5bb405e04ff4b28aa587fd39076a81d6e8f6a905bf0681fe4` |
| `stageB/ANNOTATIONS.jsonl` | `44e806f69e615206e38884499cf813d021c5b1e5c2e132b9f0bad162e9a85658` |
| `stageB/LEDGER.md` | `a44fbfd92137946f9c3a98b4866f77ba827b33e86ee2a583d1b4fa30ddfddc6e` |
| `stageB/COVERAGE.md` | `e91bca44d1ca0241acf8f9ac952f88eacd5281cdf4d2b77871c2d0638473b514` |
| `stageB/APPENDIX-SHORTLIST.md` | `7a3b0cf60f1aa21998e532a5501afe8434e26a1ceed2909286f0794dc96a0943` |
| `stageB/READING-PACK.md` | `a38abe0e052520efc984094899d07383db93a1c50c9bae0c494f979fc0e5bfbf` |
| `stageB/VERIFY.json` | `46d4f3312f451863c9106eca8d3fc37c05ec300fbb972b2c4c798551bb1cb9ef` |
| `stageB/VERIFY-REVIEW.json` | `c2784e5e2209228016c2d1f03ae1d152894628499d615d5f361765799d37103d` |
| `BRIEF-A.md` | `a96aa66a709559f57d09050445b1ca6ee54280d2c71bdab50533d3a8958c0bd6` |
| `BRIEF-B.md` | `211cc8a1a55331f691d798500ae17b59e5023637ecc01ddb7a966773693e161c` |
| `stageB/AMENDMENT-B1.md` | `50e3861ee37e00c19d3f9ff7f94659d40ca8f3b7adf891d2200ba090811e0ef3` |
