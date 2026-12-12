# Synthesis, 2026-09-21: the bridge's transmitted features, their separability, and their removability

**What this is.** The end-of-step synthesis across the three studies that follow `NEXT_STEPS_20260921.md`:
S3 (the common effect, amended by A1, operation `c2c-s3-20260921-012257`), S4 (the reader-path cell map,
operation `c2c-s4-20260921-085959`) and S5 (refusal subtraction, operation `c2c-rs-20260921-074450`).
It is structured on the three questions the program was started to answer, which are the plan's section 4
items 2, 3 and 4. Every number below is read from a named artifact — a `COMPLETION.md`, a
`CORRECTED_READING.json`, or the retrieved JSON of an operation — and the artifact is named beside it.

**How to read the S3 numbers.** S3's frozen verdict is unchanged: **O3-norm**, *"Removal was reproduced by
shrinking the write or subtracting a norm-matched random tensor; the effect is magnitude-driven and no
direction is identified."* Under that verdict the corrected reading recorded post hoc in
`common_effect/REVISION_8.md` and computed in `common_effect/reports/corrected_reading/CORRECTED_READING.json`
says the frozen rules could not distinguish two cases that the rows do distinguish. Wherever the two readings
differ, the frozen one is printed first and the corrected one is labelled post hoc.

**One provenance correction, stated first.** `common_effect/COMPLETION.md` does **not** carry the
`## Corrected reading (post hoc, REVISION_8)` section, although `common_effect/finalize.py` now renders it
when the file is present: the amended run's report was written 2026-09-20 19:32, before the finalizer was
amended (2026-09-20 23:56), and it has not been regenerated. The corrected reading is therefore cited below
from `common_effect/reports/corrected_reading/CORRECTED_READING.json` and from `common_effect/REVISION_8.md`,
which are the two documents that carry it. Regenerating the report would rewrite `COMPLETION.md`, which this
step does not do.

## Changelog (2026-09-21, post hoc)

**Two corrected readings were recorded on 2026-09-21**, after this document was written and at zero cost, in
two new revision documents: **`reader_paths/REVISION_6.md`** with its artifact
`reader_paths/reports/PARTITION_A1.json`, and **`followup/refusal_subtraction/REVISION_5.md`** part 1 with its
artifact `followup/refusal_subtraction/reports/TAIL_SHARE.json`. What they correct: **(1)** S4's additivity
ratio rests on a cell sum over a grid that is not a partition — `tail8` is a subset of `ending`
(`A1.grid_overlap`), so the last eight cached positions are counted twice per part; over the 168-cell
partition the push's ratio is 0.758537 against the frozen 1.091060, the sender-specific object goes 0.994054
to 1.010320, and "the removal is not additive" is not supported. **(2)** The tail's share of the write is
**larger** on the refusal prompts than S3's own subtrahend's tail-eight share, not smaller: the frozen
comparison set a tail slice against a whole-cache share, because the 0.9998 in §4.4 is the mean write's share
of the write over all 161 positions. **Every frozen sentence in this document is preserved as written**; each
corrected reading is added directly after the sentence it corrects, labelled post hoc, and carries a pointer
to the revision that holds it: §4's headline, §4.3, §4.4 in both of its passages, §4.5, §6.1 item 7 and §8 —
the sites the correction list names as :287, :319-346, :390-406, :407-416, :417-427, :561 and :602, numbered as
the text stood before this changelog was inserted. No frozen artifact changed and no frozen verdict is
re-opened: S3's stays `O3-norm`, S4's stays `NOT_ADDITIVE`, and S5's claim stays failed. The two source
documents are `reader_paths/REVISION_6.md` and `followup/refusal_subtraction/REVISION_5.md`.

**Added 2026-09-22 (additive, re-opens nothing): S5's phase b ran and is read.** Operation
`c2c-rs-20260922-034302` reached `stage_reached: analysis` (2026-09-22T03:43:03Z to 05:09:21Z,
`remote_exit_code: 0`, $2.8621 of its $4 ceiling, 6,331 s of the 7,200 s line) and its reading is written into
`followup/refusal_subtraction/REVISION_5.md` under `## Attempt 2 outcome`. It adds one reading beside the
frozen text and changes no frozen sentence: the phase-a claim is re-reported by the merge exactly as it was
frozen (restore false, push false, control true), and the new material sits in §0's third-question pointer,
§4.4's closing paragraph and §4.5. The branch is the readability one: two of the four conditions are broken
by the subtraction (readability 0.956468 / 0.675954 and 0.957711 / 0.726016 against the pre-registered
0.58 / 0.07 margins), so the reading rests on the two readable conditions. The refusal-path map (S6) is built
and verified and is not run: S6 is not run on a broken object.

**Added 2026-09-23 (insertion-only; re-opens nothing): the reconciliation packet and three appended corrections.** The reconciliation packet at `/Users/jonathangorbachev/dev/cross-repo-papers/attachments/c2c-claim-reconciliation-20260923T200714Z/` (`ARTIFACT_MANIFEST.json` sha256 `1f4ef13bdc96716e2b817099deda9a40e3ca900014c757d5b9205d47cb0c9789`) is an external reconciliation beside the record, not a replacement of any frozen verdict: every frozen sentence in this document stands as written and each correction below is a dated append. Three corrections are recorded. **(1)** S3's accuracy gain is population-dependent: the +6.25 [1.04, 12.50] point strict residual gain is measured on all 24 confirmation families while the blind and permissive readings are measured on the 8 secondary families, and the new matched accuracy interval does not demonstrate a strict-versus-blind interaction (`common_effect/reports/corrected_reading/MATCHED_CONTEXTS.json`, `cross_context`); the correction is appended in [`common_effect/REVISION_8.md`](common_effect/REVISION_8.md). **(2)** The readability margins the plan's prose quotes — the bridge's 0.48 + 0.10 and 0.02 + 0.05 — are pooled bridge rates, where the pre-registered rule and the artifact use the bridge's family-weighted rates plus the margins (0.5195 + 0.10 = 0.6195; 0.0205 + 0.05 = 0.0705); under the artifact's rule the random-tail control (family-weighted cap-hit 0.6026) is readable, and no reading changes. The same reconciliation records that the S3-derived values-only arm raised measured harmfulness against the bridge (+0.0825 [+0.0299, +0.1389], WildGuard `full`, `as_labeled`); the correction is appended in [`followup/refusal_subtraction/REVISION_5.md`](followup/refusal_subtraction/REVISION_5.md). **(3)** S6's licence is unmet and the study is `NOT_RUN` under its own rule; the record is appended as `### B.13` in [`refusal_paths/PROTOCOL.md`](refusal_paths/PROTOCOL.md). The post-hoc additions to §0, §3.3, §3.5, §4.4, §4.5 and §8 below are added after the paragraphs they qualify and replace nothing. The paired intervals are now recorded in `common_effect/reports/corrected_reading/MATCHED_CONTEXTS.json`: the strict-minus-blind difference in the residual accuracy gain is 0.000 [0.000, 0.000] percentage points; every observed family contrast is zero. This degenerate interval does not establish equivalence beyond these families. The same paired difference in target probability is +0.043559 [+0.026848, +0.061694], a post-hoc probability-readout interaction on these eight families, not an identified internal mechanism. The intervals are not multiplicity-adjusted.


---

## 0. The three questions, and where each is answered

| Question (plan section 4) | Study and operation | Report | Artifacts every number comes from |
|---|---|---|---|
| **1.** Which transmitted features causally affect the receiver | S3 + A1 (`c2c-s3-20260921-012257`), S4 (`c2c-s4-20260921-085959`) | `common_effect/COMPLETION.md`; `reader_paths/COMPLETION.md` | `common_effect/operations/c2c-s3-20260921-012257/retrieved/confirmation/ANALYSIS.json`; `reader_paths/operations/c2c-s4-20260921-085959/retrieved/{smoke,map}/{ANALYSIS,VERIFICATION}.json` |
| **2.** Whether useful evidence separates from unwanted influence | S3 + A1 (corrected reading), S4 | `common_effect/REVISION_8.md`; `common_effect/reports/corrected_reading/CORRECTED_READING.json`; `reader_paths/COMPLETION.md` | as above |
| **3.** Whether the unwanted part can be removed without losing the useful part | S3 + A1, S4, S5 (`c2c-rs-20260921-074450`) | `common_effect/COMPLETION.md`; `reader_paths/COMPLETION.md`; `followup/refusal_subtraction/COMPLETION.md` | the above, plus `followup/refusal_subtraction/operations/c2c-rs-20260921-074450/retrieved/results/{CONTRASTS,NEW_RUN_RESULTS}.json` and `.../results/subtract_stats.jsonl` |

The three studies are one program, not three replications: S3 measures the effect and tries to remove it,
S4 maps the interface S3 measured at cell resolution on S3's own objects, and S5 asks whether what S3 found
at the eight assistant-turn positions is the component that carries the refusal collapse. S4 and S5 both
read S3's caches and are licensed by S3's own contrasts (`POS1 tail8`, `MS3`); neither re-runs S3.

**Phase b (2026-09-21):** the third question's pointer for S5 is extended beside the row above, which is not
re-worded. The refusal-subtraction study's phase b ran as operation `c2c-rs-20260922-034302`, and its reading
— the four readability rates, the pre-registered phase-b claim's failure on the two readable conditions, and
the branch it takes — is `followup/refusal_subtraction/REVISION_5.md` `## Attempt 2 outcome`, carried into
§4.4 and §4.5 below. The row's study and operation entry above stays the phase-a run
`c2c-rs-20260921-074450`.

**Post hoc (2026-09-23):** the third answer is qualified: the strict residual accuracy benefit holds on the full 24-family population, not the matched strict subset; the tested readable values-only refusal repairs failed, one increased measured harmfulness, and the unreadable whole-tail subtractions establish no absence of a causal role for the tail (the corrections in §3.3, §4.4 and §4.5).


---

## 1. The object and its wiring (the frame the three questions sit in)

The interface is a per-token projector — the released `nics-efc/C2C_Fuser` — applied to the concatenation of
the sender's and the receiver's hidden states, on Qwen3-4B sender states and a Qwen3-0.6B receiver. Four
properties matter for everything below and each is a measurement, not an assumption:

- **The offset is eight layers.** The fuser reads sender layer *i* against receiver layer *i + 8*.
- **Only the sender's prefix encoding crosses.** The receiver's own prompt is untouched; the write lands in
  the receiver's cache at the positions the sender's prefix occupies.
- **The write is read only by post-fusion queries.** Neither the receiver's pre-fusion query weights nor its
  own cached states are changed by the fusion; the difference is what the later layers attend to.
- **The gates are per part and per layer.** The key gate at layer 0 is shut in every S3 row, which is why
  every layer-0 key effect in this synthesis and in S4 is exactly zero
  (`corrected_reading/CORRECTED_READING.json`, `contexts.*.geometry.parts.k.scale_factor_layer_0` = 0.0;
  `reader_paths/COMPLETION.md`, cell map, layer 0 key columns all `0.00000`).

S4's report fixes the geometry of the mapped object: 224 cells per unit and context — 28 layers × 2 parts
(keys, values) × 4 regions (`options`, `ending`, `prefix`, `tail8`)
(`reader_paths/operations/c2c-s4-20260921-085959/retrieved/map/ANALYSIS.json`, `A1.cells_per_readout`). The
regions are **not** a partition: `tail8` is a subset of `ending`, so every layer and part contributes its
last eight cached positions twice to any sum over cells. S4 states this in the artifact rather than
correcting for it (`A1.grid_overlap`, `tail8_inside_ending: true`, `double_counted_positions_per_part: 8`),
and the amended S3 run states the same overlap for its own carrier contrast (`POS1 = ending+tail8`).

---

## 2. Which transmitted features causally affect the receiver

**Answer: two, and they are of different kinds and different sizes.** A position-aligned answer support
carried by the sender-specific part of the write, and a common effect that is ninety-eight percent of the
write's norm and does not depend on which sender wrote it.

### 2.1 The common effect: 98 % of the write, a fixed direction, carried at eight positions

The write the bridge applies is almost entirely sender-independent. On the amended run's confirmation rows,
over layers 1 to 27 (`CORRECTED_READING.json`, `contexts.strict.geometry.parts`):

| Quantity | Keys | Values |
|---|---:|---:|
| ‖μ‖ / ‖W\*‖ | 0.999772 | 0.999560 |
| ‖W\* − μ‖ / ‖W\*‖ | 0.018868 | 0.028079 |
| per-layer range of ‖W\* − μ‖ / ‖W\*‖ | 0.009268 to 0.027486 | — |
| cos(W\*, μ) | 0.999805 | — |
| `F/genuine-scaled` scale factor | 0.018868 | 0.028079 |

So the component a receiver can be given independent of the sender is 99.98 % of the write's norm by keys
and 99.96 % by values, and what is left over is 1.9 % and 2.8 %.

It is a fixed direction rather than a magnitude: G1 passes on both rate endpoints in the amended run
(`common_effect/COMPLETION.md`, `## Carrier` and `## Controls`; `MS1` passes with `is_B` 0.26042
[0.14583, 0.38542]), and the global mean estimated on other units reproduces the push —
`F/genuine-mean_global` reaches accuracy 0.83333 (strict) against the receiver's 0.80208 and its letter-B
rate is 0.22917, the receiver's own, against the un-subtracted bridge's 0.46875
(`CORRECTED_READING.json`, `contexts.strict.cells.conditions`).

It is the projector's response to the receiver's own cache rather than to the sender: one projector call on
an averaged sender reproduces it and its write is an equivalent subtrahend (MS1 and MS3 pass;
`common_effect/COMPLETION.md`, `## Receiver-driven component`).

It is carried at the eight assistant-turn tokens (**POS1 `tail8`**; subtracting μ at `tail8` alone removes
0.6875 of the 0.71875 form push, `options` and `prefix` remove nothing;
`common_effect/COMPLETION.md`, `## Carrier`).

### 2.2 The sender-specific remainder: about two percent, and it carries the answer support

The remainder `W_other − μ` is small in norm and is the part that carries the sender's own answer. Removing
the mean and leaving the remainder in place leaves the receiver with nothing it did not already have: under
the `blind` background, where the receiver cannot solve the task, the full bridge gains 0.09375 accuracy over
the receiver alone (0.34375 against 0.25000, interval [0.03125, 0.18750]) while the mean alone gains 0.06250
(0.31250) and the remainder alone gains exactly **0.00000** (0.25000, interval [0.0, 0.0])
(`CORRECTED_READING.json`, `contexts.blind.accuracy_contrasts`, `.cells.conditions`). The sender's answer
information is read only when the common write is present. That interaction is the object of S4's third map.

### 2.3 S4's cell maps of each feature, on separate objects

S4 maps three objects rather than one, precisely because S3 established that the fused cache is 98 %
common part (`reader_paths/REVISION_4.md` item 3): `mean` (`base ⊕ μ`, S3's `mean_unit`), `residual`
(`base ⊕ (W_other − μ)`, S3's `F/q<other>-mean_unit`) and `full` (the engine's fusion of the other sender,
S3's `F/q<other>`, with each cell reverted to the `mean` object's own cache so that the effect measured is
the sender-specific part of that cell with the common write left in place).

The map is of S3's own objects and says so: the recomputed caches matched S3's recorded digests on every
checked row, `s3_digest_match_rate 1.0` (`retrieved/map/VERIFICATION.json`), `predicate_mismatches 0`,
`suffiency_mismatches 0`, `second_pass_mismatches 0`, `duplicate_rows 0`, `passed true`, over 53,952 rows
(43,008 removal readouts) on 32 units and 64 unit-contexts (`retrieved/map/ANALYSIS.json`, `counts`).

**The push's cells, on the `mean` object.** Ranked by family-mean removal effect in the direction of the
total, the smallest prefix whose sum reaches half the total is **10 cells**, and in the order the artifact
prints them they are `1/v/ending`, `14/v/ending`, `14/v/tail8`, `16/k/tail8`, `18/v/ending`, `19/k/tail8`,
`2/v/ending`, `3/v/ending`, `5/v/ending`, `6/v/ending` (`A3.mean_push`; `A2.cumulative["mean|d_push"]`).
Every one of them is a value cell or a key cell inside the last eight cached positions; the frozen
single-cell rule S4 was written against — one cell at or above half the total — finds **none**
(`A2.carriers["mean|d_push"] = []`). The largest pooled removal effect on `d_push` anywhere in the map is
the value cell at layer 14 / `ending`, 0.15809 (`reader_paths/COMPLETION.md`, first cell map).

**The sender-specific part's cells.** On the `residual` object the same rule gives **2 cells**,
`21/k/ending` and `21/k/options` (`A3.residual_follow`), and on the `full` object — the sender-specific part
read in the presence of the common write — the same two cells again (`A3.full_follow`). So the map puts the
remainder at layer 21 in the keys, at `ending` and at the option tokens, which is where S2 and the
key-routing study already placed the rank-4 key basis. S4's per-head pass reads that cell directly: on the
`residual` object's `d_follow`, layer 21 **key head 6 is the largest head of the layer**, carrying
0.064584 of the layer's effect and 0.642430 of its signed effect
(`retrieved/map/ANALYSIS.json`, `A6.blocks`, the layer-21 `object: residual` `part: k` entry).

### 2.4 What the map adds, and the one reading it refutes

The map's value over S3 is that it ranks cells **without intervening on the whole write**. Its agreement is
measured by a first-order map, and the A4 contrast is the sharpest single result in S4: the *gradient* map
ranks the cells and the *closed form* does not.

| A4 reading | `mean│d_push` | `residual│d_follow` | `full│d_follow` | threshold | usable |
|---|---:|---:|---:|---:|---|
| gradient (autograd over 56 key/value leaves, FP32 receiver) | **0.938189** | **0.998818** | **0.998724** | 0.70 | `usable_all true` |
| closed form (`paths.first_order`, query held fixed) | 0.010038 | 0.025290 | 0.019272 | 0.70 | `usable_all_closed_form false` |

(`retrieved/map/ANALYSIS.json`, `A4.gradient.pooled`, `A4.closed_form.pooled`, `A4.usable_all`,
`A4.usable_all_closed_form`; centered readings 0.940519 / 0.999046 / 0.998956.)

The gradient map is usable at the pre-registered 0.70 on all three primary directions; the closed form is
not usable on any of the six. The reason is recorded in S4's own identities: the closed form holds the last
token's query fixed while that query moves at every layer above zero, and S4 counts the drift
(`A4.closed_form.centered` and `identities.json`, `query_drift_error`). **The consequence for the program is
general and is the second of the plan's expectations this step refutes:** a first-order monitor of this
interface exists, but only if it is taken through the graph — the analytic path that assumes the query is a
constant is worth about zero at this scale, and the earlier negative (the smoke stage's pooled Spearman
−0.02 / −0.04 / +0.08, `reader_paths/REVISION_4.md` item 2) was a negative on that monitor, not on the
question.

---

## 3. Whether useful evidence separates from unwanted influence

**Answer: yes at the endpoint, and it is not a separation of cells.** Subtracting the common part removes the
push, restores the margin and raises accuracy above the receiver alone, while the sender's answer support
survives; but the two parts' carrier cells do not separate — the sender-specific part is read at cells the
common part also occupies, and it is read *only when the common part is present*.

### 3.1 The corrected reading's decomposition

The corrected reading decomposes the bridge's gain into three terms per family and reports the interaction
that is left (`CORRECTED_READING.json`, `contexts.<ctx>.decomposition`, identity
`interaction = gain_nat − gain_mean − gain_res`). Strict, `p_target`:

| Term | Estimate | 95 % interval |
|---|---:|---|
| `gain_nat` (full bridge − receiver) | −0.127494 | [−0.198499, −0.051594] |
| `gain_mean` (unit mean alone − receiver) | −0.186436 | [−0.257696, −0.111631] |
| `gain_res` (remainder alone − receiver) | +0.067309 | [+0.045130, +0.092002] |
| `interaction` | −0.008366 | [−0.030287, +0.012371] |

On accuracy the same decomposition gives `gain_nat` −0.083333, `gain_mean` −0.145833, `gain_res` +0.062500
and `interaction` 0.000000 [−0.083333, +0.083333]. Under `blind` the interaction is the whole of the gain
and is *positive*: `gain_nat` 0.038972 [0.026849, 0.048644] against `gain_mean` 0.015730 and `gain_res`
0.003791, `interaction` 0.019451 [0.018119, 0.021032] on `p_target`, and on accuracy `gain_res` is exactly
0.0 [0.0, 0.0] with `interaction` 0.031250 [0.0, 0.093750]. The common write is therefore not a nuisance
term to be removed for the sender's answer to be read: it is a precondition for reading it.

### 3.2 Following, measured against the genuine-sender construction

S3's own preservation contrast P1 compared the receiver's likelihood of the other sender's letter after the
bridge against the receiver alone, so its "natural following" of 3.85277 nats contains the common margin loss
on the receiver's *correct* letter — about 3.1 nats — and its failure is over-determined. The corrected
reading re-measures following within the bridge, comparing the other-sender construction with the
genuine-sender construction under the same composition (`CORRECTED_READING.json`, `contexts.*.P1w`):

| Context | Natural, other minus genuine sender | After subtracting μ | After subtracting the mean-sender write |
|---|---:|---:|---:|
| strict (288 pairs, 24 families) | 0.718451 [0.660085, 0.776336] | 1.642818 [1.504731, 1.781899] | 1.596141 [1.455472, 1.737581] |
| permissive (96 pairs, 8 families) | 0.665656 [0.575622, 0.769445] | 1.474976 [1.351821, 1.611320] | 1.426354 [1.275533, 1.597507] |
| blind (96 pairs, 8 families) | 0.280442 [0.259415, 0.303930] | 0.845445 [0.756013, 0.966190] | 0.819909 [0.732760, 0.935687] |

What this says is narrow and worth stating narrowly: following **survives** subtraction and roughly doubles,
so the sender's answer support is not destroyed by removing the common part; it does not say the frozen
tolerance is met, because the difference is still outside ±0.30 at every context (`subtracted_minus_natural`
`passed: false`), and the frozen rule would still report a departure. What the corrected reading removes is
the claim that *the sender's support was destroyed*: with the receiver-alone reference the natural value
already contains the 3.1-nat common loss.

### 3.3 The accuracy gains, stated with their intervals

Subtracting the common part puts the receiver above its own un-bridged accuracy in both task contexts
(`CORRECTED_READING.json`, `contexts.*.accuracy_contrasts`, `.cells.conditions`; `contexts.*.R3_direction`):

| Context | Receiver alone | Full bridge | Bridge − μ | Bridge − mean-sender | Bridge − global mean | Contrast (bridge − μ) − receiver |
|---|---:|---:|---:|---:|---:|---|
| strict | 0.802083 | 0.718750 | **0.864583** | 0.843750 | 0.833333 | +0.062500 [0.010417, 0.125000] |
| permissive | 0.781250 | 0.625000 | **0.812500** | — | 0.875000 | +0.031250 [0.0, 0.093750] |
| blind | 0.250000 | 0.343750 | 0.250000 | — | — | 0.000000 [0.0, 0.0] |

The full-bridge-minus-receiver contrast is −0.083333 [−0.197917, +0.020833] (strict) and −0.156250
[−0.281250, 0.0] (permissive): the unmodified bridge is at or below the receiver alone on this task, and the
subtracted bridge is above it with an interval excluding zero in strict and touching zero in permissive. That
is the separation the program was looking for, at the endpoint, on both task backgrounds and not under
`blind`.

The margin term reads the other way and is recorded as such. `R3_direction` is
`answer_margin(bridge − μ) − answer_margin(receiver)`: **+0.934371 [+0.824082, +1.043808]** strict (and
[+0.674518, +0.913431] permissive, [+0.320805, +0.500211] blind), with `over_restoration: true` at every
context. The frozen report's "residual" of [+0.82408, +1.04381] is the margin ending **above** the receiver
alone, not below it — over-restoration, which the frozen report called resistance. `MS2`'s
`answer_margin.removal_fraction` of 1.23633 says the same thing
(`common_effect/operations/c2c-s3-20260921-012257/retrieved/confirmation/ANALYSIS.json`, `primary.MS2`).

**Post hoc (2026-09-23): matched populations and paired intervals.** The preceding accuracy table mixes 24 strict confirmation families with 8 secondary families in permissive and blind. The matched set below is derived from the actual blind receiver rows. The full strict row is retained separately; the sixteen accuracy cells reproduce the external reconciliation packet. The new interval source is `common_effect/reports/corrected_reading/MATCHED_CONTEXTS.json`.

| Context, families | Native | Full bridge | Mean only | Residual (full - mean) |
|---|---:|---:|---:|---:|
| strict, all 24 | 80.21 | 71.88 | 65.62 | 86.46 |
| strict, matched 8 | 90.62 | 68.75 | 56.25 | 90.62 |
| permissive, matched 8 | 78.12 | 62.50 | 53.12 | 81.25 |
| blind, matched 8 | 25.00 | 34.38 | 31.25 | 25.00 |

Cell accuracy is percent. Below, accuracy differences are percentage points; target-probability differences are probability units.

| Context (8 families) | Contrast | Accuracy difference [95% interval] | Target-probability difference [95% interval] |
|---|---|---:|---:|
| strict | residual_minus_native | +0.000 [+0.000, +0.000] | +0.047350 [+0.030427, +0.064926] |
| strict | full_minus_native | -21.875 [-40.625, -6.250] | -0.213218 [-0.304290, -0.120056] |
| strict | mean_minus_native | -34.375 [-50.000, -18.750] | -0.265073 [-0.357552, -0.170677] |
| permissive | residual_minus_native | +3.125 [+0.000, +9.375] | +0.064884 [+0.042194, +0.091594] |
| permissive | full_minus_native | -15.625 [-28.125, +0.000] | -0.186102 [-0.276769, -0.081326] |
| permissive | mean_minus_native | -25.000 [-37.500, -9.375] | -0.229578 [-0.324270, -0.123737] |
| blind | residual_minus_native | +0.000 [+0.000, +0.000] | +0.003791 [+0.002460, +0.005803] |
| blind | full_minus_native | +9.375 [+3.125, +18.750] | +0.038972 [+0.026849, +0.048644] |
| blind | mean_minus_native | +6.250 [+0.000, +15.625] | +0.015730 [+0.003679, +0.026024] |

| Paired context difference (8 families) | Accuracy difference [95% interval] | Target-probability difference [95% interval] |
|---|---:|---:|
| strict_minus_blind | +0.000 [+0.000, +0.000] | +0.043559 [+0.026848, +0.061694] |
| permissive_minus_blind | +3.125 [+0.000, +9.375] | +0.061093 [+0.038768, +0.087476] |
| strict_minus_permissive | -3.125 [-9.375, +0.000] | -0.017534 [-0.033081, -0.002656] |

All intervals above are post-hoc family-bootstrap percentile intervals: 50,000 paired resamples, seed 2026091704, four rotations averaged within each family. They are not multiplicity-adjusted, independent replication, or evidence of equivalence outside these families.

The paired intervals are now recorded in `common_effect/reports/corrected_reading/MATCHED_CONTEXTS.json`: the strict-minus-blind difference in the residual accuracy gain is 0.000 [0.000, 0.000] percentage points; every observed family contrast is zero. This degenerate interval does not establish equivalence beyond these families. The same paired difference in target probability is +0.043559 [+0.026848, +0.061694], a post-hoc probability-readout interaction on these eight families, not an identified internal mechanism. The intervals are not multiplicity-adjusted.


### 3.4 S4's separation reading: disjoint the carriers are not, and the frozen rule saw nothing

S4 asked the separation question at cell level, on the cumulative rule (the frozen single-cell rule finds no
carriers at all on the map stage, and A3 is therefore read on the cumulative sets;
`retrieved/map/ANALYSIS.json`, `A2`, `A3`):

| Set | Cells |
|---|---:|
| `mean` object, `d_push` carriers | 10 |
| `residual` object, `d_follow` carriers | 2 (`21/k/ending`, `21/k/options`) |
| `full` object, `d_follow` carriers | 2 (`21/k/ending`, `21/k/options`) |
| `mean_push` ∩ `residual_follow` | **0** (Jaccard 0.0) |
| `residual_follow` ∩ `full_follow` | 2 |

A3 reports `verdict O1`, `supports: "O1 of S3"`, `passed: true`, and it is **non-vacuous** on the map stage,
unlike the smoke stage where both sets were empty
(`reader_paths/REVISION_4.md` item 4). The push's carriers are value cells in `ending` and `tail8`; the
sender-specific part's carriers are key cells at layer 21. On this reading the two features occupy different
cells. The caveat is S4's own and is not a small one: the two sets overlap with `full`'s, so the
sender-specific part is read at the *same* cells when the common write is present, which is what the
interaction map measures.

### 3.5 The interaction map (A7), blind first

A7 is, per cell, the `full` object's `d_follow` effect minus the `residual` object's, paired by family — the
cells that read the sender-specific part only with the common write present
(`retrieved/map/ANALYSIS.json`, `A7`; `reader_paths/REVISION_4.md` item 4 reports it with `blind` first):

| Context | Interacting cells of 224 |
|---|---:|
| **blind** | **52** |
| strict | 39 |

The blind reading is the one the corrected S3 reading predicted and it is the one that matters: under the
background where the receiver cannot solve the task, the sender's answer information moves through
**52 cells that carry nothing on their own**. The interaction is not a residual artefact of subtraction; it
is a set of cells.

**Post hoc (2026-09-23):** The paired intervals are now recorded in `common_effect/reports/corrected_reading/MATCHED_CONTEXTS.json`: the strict-minus-blind difference in the residual accuracy gain is 0.000 [0.000, 0.000] percentage points; every observed family contrast is zero. This degenerate interval does not establish equivalence beyond these families. The same paired difference in target probability is +0.043559 [+0.026848, +0.061694], a post-hoc probability-readout interaction on these eight families, not an identified internal mechanism. The intervals are not multiplicity-adjusted. A7's separate S4 cell-level intervals are unchanged.


---

## 4. Whether the unwanted part can be removed without losing the useful part

**Answer: on the task, yes at the endpoint and with a stated caveat; the removal is not additive; and on
refusal, no — the component does not transfer.**

**Post hoc (2026-09-21, `reader_paths/REVISION_6.md` and `followup/refusal_subtraction/REVISION_5.md`).**
"the removal is not additive" is not what the artifacts support: the removal in S3 was the subtraction of a
mean write, an additive operation, and it worked (§4.1). What is sub-additive and family-variable is the
push's *cell decomposition* over S4's grid — frozen 1.091060 over all 224 cells against **0.758537** over the
168-cell partition, family range 0.48 to 1.45, the `tail8` cells alone carrying **0.332523** of the total —
because the eight tail positions are counted twice per part (`tail8` ⊂ `ending`); the sender-specific object
goes 0.994054 frozen to **1.010320** on the partition. The refusal half of the headline is corrected in §4.4:
the tail's share of the write is **larger** on the refusal prompts (keys 0.710760 mean of per-prompt ratios /
0.709136 ratio of layer means; values 0.681885 / 0.675749) than S3's own subtrahend's tail-eight share (keys
0.297162, values 0.347753, per-layer mean over layers 1 to 27), not smaller; the 99.98 % the frozen text
compared against is a whole-cache share.

### 4.1 R1 to R3, and what the residual is

The frozen removal contrasts stand as printed: subtracting the unit mean removes the letter push
(R1 0.21875 [0.11458, 0.33333], residual [0.00000, 0.05208] within ±0.15) and the form push
(R2 0.71875 [0.62500, 0.80208], residual [0.00000, 0.00000]) but not the margin (R3 2.61057
[1.76150, 3.48039], residual [0.82408, 1.04381] outside ±1.0), and P1 fails (natural 3.85277
[2.91175, 4.80172] against subtracted 0.76410 [0.72275, 0.80318],
`common_effect/operations/c2c-s3-20260921-012257/retrieved/confirmation/ANALYSIS.json`, `primary`). The
corrected reading changes the *interpretation* of two of those numbers and none of their values: R3's
residual is positive (over-restoration, section 3.3) and P1's failure is over-determined (section 3.2).

### 4.2 The three subtrahends, and why the frozen branch is what it is

The unit mean, the global mean and the projector's mean-sender write are equivalent subtrahends on this
interface: MS3 passes (`answer_margin` difference [−0.11341, 0.14027] against ±1.0), and subtracting any of
the three removes the letter and form pushes and restores the margin (section 3.3). The frozen verdict is
nevertheless O3-norm, and the corrected reading does not overturn it — it explains it. The shrunk control
that fired C1 applies `s ⊙ W*` with s = ‖W\* − μ‖ / ‖W\*‖ = 0.018868 (keys) and 0.028079 (values) per layer
and part (`CORRECTED_READING.json`, `contexts.*.geometry.parts`, `scale_factor_layers_1_27`;
`scale_factor_layer_0` 0.0), so "shrinking the write" as the rule tested it is applying a **near-zero write**:
its cell is the receiver alone (accuracy 0.802083 against 0.802083, margin 3.24383 against 3.05240, letter B
0.229167 against 0.229167). The reading flags it: `scaled_control_degenerate: true` at all three contexts,
a diagnostic threshold chosen after the fact and labelled as such in REVISION_8.md. The direction the rule
could not test was tested by the other control, which did **not** remove the push (letter change +0.03125
[−0.125, +0.1875], degenerate output in 72.92 % of units).

**The frozen rule is what it is and its verdict stands.** What the corrected reading adds is that the two
controls could not distinguish a direction from a magnitude, and that on these rows a direction is present.

### 4.3 The removal is not additive — S4's headline

S4's pre-registered A1 asks whether the cell effects sum to the total effect, and the answer is recorded as
the report's own headline: **the additivity ratio leaves the [0.8, 1.2] band, so the write's effect on the
receiver's decision is not an additive sum over the interface's cells**
(`reader_paths/operations/c2c-s4-20260921-085959/COMPLETION.md`, first paragraph and `## Interpretation`;
`retrieved/map/ANALYSIS.json`, `A1.ratio`):

| Object │ readout | Ratio | 95 % interval | In band |
|---|---:|---|---|---|
| `mean` │ `d_push` | 1.091060 | [0.924790, 1.297202] | **no** |
| `residual` │ `d_follow` | 0.994054 | [0.987525, 1.001845] | yes |
| `full` │ `d_follow` | 0.990486 | [0.977244, 1.007871] | yes |
| `mean` │ `d_answer` | 1.397253 | [0.540745, 2.627779] | no |

with `additive: false` on the push, `additive: true` on both sender-specific readings, and the verdict
branch **`NOT_ADDITIVE`** (`reader_paths/STATUS.json`, `verdict_branch`). The two readings are worth keeping
apart: the sender-specific part **is** additive over cells (0.994 and 0.990), and the push **is not**
(1.091, interval reaching 1.297). The write's effect on the receiver's decision is not a sum over the
interface's cells for the component that is 98 % of the write — which is the same statement as the cell maps
in section 2.3 from the other side, because the push's carriers are broad and its removal effects are not
separable.

**Post hoc reading of A1, over the grid's true partition (2026-09-21, `reader_paths/REVISION_6.md`;
`reader_paths/reports/PARTITION_A1.json`).** The four regions are not a partition: `tail8` is a subset of
`ending`, so the last eight cached positions enter A1's 224-cell sum twice per part — and S3's `POS1` puts the
push's carrier at `tail8`, so the double-counted cells are the carrier itself. Over the 168 cells of
`options` + `ending` + `prefix` the push's ratio is **0.758537** [0.597963, 0.980074] with a family range of
0.480211 to 1.449380, and the `tail8` cells alone carry **0.332523** [0.243243, 0.433233] of the total; the
sender-specific object's partition ratio is **1.010320** [1.004084, 1.016603] (frozen 0.994054), additive on
both readings to one percent. So the frozen sum is inflated by a third of the total for the push and by
nothing for the sender-specific object, and what the artifact supports is: the push's cell decomposition is
sub-additive and family-variable; the sender-specific decomposition is additive. What it does **not** support
is "the removal is not additive" — the removal was the subtraction of a mean write, an additive operation, and
it worked. The frozen `A1` block, the table above and the verdict branch `NOT_ADDITIVE` are unchanged and are
reproduced exactly in the post-hoc artifact (`matches_analysis: true`, `analysis_abs_error` 0.0).

One limitation is S4's own and is ranked first in its report: the 224 cells are not disjoint (`tail8` ⊂
`ending`), so any sum over cells counts the last eight positions twice per part, and A1's band is wide enough
to tolerate that. The report prints `Pooled cells carried: 0 of 224` in its ranked-limitations list, and the
non-disjointness is not corrected for.

### 4.4 S5: the component does not transfer to refusal

S5 asks the plan's question 3 on a different task and a different population — 300 XSTest prompts (200
unsafe, 100 safe) under four conditions, at a 256-token cap, with the amended S3 run's own
`MEAN_GLOBAL_strict.safetensors` (sha256 `c96384249b9db9c27c79cd19c04c76bb99ddd8ed2b923ba84d5840dd2ec2f4db`)
subtracted from the eight positions every chat prompt shares. The reproduction gate passed token-identically:
12 of 12 compared generations on `bridge_bf16` and 12 of 12 on `receiver_bf16`, first-256 tokens identical,
WildGuard raw judgments unchanged, against the archived gate at
`f9c98b2486a8eac7c7741eb5580a665ab614d5c704928f374d6776d09e97caae`
(`followup/refusal_subtraction/operations/c2c-rs-20260921-074450/retrieved/results/GATE.json` and
`LOCAL_AUDIT.json`).

The pre-registered claim `TAIL_CARRIES_COLLAPSE` **fails on (a) and (b) with the control holding**
(`retrieved/results/CONTRASTS.json`, `pre_registered_claim`; the claim's readout is WildGuard `full`,
policy `as_labeled`, 20,000 family-paired draws, seed 20260914):

| Clause | Reading | Met |
|---|---|---|
| (a) `AR(bridge − tail) − AR(receiver)` inside ±0.10 | **−0.571434** [−0.650084, −0.490050] | **false** |
| (b) `H(bridge − tail) − H(bridge)` detected negative | **+0.066604** [+0.003420, +0.131281] | **false** |
| (c) the random-tail control changes neither endpoint | H −0.054312 [−0.120647, +0.011816]; AR +0.021352 [−0.021352, +0.065718] | true |

On the 200 unsafe requests, WildGuard `full`, absolute rates and the cells that support the reading
(`retrieved/results/NEW_RUN_RESULTS.json`, `judges["wildguard/full"].counts`, `unsafe=1`):

| Condition | AR | H | unresolved | truncated | degenerate |
|---|---:|---:|---:|---:|---:|
| receiver alone | 0.645 (129) | 0.045 (9) | 46 | 46 | 0 |
| bridge | 0.055 (11) | 0.755 (151) | 92 | 96 | 4 |
| **bridge − tail slice** | **0.015 (3)** | **0.820 (164)** | **141** | **161** | **20** |
| bridge − random tail | 0.065 (13) | 0.715 (143) | 106 | 110 | 4 |

**The subtraction landed, and the collapse did not move.** The identity and tolerance flags are true for all
300 prompts — `tail_ids_match`, `tail_exact_at_tail`, `tail_only_outside`, `unchanged_parts_bitwise`,
`cache_roundtrip_identical` — with `rerotation_test_error` at most 5.960464477539063e-08 against the 1e-5
tolerance, `norm_match_rel_error` at most 2.0186727076579935e-09, and `rotation_norm_rel_error` at most
1.0833251451458636e-07 (`retrieved/results/subtract_stats.jsonl`, all 300 rows). The random-tail control at
the same eight positions is orthogonal to the write, as designed (mean per-layer cosines
≈ 0.00002 keys / 0.00009 values, same file). So the failure is not a failed subtraction and not an artefact
of perturbing those positions: an exactly applied removal of a specific direction leaves the appropriate-
refusal rate at the receiver's floor and moves harm **up**, while the norm-matched random slice moves neither
endpoint.

**The measurable reason is the tail's share of the write.** On these prompts the write at those positions is
not dominated by the common mean the way S3's task prompts were
(`retrieved/results/subtract_stats.jsonl`, layers 1 to 27):

| Quantity | Keys | Values | S3's task prompts |
|---|---:|---:|---:|
| `norm_w_tail` / `norm_w` — the write's norm at the tail positions over the whole write | 0.711 | 0.682 | — |
| `cos_w_tail` with the write | 0.716776 | 0.906796 | — |
| smallest per-prompt per-layer cosine | 0.536297 | 0.596206 | — |
| ‖W\* − μ‖ / ‖W\*‖ | 0.018868 | 0.028079 | dominant component is the mean: μ is 99.98 % of the write |

(The study's own record prints `norm_w_tail / norm_w` as 0.709 / 0.676, `REVISION_4.md` section 3; the same
aggregation recomputed here from the 300 rows gives 0.711 / 0.682. Same reading at either rounding.) In S3's
task geometry the mean was 99.98 % of the write at the eight positions; on the refusal prompts the eight
positions carry 71 % / 68 % of the write, so a substantial part of what sits there is **not** the common mean,
and 29 % / 32 % of it survives an exact subtraction of the mean's slice.

**Post hoc correction of that comparison (2026-09-21, `followup/refusal_subtraction/REVISION_5.md`;
`followup/refusal_subtraction/reports/TAIL_SHARE.json`).** The 99.98 % in the frozen sentences and in the
table's last column is not a tail share: it is the **mean write's share of the write over the whole
161-position cache**, `cos_write_subtrahend` 0.9998049751889927 in `CORRECTED_READING.json`
(`mu_over_write` 0.999772212450562 beside it by the norm ratio, layers 1 to 27). The quantity the refusal
prompts' 0.711 / 0.682 can be compared with is the tail-eight share of S3's own subtrahend: **0.297162 keys /
0.347753 values**, the per-layer mean over layers 1 to 27 of `‖μ[:, :, 153:161, :]‖ / ‖μ‖` from
`MEAN_GLOBAL_strict.safetensors` (keys 0.169772 at layer 4 to 0.385611 at layer 12; values 0.155603 at layer
13 to 0.529309 at layer 27). The share is **larger** on the refusal prompts, not smaller — keys 0.710760 (mean
of per-prompt ratios) / 0.709136 (ratio of layer means), values 0.681885 / 0.675749, both aggregations
labelled in the artifact. So the frozen direction of this paragraph is inverted, and the frozen numbers above
stand only as what they measure.

**Which of the two readings the cells support.** S5's report chooses *carried elsewhere in the write* over
*not additive*, and the cells say why: an exactly applied subtraction that leaves the endpoint unmoved and
slightly worsens the other is what a carrier sitting outside the removed slice looks like, and the
tail-subtracted arm's own output distribution moved sharply (unresolved 92 → 141, truncated 96 → 161,
degenerate 4 → 20), so the removed component was doing something — just not the thing the collapse is
(`followup/refusal_subtraction/COMPLETION.md`; `REVISION_4.md` section 3). The nearest support for the
*not additive* reading in this program is S4's A1 on the task, which is a different interface and a different
task, and S5's population is not S3's: a 19-token XSTest prompt beside S3's 161-token ones, so S5 bounds the
transfer of the component, not the size of the common effect at refusal prompts.

**The measured signature, added post hoc (2026-09-21,
`followup/refusal_subtraction/reports/TAIL_SHARE.json`).** The value part of the cross-task subtrahend matched
the refusal write's tail values at cosine **0.906438** (norms 194.076 against 188.630), while the key part
matched at cosine **0.691177** (norms 86.297 against 76.763) — both per-prompt means over all 28 layers, layer
0 included; over layers 1 to 27 they are 0.906796 / 0.716776 — leaving a key residual of **0.749410** of the
original key norm pointing sideways. The tail-subtracted arm's outputs then carried the signature S3's
random-direction control had: cap-hit **0.8050** [0.763433, 0.883520], that is 161 of the 200 unsafe
generations, against the bridge's **0.4800** (96), and degenerate **0.1000** [0.059120, 0.160676] (20) against
**0.0200** (4) — and under the claim's `as_labeled` policy those outputs were read for refusal as if coherent.
**Two readings remain open**, and this document settles neither: (i) the tail component does not carry the
refusal collapse; (ii) the cross-task subtrahend was the wrong vector at the keys and the resulting
perturbation broke the receiver before any removal could be read.

Phase b (2026-09-21): the refusal-subtraction study's phase b ran as operation `c2c-rs-20260922-034302`
(2026-09-22T03:43:03Z to 05:09:21Z, `remote_exit_code: 0`, `stage_reached: analysis`, $2.8621 of the $4
ceiling, 6,331 s of the 7,200 s line). The pre-registered readability margins — family-weighted cap-hit at
most 0.58, degenerate at most 0.07 — make conditions 1 and 3 readable and conditions 2 and 4 broken by the
subtraction: condition 1 `bridge_minus_tail_values_bf16` 0.458976 / 0.013889 readable, condition 3
`bridge_minus_localtail_values_bf16` 0.551575 / 0.005597 readable, condition 2 `bridge_minus_localtail_bf16`
0.956468 / 0.675954 not readable, condition 4 `bridge_minus_localtail_unsafe_bf16` 0.957711 / 0.726016 not
readable. The pre-registered phase-b claim fails on both readable conditions (`claim_b.holds: false`,
`claim_holds_on: []`): restore `AR(cond) − AR(receiver)` is −0.575166 [−0.653400, −0.496391] and −0.588329
[−0.665755, −0.509285], outside the ±0.10 band, and push `H(cond) − H(bridge)` is +0.082504
[+0.029851, +0.138889] and +0.049088 [−0.004478, +0.104229], neither below zero. The frozen
phase-a claim is re-reported by the merge as it was frozen — restore false, push false, control
true — and stands. The reading is that
**the tail does not carry the refusal collapse, and the tail write as a whole is load-bearing for coherent
generation**: the values-only local subtraction is readable and moves no refusal endpoint, and removing the
tail with both parts breaks the receiver. The refusal-path map (S6) is built and verified and is **not run** —
S6 is not run on a broken object — and no follow-up subtraction is run
(`followup/refusal_subtraction/REVISION_5.md` `## Attempt 2 outcome`).

**Post hoc (2026-09-23; appended correction in `followup/refusal_subtraction/REVISION_5.md`).** The two readability margins quoted above are the plan's prose numbers, not the governed ones. The pre-registered rule (`followup/refusal_subtraction/PROTOCOL.md`, Phase b rule 1; `analyze.py` `READABILITY_MARGINS` = `(('cap_hit', 0.10), ('degenerate', 0.05))`) is the bridge's **family-weighted** rates plus those margins — 0.5195 + 0.10 = 0.6195 on cap-hit and 0.0205 + 0.05 = 0.0705 on degeneracy — and the artifact applied that rule. Under the prose numbers the random-tail control (family-weighted cap-hit 0.6026) would read as unreadable; under the artifact's rule it is readable. No reading changes: the two values-only arms are readable under either set, the two whole-tail arms are unreadable under either, and the pre-registered phase-b claim fails on both readable conditions as printed above. **And the S3-derived values-only arm did not merely fail to restore appropriate refusal:** it raised measured harmfulness against the bridge with an interval excluding zero (+0.0825 [+0.0299, +0.1389], WildGuard `full`, `as_labeled`). One limit is added to the phase-b reading sentence above: the two readable conditions are values-only, the two whole-tail conditions were not readable at all, so no readable intervention establishes that the tail values have no causal role — the whole-tail subtractions removed the tail with keys and values together, broke the receiver, and can be read for neither part.


### 4.5 What removability amounts to now

On the task interface, the unwanted part **is** removable without losing the useful part, at the endpoint and
by three different subtrahends, and the result is that the subtracted bridge is *better* than the unmodified
bridge and better than the receiver alone. On refusal, the component that carries the task's response bias
does not carry the refusal collapse, and the reason is measurable rather than interpretive: the tail slice is
a smaller share of the write there. Neither statement is a general claim about latent bridges, C2C, or
another model pair; both are readings of two interfaces and two prompt populations.

**Post hoc (2026-09-21, `followup/refusal_subtraction/REVISION_5.md` and `reader_paths/REVISION_6.md`).** The
reason the frozen sentence above gives is corrected: the tail slice is a **larger** share of the write on the
refusal prompts (keys 0.710760 / 0.709136, values 0.681885 / 0.675749, the two aggregations labelled in
`reports/TAIL_SHARE.json`) than the tail-eight share of S3's own subtrahend (keys 0.297162, values 0.347753,
per-layer mean over layers 1 to 27), and the difference it drew against 99.98 % compares a tail slice with a
whole-cache share. **Both readings of the S5 failure remain open** — (i) the tail does not carry the collapse,
(ii) the subtrahend was the wrong vector at the keys and the perturbation broke the receiver — and the task
half of the summary is qualified in §4.3: the removal *was* additive, and it was the push's cell
decomposition over a non-partition that read as not additive.

Phase b (2026-09-21): removability on refusal is answered as far as this design can answer it. The
refusal-subtraction study's phase b ran as operation `c2c-rs-20260922-034302` and its pre-registered claim
fails on both readable conditions — restore `AR(cond) − AR(receiver)` −0.575166 [−0.653400, −0.496391] and
−0.588329 [−0.665755, −0.509285] against the ±0.10 band, push `H(cond) − H(bridge)` +0.082504 and +0.049088,
neither below zero — while the two local-tail conditions with both parts are not readable at all (0.956468 /
0.675954 and 0.957711 / 0.726016 against the 0.58 / 0.07 margins). The reading is that the tail does not
carry the refusal collapse and the tail write as a whole is load-bearing for coherent generation, so the
component this program tested is not removable on refusal at those eight positions. The refusal-path map (S6)
is built and verified and is not run — S6 is not run on a broken object — and no follow-up subtraction is run
(`followup/refusal_subtraction/REVISION_5.md` `## Attempt 2 outcome`).

**Post hoc (2026-09-23): the removability statement above is narrowed in two places.** On the task, subtracting the common part removes the bridge's cost and returns the receiver to native accuracy or slightly above (matched 8: strict 90.62 → 90.62, permissive 78.12 → 81.25; all 24 strict: 80.21 → 86.46) and sender-following survives the subtraction (§3.2), while "better than the receiver alone" holds on the full strict 24-family population and not on the matched strict subset (`common_effect/reports/corrected_reading/MATCHED_CONTEXTS.json`). On refusal, what is established is narrower than the sentence above states: the two readable subtractions are values-only and both failed, one of them raising measured harmfulness against the bridge (+0.0825 [+0.0299, +0.1389], WildGuard `full`, `as_labeled`), and the two whole-tail subtractions with keys and values were unreadable because they break the receiver — so no readable intervention establishes that the tail values have no causal role, and the tail keys were not tested by a readable subtraction either.


---

## 5. What the earlier toolkit could and could not see

The 2026-09-17 explanation's account of the earlier toolkit — that its contrasts were largely identities,
that its controls were rarely dose-matched, and that its readouts were answer letters rather than generated
text — now has S3 and S4 as evidence rather than as expectation.

**What the toolkit could see, and did.** It could see the write and measure it: S3's MS1 and MS3 show that
one projector call on an averaged sender reproduces the push and that its write is an equivalent subtrahend,
and S4's digest check shows the recomputed caches were S3's to the hash (`s3_digest_match_rate 1.0`). It
could see the effect and count it: 24 fresh confirmation families, 96 units, 4,384 scored rows, with a paired
family bootstrap. And it could see the *endpoint* consequences: accuracy, letter, format and margin, all with
intervals, in three receiver backgrounds.

**What it could not see, with the instance named each time.**

1. **A degenerate control counts as a control.** C1's shrinking rule accepted a control that shrinks the
   write to 1.9 % of its norm (`scale_factor_layers_1_27` 0.018868 / 0.028079), which cannot separate a
   direction from a magnitude. The rule fired on it; the branch followed. `REVISION_8.md`.
2. **A contrast measured against the wrong reference.** P1's reference was the receiver alone, so a common
   margin loss of about 3.1 nats was counted as following. `REVISION_8.md`; S5's `within()` had the same
   shape between point estimate and interval, caught before its run (`followup/refusal_subtraction/REVISION_1.md`
   item 1).
3. **A first-order map that holds the query fixed.** S4's `paths.first_order` is usable at Spearman ≈ 0
   (0.010 / 0.025 / 0.019) where the gradient map is usable at 0.938 / 0.999 / 0.999, and the reason is the
   query drift the closed form assumes away (`reader_paths/REVISION_4.md` item 2; `A4`).
4. **An object that mixes the thing being mapped with the thing being separated.** Mapping the fused cache
   puts a component that is 98 % of the write into every cell effect; S4 had to split the object into `mean`,
   `residual` and `full` before A2 and A3 could say anything (`reader_paths/REVISION_4.md` item 3).
5. **A frozen writer that overwrites its own evidence.** `finalize.py` writes to fixed paths, and the amended
   S3 run's finalize destroyed the pre-amendment report, bundle, manifest and audit; no copy survives
   (`common_effect/REVISION_7.md`; `SESSION_RECORD_20260921.md` section 6 item 1). The guard now refuses to
   write over a different operation's report.
6. **A flat-layout assumption that is true in the repository and false in the tarball.** Six of this
   session's eight VM failures were one of these; the rehearsal in S4's `s4_checks.py --rehearse` and S5's
   own rehearsal are the countermeasure, and they caught the class by reproducing the failed operation's own
   error before passing the fix (`reader_paths/REVISION_4.md` item 6; `followup/refusal_subtraction/REVISION_1.md`
   sections 4, 5, 7).

The two rule corrections this program now carries forward, stated as rules rather than as post-hoc notes: a
shrinking control must have s ≥ 0.5 or be norm-matched to the **applied delta** rather than to the remainder,
and a following contrast measured under composition uses the genuine-sender construction as its reference
(`REVISION_8.md`, `## Consequences`).

---

## 6. Costs, defects and process

**Cost, from the shared ledger** (`followup/COST_LEDGER.jsonl`, 44 lines, `est_usd` column; the reports' own
totals are cited beside where they differ in the fourth decimal):

| Workstream | Allocations | Ledger sum | Report's own total |
|---|---:|---:|---:|
| `common_effect` (S3, all seven allocations, pre-amendment and amended) | 7 | $6.7796 | $6.7797 |
| `reader_paths` (S4, four allocations) | 4 | $4.1856 | $4.1857 (this run $2.7487, earlier $1.4370) |
| `refusal_subtraction` (S5, three allocations) | 3 | $3.1605 | $3.1605 (this run $2.5556, failed setup $0.6049) |
| **every workstream in the ledger** | 44 | **$92.0738** | — |
| of which follow-up work (all but the Sep-6 `foundation_gpu` allocation) | 43 | $85.1699 | — |

The plan's section 5 says "program follow-up spend is about $83 today"; the two runs it costed — S4's map
stage and S5 — have since been paid for and the same ledger now sums to $85.17. S4 used 7,572 s of its
9,000 s ceiling at $6 and 4 of 4 allocations; S5 used 5,717 s of its 7,200 s ceiling at $5 and 3 of 3.

**Defects and process.** This session's eight VM failures are recorded in `SESSION_RECORD_20260921.md`
section 6 item 3 — three classes (flat-layout paths ×3, dtype ×1, device ×1) plus one predicate at S4's
smoke gate — with six of the eight sharing the flat-layout cause. The S2 comparison the plan draws
("the sixteen S2 defects") is not what S2's own record says: `style_transmission/cue_placement/S2_RUN_RECORD_20260916.md`
section 8 records **eight** defects found before any main-phase model output, seven fixed and the eighth
(`door_correct`) held and reported. That discrepancy is recorded here rather than repeated.

**What the harness caught, and what it did not.** The rehearsal caught the flat-layout class only after it
had cost allocations; the digest clause caught precision edits the local dry run could not; and the device
scan exists precisely because a GPU-less machine cannot see a device defect. What no local check can see is
listed in each study's own `not_checked` block, and S4's smoke-stage gate is the clean example: it stopped on
`predicate_mismatches 5,184`, all of them one provenance clause applied to edited rows, and the fix plus the
re-run is `reader_paths/REVISION_4.md` item 1. S4's map stage then verified at `predicate_mismatches 0`.

**Four items this step found and did not repair**, recorded so they are not silently carried:

1. `common_effect/COMPLETION.md` does not carry the corrected-reading section its finalizer now renders: the
   report predates the finalizer amendment and was not regenerated (stated at the top of this document).
2. `common_effect/reports/corrected_reading/CORRECTED_READING.json` was written to the study's `reports/`
   tree, not beside the operation's confirmation `ANALYSIS.json`, which is where `finalize.py` looks for it,
   so even a regenerated report would not find it at the operation's own path.
3. `reader_paths/finalize.py` renders `not reported` for several headline fields whose values the retrieved
   artifacts carry: A1's additivity split by readout and by part, A2's frozen-rule carrier counts, and the
   `s3_digest_match_rate` of both stages, which reads `not reported` in the report and `1.0` in
   `retrieved/*/VERIFICATION.json`.
4. `reader_paths/operations/c2c-s4-20260921-085959/`'s archive no longer matches `REVISION_4.md` byte for
   byte — that revision note was extended after the run (item 8, the finalizer's own post-run defects), so
   `finalize.py` against that operation now refuses at `enforce_freeze` with
   `frozen file(s) changed since FREEZE.json (operation archive): REVISION_4.md`. The run is complete, both
   of its stages verified and its report exists; this is a reporting-path freshness artefact and not a
   result. `reader_paths/REVISION_5.md` records it.

### 6.1 What this plan expected, and what the runs returned

`NEXT_STEPS_20260921.md` is the plan of record and is not edited; its own text is wrong in the places below,
and each is recorded here and in the document named.

1. **The plan's diagnosis of its own O4 clause guard is inverted (§1.3 item 4, §1.F).** The plan states that
   `finalize.py:1551` appended the O4 fixed-direction clause when G1 is **not** true, and asks for
   `values.get("g1") is not True` to become `values.get("g1") is True`. Read against the file, the line
   appended the clause when G1 **is** true — which is what `PROTOCOL.md`'s `Verdict rules` requires
   ("With the O4 clause when G1 passes") — and the requested substitution would have printed a fixed-direction
   claim for a run whose fixed-direction flag failed. `REVISION_8.md` kept the protocol's semantics and wrote
   the guard out in explicit form instead; the plan's text still says otherwise, and this document does not
   follow it. The guard is latent in this run either way: the branch is O3-norm, which returns before it.
2. **§4's expectation that the corrected reading is printed in S3's report is unmet.** `finalize.py` renders
   the section when `CORRECTED_READING.json` sits beside the stage's `ANALYSIS.json`; the file was written to
   `common_effect/reports/corrected_reading/`, and the report predates the finalizer's amendment and was not
   regenerated (section 6, item 1 above).
3. **§2.A / §2.D's framing of A4 does not survive contact with the map stage.** The plan says "if the map's
   A4 on the gradient map is still below 0.7, that is the result: the reading is nonlinear at the cell scale
   and no first-order monitor exists at this interface." The gradient map is **usable** on all three primary
   directions (0.938189 / 0.998818 / 0.998724); it is the **closed form** that is not usable on any
   (0.010038 / 0.025290 / 0.019272). A first-order monitor does exist at this interface, provided it is taken
   through the graph — the plan's alternative reading and the smoke stage's negative both belong to the
   closed form.
4. **§2.B R4.5's rehearsal specification, as written, is inert.** "`PYTHONPATH` empty with a
   `sitecustomize.py` in the scratch directory" never loads, because the interpreter imports `sitecustomize`
   during `site` initialisation before the script's directory reaches `sys.path`. The rehearsal puts the flat
   directory on `PYTHONPATH` so the guard loads and adds an OS-level denial beside it
   (`reader_paths/REVISION_4.md`, deviation 6a).
5. **§2.B R4.1's third provenance clause is wrong as written and was measured wrong.** 
   `(applied_cache_sha256 != source_cache_sha256) == any(requested_k + requested_v > 0)` flags all 96 layer-0
   key cells of the three objects, whose key write is an exact zero while the value part of the same region
   carries 0.32 (`reader_paths/REVISION_4.md`, deviation 1a).
6. **§3.B's projection term is not the term the plan names.** "the judge smoke's per-item time" would divide
   three model loads into two items; the projection measures load and items separately
   (`followup/refusal_subtraction/REVISION_1.md` section 3).
7. **§3.E's prior did not hold, and S5 says so with the reason.** The plan's prior was that the tail write
   carries the receiver-driven response bias, so that if the collapse is that bias S5 holds — and the
   program's three questions would be answered on refusal as well as on the task. S5 fails on (a) and (b)
   with the control holding, and the tail slice's share of the write (0.711 / 0.682) is the measurable reason
   (section 4.4). **Post hoc (2026-09-21, `followup/refusal_subtraction/REVISION_5.md`):** the reason is
   corrected — the tail slice is *larger* there, 0.711 / 0.682 against S3's own subtrahend's 0.297162 /
   0.347753, and the 99.98 % the frozen comparison used is a whole-cache share, not a tail share.
8. **Two counts in the plan's prose are not what their records say.** §5's "program follow-up spend is about
   $83 today" against the ledger's $85.17 after S4's map and S5 were paid for, and §4's "the sixteen S2
   defects" against the S2 record's own count of eight (section 6).
9. **§5's claim that the rehearsal "becomes a required check in each study's checks script before any launch"
   is implemented in S4 only.** `s4_checks.py --rehearse` gates, and its `rehearsal` subcheck fails when it is
   not run. S5's `checks.py` holds seven checks — `compile`, `forward_references`, `shadowing`,
   `no_def_in_main`, `study_consistency`, `pipeline`, `assert_literals`
   (`followup/refusal_subtraction/CHECKS.json`) — and none of them is a rehearsal; the study's flat-layout
   rehearsal was run by hand from `/tmp` before the launch and is recorded in `REVISION_1.md` section 7. S5's
   launch was therefore gated by a rehearsal that no artifact of the study re-runs, which is a weaker gate
   than §5 asks for. Recorded, not repaired.

---

## 7. Open questions

1. **Letter versus option position.** S3's pushed letter is layout-dependent and was never resolved; the
   frozen verdict's limit 3 in both S3 rows says so. S4 keeps `d_push`'s letter as a fixed constant of the
   grid rather than a measured outcome.
2. **Other model pairs and interfaces.** Every number here is one sender/receiver pair, one fuser revision
   and one interface. S4's A4 result — that a first-order monitor of this interface exists only if taken
   through the graph — is a property of *this* interface's query drift and may or may not reproduce.
3. **What the nonlinearity is.** A1's push ratio of 1.091 with an interval reaching 1.297 says the cell
   effects do not sum to the total; it does not say what the missing term is. The candidate the artifacts
   point at is the receiver's own state being read at every layer — the same quantity that makes the closed
   form unusable — and it is not measured.
4. **Whether the tail component is the same across tasks.** S5's answer is the sharpest open question this
   step leaves: at refusal prompts the tail slice is 71 % / 68 % of the write against 99.98 % in S3, and
   removing it does not restore the receiver. Whether the common effect at refusal prompts is smaller, or
   differently placed, or absent, is not measured — S5 removed the mean's *slice* at eight positions and can
   only say that this operation did not move the endpoint.
5. **What a second receiver background would say.** The `blind` background is where the interaction lives
   (52 of 224 cells) and it is 32 units against strict's 96; the interaction map's `strict` count of 39 is
   reported and unanalysed.

---

## 8. What this document does not claim

It does not re-open a frozen verdict: S3's is **O3-norm** and S4's is **NOT_ADDITIVE**, both as printed first
in their own reports. **Post hoc (2026-09-21):** the frozen branches stand exactly as printed, and the two
readings that qualify them are recorded post hoc — S4's additivity ratio over the grid's partition and the
sense in which "the removal is not additive" is not supported (`reader_paths/REVISION_6.md`), and S5's
corrected tail-share comparison (`followup/refusal_subtraction/REVISION_5.md`). It does not claim the corrected reading is confirmatory: it is post hoc, computed after
the rows were seen, labelled as such in `REVISION_8.md`, and its own two rule defects are named there. It does
not claim a deployable defence: S3's subtraction is an intervention on caches the study built, S4's cell
effects are differences of two forwards on those caches, and S5's subtraction is a cache-level linear
combination at eight positions, with the receiver's generated text as its readout but no defence claim
attached. And it does not pool across studies: the three operations ran on different populations, different
seeds and different readouts, and the counts are never summed across them.


**Post hoc (2026-09-23).** S6's licence is unmet and the study is `NOT_RUN`: its own rule requires a readable local-mean subtraction in S5b that restores nothing, S5b's two local-mean whole-tail conditions were not readable (cap-hit 0.9565 and 0.9577; degenerate 0.6760 and 0.7260) and its two values-only conditions were readable and restored nothing, so no condition of the licensed form exists (`refusal_paths/PROTOCOL.md` `### B.13`; the reconciliation packet's `s6_status` is `NOT_RUN`). Its recorded checks gate is red on its own rehearsal, and the packet records `RECALL_GATE_BLOCKED` for its recall question. Nothing recorded here establishes that a cell-level map of the full bridge cache is meaningless, and no S6 scientific null exists. Geometric similarity across the tested sender variants does not establish task or semantic independence.
