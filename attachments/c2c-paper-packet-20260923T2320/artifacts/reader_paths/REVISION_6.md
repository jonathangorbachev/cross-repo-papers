# S4 revision 6: the additivity ratio over a non-partition, both readings

Opened 2026-09-21 after the map stage completed and its outputs were seen. **No frozen file changes**;
the verdict printed first in `COMPLETION.md` stays `NOT_ADDITIVE`, the verdict of the frozen rules. This
revision adds the post-hoc reading of A1 that the four regions were never a partition over, its numbers
in `reader_paths/reports/PARTITION_A1.json`, produced by `reader_paths/post/partition_additivity.py`. The
frozen `A1` block of `retrieved/map/ANALYSIS.json` is neither edited nor superseded: it is reproduced
exactly, from the archived rows, and asserted here (§3).

## 1. The rule and the grid

A1 sums the removal effects of 224 cells over four regions, and `tail8` is a subset of `ending`
(`grid.py` `REGIONS`, `PARTITION_REGIONS`, `SUBSET_REGIONS`; `analyze.py` `grid_overlap` :465), so the
last eight cached positions enter the sum **twice per part**. The grid came from the S3 plan's mask table
(S3_PLAN section 2.2), which named `last8` as a subset of `ending`; A1's band was written to "tolerate"
that overlap, which it cannot do when the overlapping cells are the carrier. S3's `POS1` places the push
at `tail8` (it removes 0.6875 of the 0.71875 form push).

Three sums are reported, per object and readout, over the same archived rows:

* `frozen` — all 224 cells, the frozen A1 sum (the double-count included);
* `partition` — the 168 cells of `options` + `ending` + `prefix`, the grid's true partition of the
  cached positions;
* `tail8_share` — the 56 `tail8` cells alone, as a share of the object's total effect — how much of the
  total the subset carries on its own account.

Every effect is formed as `analyze.py`'s `cell_effects` (:570) forms it — `total[readout]` minus the
removal row's `readout`, one cell at a time — and the denominator is `total[readout] -
total["base_" + readout]` (the reference `grid.REVERT_TARGETS` gives the `mean` and `residual` objects).
The `full` object reverts to `mean`, not to `base`, so its denominator is a different object pair; it is
excluded here and its frozen A1 stands beside this reading (0.990 on `d_follow`, 0.924 on `d_answer`).

## 2. Both readings, 8 families

Family means over the eight `map` families (four rotations and both contexts each, `n_families` 8,
nothing degenerate), paired family bootstrap at 50,000 draws and seed 2026091705 — S4's frozen bootstrap:

```
mean|d_push:      frozen 1.091060 [0.924790, 1.297202], not additive by the band rule
                  partition-only (168 cells) 0.758537 [0.597963, 0.980074], family range 0.4802 to 1.4494
                  tail8 cells alone carry 0.332523 [0.243243, 0.433233] of the total
mean|d_answer:    frozen 1.397253 [0.540745, 2.627779]; partition 0.991556 [0.370507, 1.990072];
                  family range 0.1130 to 4.2841; tail8 alone 0.405697
residual|d_follow: frozen 0.994054 [0.987525, 1.001845]; partition 1.010320 [1.004084, 1.016603];
                  family range 0.9980 to 1.0231; tail8 alone -0.016266 [-0.024617, -0.009120]
residual|d_answer: frozen 0.893759 [0.480693, 1.153462]; partition 0.903529 [0.509294, 1.154148];
                  family range -0.3904 to 1.3355; tail8 alone -0.009770
```

The band's two readings are carried for each block, `additive` (the whole 95% interval inside
[0.8, 1.2]) and `mean_in_band` (the point inside): on the frozen sum `mean|d_push` is not additive and
its point is in band, `mean|d_answer` is neither, `residual|d_follow` is additive on both readings and
`residual|d_answer` is not additive with its point in band. On the partition sum `mean|d_push` is
neither, `mean|d_answer` has its point in band, `residual|d_follow` is additive on both readings and
`residual|d_answer` has its point in band.

The eight per-family values are in the JSON. The push's frozen sum spreads from 0.812592
(`s3-confirmation-05`) to 1.680251 (`s3-confirmation-06`); its partition sum spreads from 0.480211
(`s3-confirmation-07`) to 1.449380 (`s3-confirmation-06`). The two contexts, each over its four
rotations:

| object, readout | context | frozen | partition | tail8 share |
|---|---|---:|---:|---:|
| `mean`, `d_push` | strict | 1.041267 [0.814880, 1.375220] | 0.768303 [0.510868, 1.168639] | 0.272963 |
| `mean`, `d_push` | blind | 1.140853 [0.940678, 1.423895] | 0.748771 [0.622743, 0.917674] | 0.392082 |
| `mean`, `d_answer` | strict | 2.408510 [0.688318, 4.865036] | 1.664939 [0.426417, 3.676801] | 0.743572 |
| `mean`, `d_answer` | blind | 0.385995 [0.338593, 0.434829] | 0.318173 [0.281400, 0.356399] | 0.067823 |
| `residual`, `d_follow` | strict | 1.000336 [0.981895, 1.016919] | 1.016207 [1.005654, 1.027817] | -0.015871 |
| `residual`, `d_follow` | blind | 0.987772 [0.974981, 1.001647] | 1.004433 [0.998694, 1.010365] | -0.016661 |
| `residual`, `d_answer` | strict | 0.708835 [-0.075052, 1.153886] | 0.719114 [-0.032198, 1.159220] | -0.010279 |
| `residual`, `d_answer` | blind | 1.078682 [0.967050, 1.263174] | 1.087943 [0.997928, 1.259921] | -0.009261 |

The frozen sum is inflated by the carrier and the partition sum is not: for the push the double-counted
cells are worth a third of the total, and for the sender-specific object they are worth nothing
(`-0.016`, an interval excluding zero on the other side). What the number does not measure: A1's own
verdict uses the frozen sum, so the push reads *less* additive than the grid it was measured on can
justify — under a perfectly additive push carried at `tail8` the frozen sum reads 4/3 = 1.333 and the
partition sum reads exactly 1.00, which is the planted case `reader_paths/post/test_partition_additivity.py`
asserts.

## 3. Reproduction, and what it was computed from

```
$ .venv-s3/bin/python reader_paths/post/test_partition_additivity.py
67 checks, 0 failed
all checks passed                                                                  # exit 0

$ .venv-s3/bin/python reader_paths/post/partition_additivity.py \
      --operation reader_paths/operations/c2c-s4-20260921-085959 \
      --out reader_paths/reports/PARTITION_A1.json --draws 50000 --seed 2026091705
wrote reader_paths/reports/PARTITION_A1.json                                       # exit 0
```

The script asserts the four `frozen` ratios against `ANALYSIS.json`'s `A1.ratio[label].mean` to 1e-9 and
exits non-zero when they disagree; on this operation all four match with an absolute error of 0.0
(`mean|d_push` 1.0910599564013896, `mean|d_answer` 1.3972528220808251, `residual|d_follow`
0.9940542089873703, `residual|d_answer` 0.8937588111442176). Provenance, all recorded in the JSON:
`records_sha256` `dcbebbf7ed627d99…` (`retrieved/map/cells.jsonl.gz`, 192 `total` rows, 43,008 `removal`
rows, 32 units, 8 families, no duplicate keys), `analysis_sha256` `2d095d563f208072…`, `script_sha256`
`f45057d2396090f5…`, `post_hoc: true`, `revision: 6`, the grid read from `reader_paths/grid.py` itself
(224 / 168 / 56 cells per unit-context, verified on the rows).

## 4. What is and is not supported

**Supported:** the push's decomposition over cells is sub-additive and varies widely across families —
its partition sum is 0.759 with a family spread of 0.48 to 1.45, against a frozen sum of 1.091; the
sender-specific decomposition is additive to one percent (partition 1.010, family range 0.998 to 1.023).
**Not supported: "the removal is not additive".** The removal in S3 was the subtraction of a mean write,
an additive operation, and it was complete on both the letter and form endpoints with the margin
over-restored (`common_effect/REVISION_8.md`; S3's R1 and R2). The verdict branch `NOT_ADDITIVE`
(`finalize.py` `verdict_branch`) fires on the frozen A1 alone, before any carrier or map reading, and
says nothing about the removal — it is a statement about the cell decomposition of the push's write over
this grid.

## 5. What is and is not changed

**Changed: nothing that is frozen.** This file is new, and so are
`reader_paths/post/partition_additivity.py`, its test and `reader_paths/reports/PARTITION_A1.json`; no
source, no `LOG`/`ANALYSIS.json`/`VERIFICATION.json`, no report, no pin and no number of the frozen set
is edited. `COMPLETION.md` keeps its frozen verdict first, and `SYNTHESIS_20260921.md` sections 4.3 and
4.5 carry both readings from this revision on.

## 6. Consequences for the next grid

The next cell grid is a partition, or A1 is defined on the partition and the subset is reported beside
it. On this grid the two readings differ by a third of the total for the push and by nothing for the
sender-specific object, and the subset's share is the number that reconciles them; both are in
`PARTITION_A1.json` for any later reader that wants to subtract the eight doubly-counted cells without
re-running anything. A new `REVISION_*.md` in this directory is itself a frozen source under
`launch.py`'s `frozen_paths()`, so `CHECKS.json` must be regenerated by its owner before the next
allocation's freshness gate will pass — this revision changes no code and no artifact of the completed
run.
