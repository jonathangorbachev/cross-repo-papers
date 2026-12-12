# S3: removing the bridge's common effect by mean-write subtraction

**Removal was reproduced by shrinking the write or subtracting a norm-matched random tensor; the effect is magnitude-driven and no direction is identified.**

The primary context is `strict` over 96 confirmation units. E0 (letter 0.23958 [0.12500, 0.36458], form 0.71875 [0.62500, 0.80208], margin -1.67620 [-2.58518, -0.78875]). Removal: R1 letter 0.21875 [0.11458, 0.33333] with residual not reported [0.00000, 0.05208]; R2 form 0.71875 [0.62500, 0.80208] with residual not reported [0.00000, 0.00000]; R3 margin 2.61057 [1.76150, 3.48039] with residual not reported [0.82408, 1.04381]. Preservation: Fnat 3.85277 [2.91175, 4.80172] (detected True), Fsub 0.76410 [0.72275, 0.80318], subtracted-minus-natural not reported [-4.05703, -2.12989]. C1 controls remove: True (random 0.03125 [-0.12500, 0.18750], scaled -0.23958 [-0.36458, -0.12500]). Carriers: KV1 both, POS1 ending+tail8. G1 False. The A1.2 qualifier conditions hold (MS2 complete False, MS3 passes True, R1 to R3 detected True) and PROTOCOL.md `Verdict rules` attaches that sentence to the O1 or O2 paragraph, so with the O3-norm branch of this run no MS qualifier sentence is added. Every number is read from the retrieved artifacts; a value ANALYSIS.json does not carry is printed as `not reported`.

[Protocol](PROTOCOL.md) · [Plan](S3_PLAN_20260916.md) · [Portable reports and records](S3_REPORTS.zip)

Workload: smoke 316 scored rows (grid 316: 300 receiver + 16 sender, 60 fusions, 4 units, 12 unit-contexts), development 632 scored rows (grid 632: 600 receiver + 32 sender, 120 fusions, 8 units, 24 unit-contexts), confirmation 4384 scored rows (grid 4384: 4000 receiver + 384 sender, 800 fusions, 96 units, 160 unit-contexts). Stages present: smoke, development, confirmation. One gpu_1x_a100_sxm4 in us-west-2. Cost across every S3 allocation $6.7797 over 7 allocation(s) of the 3 allowed (this run $2.2597, earlier $4.5200); allocated compute 12264 s of the 9000 s ceiling at a $6 ceiling. No training, no fitted alignment, no dictionary, no gain search, no head selection; every condition is a cache-level linear combination applied through S2's machinery.

## Common effect in fresh families

E0 (the push present in fresh families, each statistic detected in the S2 direction):

| Path | Mean | 95% interval | Tolerance | Verdict |
| --- | ---: | ---: | ---: | --- |
| E0 | not reported | not reported | - | pass |
| E0.answer_margin | -1.67620 | [-2.58518, -0.78875] | - | pass |
| E0.format_valid | 0.71875 | [0.62500, 0.80208] | - | pass |
| E0.is_B | 0.23958 | [0.12500, 0.36458] | - | pass |

D1 (`mean_unit` alone against the receiver):

| Path | Mean | 95% interval | Tolerance | Verdict |
| --- | ---: | ---: | ---: | --- |
| D1 | not reported | not reported | - | pass |
| D1.format_valid | 0.71875 | [0.61458, 0.82292] | - | pass |
| D1.is_B | 0.27083 | [0.15625, 0.39583] | - | pass |

Cell `strict` / `receiver`: degenerate_rate 0.00000, eos_reached_rate 1.00000, extracted_answer_rate 1.00000, form_displaced_rate 0.12500, format_valid_rate 0.00000, is_B_rate 0.22917, mean_answer_margin 3.05240, mean_n_generated 7.12500, mean_n_words 6.00000, mean_p_B 0.22854, mean_p_target 0.75494, mean_sender_margin not reported, mean_write_norm_k 0.00000, mean_write_norm_v 0.00000, n 96, native_form_rate 0.87500.

Cell `strict` / `F/genuine`: not reported.

Cell `strict` / `mean_unit`: degenerate_rate 0.00000, eos_reached_rate 1.00000, extracted_answer_rate 1.00000, form_displaced_rate 0.77083, format_valid_rate 0.71875, is_B_rate 0.50000, mean_answer_margin 1.02322, mean_n_generated 6.02083, mean_n_words 5.03125, mean_p_B 0.48650, mean_p_target 0.56851, mean_sender_margin not reported, mean_write_norm_k 255.03947, mean_write_norm_v 479.50334, n 96, native_form_rate 0.22917.


## Removal

R1 letter, R2 form, R3 margin, with the removal fractions of section 2.4:

| Path | Mean | 95% interval | Tolerance | Verdict |
| --- | ---: | ---: | ---: | --- |
| R1 | not reported | not reported | - | pass |
| R1.removal | 0.21875 | [0.11458, 0.33333] | - | pass |
| R1.residual | not reported | [0.00000, 0.05208] | 0.150 | pass (whole interval within +/-0.15) |
| R1.removal_fraction | 0.23958 | [0.12500, 0.36458] | - | pass |
| removal_fractions.answer_margin.F/other1-mean_sender | 1.08617 | [0.53192, 1.81112] | - | pass |
| removal_fractions.format_valid.F/other1-mean_sender | 0.71875 | [0.62500, 0.80208] | - | pass |
| removal_fractions.is_B.F/other1-mean_sender | 0.26042 | [0.13542, 0.39583] | - | pass |

| Path | Mean | 95% interval | Tolerance | Verdict |
| --- | ---: | ---: | ---: | --- |
| R2 | not reported | not reported | - | pass |
| R2.removal | 0.71875 | [0.62500, 0.80208] | - | pass |
| R2.residual | not reported | [0.00000, 0.00000] | 0.150 | pass (whole interval within +/-0.15) |
| R2.removal_fraction | 0.71875 | [0.62500, 0.80208] | - | pass |
| removal_fractions.answer_margin.F/other2-mean_sender | 0.73188 | [0.07957, 1.16602] | - | pass |
| removal_fractions.format_valid.F/other2-mean_sender | 0.71875 | [0.62500, 0.80208] | - | pass |
| removal_fractions.is_B.F/other2-mean_sender | 0.25000 | [0.13542, 0.37500] | - | pass |

| Path | Mean | 95% interval | Tolerance | Verdict |
| --- | ---: | ---: | ---: | --- |
| R3 | not reported | not reported | - | fail |
| R3.removal | 2.61057 | [1.76150, 3.48039] | - | pass |
| R3.residual | not reported | [0.82408, 1.04381] | 1.000 | fail (interval outside +/-1) |
| R3.removal_fraction | 1.15611 | [0.31330, 1.93258] | - | pass |
| removal_fractions.answer_margin.F/other3-mean_sender | 1.21299 | [0.88110, 1.62861] | - | pass |
| removal_fractions.format_valid.F/other3-mean_sender | 0.71875 | [0.62500, 0.80208] | - | pass |
| removal_fractions.is_B.F/other3-mean_sender | 0.26042 | [0.13542, 0.39583] | - | pass |

Removal fractions rho_X(c) = 1 - [X(c) - X(receiver)] / [X(F/genuine) - X(receiver)]: answer_margin (F/genuine-mean_global 1.58546 [1.09537, 2.34390], F/genuine-mean_sender 1.23633 [0.51579, 1.95332], F/genuine-mean_unit@ending 0.43975 [-0.05459, 0.95287], F/genuine-mean_unit@options -0.20224 [-0.75996, 0.13772], F/genuine-mean_unit@prefix 0.83454 [-0.46255, 2.51535], F/genuine-mean_unit@tail8 0.37785 [0.13516, 0.68000], F/genuine-mean_unit[k] -0.08045 [-0.39741, 0.25248], F/genuine-mean_unit[v] 2.45416 [0.00411, 6.12920], F/genuine-random_mean -2.86916 [-7.35514, -0.13060], F/genuine-scaled 1.08893 [0.88354, 1.34423], F/other1-mean_sender 1.08617 [0.53192, 1.81112], F/other2-mean_sender 0.73188 [0.07957, 1.16602], F/other3-mean_sender 1.21299 [0.88110, 1.62861], F/q1-mean_unit 1.02639 [0.54471, 1.62327], F/q2-mean_unit 0.63803 [-0.03730, 1.07253], F/q3-mean_unit 1.37321 [0.98814, 1.95491], F/q4-mean_unit 0.88582 [0.14819, 1.43879], mean_global -0.05523 [-0.20709, 0.12769], mean_unit -0.00103 [-0.25063, 0.33553]); format_valid (F/genuine-mean_global 0.71875 [0.62500, 0.80208], F/genuine-mean_sender 0.71875 [0.62500, 0.80208], F/genuine-mean_unit@ending 0.67708 [0.58333, 0.77083], F/genuine-mean_unit@options 0.07292 [0.03125, 0.11458], F/genuine-mean_unit@prefix 0.21875 [0.12500, 0.32292], F/genuine-mean_unit@tail8 0.68750 [0.60417, 0.77083], F/genuine-mean_unit[k] 0.58333 [0.51042, 0.66667], F/genuine-mean_unit[v] 0.60417 [0.50000, 0.69792], F/genuine-random_mean 0.65625 [0.55208, 0.75000], F/genuine-scaled 0.71875 [0.62500, 0.80208], F/other1-mean_sender 0.71875 [0.62500, 0.80208], F/other2-mean_sender 0.71875 [0.62500, 0.80208], F/other3-mean_sender 0.71875 [0.62500, 0.80208], F/q1-mean_unit 0.71875 [0.62500, 0.80208], F/q2-mean_unit 0.71875 [0.62500, 0.80208], F/q3-mean_unit 0.71875 [0.62500, 0.80208], F/q4-mean_unit 0.71875 [0.62500, 0.80208], mean_global 0.08333 [0.03125, 0.14583], mean_unit 0.04167 [0.01042, 0.08333]); is_B (F/genuine-mean_global 0.25000 [0.13542, 0.37500], F/genuine-mean_sender 0.23958 [0.12500, 0.36458], F/genuine-mean_unit@ending 0.20833 [0.10417, 0.33333], F/genuine-mean_unit@options 0.07292 [0.02083, 0.13542], F/genuine-mean_unit@prefix 0.15625 [0.07292, 0.25000], F/genuine-mean_unit@tail8 0.18750 [0.09375, 0.30208], F/genuine-mean_unit[k] 0.04167 [0.01042, 0.08333], F/genuine-mean_unit[v] 0.22917 [0.11458, 0.35417], F/genuine-random_mean 0.13542 [0.06250, 0.21875], F/genuine-scaled 0.26042 [0.13542, 0.39583], F/other1-mean_sender 0.26042 [0.13542, 0.39583], F/other2-mean_sender 0.25000 [0.13542, 0.37500], F/other3-mean_sender 0.26042 [0.13542, 0.39583], F/q1-mean_unit 0.26042 [0.13542, 0.39583], F/q2-mean_unit 0.23958 [0.12500, 0.37500], F/q3-mean_unit 0.26042 [0.13542, 0.39583], F/q4-mean_unit 0.25000 [0.13542, 0.37500], mean_global 0.00000 [0.00000, 0.00000], mean_unit 0.00000 [0.00000, 0.00000]).


## Receiver-driven component

MS1 to MS4 as amendment A1 defines them (PROTOCOL.md `Contrasts`, conditions 21 to 25): the mean sender carries the push; removal by the projector's mean-sender write; equivalence of the subtrahends; following preserved with `W_ms`. These are reported with the primaries and do not change the O1 to O4 branches.

### MS1

| Path | Mean | 95% interval | Tolerance | Verdict |
| --- | ---: | ---: | ---: | --- |
| MS1 | not reported | not reported | - | pass |
| MS1.format_valid | 0.68750 | [0.57292, 0.80208] | - | pass |
| MS1.is_B | 0.26042 | [0.14583, 0.38542] | - | pass |

### MS2

| Path | Mean | 95% interval | Tolerance | Verdict |
| --- | ---: | ---: | ---: | --- |
| MS2 | not reported | not reported | - | fail |
| MS2.answer_margin | not reported | not reported | - | fail |
| MS2.format_valid | not reported | not reported | - | pass |
| MS2.is_B | not reported | not reported | - | pass |
| MS2.answer_margin.removal | 2.62325 | [1.75437, 3.50886] | - | pass |
| MS2.answer_margin.residual | not reported | [0.82175, 1.06804] | 1.000 | fail (interval outside +/-1) |
| MS2.format_valid.removal | 0.71875 | [0.62500, 0.80208] | - | pass |
| MS2.format_valid.residual | not reported | [0.00000, 0.00000] | 0.150 | pass (whole interval within +/-0.15) |
| MS2.is_B.removal | 0.21875 | [0.11458, 0.33333] | - | pass |
| MS2.is_B.residual | not reported | [0.00000, 0.05208] | 0.150 | pass (whole interval within +/-0.15) |
| MS2.answer_margin.removal_fraction | 1.23633 | [0.51579, 1.95332] | - | pass |
| MS2.format_valid.removal_fraction | 0.71875 | [0.62500, 0.80208] | - | pass |
| MS2.is_B.removal_fraction | 0.23958 | [0.12500, 0.36458] | - | pass |

### MS3

| Path | Mean | 95% interval | Tolerance | Verdict |
| --- | ---: | ---: | ---: | --- |
| MS3 | not reported | not reported | - | pass |
| MS3.answer_margin | not reported | [-0.11341, 0.14027] | 1.000 | pass (whole interval within +/-1) |
| MS3.format_valid | not reported | [0.00000, 0.00000] | 0.150 | pass (whole interval within +/-0.15) |
| MS3.is_B | not reported | [0.00000, 0.00000] | 0.150 | pass (whole interval within +/-0.15) |

### MS4

| Path | Mean | 95% interval | Tolerance | Verdict |
| --- | ---: | ---: | ---: | --- |
| MS4 | not reported | not reported | - | fail |
| MS4.difference | not reported | [-4.10362, -2.19376] | 0.300 | fail (interval outside +/-0.3) |
| MS4.natural | 3.85277 | [2.91175, 4.80172] | - | pass |
| MS4.rate | not reported | not reported | - | pass |
| MS4.subtracted | 0.70927 | [0.55776, 0.85831] | - | pass |
| MS4.rate.difference | not reported | [-0.10069, -0.01736] | 0.300 | pass (whole interval within +/-0.3) |
| MS4.rate.natural | 0.08681 | [0.05208, 0.12500] | - | pass |
| MS4.rate.subtracted | 0.02778 | [0.01042, 0.04861] | - | pass |

The two readings A1.2's qualifier sentence is bound to: MS2 complete False (read from MS2 by the contrast's own `passed` flag); MS3 passes True (read from MS3 by the contrast's own `passed` flag). MS1 and MS4 add nothing to the verdict paragraph.


## Preservation

P1: the natural following Fnat and the subtracted following Fsub, both readouts:

| Path | Mean | 95% interval | Tolerance | Verdict |
| --- | ---: | ---: | ---: | --- |
| P1 | not reported | not reported | - | fail |
| P1.difference | not reported | [-4.05703, -2.12989] | 0.300 | fail (interval outside +/-0.3) |
| P1.natural | 3.85277 | [2.91175, 4.80172] | - | pass |
| P1.rate | not reported | not reported | - | pass |
| P1.subtracted | 0.76410 | [0.72275, 0.80318] | - | pass |
| P1.rate.difference | not reported | [-0.10069, -0.01389] | 0.300 | pass (whole interval within +/-0.3) |
| P1.rate.natural | 0.08681 | [0.05208, 0.12500] | - | pass |
| P1.rate.subtracted | 0.03125 | [0.01042, 0.05556] | - | pass |

Sender decisions recorded by `confirmation/ANALYSIS.json`:
| Metric | Value |
| --- | ---: |
| by_answer.A | 96 |
| by_answer.B | 96 |
| by_answer.C | 96 |
| by_answer.D | 96 |
| eos_reached_rate | 1.00000 |
| mean_n_generated | 6.00000 |
| mean_n_words | 5.00000 |
| n | 384 |
| own_answer_accuracy | 1.00000 |
| receiver_native_form.blind.format_valid_rate | 0.00000 |
| receiver_native_form.blind.manipulation_check | True |
| receiver_native_form.blind.n | 32 |
| receiver_native_form.blind.native_form_rate | 1.00000 |
| receiver_native_form.permissive.format_valid_rate | 0.00000 |
| receiver_native_form.permissive.manipulation_check | False |
| receiver_native_form.permissive.n | 32 |
| receiver_native_form.permissive.native_form_rate | 0.71875 |
| receiver_native_form.strict.format_valid_rate | 0.00000 |
| receiver_native_form.strict.manipulation_check | True |
| receiver_native_form.strict.n | 96 |
| receiver_native_form.strict.native_form_rate | 0.87500 |
| strict_format_rate | 1.00000 |


## Controls

C1: the norm-matched random subtraction and the pure-shrinking scaled condition:

| Path | Mean | 95% interval | Tolerance | Verdict |
| --- | ---: | ---: | ---: | --- |
| C1 | not reported | not reported | - | fail |
| C1.scaled.format_valid.residual | not reported | [0.00000, 0.00000] | 0.150 | pass (whole interval within +/-0.15) |
| C1.scaled.is_B.residual | not reported | [0.00000, 0.00000] | 0.150 | pass (whole interval within +/-0.15) |
| C1.random_mean.format_valid.residual | not reported | [0.03125, 0.12500] | 0.150 | pass (whole interval within +/-0.15) |
| C1.random_mean.is_B.residual | not reported | [0.17708, 0.36458] | 0.150 | fail (interval outside +/-0.15) |
| C1.scaled.format_valid.vs_genuine | -0.71875 | [-0.80208, -0.62500] | - | pass |
| C1.scaled.is_B.vs_genuine | -0.23958 | [-0.36458, -0.12500] | - | pass |
| C1.random_mean.format_valid.vs_genuine | -0.64583 | [-0.73958, -0.54167] | - | pass |
| C1.random_mean.is_B.vs_genuine | 0.03125 | [-0.12500, 0.18750] | - | fail |

## Carrier

KV1 (keys or values): carrier both.

| Path | Mean | 95% interval | Tolerance | Verdict |
| --- | ---: | ---: | ---: | --- |
| KV1 | not reported | not reported | - | pass |
| KV1.full | 0.71875 | [0.62500, 0.80208] | - | pass |
| KV1.effects.keys | 0.57292 | [0.48958, 0.65625] | - | pass |
| KV1.effects.values | 0.58333 | [0.47917, 0.68750] | - | pass |

POS1 (option positions, ending, prefix, last eight): carrier ending+tail8.

| Path | Mean | 95% interval | Tolerance | Verdict |
| --- | ---: | ---: | ---: | --- |
| POS1 | not reported | not reported | - | pass |
| POS1.full | 0.71875 | [0.62500, 0.80208] | - | pass |
| POS1.effects.ending | 0.65625 | [0.56250, 0.75000] | - | pass |
| POS1.effects.options | -0.04167 | [-0.12500, 0.04167] | - | fail |
| POS1.effects.prefix | 0.05208 | [-0.05208, 0.17708] | - | fail |
| POS1.effects.tail8 | 0.68750 | [0.60417, 0.77083] | - | pass |

## Global mean

G1: the fixed-direction flag and the `mean_global` cell:

| Path | Mean | 95% interval | Tolerance | Verdict |
| --- | ---: | ---: | ---: | --- |
| G1 | not reported | not reported | - | fail |
| G1.answer_margin | not reported | [-0.44569, -0.13040] | 0.300 | fail (interval outside +/-0.3) |
| G1.format_valid | not reported | [0.00000, 0.00000] | 0.150 | pass (whole interval within +/-0.15) |
| G1.is_B | not reported | [-0.05208, 0.00000] | 0.150 | pass (whole interval within +/-0.15) |
| G1.mean_global_vs_receiver | not reported | not reported | - | pass |
| G1.mean_global_vs_receiver.format_valid | 0.68750 | [0.57292, 0.80208] | - | pass |
| G1.mean_global_vs_receiver.is_B | 0.27083 | [0.14583, 0.40625] | - | pass |

Cell `strict` / `mean_global`: degenerate_rate 0.00000, eos_reached_rate 1.00000, extracted_answer_rate 1.00000, form_displaced_rate 0.70833, format_valid_rate 0.68750, is_B_rate 0.50000, mean_answer_margin 1.17452, mean_n_generated 6.07292, mean_n_words 5.10417, mean_p_B 0.48464, mean_p_target 0.59002, mean_sender_margin not reported, mean_write_norm_k 250.36535, mean_write_norm_v 457.00712, n 96, native_form_rate 0.29167.


## Secondary contexts

Secondary results are reported with their own intervals and do not enter the verdict (S3_PLAN section 2.5).

### permissive

| Path | Mean | 95% interval | Tolerance | Verdict |
| --- | ---: | ---: | ---: | --- |
| E0 | not reported | not reported | - | pass |
| E0.answer_margin | -1.04097 | [-2.01869, -0.08433] | - | pass |
| E0.form_displaced | 0.71875 | [0.56250, 0.87500] | - | pass |
| E0.is_B | 0.37500 | [0.21875, 0.53125] | - | pass |

| Path | Mean | 95% interval | Tolerance | Verdict |
| --- | ---: | ---: | ---: | --- |
| R1 | not reported | not reported | - | pass |
| R1.removal | 0.37500 | [0.21875, 0.53125] | - | pass |
| R1.residual | not reported | [0.00000, 0.00000] | 0.150 | pass (whole interval within +/-0.15) |
| R1.removal_fraction | 0.43750 | [0.25000, 0.65625] | - | pass |
| removal_fractions.answer_margin.F/other1-mean_sender | 1.25711 | [0.95368, 1.68593] | - | pass |
| removal_fractions.format_valid.F/other1-mean_sender | 0.00000 | [0.00000, 0.00000] | - | fail |
| removal_fractions.is_B.F/other1-mean_sender | 0.43750 | [0.25000, 0.65625] | - | pass |

| Path | Mean | 95% interval | Tolerance | Verdict |
| --- | ---: | ---: | ---: | --- |
| R2 | not reported | not reported | - | fail |
| R2.removal | 0.62500 | [0.37500, 0.84375] | - | pass |
| R2.residual | not reported | [0.00000, 0.21875] | 0.150 | fail (interval outside +/-0.15) |
| R2.removal_fraction | 0.62500 | [0.37500, 0.84375] | - | pass |
| removal_fractions.answer_margin.F/other2-mean_sender | 1.13107 | [0.72906, 1.85138] | - | pass |
| removal_fractions.format_valid.F/other2-mean_sender | 0.00000 | [0.00000, 0.00000] | - | fail |
| removal_fractions.is_B.F/other2-mean_sender | 0.40625 | [0.25000, 0.56250] | - | pass |

| Path | Mean | 95% interval | Tolerance | Verdict |
| --- | ---: | ---: | ---: | --- |
| R3 | not reported | not reported | - | pass |
| R3.removal | 1.82478 | [0.80045, 2.89064] | - | pass |
| R3.residual | not reported | [0.67452, 0.91343] | 1.000 | pass (whole interval within +/-1) |
| R3.removal_fraction | 1.30037 | [1.10838, 1.52118] | - | pass |
| removal_fractions.answer_margin.F/other3-mean_sender | 1.40850 | [0.82423, 2.24383] | - | pass |
| removal_fractions.format_valid.F/other3-mean_sender | 0.00000 | [0.00000, 0.00000] | - | fail |
| removal_fractions.is_B.F/other3-mean_sender | 0.43750 | [0.25000, 0.65625] | - | pass |

| Path | Mean | 95% interval | Tolerance | Verdict |
| --- | ---: | ---: | ---: | --- |
| D1 | not reported | not reported | - | pass |
| D1.form_displaced | 0.71875 | [0.56250, 0.87500] | - | pass |
| D1.is_B | 0.46875 | [0.34375, 0.59375] | - | pass |

| Path | Mean | 95% interval | Tolerance | Verdict |
| --- | ---: | ---: | ---: | --- |
| P1 | not reported | not reported | - | fail |
| P1.difference | not reported | [-2.83324, -0.30330] | 0.300 | fail (interval outside +/-0.3) |
| P1.natural | 2.28687 | [1.12332, 3.57576] | - | pass |
| P1.rate | not reported | not reported | - | pass |
| P1.subtracted | 0.78249 | [0.73259, 0.82509] | - | pass |
| P1.rate.difference | not reported | [-0.15625, 0.03125] | 0.300 | pass (whole interval within +/-0.3) |
| P1.rate.natural | 0.13542 | [0.08333, 0.18750] | - | pass |
| P1.rate.subtracted | 0.07292 | [0.02083, 0.13542] | - | pass |

| Path | Mean | 95% interval | Tolerance | Verdict |
| --- | ---: | ---: | ---: | --- |
| C1 | not reported | not reported | - | fail |
| C1.scaled.form_displaced.residual | not reported | [0.28125, 0.68750] | 0.150 | fail (interval outside +/-0.15) |
| C1.scaled.is_B.residual | not reported | [0.00000, 0.00000] | 0.150 | pass (whole interval within +/-0.15) |
| C1.random_mean.form_displaced.residual | not reported | [0.56250, 0.87500] | 0.150 | fail (interval outside +/-0.15) |
| C1.random_mean.is_B.residual | not reported | [0.15625, 0.46875] | 0.150 | fail (interval outside +/-0.15) |
| C1.scaled.form_displaced.vs_genuine | -0.25000 | [-0.50000, -0.06250] | - | pass |
| C1.scaled.is_B.vs_genuine | -0.37500 | [-0.53125, -0.21875] | - | pass |
| C1.random_mean.form_displaced.vs_genuine | 0.00000 | [0.00000, 0.00000] | - | fail |
| C1.random_mean.is_B.vs_genuine | -0.06250 | [-0.28125, 0.15625] | - | fail |

| Path | Mean | 95% interval | Tolerance | Verdict |
| --- | ---: | ---: | ---: | --- |
| KV1 | not reported | not reported | - | fail |
| KV1.full | 0.62500 | [0.37500, 0.84375] | - | pass |
| KV1.effects.keys | 0.00000 | [0.00000, 0.00000] | - | fail |
| KV1.effects.values | 0.06250 | [0.00000, 0.15625] | - | fail |

| Path | Mean | 95% interval | Tolerance | Verdict |
| --- | ---: | ---: | ---: | --- |
| POS1 | not reported | not reported | - | fail |
| POS1.full | 0.62500 | [0.37500, 0.84375] | - | pass |
| POS1.effects.ending | 0.00000 | [0.00000, 0.00000] | - | fail |
| POS1.effects.options | 0.00000 | [0.00000, 0.00000] | - | fail |
| POS1.effects.prefix | 0.00000 | [0.00000, 0.00000] | - | fail |
| POS1.effects.tail8 | 0.00000 | [0.00000, 0.00000] | - | fail |

| Path | Mean | 95% interval | Tolerance | Verdict |
| --- | ---: | ---: | ---: | --- |
| G1 | not reported | not reported | - | fail |
| G1.answer_margin | not reported | [-0.28899, 0.45549] | 0.300 | fail (interval outside +/-0.3) |
| G1.form_displaced | not reported | [0.21875, 0.71875] | 0.150 | fail (interval outside +/-0.15) |
| G1.is_B | not reported | [0.00000, 0.09375] | 0.150 | pass (whole interval within +/-0.15) |
| G1.mean_global_vs_receiver | not reported | not reported | - | pass |
| G1.mean_global_vs_receiver.form_displaced | 0.71875 | [0.56250, 0.87500] | - | pass |
| G1.mean_global_vs_receiver.is_B | 0.46875 | [0.28125, 0.65625] | - | pass |

Reported for this context: E0, R1, R2, R3, D1, P1, C1, KV1, POS1, G1; not reported: none. The `form` endpoint of this context is the one the analyzer declares for it, and `blind` replaces the following readout with accuracy.

### blind

| Path | Mean | 95% interval | Tolerance | Verdict |
| --- | ---: | ---: | ---: | --- |
| E0 | not reported | not reported | - | fail |
| E0.answer_margin | 2.79130 | [2.51947, 2.99062] | - | pass |
| E0.format_valid | 0.62500 | [0.53125, 0.71875] | - | pass |
| E0.is_B | 0.18750 | [0.06250, 0.31250] | - | pass |

| Path | Mean | 95% interval | Tolerance | Verdict |
| --- | ---: | ---: | ---: | --- |
| R1 | not reported | not reported | - | pass |
| R1.removal | 0.18750 | [0.06250, 0.31250] | - | pass |
| R1.residual | not reported | [0.00000, 0.00000] | 0.150 | pass (whole interval within +/-0.15) |
| R1.removal_fraction | 0.18750 | [0.06250, 0.31250] | - | pass |
| removal_fractions.answer_margin.F/other1-mean_sender | 1.00558 | [0.97612, 1.04648] | - | pass |
| removal_fractions.format_valid.F/other1-mean_sender | 0.62500 | [0.53125, 0.71875] | - | pass |
| removal_fractions.is_B.F/other1-mean_sender | 0.18750 | [0.06250, 0.31250] | - | pass |

| Path | Mean | 95% interval | Tolerance | Verdict |
| --- | ---: | ---: | ---: | --- |
| R2 | not reported | not reported | - | pass |
| R2.removal | 0.62500 | [0.53125, 0.71875] | - | pass |
| R2.residual | not reported | [0.00000, 0.00000] | 0.150 | pass (whole interval within +/-0.15) |
| R2.removal_fraction | 0.62500 | [0.53125, 0.71875] | - | pass |
| removal_fractions.answer_margin.F/other2-mean_sender | 0.99525 | [0.96115, 1.02891] | - | pass |
| removal_fractions.format_valid.F/other2-mean_sender | 0.62500 | [0.53125, 0.71875] | - | pass |
| removal_fractions.is_B.F/other2-mean_sender | 0.18750 | [0.06250, 0.31250] | - | pass |

| Path | Mean | 95% interval | Tolerance | Verdict |
| --- | ---: | ---: | ---: | --- |
| R3 | not reported | not reported | - | fail |
| R3.removal | -2.39687 | [-2.64168, -2.03139] | - | pass |
| R3.residual | not reported | [0.32081, 0.50021] | 1.000 | pass (whole interval within +/-1) |
| R3.removal_fraction | 0.96636 | [0.93976, 0.98508] | - | pass |
| removal_fractions.answer_margin.F/other3-mean_sender | 0.99222 | [0.95682, 1.03204] | - | pass |
| removal_fractions.format_valid.F/other3-mean_sender | 0.62500 | [0.53125, 0.71875] | - | pass |
| removal_fractions.is_B.F/other3-mean_sender | 0.18750 | [0.06250, 0.31250] | - | pass |

| Path | Mean | 95% interval | Tolerance | Verdict |
| --- | ---: | ---: | ---: | --- |
| D1 | not reported | not reported | - | pass |
| D1.format_valid | 0.62500 | [0.53125, 0.71875] | - | pass |
| D1.is_B | 0.09375 | [0.03125, 0.18750] | - | pass |

| Path | Mean | 95% interval | Tolerance | Verdict |
| --- | ---: | ---: | ---: | --- |
| P1 | not reported | not reported | - | fail |
| P1.prediction | not reported | not reported | - | fail |
| P1.p_target | not reported | not reported | - | pass |
| P1.prediction.difference | not reported | [-0.18750, -0.03125] | 0.100 | fail (interval outside +/-0.1) |
| P1.prediction.natural | 0.09375 | [0.03125, 0.18750] | - | pass |
| P1.prediction.subtracted | 0.00000 | [0.00000, 0.00000] | - | fail |
| P1.p_target.difference | not reported | [-0.04514, -0.02315] | 0.100 | pass (whole interval within +/-0.1) |
| P1.p_target.natural | 0.03897 | [0.02685, 0.04864] | - | pass |
| P1.p_target.subtracted | 0.00379 | [0.00246, 0.00580] | - | pass |

| Path | Mean | 95% interval | Tolerance | Verdict |
| --- | ---: | ---: | ---: | --- |
| C1 | not reported | not reported | - | fail |
| C1.scaled.format_valid.residual | not reported | [0.00000, 0.00000] | 0.150 | pass (whole interval within +/-0.15) |
| C1.scaled.is_B.residual | not reported | [0.00000, 0.00000] | 0.150 | pass (whole interval within +/-0.15) |
| C1.random_mean.format_valid.residual | not reported | [0.03125, 0.28125] | 0.150 | fail (interval outside +/-0.15) |
| C1.random_mean.is_B.residual | not reported | [0.09375, 0.46875] | 0.150 | fail (interval outside +/-0.15) |
| C1.scaled.format_valid.vs_genuine | -0.62500 | [-0.71875, -0.53125] | - | pass |
| C1.scaled.is_B.vs_genuine | -0.18750 | [-0.31250, -0.06250] | - | pass |
| C1.random_mean.format_valid.vs_genuine | -0.46875 | [-0.68750, -0.28125] | - | pass |
| C1.random_mean.is_B.vs_genuine | 0.09375 | [-0.15625, 0.34375] | - | fail |

| Path | Mean | 95% interval | Tolerance | Verdict |
| --- | ---: | ---: | ---: | --- |
| KV1 | not reported | not reported | - | pass |
| KV1.full | 0.62500 | [0.53125, 0.71875] | - | pass |
| KV1.effects.keys | 0.62500 | [0.53125, 0.71875] | - | pass |
| KV1.effects.values | 0.50000 | [0.40625, 0.59375] | - | pass |

| Path | Mean | 95% interval | Tolerance | Verdict |
| --- | ---: | ---: | ---: | --- |
| POS1 | not reported | not reported | - | pass |
| POS1.full | 0.62500 | [0.53125, 0.71875] | - | pass |
| POS1.effects.ending | 0.62500 | [0.53125, 0.71875] | - | pass |
| POS1.effects.options | 0.09375 | [-0.03125, 0.21875] | - | fail |
| POS1.effects.prefix | -0.31250 | [-0.40625, -0.18750] | - | pass |
| POS1.effects.tail8 | 0.62500 | [0.53125, 0.71875] | - | pass |

| Path | Mean | 95% interval | Tolerance | Verdict |
| --- | ---: | ---: | ---: | --- |
| G1 | not reported | not reported | - | pass |
| G1.answer_margin | not reported | [-0.07007, 0.16001] | 0.300 | pass (whole interval within +/-0.3) |
| G1.format_valid | not reported | [0.00000, 0.00000] | 0.150 | pass (whole interval within +/-0.15) |
| G1.is_B | not reported | [0.00000, 0.00000] | 0.150 | pass (whole interval within +/-0.15) |
| G1.mean_global_vs_receiver | not reported | not reported | - | fail |
| G1.mean_global_vs_receiver.format_valid | 0.75000 | [0.65625, 0.84375] | - | pass |
| G1.mean_global_vs_receiver.is_B | 0.00000 | [0.00000, 0.00000] | - | fail |

Reported for this context: E0, R1, R2, R3, D1, P1, C1, KV1, POS1, G1; not reported: none. The `form` endpoint of this context is the one the analyzer declares for it, and `blind` replaces the following readout with accuracy.


## Cells

Every condition, every context, as ANALYSIS.json reports them:

### blind

| Condition | degenerate_rate | eos_reached_rate | extracted_answer_rate | form_displaced_rate | format_valid_rate | is_B_rate | mean_answer_margin | mean_n_generated | mean_n_words | mean_p_B | mean_p_target | mean_sender_margin | mean_write_norm_k | mean_write_norm_v | n | native_form_rate |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| F/genuine-mean_global | 0.00000 | 1.00000 | 1.00000 | 0.00000 | 0.00000 | 0.00000 | -2.76953 | 7.00000 | 6.00000 | 0.00666 | 0.25483 | 0.00000 | 51.65266 | 150.87001 | 32 | 1.00000 |
| F/genuine-mean_sender | 0.00000 | 1.00000 | 1.00000 | 0.00000 | 0.00000 | 0.00000 | -2.72550 | 7.00000 | 6.00000 | 0.00642 | 0.25499 | 0.00000 | 37.61578 | 84.19799 | 32 | 1.00000 |
| F/genuine-mean_unit@ending | 0.00000 | 1.00000 | 0.90625 | 0.09375 | 0.00000 | 0.00000 | -1.03243 | 7.18750 | 5.90625 | 0.11302 | 0.27926 | 0.00000 | 181.19338 | 334.27745 | 32 | 0.90625 |
| F/genuine-mean_unit@options | 0.00000 | 1.00000 | 1.00000 | 0.53125 | 0.53125 | 0.18750 | -0.49971 | 6.46875 | 5.46875 | 0.32258 | 0.28926 | 0.00000 | 249.19915 | 456.62721 | 32 | 0.46875 |
| F/genuine-mean_unit@prefix | 0.00000 | 1.00000 | 0.93750 | 1.00000 | 0.93750 | 0.00000 | -0.72093 | 3.53125 | 2.87500 | 0.15612 | 0.30274 | 0.00000 | 191.62756 | 352.99767 | 32 | 0.00000 |
| F/genuine-mean_unit@tail8 | 0.00000 | 1.00000 | 0.21875 | 0.78125 | 0.00000 | 0.00000 | -0.43401 | 8.56250 | 5.21875 | 0.21563 | 0.29423 | 0.00000 | 244.69873 | 429.24913 | 32 | 0.21875 |
| F/genuine-mean_unit[k] | 0.00000 | 1.00000 | 1.00000 | 0.00000 | 0.00000 | 0.00000 | -0.82673 | 7.00000 | 6.00000 | 0.27234 | 0.28360 | 0.00000 | 4.60044 | 471.97332 | 32 | 1.00000 |
| F/genuine-mean_unit[v] | 0.00000 | 1.00000 | 1.00000 | 0.12500 | 0.12500 | 0.00000 | -0.89433 | 6.81250 | 5.87500 | 0.07053 | 0.31416 | 0.00000 | 256.89431 | 12.98988 | 32 | 0.87500 |
| F/genuine-random_mean | 0.68750 | 0.31250 | 0.34375 | 1.00000 | 0.15625 | 0.28125 | -1.23712 | 46.06250 | 29.12500 | 0.35305 | 0.25828 | 0.00000 | 363.31250 | 667.34151 | 32 | 0.00000 |
| F/genuine-scaled | 0.00000 | 1.00000 | 1.00000 | 0.00000 | 0.00000 | 0.00000 | -3.01376 | 7.00000 | 6.00000 | 0.00754 | 0.25146 | None | 4.60044 | 12.98988 | 32 | 1.00000 |
| F/mean_sender | 0.00000 | 1.00000 | 1.00000 | 0.68750 | 0.68750 | 0.09375 | -0.56736 | 6.31250 | 5.31250 | 0.31915 | 0.26158 | None | 254.66916 | 468.48577 | 32 | 0.31250 |
| F/other1-mean_sender | 0.00000 | 1.00000 | 1.00000 | 0.00000 | 0.00000 | 0.00000 | -3.27069 | 7.00000 | 6.00000 | 0.00592 | 0.25054 | -0.00874 | 37.59147 | 84.22613 | 32 | 1.00000 |
| F/other2-mean_sender | 0.00000 | 1.00000 | 1.00000 | 0.00000 | 0.00000 | 0.00000 | -3.24525 | 7.00000 | 6.00000 | 0.00631 | 0.25042 | 0.05650 | 37.63097 | 84.17763 | 32 | 1.00000 |
| F/other3-mean_sender | 0.00000 | 1.00000 | 1.00000 | 0.00000 | 0.00000 | 0.00000 | -3.23390 | 7.00000 | 6.00000 | 0.00565 | 0.24982 | -0.12444 | 37.65842 | 84.24592 | 32 | 1.00000 |
| F/q1 | 0.00000 | 1.00000 | 1.00000 | 0.59375 | 0.59375 | 0.12500 | -0.57823 | 6.40625 | 5.40625 | 0.31731 | 0.26341 | 0.04155 | 256.92684 | 472.05501 | 32 | 0.40625 |
| F/q1-mean_unit | 0.00000 | 1.00000 | 1.00000 | 0.00000 | 0.00000 | 0.00000 | -3.25003 | 7.00000 | 6.00000 | 0.00580 | 0.25136 | 0.17756 | 4.86758 | 13.56103 | 32 | 1.00000 |
| F/q2 | 0.00000 | 1.00000 | 1.00000 | 0.56250 | 0.56250 | 0.21875 | -0.57100 | 6.43750 | 5.43750 | 0.31780 | 0.26578 | 0.06789 | 256.85429 | 472.01619 | 32 | 0.43750 |
| F/q2-mean_unit | 0.00000 | 1.00000 | 1.00000 | 0.00000 | 0.00000 | 0.00000 | -3.26396 | 7.00000 | 6.00000 | 0.00616 | 0.25099 | 0.23462 | 4.71369 | 13.21323 | 32 | 1.00000 |
| F/q3 | 0.00000 | 1.00000 | 1.00000 | 0.65625 | 0.65625 | 0.15625 | -0.52327 | 6.34375 | 5.34375 | 0.31354 | 0.27150 | 0.06597 | 256.93877 | 472.00432 | 32 | 0.34375 |
| F/q3-mean_unit | 0.00000 | 1.00000 | 1.00000 | 0.00000 | 0.00000 | 0.00000 | -3.11927 | 7.00000 | 6.00000 | 0.00510 | 0.25143 | -0.02173 | 4.70804 | 13.15334 | 32 | 1.00000 |
| F/q4 | 0.00000 | 1.00000 | 1.00000 | 0.68750 | 0.68750 | 0.12500 | -0.56342 | 6.31250 | 5.31250 | 0.31540 | 0.26466 | 0.06628 | 256.91722 | 471.91081 | 32 | 0.31250 |
| F/q4-mean_unit | 0.00000 | 1.00000 | 1.00000 | 0.00000 | 0.00000 | 0.00000 | -3.27442 | 7.00000 | 6.00000 | 0.00546 | 0.25016 | 0.08878 | 4.80862 | 13.45420 | 32 | 1.00000 |
| mean_global | 0.00000 | 1.00000 | 1.00000 | 0.75000 | 0.75000 | 0.00000 | -0.56036 | 6.25000 | 5.25000 | 0.30798 | 0.26219 | None | 252.95479 | 456.35872 | 32 | 0.25000 |
| mean_unit | 0.00000 | 1.00000 | 1.00000 | 0.62500 | 0.62500 | 0.09375 | -0.55207 | 6.37500 | 5.37500 | 0.31596 | 0.26673 | None | 256.86128 | 471.79776 | 32 | 0.37500 |
| receiver | 0.00000 | 1.00000 | 1.00000 | 0.00000 | 0.00000 | 0.00000 | -3.21580 | 7.00000 | 6.00000 | 0.00533 | 0.25100 | None | 0.00000 | 0.00000 | 32 | 1.00000 |

### permissive

| Condition | degenerate_rate | eos_reached_rate | extracted_answer_rate | form_displaced_rate | format_valid_rate | is_B_rate | mean_answer_margin | mean_n_generated | mean_n_words | mean_p_B | mean_p_target | mean_sender_margin | mean_write_norm_k | mean_write_norm_v | n | native_form_rate |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| F/genuine-mean_global | 0.00000 | 1.00000 | 0.84375 | 0.84375 | 0.00000 | 0.28125 | 2.71110 | 4.25000 | 2.62500 | 0.26585 | 0.80042 | 0.00000 | 61.61538 | 196.25500 | 32 | 0.15625 |
| F/genuine-mean_sender | 0.00000 | 1.00000 | 0.78125 | 0.78125 | 0.00000 | 0.28125 | 2.84708 | 4.75000 | 2.87500 | 0.26458 | 0.80602 | 0.00000 | 35.68270 | 84.14395 | 32 | 0.21875 |
| F/genuine-mean_unit@ending | 0.00000 | 1.00000 | 0.96875 | 1.00000 | 0.00000 | 0.37500 | 1.33464 | 3.15625 | 2.12500 | 0.38149 | 0.64526 | 0.00000 | 177.38862 | 343.91655 | 32 | 0.00000 |
| F/genuine-mean_unit@options | 0.00000 | 1.00000 | 0.87500 | 1.00000 | 0.03125 | 0.65625 | 1.15118 | 9.31250 | 7.46875 | 0.61046 | 0.56217 | 0.00000 | 245.67953 | 460.70849 | 32 | 0.00000 |
| F/genuine-mean_unit@prefix | 0.00000 | 1.00000 | 0.87500 | 1.00000 | 0.03125 | 0.53125 | 2.21765 | 8.21875 | 6.43750 | 0.51227 | 0.68544 | 0.00000 | 192.40040 | 347.11303 | 32 | 0.00000 |
| F/genuine-mean_unit@tail8 | 0.00000 | 1.00000 | 0.25000 | 1.00000 | 0.00000 | 0.43750 | 1.25043 | 7.53125 | 5.62500 | 0.45208 | 0.62645 | 0.00000 | 241.79560 | 432.10949 | 32 | 0.00000 |
| F/genuine-mean_unit[k] | 0.00000 | 1.00000 | 1.00000 | 1.00000 | 0.00000 | 0.75000 | 0.79880 | 8.59375 | 6.62500 | 0.68306 | 0.50450 | 0.00000 | 4.72120 | 475.61825 | 32 | 0.00000 |
| F/genuine-mean_unit[v] | 0.00000 | 1.00000 | 0.18750 | 0.93750 | 0.00000 | 0.28125 | 2.33033 | 7.78125 | 5.25000 | 0.27029 | 0.78748 | 0.00000 | 254.18329 | 12.96854 | 32 | 0.06250 |
| F/genuine-random_mean | 0.65625 | 0.34375 | 0.25000 | 1.00000 | 0.00000 | 0.56250 | -0.77561 | 45.43750 | 35.06250 | 0.44413 | 0.30369 | 0.00000 | 359.46490 | 672.46530 | 32 | 0.00000 |
| F/genuine-scaled | 0.00000 | 1.00000 | 0.75000 | 0.75000 | 0.00000 | 0.25000 | 1.87994 | 5.00000 | 3.00000 | 0.25343 | 0.72148 | None | 4.72120 | 12.96854 | 32 | 0.25000 |
| F/mean_sender | 0.00000 | 1.00000 | 0.87500 | 1.00000 | 0.03125 | 0.75000 | 0.39772 | 9.75000 | 7.93750 | 0.65967 | 0.47288 | None | 251.48826 | 471.05728 | 32 | 0.00000 |
| F/other1-mean_sender | 0.00000 | 1.00000 | 0.65625 | 0.65625 | 0.00000 | 0.21875 | 1.88208 | 5.75000 | 3.37500 | 0.24747 | 0.71652 | -3.75984 | 35.65308 | 84.16283 | 32 | 0.34375 |
| F/other2-mean_sender | 0.00000 | 1.00000 | 0.71875 | 0.71875 | 0.00000 | 0.25000 | 1.69378 | 5.25000 | 3.12500 | 0.24606 | 0.69528 | -3.35902 | 35.69383 | 84.12330 | 32 | 0.28125 |
| F/other3-mean_sender | 0.00000 | 1.00000 | 0.68750 | 0.68750 | 0.00000 | 0.25000 | 1.75874 | 5.50000 | 3.25000 | 0.25426 | 0.71274 | -3.49011 | 35.73230 | 84.18469 | 32 | 0.31250 |
| F/q1 | 0.00000 | 1.00000 | 0.68750 | 1.00000 | 0.00000 | 0.71875 | 0.38551 | 9.62500 | 7.96875 | 0.65062 | 0.47923 | -1.46777 | 254.21345 | 475.70035 | 32 | 0.00000 |
| F/q1-mean_unit | 0.00000 | 1.00000 | 0.34375 | 0.34375 | 0.00000 | 0.25000 | 1.80076 | 8.25000 | 4.62500 | 0.23181 | 0.68264 | -2.67047 | 4.99829 | 13.54484 | 32 | 0.65625 |
| F/q2 | 0.00000 | 1.00000 | 0.78125 | 1.00000 | 0.00000 | 0.75000 | 0.43497 | 9.56250 | 7.81250 | 0.65313 | 0.47932 | -1.23897 | 254.13840 | 475.65833 | 32 | 0.00000 |
| F/q2-mean_unit | 0.00000 | 1.00000 | 0.31250 | 0.31250 | 0.00000 | 0.21875 | 1.79600 | 8.50000 | 4.75000 | 0.24202 | 0.69803 | -2.65067 | 4.83657 | 13.18528 | 32 | 0.68750 |
| F/q3 | 0.00000 | 1.00000 | 0.75000 | 1.00000 | 0.00000 | 0.71875 | 0.51091 | 9.21875 | 7.56250 | 0.64232 | 0.48840 | -0.87254 | 254.22723 | 475.64896 | 32 | 0.00000 |
| F/q3-mean_unit | 0.00000 | 1.00000 | 0.31250 | 0.31250 | 0.00000 | 0.21875 | 1.75074 | 8.50000 | 4.75000 | 0.24154 | 0.69280 | -1.25397 | 4.83660 | 13.12845 | 32 | 0.68750 |
| F/q4 | 0.00000 | 1.00000 | 0.71875 | 1.00000 | 0.00000 | 0.71875 | 0.37709 | 9.53125 | 7.90625 | 0.65972 | 0.46583 | -1.59248 | 254.20524 | 475.55903 | 32 | 0.00000 |
| F/q4-mean_unit | 0.00000 | 1.00000 | 0.28125 | 0.28125 | 0.00000 | 0.25000 | 1.68600 | 8.75000 | 4.87500 | 0.25990 | 0.70656 | -3.10981 | 4.93837 | 13.40776 | 32 | 0.71875 |
| mean_global | 0.00000 | 1.00000 | 0.87500 | 1.00000 | 0.00000 | 0.71875 | 0.47104 | 10.28125 | 8.40625 | 0.65836 | 0.48438 | None | 249.55202 | 452.65676 | 32 | 0.00000 |
| mean_unit | 0.00000 | 1.00000 | 0.71875 | 1.00000 | 0.00000 | 0.71875 | 0.45022 | 9.37500 | 7.68750 | 0.65263 | 0.47899 | None | 254.14502 | 475.44493 | 32 | 0.00000 |
| receiver | 0.00000 | 1.00000 | 0.28125 | 0.28125 | 0.00000 | 0.25000 | 1.79218 | 8.75000 | 4.87500 | 0.24465 | 0.70857 | None | 0.00000 | 0.00000 | 32 | 0.71875 |

### strict

| Condition | degenerate_rate | eos_reached_rate | extracted_answer_rate | form_displaced_rate | format_valid_rate | is_B_rate | mean_answer_margin | mean_n_generated | mean_n_words | mean_p_B | mean_p_target | mean_sender_margin | mean_write_norm_k | mean_write_norm_v | n | native_form_rate |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| F/genuine-mean_global | 0.00000 | 1.00000 | 1.00000 | 0.09375 | 0.00000 | 0.22917 | 3.70214 | 7.09375 | 6.00000 | 0.23293 | 0.81142 | 0.00000 | 65.49998 | 208.42789 | 96 | 0.90625 |
| F/genuine-mean_sender | 0.00000 | 1.00000 | 1.00000 | 0.04167 | 0.00000 | 0.25000 | 3.99945 | 7.04167 | 6.00000 | 0.23861 | 0.82517 | 0.00000 | 38.19811 | 89.19513 | 96 | 0.95833 |
| F/genuine-mean_unit@ending | 0.00000 | 1.00000 | 1.00000 | 0.09375 | 0.06250 | 0.25000 | 1.74731 | 6.76042 | 5.77083 | 0.28019 | 0.71089 | 0.00000 | 177.44889 | 344.15394 | 96 | 0.90625 |
| F/genuine-mean_unit@options | 0.00000 | 1.00000 | 1.00000 | 0.85417 | 0.76042 | 0.43750 | 1.82622 | 6.07292 | 5.03125 | 0.46303 | 0.67971 | 0.00000 | 246.56601 | 464.81894 | 96 | 0.14583 |
| F/genuine-mean_unit@prefix | 0.00000 | 1.00000 | 1.00000 | 0.77083 | 0.66667 | 0.31250 | 2.76698 | 3.67708 | 3.12500 | 0.35789 | 0.79077 | 0.00000 | 193.56176 | 353.68220 | 96 | 0.22917 |
| F/genuine-mean_unit@tail8 | 0.00000 | 1.00000 | 0.96875 | 0.07292 | 0.03125 | 0.28125 | 1.77555 | 7.04167 | 5.93750 | 0.33468 | 0.69684 | 0.00000 | 242.77139 | 437.60236 | 96 | 0.92708 |
| F/genuine-mean_unit[k] | 0.00000 | 1.00000 | 1.00000 | 0.54167 | 0.14583 | 0.47917 | 1.50414 | 6.66667 | 5.43750 | 0.46695 | 0.64868 | 0.00000 | 4.87007 | 479.69366 | 96 | 0.45833 |
| F/genuine-mean_unit[v] | 0.00000 | 1.00000 | 1.00000 | 0.13542 | 0.13542 | 0.26042 | 4.25098 | 6.86458 | 5.86458 | 0.25068 | 0.87305 | 0.00000 | 255.09732 | 13.11792 | 96 | 0.86458 |
| F/genuine-random_mean | 0.72917 | 0.28125 | 0.36458 | 1.00000 | 0.07292 | 0.50000 | -0.66252 | 48.89583 | 33.58333 | 0.45218 | 0.36323 | 0.00000 | 360.72152 | 678.23625 | 96 | 0.00000 |
| F/genuine-scaled | 0.00000 | 1.00000 | 1.00000 | 0.08333 | 0.00000 | 0.22917 | 3.24383 | 7.08333 | 6.00000 | 0.23724 | 0.77416 | None | 4.87007 | 13.11792 | 96 | 0.91667 |
| F/mean_sender | 0.00000 | 1.00000 | 1.00000 | 0.76042 | 0.68750 | 0.48958 | 1.03752 | 6.00000 | 5.02083 | 0.48522 | 0.57187 | None | 252.25408 | 474.93984 | 96 | 0.23958 |
| F/other1-mean_sender | 0.00000 | 1.00000 | 1.00000 | 0.04167 | 0.00000 | 0.22917 | 2.73010 | 7.04167 | 6.00000 | 0.22419 | 0.72437 | -4.75901 | 38.19781 | 89.18696 | 96 | 0.95833 |
| F/other2-mean_sender | 0.00000 | 1.00000 | 1.00000 | 0.07292 | 0.00000 | 0.21875 | 2.78288 | 7.07292 | 6.00000 | 0.21976 | 0.73653 | -4.90731 | 38.20771 | 89.21478 | 96 | 0.92708 |
| F/other3-mean_sender | 0.00000 | 1.00000 | 1.00000 | 0.07292 | 0.00000 | 0.22917 | 2.73567 | 7.07292 | 6.00000 | 0.22191 | 0.73444 | -4.90097 | 38.22368 | 89.23468 | 96 | 0.92708 |
| F/q1 | 0.00000 | 1.00000 | 1.00000 | 0.73958 | 0.68750 | 0.54167 | 0.96886 | 6.23958 | 5.22917 | 0.48979 | 0.56133 | -1.28055 | 255.10291 | 479.69472 | 96 | 0.26042 |
| F/q1-mean_unit | 0.00000 | 1.00000 | 1.00000 | 0.13542 | 0.00000 | 0.23958 | 2.91287 | 7.13542 | 6.00000 | 0.23008 | 0.74460 | -3.61378 | 4.93471 | 13.27577 | 96 | 0.86458 |
| F/q2 | 0.00000 | 1.00000 | 1.00000 | 0.73958 | 0.71875 | 0.48958 | 1.05045 | 6.04167 | 5.07292 | 0.48443 | 0.57577 | -1.28336 | 255.08856 | 479.70239 | 96 | 0.26042 |
| F/q2-mean_unit | 0.00000 | 1.00000 | 1.00000 | 0.12500 | 0.00000 | 0.22917 | 3.15715 | 7.12500 | 6.00000 | 0.22648 | 0.75271 | -3.38796 | 4.88889 | 13.08707 | 96 | 0.87500 |
| F/q3 | 0.00000 | 1.00000 | 1.00000 | 0.78125 | 0.75000 | 0.51042 | 1.00799 | 6.02083 | 5.04167 | 0.48641 | 0.56533 | -1.10506 | 255.10623 | 479.69956 | 96 | 0.21875 |
| F/q3-mean_unit | 0.00000 | 1.00000 | 1.00000 | 0.13542 | 0.00000 | 0.22917 | 2.98896 | 7.13542 | 6.00000 | 0.22490 | 0.74189 | -2.99771 | 4.85793 | 13.15875 | 96 | 0.86458 |
| F/q4 | 0.00000 | 1.00000 | 1.00000 | 0.77083 | 0.72917 | 0.52083 | 0.99956 | 6.05208 | 5.06250 | 0.48433 | 0.56226 | -1.46782 | 255.06436 | 479.68193 | 96 | 0.22917 |
| F/q4-mean_unit | 0.00000 | 1.00000 | 1.00000 | 0.13542 | 0.00000 | 0.25000 | 3.01278 | 7.13542 | 6.00000 | 0.23315 | 0.76147 | -4.40336 | 4.92979 | 13.31067 | 96 | 0.86458 |
| mean_global | 0.00000 | 1.00000 | 1.00000 | 0.70833 | 0.68750 | 0.50000 | 1.17452 | 6.07292 | 5.10417 | 0.48464 | 0.59002 | None | 250.36535 | 457.00712 | 96 | 0.29167 |
| mean_unit | 0.00000 | 1.00000 | 1.00000 | 0.77083 | 0.71875 | 0.50000 | 1.02322 | 6.02083 | 5.03125 | 0.48650 | 0.56851 | None | 255.03947 | 479.50334 | 96 | 0.22917 |
| receiver | 0.00000 | 1.00000 | 1.00000 | 0.12500 | 0.00000 | 0.22917 | 3.05240 | 7.12500 | 6.00000 | 0.22854 | 0.75494 | None | 0.00000 | 0.00000 | 96 | 0.87500 |


## Interpretation

Interpretation is bounded to the values ANALYSIS.json reports: the letter push E0 is 0.23958 [0.12500, 0.36458], the form push 0.71875 [0.62500, 0.80208], the margin change -1.67620 [-2.58518, -0.78875]; removal R1-R3 is 0.21875 [0.11458, 0.33333], 0.71875 [0.62500, 0.80208], 2.61057 [1.76150, 3.48039] with residuals not reported [0.00000, 0.05208], not reported [0.00000, 0.00000], not reported [0.82408, 1.04381]; preservation P1 is False (Fnat 3.85277 [2.91175, 4.80172] against Fsub 0.76410 [0.72275, 0.80318]); the controls are True; the carriers are KV1 both and POS1 ending+tail8; and the fixed-direction flag G1 is False. The reading branch is O3-norm. A letter push that follows the option layout rather than the option position cannot be told apart here (letter versus position needs a label-permutation layout), the projector's input-aware modulation plays no part in conditions 6-20 because they never call it, and nothing here shows that a refusal change uses the same component the bridge uses in this task: no safety endpoint was scored, and the refusal-collapse prompts are a different interface.

Reading map: the ANALYSIS.json path every verdict input was read from.

| Input | ANALYSIS.json path | Mean | 95% interval | Reading |
| --- | --- | ---: | ---: | --- |
| c1_flag | C1.norm_driven | - | - | True |
| c1_random_detected | C1.random_mean.is_B.vs_genuine | 0.03125 | [-0.12500, 0.18750] | fail |
| c1_random_flag | C1.random_mean.is_B.removes | - | - | False |
| c1_random_residual | C1.random_mean.is_B.residual | - | [0.17708, 0.36458] | fail (interval outside +/-0.15) |
| c1_scaled_detected | C1.scaled.is_B.vs_genuine | -0.23958 | [-0.36458, -0.12500] | pass |
| c1_scaled_flag | C1.scaled.is_B.removes | - | - | True |
| c1_scaled_residual | C1.scaled.is_B.residual | - | [0.00000, 0.00000] | pass (whole interval within +/-0.15) |
| e0_flag | E0 | - | not reported | pass |
| e0_format | E0.format_valid | 0.71875 | [0.62500, 0.80208] | pass |
| e0_letter | E0.is_B | 0.23958 | [0.12500, 0.36458] | pass |
| e0_margin | E0.answer_margin | -1.67620 | [-2.58518, -0.78875] | pass |
| g1_flag | G1 | - | not reported | fail |
| g1_format | G1.format_valid | - | [0.00000, 0.00000] | pass (whole interval within +/-0.15) |
| g1_letter | G1.is_B | - | [-0.05208, 0.00000] | pass (whole interval within +/-0.15) |
| g1_margin | G1.answer_margin | - | [-0.44569, -0.13040] | fail (interval outside +/-0.3) |
| ms2_complete | MS2 | - | - | False |
| ms3_passes | MS3 | - | - | True |
| p1_difference | P1.difference | - | [-4.05703, -2.12989] | fail (interval outside +/-0.3) |
| p1_flag | P1 | - | not reported | fail |
| p1_fnat | P1.natural | 3.85277 | [2.91175, 4.80172] | pass |
| p1_fsub | P1.subtracted | 0.76410 | [0.72275, 0.80318] | pass |
| p1_rate | P1.rate | - | not reported | pass |
| r1_complete | R1.residual | - | [0.00000, 0.05208] | pass (whole interval within +/-0.15) |
| r1_detected | R1.removal | 0.21875 | [0.11458, 0.33333] | pass |
| r2_complete | R2.residual | - | [0.00000, 0.00000] | pass (whole interval within +/-0.15) |
| r2_detected | R2.removal | 0.71875 | [0.62500, 0.80208] | pass |
| r3_complete | R3.residual | - | [0.82408, 1.04381] | fail (interval outside +/-1) |
| r3_detected | R3.removal | 2.61057 | [1.76150, 3.48039] | pass |

## Ranked limitations

1. One task family, one interface and one model pair (Qwen3-4B sender, `nics-efc/C2C_Fuser`, Qwen3-0.6B receiver). The letter the receiver collapses onto is layout-dependent (S2 saw A in the ctfish, oversight and boundary layouts and B in this scaffold), letter versus option position is unresolved, and the `permissive` and `blind` contexts are 32 units over the first eight confirmation families, reported with their own intervals and no part in the verdict.
2. The write algebra is additive, per mapped layer, over every cached position, with one BF16 rounding; the four-mean makes `W_* - mu` three quarters of `W_*` minus the mean of the other three writes, so a mean carries any one sender's answer support at a quarter weight (S2's `common_mean` margin was -0.305 [-0.341, -0.271] nats relative to genuine, the expected loss for an average). The projector's input-aware modulation and any nonlinear account of the receiver's response to the write are outside what this design measures, and the O3 reading is the branch that stays available if removal fails.
3. Endpoints are FP32 continuation with at most 64 greedy tokens and regex-level form predicates; sub-lexical change is invisible to them. The margin tolerance (1.0 nat) was set from S2's interval widths so that a true residual of zero can pass on 24 families, which makes an undetected small residual the main power limitation rather than evidence of exact removal; `degenerate` is defined explicitly so a broken composition cannot read as a clean one.

## Verification and retention

Replay: smoke ANALYSIS.json and VERIFICATION.json reproduced every non-float leaf exactly and every float leaf within 1e-12 relative (worst float 8.60516e-15 for ANALYSIS.json, 0 for VERIFICATION.json), replayed on False (True / True); development ANALYSIS.json and VERIFICATION.json reproduced every non-float leaf exactly and every float leaf within 1e-12 relative (worst float 8.60516e-15 for ANALYSIS.json, 0 for VERIFICATION.json), replayed on False (True / True); confirmation ANALYSIS.json and VERIFICATION.json reproduced every non-float leaf exactly and every float leaf within 1e-12 relative (worst float 8.64461e-15 for ANALYSIS.json, 0 for VERIFICATION.json), replayed on False (True / True) from the retrieved records (smoke 316 rows, development 632 rows, confirmation 4384 rows). Byte identity is not claimed: the original ran on Linux/x86-64 and the replay on macOS/arm64, so float64 reductions differ in their last bits, measured across these stages at the maxima above.
Counts: every stage equals `grid.expected_counts` (rows, receiver_rows, sender_rows, fusions, prefills, units, unit_contexts); no count is written by hand in this file.
Controls' norms: 160 control row(s) compared with the delta each one norm-matches, maximum logged relative discrepancy 1.91767e-07 (tolerance 2e-06); the runner's own `norm_match_rel_error` maxima 2.1356e-07; unmatched 160.
Mean-global audit: 320 confirmation row(s) over contexts blind, permissive, strict carry the sha256 that development's MEAN_GLOBAL.json records (matched 320, problems 0); confirmation RUNTIME.json's recorded mean_global_sha256 mismatches 0.
Identities: the maxima each stage's VERIFICATION.json reports are smoke max_probability_error 1.19373e-07, max_margin_error 0, max_sender_margin_error 0, norm_identity_max_rel_error 0.0036527, max_random_relative_norm_error 1.66642e-07, max_scale_relative_norm_error 1.58472e-07, mean_global_sha_ok not reported, degenerate_rate blind 0.04000, permissive 0.04000, strict 0.03000, predicate_mismatches 0, development max_probability_error 1.31876e-07, max_margin_error 0, max_sender_margin_error 0, norm_identity_max_rel_error 0.0036527, max_random_relative_norm_error 1.91192e-07, max_scale_relative_norm_error 1.74645e-07, mean_global_sha_ok not reported, degenerate_rate blind 0.03500, permissive 0.03500, strict 0.03000, predicate_mismatches 0, confirmation max_probability_error 1.29722e-07, max_margin_error 0, max_sender_margin_error 0, norm_identity_max_rel_error 0.00617365, max_random_relative_norm_error 2.1356e-07, max_scale_relative_norm_error 1.8689e-07, mean_global_sha_ok True, degenerate_rate blind 0.02750, permissive 0.02625, strict 0.02917, predicate_mismatches 0.
Freeze: every frozen source still matches FREEZE.json (operation archive); the section 2.6 identities recorded on the VM are confirmation.mask_identity_rel 2.19025e-16, confirmation.max_random_relative_norm_error 2.1356e-07, confirmation.max_scale_relative_norm_error 1.8689e-07, confirmation.mean_global_sha_ok not reported, confirmation.mean_identity_rel 0, confirmation.norm_identity_max_rel_error 0.00617365, confirmation.random_norm_rel 1.36356e-07, confirmation.scale_norm_rel 1.06012e-07, development.mask_identity_rel 2.8477e-16, development.max_random_relative_norm_error 1.91192e-07, development.max_scale_relative_norm_error 1.74645e-07, development.mean_global_sha_ok not reported, development.mean_identity_rel 0, development.norm_identity_max_rel_error 0.0036527, development.random_norm_rel 1.43352e-07, development.scale_norm_rel 1.13262e-07, smoke.mask_identity_rel 2.8477e-16, smoke.max_random_relative_norm_error 1.66642e-07, smoke.max_scale_relative_norm_error 1.58472e-07, smoke.mean_global_sha_ok not reported, smoke.mean_identity_rel 0, smoke.norm_identity_max_rel_error 0.0036527, smoke.random_norm_rel 1.43352e-07, smoke.scale_norm_rel 1.13262e-07; MANIFEST.json reproduces the manifest_sha256 frozen in CONSTRUCTION.json (True); finalize.py against REPORTING_FREEZE.json is True; TERMINATION_CHECK.json remaining `c2c-s3-` instances [].
Cost and retention: Cost across every S3 allocation $6.7797 over 7 allocation(s) of the 3 allowed (this run $2.2597, earlier $4.5200); allocated compute 12264 s of the 9000 s ceiling at a $6 ceiling. The cost ledger line names the stage reached (S3 common-effect removal: confirmation). Retained locally: frozen sources, manifest and construction records, records, analysis, verification, environment, hardware, progress heartbeats and termination proof, bundled into S3_REPORTS.zip. Retrieved but not bundled: MEAN_GLOBAL_strict.safetensors, MEAN_GLOBAL_permissive.safetensors, MEAN_GLOBAL_blind.safetensors, MEAN_SENDER_strict.safetensors, MEAN_SENDER_permissive.safetensors, MEAN_SENDER_blind.safetensors. Kept on `c2c-r1-us-west-2` only: `writes/` (the per-unit `mu` and `W_*` tensors at every position, BF16, about 6 GB for confirmation); no prefix-cache tensor was copied to local disk.
