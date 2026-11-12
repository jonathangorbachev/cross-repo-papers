# Digest receipt — arXiv listing of Monday 9 November 2026

Written by the parent (Hermes) at 2026-11-09 19:30 UTC. Deliverable: `stageB/DIGEST-v2.md` (sha256 `d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c`). It was assembled by the child-delivered `work/assemble_digest-20261109.py` from `stageB/NARRATIVE.md` (parent-written, sha256 `3deb4f5fcc5b55f13ca0bd9495062cad6e5eeb6a7574015388812f530c3134d8`), which replaced the `COVERAGE`, `LEDGER` and `APPENDIX` markers with `COVERAGE.md`, `LEDGER.md` and the appendix sentence (count read from `APPENDIX-SHORTLIST.md`), producing `DIGEST.md` (sha256 `f9950207b33c79f331d16a2f7e3d83d8d382af0fd28e7e1c574b2dc72376573c`); the parent then wrote `DIGEST-v2.md` from it with a scripted heading normalisation that changes only five heading lines and asserts every other line, every numeric token and every link unchanged. `DIGEST.md` is kept unmodified; `DIGEST-v2.md` is the digest of record.

## Run in numbers

| Item | Value | Source |
|---|---|---|
| Records in the listing | 1577 (new 818, cross 123, replacement 636) | `records.jsonl` |
| First-pass scores 0/1/2/3 | 821 / 435 / 268 / 53 | `SCREEN_RESULT.json` |
| Final scores 0/1/2/3 | 798 / 423 / 302 / 54 | `SCREEN_RESULT.json` |
| Shortlist | 356 (302 at 2, 54 at 3) | `SHORTLIST.jsonl` |
| Annotated | 190: 56 full text, 134 abstract; P1 52, P2 93, P3 45; listing types {'replacement': 89, 'cross': 2, 'new': 99} | `ANNOTATIONS.jsonl` |
| Full texts captured | 56 of 56; 0 HTML fallbacks, 0 abstract fallbacks; no PDF written | `MANIFEST.json` |
| Verifier rows | 842 over 76 records; cells {'CONFIRMED': 385, 'CONTRACT-REQUIRED': 82, 'IMPRECISE': 11, 'UNSUPPORTED': 1, 'WRONG': 3}; key results {'CONFIRMED': 349, 'WRONG': 6, 'IMPRECISE': 5} | `VERIFY-REVIEW.json` |
| Fixes applied | 13; unresolved 0 | `VERIFY-REVIEW.json` |
| Flagged key results | 10 in 9 records, omitted from the reading pack | `ANNOTATIONS.jsonl` |
| Appendix | 166 score-2 records not annotated | `APPENDIX-SHORTLIST.md` |
| Agent cost | $3.176 (Stage A $0.805 over 27 sessions, 37.2 min; Stage B $2.371 over 30 sessions, 53.4 min), summed per stage tree from `state.db` | `state.db` |

## Files (sha256)

| Path | sha256 |
|---|---|
| `BRIEF-A.md` | `1d8986a009ae71658098407a09acd1d3b5d184167a65a1396ac9569b19060e66` |
| `BRIEF-B.md` | `56a1f612b2e885218c5bb44bcd3524b06b379ff354f7d52ef7f36213119e17d5` |
| `topics/lit-search.md` | `4e3175eff44ee1bbb33fb5cf20a6d132317be42e8ab1d4250d854bdf30629d79` |
| `topics/TAXONOMY.md` | `c84372f03b857481b9f8dde7db12a19008957e9d2e428e1acb9d8b85c16ac985` |
| `capture/LISTINGS.sha256` | `a6a068422bb612b8c82daa786309df51cba78d40564f8864a5f006159f31970f` |
| `records.jsonl` | `f2749bdac2f89c5dfa59b10a677d638d905ba709a8a845611e0db1627fa3291f` |
| `ENUMERATION.json` | `a1f7adb71d071a68e1826842580329786f78f23367c28e57d94df3f5e365602b` |
| `SCREEN_RESULT.json` | `dcf0ac2d018a5ae68e3777647e03241212540335d4c1a862520e3d67a9327f55` |
| `SHORTLIST.jsonl` | `c9e0befda51b7adbe95629f1ba97db4881283c3eb2ab22d71c25f8c2f1069861` |
| `receipt.json` | `985736ac528d6bc19e7f6eb275ee8351359d8d388886bbb2261a68af427a2c76` |
| `stageB/ANNOTATE.ids` | `8c41d25edce07457dcb32faf40700cef9aa742e55dfe0bd68bd91b24ad7fed6e` |
| `stageB/SCORE3.ids` | `39b500e879c8cde3cf8c047303bb0c1943626a9c4c6817583f0fc5079bbfb64f` |
| `stageB/SCORE2-SELECTED.ids` | `80b664f3d9310236e26bbfec34543f6004d1af5fc09b3efee6e848a4f84d8e3b` |
| `stageB/FULLTEXT-GROUPS.json` | `f320caf0a312ea4905c4882af878d34f24425dbe8449db304e5766a7e331c4a2` |
| `stageB/fulltext/MANIFEST.json` | `c959248553bd54b79c8e36fff3a6c26b9aaf4b6c6d831cdd1a55bcfaf9b9b11f` |
| `stageB/ANNOTATIONS.jsonl` | `f5e336c7445d76e7142971c2fdc050fd500fc58913d643e991b2e56cb77d7f30` |
| `stageB/LEDGER.md` | `e4dd0187832de2895ecbdeed8767ca8984c2c2cd6409bd9b7b64ac646aa58c05` |
| `stageB/COVERAGE.md` | `7dfba8c63140d10f690273d4e9a5c01f6ffd707f99ad2713c2d223d8c416cc97` |
| `stageB/APPENDIX-SHORTLIST.md` | `05179379dfcc65c45f198f057bd3dcfb69739e7f5ef924bfb31c0bad68901894` |
| `stageB/READING-PACK.md` | `92fb733856eb1e3d59c7890779e9bdc614ee409b9094f2c8af5d95d4ee2cbb4d` |
| `stageB/VERIFY.json` | `2994159214e1fb15dbe2d5d27f8870a8da0537df8abff2b0d62c2cd0248b8c90` |
| `stageB/VERIFY-REVIEW.json` | `e1454392baf04880b6668bf7ff59ed9012520799bc2e84309a98f72d5a7c0dbf` |
| `stageB/NARRATIVE.md` | `3deb4f5fcc5b55f13ca0bd9495062cad6e5eeb6a7574015388812f530c3134d8` |
| `stageB/DIGEST.md` | `f9950207b33c79f331d16a2f7e3d83d8d382af0fd28e7e1c574b2dc72376573c` |
| `stageB/DIGEST-v2.md` | `d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c` |
| `stageB/work/check_narrative-20261109.py` | `85aa742197253780b5b262ac943c8e9a32fdcb5b95242b7b65d36fd76f1e5217` |
| `stageB/work/assemble_digest-20261109.py` | `0f3d8f01239bb25c9951e7945f6401b7252bcf95e922cc977c5051292a249b1e` |

## Checks run by the parent

- `stage_a_parent_check.py` re-parsed the 39 frozen pages and re-derived every Stage A figure; every line agreed with `STATUS.md` (records, types, window edges, second-look frame, seeded calibration draw, boundary band and lifts, max rule, `final_source`, shortlist, drift table).
- Stage A hygiene: 27 sessions, all deepseek-flash, $0.805, 37.2 minutes, 26 children of 36, 0 writes outside the run, 0 tools outside the read/write/delegate set; 103 archived files unchanged against the pre-A recovery archive.
- Stage B hygiene: 30 sessions, all deepseek-flash, $2.371, 53.4 minutes, 29 children of 30, 0 writes outside `stageB/`, 0 deletes, 0 tools outside the set.
- Parent re-implementation over `ANNOTATIONS.jsonl`: IDs set-equal to `ANNOTATE.ids`; 313/313 key-result quotes verbatim after normalization; every numeric token of both cells of all 190 records present in its own source, none only in a sibling; 0 coverage defects.
- Narrative number gate (`work/check_narrative-20261109.py`): all numeric tokens in 36 checkable blocks found in the cited sources.
- Link audit: 96 narrative links, every one pointing at an annotated record; acronym-only link texts reviewed by hand against their titles.
- Assembly identity: `DIGEST-v2.md` differs from `DIGEST.md` only in five heading lines; assertions confirmed identical line count, identical numeric-token multiset outside those lines, and identical link sequence.

## Known unfixed details (recorded, not corrected)

- Two key-result page numbers are wrong in the stored annotations: `2603.02865` item 3 claims page 8 and the quote begins on page 7, and `2610.30320` item 0 claims page 8 and the quote occurs on page 1. Found by the parent page spot-check; quotes and digest cells are unaffected.
- `2601.22447` records `read_status` "full-text" with `pages_read` "1-25" on a 37-page paper; its key results cite pages 6-8.
- Two verifier rows are duplicated (tallies count 842 rows, 840 distinct claim labels).

## Deviations from the briefs

- Stage A: three screening outputs were rewritten by the children that owned them (one first-pass output once; two second-look outputs several times). No score changed and no other file was touched; the root recorded it in `STATUS.md`.
- Stage B: four reader-owned output files were patched by their own readers (FT-03.md, FT-08.md, FT-12.jsonl, FT-14.md); the root recorded only FT-12. Three write attempts were refused by the tool overwrite guard; corrected copies were written under new names.
- The parent wrote five window-probe files to the session scratch directory before the run directory existed; they were copied into `work/parent-prep/probe/window/` afterwards and are kept there as evidence.
- The child-delivered assembler splices the generated `COVERAGE.md` and `LEDGER.md` with their file-level H1 headings, where the user's digest format has the H2 sections `## Coverage and reading depth` and `## Annotated paper ledger`; the parent's normalisation restores those two headings and demotes the three coverage subsections. No content line changed.

## Statement

The digest is complete: every record in the listing was screened against the unchanged taxonomy, 190 records are annotated (56 from full text), every full-text cell was claim-verified by an independent verifier with the fixes applied and gated, and every figure in this receipt and in the coverage section was read from the artifact named beside it. Nothing was reproduced, and nothing was written to the vault.
