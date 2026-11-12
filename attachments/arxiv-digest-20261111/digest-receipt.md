# Digest receipt — lit-search-20261111

**Digest of record: `stageB/DIGEST-v2.md` — sha256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`.** That file, and no other, is the deliverable; its hash was taken from disk with `shasum -a 256` after assembly.

`stageB/receipt.json` (the Stage B root's receipt) names `OUT/stageB/DIGEST.md` in its `digest_of_record` field; that was the pre-heading-fix assembly and is superseded by this receipt and by `stageB/DIGEST-v2.md`. The chain is recorded here so the two names cannot be confused: `stageB/NARRATIVE.md` (superseded, 45433 chars, sha256 `89a75373be34325b86701f47a4e6639bf9760043a7a49a1c7c4d88c2748392a7`) → `stageB/NARRATIVE-b.md` (narrative of record, sha256 `04d82f08393beb60c757a64ea81e7129c46f46ba94018c6c11068e31c8db8242`) → `stageB/DIGEST.md` (assembler output, sha256 `6ba1860031abf9529275513d26a109b9ab3cf16dc0e2bb59aa630ccea66df735`) → `stageB/DIGEST-v2.md` (headings fixed, digest of record, sha256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`).

## Window

The listing is "Wednesday, 11 November 2026", posted 2026-11-10 at 20:00 EST (2026-11-11T01:00Z). It carries one day of submissions, W = [2026-11-09T19:00Z, 2026-11-10T19:00Z] — 14:00 EST Monday 9 November to 14:00 EST Tuesday 10 November — which is where the November 10 run's window ended, so the two runs join with no gap. Stage A confirmed the window from the records: 840 of 946 new submissions inside W, 106 before it, 0 at or after its end; earliest in-window 2026-11-09T19:00:01Z, latest 2026-11-10T18:59:54Z; per UTC day 164 and 676. Wednesday 11 November is an arXiv holiday *evening* (no announcement that night), so the next listing is Friday 13 November, posted 2026-11-12 at 20:00 EST and carrying W_next = [2026-11-10T19:00Z, 2026-11-12T19:00Z].

## Counts

| Item | Value |
|---|---|
| Unique records | 1,735: new 946, cross 154, replacement 635 |
| Pages / sections / entry blocks | 39 / 117 / 2,651 |
| Shortlist at final score ≥ 2 | 371: 50 at score 3, 321 at score 2 |
| Annotated | 168: 52 full text + 116 abstract-only; P1 45 |
| Full texts | 52 in 13 groups of 4; no PDF saved |
| Appendix | 203 score-2 records |
| Narrative | 74 distinct records through 89 links, 42 of them full-text reads |
| Ledger | 168 rows in 11 sections; 11 rows carry † |

## Reading depth and verification

- Every one of the 52 full-text records had both cells and every key result checked claim by claim by one of six independent verifiers; 20 abstract-only records were sampled with the same protocol; the remaining 96 abstract-only annotations were checked mechanically only.
- Mechanical checks over all 168, re-implemented by the parent: 292 quotes, 292 pass; 1,318 numeric tokens over both cells with 0 missing and 0 sibling-only; 52/52 text-file hashes match `MANIFEST.json`; 15/15 fixes pass the numeric and sentence gate; no PDF exists anywhere under the run.
- Verifier labels, recounted from `VERIFY-REVIEW-v2.json`'s 798 rows: cells 382 CONFIRMED, 16 IMPRECISE, 3 WRONG, 88 CONTRACT-REQUIRED; key results 303 CONFIRMED, 4 IMPRECISE, 2 WRONG. The tallies match the child's `overall` block exactly.
- Miss bound: 1 of 60 low/no-keyword records rescored at 2 or higher, 1.67% (95% Wilson 0.29–8.86%), an implied bound of about 21 records over a pool of 1,260; split 1/39 at first score 0 and 0/21 at first score 1; high pool 15/20.
- Screener drift: this first pass's zero share was 56.9%, inside the earlier runs' 34.4–62.4% range; the signed mean of this first pass minus the November 10 first pass on the 75 shared records was −0.11, within the observed spread. The boundary pass lifted 48 of 363, all from one to two.

## † policy

A record is marked † when its last upload predates the window: `published` before 2026-11-09T19:00:00Z for new and cross-list records, `updated` before it for replacements. Records uploaded before the window and announced inside it are kept and marked, never filtered. The ledger holds 11 † rows; the coverage block's inside/outside split (157 inside, 11 outside) was re-derived from the ledger and agrees.

## Narrative gate

The number checker passes on all 65 checkable narrative blocks in `NARRATIVE-b.md`. Run over the assembled digest it flags 13 blocks: the coverage block's eleven process bullets, the † footnote and the appendix sentence. Those are process records rather than paper claims and carry no paper link by design; every count in them was re-derived from `records.jsonl`, `SHORTLIST.jsonl`, `ANNOTATIONS.jsonl`, `MANIFEST.json` and the appendix before assembly, not retyped from a child's reply.

## Procedure deviations and interruptions

- Stage A and Stage B each completed in one pass; no stop line fired. Minimum free space recorded was 28.50 GiB against the 7.45 GiB floor.
- Stage B used both repair slots: one child rewrote 9 reader-reported records; a second re-verified the 8 records left uncovered when verifier V-02 stopped after 3 of its 11 records without a receipt.
- Six screener outputs were rewritten in place with valid final content (`out-05`, `out-09`, `out-12`, `out-17`, `out-18`, `second-look-02`); the Stage B root patched its own `ft/FT-07.md` and `ft/FT-09.md` input files; verifier V-04 rewrote one field of its own review file. No child wrote outside the run, deleted, moved or renamed anything, and the recovery-point comparisons show all 135 files archived before Stage A and all 370 archived before Stage B present and unchanged.
- Corrected copies rather than overwrites: `ANNOTATIONS-prefix`, `POSTFIX-RECORDS`, `VERIFY-REVIEW` and `INPUT-HASH-CHECK` were superseded by `-v2`/`-v3` files, and the originals remain on disk.
- The parent wrote one scratch file outside the run during the holiday check, `/tmp/hol.html` (public arXiv page text, before the brief was frozen); it is not an input and contains no credentials. The pre-stage recovery points are directory copies beside the run (`lit-search-20261111-recovery-pre-A`, `-pre-B`) because writing a `.tgz` to `~/.hermes/backups` was blocked twice by the environment's approval prompt; the copies support the same hash comparison.

## Cost and disk

- Stage A `$0.7676`, Stage B `$1.9916`: **`$2.7592`** in total, summed from `state.db` per stage tree (27 sessions each, all deepseek-flash).
- Run directory 72M; recovery copies 17M and 46M; free space at receipt time 28.5 GiB (29,889,092 KiB).

## Products

| File | sha256 |
|---|---|
| `stageB/DIGEST-v2.md` (digest of record) | `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d` |
| `stageB/DIGEST.md` (as assembled, headings superseded) | `6ba1860031abf9529275513d26a109b9ab3cf16dc0e2bb59aa630ccea66df735` |
| `stageB/NARRATIVE-b.md` (narrative of record) | `04d82f08393beb60c757a64ea81e7129c46f46ba94018c6c11068e31c8db8242` |
| `stageB/NARRATIVE.md` (superseded by one wording change) | `89a75373be34325b86701f47a4e6639bf9760043a7a49a1c7c4d88c2748392a7` |
| `stageB/ANNOTATIONS.jsonl` | `d2f244088f8d85fc3fdd575b1facbc49624938678c2a89a8cce8d3ae5767c439` |
| `stageB/LEDGER.md` | `d28c8e2b9d08d88c7ee5faefb1bf7d2fe89ea76386b565d2d173c8c0504e1bf1` |
| `stageB/COVERAGE.md` | `5eb4c08ea1fad469b925c04339424c81bf1549637f08ba0e228eac6b95439efa` |
| `stageB/APPENDIX-SHORTLIST.md` | `f91914e4f3a79e8295f0e46f5f077d1afe8a210b758009861312a82d5261240a` |
| `stageB/READING-PACK.md` | `326f40300eb855c1d572e9b747780031e2ae40b1bb7f715366e943a879025505` |
| `stageB/VERIFY.json` | `732d91694d433600d1db631ea9199c2a905f8ba1d86b23711836f8db9f97d62b` |
| `stageB/VERIFY-REVIEW-v2.json` | `3a26856deece1aae98d73c6a5f286f809750473b74333ae07287dfcfdbc5a23e` |
| `BRIEF-A.md` | `0acad3d6ef400870457f8d9dd5a21cfd4caa8aea64f4935d57a72a89ac3f173a` |
| `BRIEF-B.md` | `71161309a1cd3130dde3077b43257f8cc1ef7922cbeb49b817c8bfa217572ada` |
| `topics/lit-search.md` | `4e3175eff44ee1bbb33fb5cf20a6d132317be42e8ab1d4250d854bdf30629d79` |
| `topics/TAXONOMY.md` | `c84372f03b857481b9f8dde7db12a19008957e9d2e428e1acb9d8b85c16ac985` |
| `capture/LISTINGS.sha256` | `b800e050bf88a96a019cfc4500fcbba5cba406ad9618c3285ce07b55a70fd2be` |
| `stageB/ANNOTATE.ids` | `ee7e5c1d3af72118b7a5670611568f4cd284e9ec8d8648a65ea88e429bb1d04d` |
| `stageB/ANNOTATE-ADD.ids` | `57c4d0a5c1dbb6ddaeb623b771eaf54d2fe639e7b22c2b6bbc98361ba24c7c0e` |
| `stageB/SCORE3.ids` | `861997c0d44463b1b4f365177a5ea689f2d17950413b9ed73b81046b1214f4ec` |
| `stageB/SCORE2-SELECTED.ids` | `be132831c89cbc38ca327b5cc31c1d085e7f324811d10a1c3daf507705877912` |
| `stageB/FULLTEXT-GROUPS.json` | `c5c41c438b53cf8b67649f8b328f7964304d79985b48a3883a644dd5a70e248b` |
