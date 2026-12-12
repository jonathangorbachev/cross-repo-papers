# Completion receipt — October 7–8, 2026 literature search

Written by the parent (Hermes, claude-opus-5-5), 2026-10-08 ~21:20 PDT.

## Deliverable

- `stageB/DIGEST.md` — sha256 `0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147`
- `stageB/NARRATIVE.md` — sha256 `bcbc5946a007629005ab0ad293ec0dcecc9f0e12c9a8f18b250b86a03d018d2c`

## Superseded artifacts (kept, not overwritten)

| File | sha256 | Why superseded |
|---|---|---|
| `work/NARRATIVE.precheck.md` | `7778d8cf1bdfce7230c5e17fabbba71ac47d2d725df163c801ae074772328857` | First narrative; gate flagged 3 digits inside names ("World-3", "9D") on lines without a citation |
| `work/DIGEST.pre-cost-fix.md` | `c96f27a080841e096027f467a8bf1d984c09a00f60aafc267c4ddb8006329e96` | Cost row said $3.35 (stage A + B double-counted); corrected to $2.16 from `state.db` |

## Edit chain

1. Narrative written with `{c:<id>}` placeholders, expanded to `[full text](…/pdf/<id>vN)` or `[abstract](…/abs/<id>)` from ANNOTATIONS.jsonl source/version (all IDs asserted present); written with exclusive create.
2. Gate: `FAIL: 3 numeric token(s)` (lines 78, 112, 129). Repair by citing, not deleting: each line received the link of the paper it discusses (2610.09193, 2610.10857, 2610.09621), each anchor asserted unique.
3. Gate: `OK: all numeric tokens in 73 checkable block(s) found in cited sources.` Assembled.
4. Cost row corrected; superseded digest moved into `work/`; gate re-run `OK … 73 …`; reassembled.

The assembled digest's spliced COVERAGE/LEDGER/APPENDIX blocks are process records, not paper claims, and were not given paper links.

## Parent's independent checks (own implementation, not the child's checker)

| Check | Result |
|---|---|
| Re-parse 78 catchup pages | 3,818 unique IDs, set-equal to records.jsonl; 0 listing-type mismatches |
| First-pass screen coverage | 3,818/3,818 exactly once; 0 invalid scores/codes/reasons |
| Second-look set | 114 = first ≤ 1 ∧ strong_kw, set-equal |
| Final score rule / shortlist | 0:1671 1:1307 2:754 3:86; shortlist 840, set-equal to SHORTLIST.jsonl |
| Calibration | low/no-kw 5/60; pool 2,879 |
| Annotation coverage | 275 IDs set-equal to ANNOTATE.ids; FT set equal to FULLTEXT-GROUPS.json (48) |
| PDFs | 47/47 start with `%PDF` and match MANIFEST sha256; 1 HTML (2610.09940) |
| Quotes | 273/273 verbatim after normalization (with de-hyphenation retry) |
| Finding-cell numbers | 1,233/1,233 present in source (full text or API abstract) |
| Ledger / appendix | 275 rows / 565 bullets |
| Child verifier | 137 rows: 112 CONFIRMED, 0 IMPRECISE, 0 WRONG, 25 UNSUPPORTED (program-mapping fragments); 68/68 key-result quotes |
| Agent cost | 66 deepseek-flash sessions under this session, $2.164 (stage A tree $1.19) |

## Window remainder and what was not done

- Uploads after 2026-10-08 11:00 PDT are not public until the Sunday 20:00 ET announcement (listing "Mon, 12 Oct 2026").
- No vault writes, no experiments, no repository writes.
