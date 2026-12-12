# S4: the reader-path map

**The cell effects do not sum to the total effect: the additivity ratio leaves the pre-registered [0.8, 1.2] band, so the write's effect on the receiver's decision is not an additive sum over the interface's cells.**

S4 maps the interface between S3's sender writes and the receiver's decision on 32 units and 64 unit-contexts of the `reader_paths` link record, over 224 cells per unit and context. A1 additivity: not reported on `d_push`, not reported keys, not reported values; total effect 2.27646 [2.06644, 2.46555] on `d_push` and 0.64333 [0.55637, 0.74282] on `d_follow`. A2 carriers: 2 readout(s) reported; carrier set sizes d_push 10, d_follow 2, distributed d_push False, d_follow False. A3 separation: overlap `empty`, shared cells 0 of a union of 12. A4 first-order agreement: pooled 0.93819 not reported on `d_push`, 0.99882 not reported on `d_follow`, at the pre-registered threshold 0.70000; usable d_push True, d_follow True. S3 digests: not reported of the recomputed applied caches matched S3's recorded digests (not reported matched, not reported mismatched). Every number is read from the retrieved artifacts; a value an artifact does not carry is printed as `not reported`.

[Protocol](PROTOCOL.md) · [Portable reports and records](S4_REPORTS.zip)

Workload: smoke 7896 rows (grid 7896: 24 totals, 5376 removals, 192 sufficiency, 2304 head removal, 224 cells, 4 units, 8 unit-contexts, 8 base readouts, 7904 forwards), map 53952 rows (grid 53952: 192 totals, 43008 removals, 1536 sufficiency, 9216 head removal, 224 cells, 32 units, 64 unit-contexts, 64 base readouts, 54016 forwards). Stages present: smoke, map. One gpu_1x_a100_sxm4 in us-west-2. Cost across every S4 allocation $4.1857 over 4 allocation(s) of the 4 allowed (this run $2.7487, earlier $1.4370); allocated compute 7572 s of the 9000 s ceiling at a $6 ceiling. No training, no fitted alignment, no dictionary, no gain search, no head selection; every cache is a cell-level reversion or a cell-only write of S3's own tensors.

## Cell map

### Removal effect, d_push (mean cache)

Pooled removal effect on d_push per cell (mean over the unit-contexts the row exists in; `not reported` where no row carries the cell). Layers down; keys and values by region across.

| Layer | k/options | k/ending | k/prefix | k/tail8 | v/options | v/ending | v/prefix | v/tail8 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0.00000 | 0.00000 | 0.00000 | 0.00000 | 0.00778 | 0.05859 | 0.01899 | 0.05427 |
| 1 | 0.00116 | -0.00209 | 0.00326 | 0.00053 | -0.01971 | 0.10324 | -0.01294 | 0.09104 |
| 2 | 0.00066 | 0.00887 | -0.00345 | 0.00311 | -0.01234 | 0.10481 | -0.00841 | 0.04886 |
| 3 | 0.00160 | 0.00178 | 0.00228 | 0.00125 | 0.00777 | 0.11825 | 0.02242 | 0.03915 |
| 4 | -0.00028 | -0.00880 | -0.00284 | -0.00822 | -0.00123 | 0.01583 | 0.00348 | 0.01924 |
| 5 | -0.00013 | 0.00031 | -0.00479 | -0.00226 | 0.00240 | 0.15024 | 0.04264 | 0.08419 |
| 6 | 0.00018 | -0.00626 | 0.00640 | 0.00025 | 0.00362 | 0.11787 | 0.04645 | 0.05769 |
| 7 | 0.00056 | 0.01351 | 0.00233 | 0.01293 | 0.00145 | 0.02935 | 0.02397 | 0.00094 |
| 8 | -0.00857 | -0.01509 | 0.02535 | -0.00663 | 0.00316 | -0.03424 | 0.02961 | -0.02165 |
| 9 | -0.00808 | 0.00929 | -0.03289 | -0.02024 | 0.01601 | 0.05074 | 0.00007 | 0.01792 |
| 10 | 0.00178 | 0.01408 | -0.01699 | 0.04938 | 0.01994 | 0.04314 | -0.02180 | 0.00356 |
| 11 | 0.00332 | -0.05304 | 0.01970 | -0.00184 | 0.01784 | 0.03788 | 0.07870 | 0.00439 |
| 12 | 0.00505 | -0.05584 | 0.01735 | -0.04798 | -0.00634 | -0.05043 | -0.02170 | -0.02458 |
| 13 | -0.00260 | -0.01937 | 0.02306 | 0.01294 | 0.02477 | 0.07356 | 0.07312 | 0.01411 |
| 14 | -0.00124 | 0.00012 | 0.02247 | -0.00547 | 0.02685 | 0.15809 | 0.02528 | 0.09717 |
| 15 | -0.01076 | 0.03337 | -0.04830 | 0.02788 | 0.03398 | 0.05221 | 0.09049 | 0.02520 |
| 16 | 0.00282 | 0.05542 | 0.00107 | 0.10727 | 0.01098 | -0.07630 | -0.04422 | -0.06131 |
| 17 | -0.10098 | -0.02404 | 0.02516 | -0.00758 | -0.03064 | 0.00065 | -0.10495 | 0.00779 |
| 18 | -0.02009 | -0.03225 | 0.00857 | -0.02825 | 0.06081 | 0.09682 | 0.07723 | 0.04931 |
| 19 | -0.03621 | -0.03229 | -0.09059 | 0.09858 | 0.04950 | 0.04357 | -0.02624 | 0.06897 |
| 20 | -0.07245 | 0.03528 | 0.05514 | 0.03569 | 0.00469 | 0.03684 | -0.02857 | 0.00710 |
| 21 | 0.01836 | -0.03045 | 0.02377 | 0.02080 | 0.02288 | 0.08122 | -0.00547 | 0.03629 |
| 22 | -0.07563 | 0.01684 | 0.04261 | -0.00755 | -0.03998 | 0.08045 | -0.01866 | 0.04695 |
| 23 | -0.01690 | -0.02706 | -0.02831 | -0.00645 | 0.06203 | 0.00016 | -0.04221 | -0.01292 |
| 24 | 0.01475 | 0.01625 | 0.03074 | 0.00304 | 0.01660 | 0.02891 | 0.04334 | 0.00783 |
| 25 | -0.01780 | -0.00586 | -0.00231 | -0.00338 | 0.00333 | -0.02998 | -0.01985 | -0.00738 |
| 26 | -0.00212 | 0.05179 | 0.00209 | 0.02086 | -0.07331 | 0.00125 | -0.09688 | 0.01566 |
| 27 | -0.00294 | -0.01306 | 0.00648 | -0.00233 | 0.00232 | 0.02153 | 0.06188 | 0.00436 |

Cells carried by the artifact: 224 of 224 (8 columns x 28 layers).

### Removal effect, d_follow (residual cache)

Pooled removal effect on d_follow per cell (mean over the unit-contexts the row exists in; `not reported` where no row carries the cell). Layers down; keys and values by region across.

| Layer | k/options | k/ending | k/prefix | k/tail8 | v/options | v/ending | v/prefix | v/tail8 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0.00000 | 0.00000 | 0.00000 | 0.00000 | -0.00015 | 0.00021 | 0.00024 | 0.00026 |
| 1 | -0.00003 | -0.00012 | 0.00000 | -0.00012 | 0.00037 | -0.00046 | 0.00006 | -0.00049 |
| 2 | 0.00001 | 0.00002 | -0.00004 | 0.00003 | -0.00003 | 0.00038 | -0.00009 | 0.00041 |
| 3 | 0.00000 | 0.00002 | -0.00002 | 0.00001 | 0.00006 | -0.00027 | 0.00010 | -0.00029 |
| 4 | -0.00000 | -0.00006 | -0.00002 | -0.00006 | -0.00001 | 0.00049 | -0.00003 | 0.00044 |
| 5 | 0.00000 | 0.00002 | 0.00001 | 0.00001 | -0.00001 | 0.00003 | 0.00002 | 0.00003 |
| 6 | -0.00001 | -0.00009 | 0.00002 | -0.00001 | -0.00008 | -0.00021 | -0.00113 | -0.00005 |
| 7 | -0.00001 | -0.00008 | 0.00002 | -0.00007 | 0.00003 | -0.00001 | -0.00020 | -0.00006 |
| 8 | -0.00002 | -0.00017 | -0.00010 | -0.00013 | 0.00035 | 0.00023 | 0.00003 | 0.00025 |
| 9 | 0.00010 | 0.00008 | 0.00009 | 0.00006 | -0.00007 | -0.00011 | -0.00021 | -0.00003 |
| 10 | -0.00005 | -0.00019 | -0.00000 | -0.00019 | -0.00005 | 0.00026 | -0.00011 | 0.00003 |
| 11 | -0.00016 | 0.00001 | 0.00063 | 0.00003 | 0.00002 | -0.00050 | 0.00012 | -0.00011 |
| 12 | -0.00011 | -0.00027 | 0.00011 | 0.00011 | -0.00123 | 0.00015 | -0.00053 | 0.00004 |
| 13 | -0.00254 | 0.00184 | 0.00012 | -0.00016 | -0.00035 | 0.00739 | 0.00004 | -0.00013 |
| 14 | 0.00014 | 0.00256 | 0.00040 | 0.00002 | 0.00392 | -0.00179 | 0.00045 | -0.00068 |
| 15 | 0.01181 | 0.00359 | 0.00126 | -0.00032 | -0.00062 | 0.00141 | 0.00039 | 0.00015 |
| 16 | 0.00903 | 0.00147 | 0.00656 | -0.00080 | -0.00090 | 0.02374 | -0.00241 | -0.00007 |
| 17 | 0.05751 | 0.05574 | 0.00092 | 0.00120 | 0.00167 | 0.00355 | 0.00002 | 0.00065 |
| 18 | 0.01352 | 0.00156 | 0.00000 | -0.00347 | 0.00030 | 0.00133 | 0.00006 | -0.00067 |
| 19 | 0.00024 | 0.00662 | -0.00004 | -0.00089 | 0.00320 | 0.00103 | 0.00004 | 0.00034 |
| 20 | 0.00289 | 0.00235 | 0.00011 | -0.00035 | -0.00074 | -0.00052 | 0.00007 | -0.00014 |
| 21 | 0.17661 | 0.21835 | 0.00023 | -0.00143 | 0.00243 | 0.00046 | 0.00008 | -0.00005 |
| 22 | 0.01017 | 0.01667 | -0.00006 | 0.00030 | 0.00151 | 0.00197 | -0.00007 | -0.00063 |
| 23 | -0.00088 | 0.00157 | -0.00003 | 0.00049 | 0.00074 | -0.00038 | -0.00000 | -0.00011 |
| 24 | 0.00138 | 0.00173 | -0.00005 | -0.00038 | -0.00016 | 0.00118 | -0.00001 | -0.00007 |
| 25 | 0.00037 | -0.00013 | 0.00007 | -0.00019 | 0.00020 | 0.00126 | -0.00002 | -0.00015 |
| 26 | 0.00189 | -0.00284 | -0.00001 | -0.00014 | -0.00031 | 0.00150 | 0.00001 | 0.00013 |
| 27 | -0.00000 | -0.00005 | -0.00000 | 0.00019 | 0.00001 | 0.00029 | 0.00000 | 0.00002 |

Cells carried by the artifact: 224 of 224 (8 columns x 28 layers).

### Removal effect, d_follow (full cache)

Pooled removal effect on d_follow per cell (mean over the unit-contexts the row exists in; `not reported` where no row carries the cell). Layers down; keys and values by region across.

| Layer | k/options | k/ending | k/prefix | k/tail8 | v/options | v/ending | v/prefix | v/tail8 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0.00000 | 0.00000 | 0.00000 | 0.00000 | -0.00000 | -0.00005 | 0.00003 | -0.00005 |
| 1 | -0.00001 | -0.00000 | -0.00001 | -0.00001 | 0.00002 | -0.00006 | -0.00004 | -0.00002 |
| 2 | 0.00000 | -0.00001 | 0.00007 | -0.00000 | -0.00004 | -0.00013 | 0.00013 | -0.00005 |
| 3 | 0.00000 | -0.00001 | 0.00001 | 0.00000 | 0.00003 | 0.00005 | 0.00002 | 0.00007 |
| 4 | -0.00000 | -0.00000 | -0.00000 | -0.00000 | 0.00000 | 0.00005 | -0.00005 | 0.00002 |
| 5 | -0.00000 | 0.00003 | 0.00000 | 0.00002 | 0.00001 | -0.00002 | 0.00005 | -0.00001 |
| 6 | -0.00000 | -0.00002 | 0.00003 | -0.00001 | 0.00004 | -0.00012 | 0.00005 | -0.00007 |
| 7 | -0.00000 | -0.00007 | -0.00002 | -0.00006 | -0.00004 | 0.00008 | -0.00007 | 0.00005 |
| 8 | 0.00003 | -0.00001 | -0.00005 | -0.00002 | 0.00001 | 0.00016 | -0.00018 | 0.00011 |
| 9 | -0.00002 | -0.00003 | -0.00011 | -0.00002 | 0.00008 | 0.00006 | 0.00015 | -0.00000 |
| 10 | -0.00000 | -0.00001 | -0.00003 | 0.00004 | -0.00002 | 0.00017 | 0.00004 | 0.00007 |
| 11 | 0.00002 | 0.00005 | 0.00025 | 0.00003 | 0.00003 | -0.00008 | 0.00044 | -0.00009 |
| 12 | -0.00027 | -0.00024 | 0.00007 | -0.00000 | 0.00054 | -0.00041 | -0.00018 | 0.00000 |
| 13 | -0.00093 | -0.00079 | 0.00011 | -0.00011 | -0.00119 | 0.00077 | 0.00025 | 0.00007 |
| 14 | 0.00056 | -0.00004 | 0.00010 | -0.00008 | 0.00065 | -0.00012 | 0.00006 | -0.00015 |
| 15 | 0.00701 | 0.00083 | 0.00046 | -0.00005 | 0.00067 | 0.00046 | -0.00055 | 0.00000 |
| 16 | 0.00353 | 0.00029 | 0.00079 | -0.00041 | 0.00010 | 0.00119 | -0.00031 | -0.00006 |
| 17 | 0.01859 | 0.00978 | -0.00005 | 0.00022 | 0.00137 | 0.00061 | -0.00031 | 0.00006 |
| 18 | 0.01192 | 0.00196 | 0.00012 | -0.00141 | 0.00098 | 0.00022 | 0.00001 | -0.00010 |
| 19 | -0.00001 | -0.00016 | 0.00025 | -0.00024 | 0.00168 | 0.00074 | 0.00003 | 0.00054 |
| 20 | 0.00230 | 0.00205 | 0.00007 | -0.00011 | 0.00031 | -0.00070 | 0.00009 | -0.00002 |
| 21 | 0.07236 | 0.08739 | 0.00013 | 0.00013 | 0.00095 | 0.00059 | -0.00009 | -0.00016 |
| 22 | 0.01084 | 0.01253 | -0.00011 | 0.00024 | 0.00033 | 0.00001 | -0.00006 | -0.00035 |
| 23 | -0.00079 | 0.00013 | 0.00002 | 0.00002 | 0.00025 | -0.00020 | -0.00004 | -0.00001 |
| 24 | 0.00105 | -0.00001 | 0.00002 | -0.00008 | -0.00018 | -0.00022 | 0.00002 | -0.00006 |
| 25 | -0.00006 | -0.00022 | -0.00003 | -0.00016 | -0.00018 | -0.00023 | -0.00061 | -0.00005 |
| 26 | 0.00227 | -0.00073 | -0.00003 | -0.00028 | -0.00022 | 0.00179 | 0.00021 | 0.00011 |
| 27 | 0.00014 | -0.00045 | -0.00001 | 0.00021 | 0.00002 | -0.00006 | 0.00000 | 0.00002 |

Cells carried by the artifact: 224 of 224 (8 columns x 28 layers).

## Additivity

A1: the sum of the 224 removal effects divided by the total effect (`fused - base`) on each readout, family-bootstrapped; additive when the ratio interval is inside the pre-registered [0.8, 1.2] band.

Read from `A1`.

| Field | Value |
| --- | --- |
| additive_on | full|d_answer, full|d_follow, residual|d_follow |
| band | 0.8, 1.2 |
| cells_per_readout | 224.00000 |
| cells_per_layer | 8.00000 |
| double_counted_positions_per_part | 8.00000 |
| note | The regions are not a partition: tail8 is a subset of ending, so A1's sum of the CELLS removal effects counts the last eight cached positions twice and the second pass's layer sum counts them twice per part. Section 2.5's A1 rule is its own [0.8, 1.2] band, which tolerates the overlap; the cells are not redefined. |
| partition | options, ending, prefix |
| subset | tail8 |
| tail8_inside_ending | True |
| passed | False |
| passed_all_blocks | False |
| additive | False |
| band | 0.8, 1.2 |
| ci95 | 0.7817626656093679, 1.0378770310266225 |
| degenerate_families | 0.00000 |
| degenerate_unit_contexts | 0.00000 |
| mean | 0.92151 |
| mean_in_band | True |
| n_families | 8.00000 |
| passed | True |
| per_family | 0.997184532568074, 0.9731684219530705, 1.0164812060732158, 1.0454889959080644, 0.6737267631577722, 1.140521731842135, 0.5500507681882303, 0.9754520303104381 |
| additive | True |
| band | 0.8, 1.2 |
| ci95 | 0.8135484504216075, 1.032182852046273 |
| degenerate_families | 0.00000 |
| degenerate_unit_contexts | 0.00000 |
| mean | 0.92601 |
| mean_in_band | True |
| n_families | 8.00000 |
| passed | True |
| per_family | 0.902175016910537, 1.0021278356209244, 0.7855799677487387, 1.023182651301162, 1.1320593936114018, 1.10115373628906, 0.6413626012228202, 0.8204022786236236 |
| additive | True |
| band | 0.8, 1.2 |
| ci95 | 0.9622283931559183, 0.9874676673266225 |
| degenerate_families | 0.00000 |
| degenerate_unit_contexts | 0.00000 |
| mean | 0.97553 |
| mean_in_band | True |
| n_families | 8.00000 |
| passed | True |
| per_family | 0.9804379347845219, 0.982412157300353, 0.9664511640482696, 0.9991223205632322, 0.9891048441410966, 0.9433224710548951, 0.9528626989831019, 0.9905581873482217 |
| additive | True |
| band | 0.8, 1.2 |
| ci95 | 0.9865865645910938, 1.0341721117139797 |
| degenerate_families | 0.00000 |
| degenerate_unit_contexts | 0.00000 |
| mean | 1.00544 |
| mean_in_band | True |
| n_families | 8.00000 |
| passed | True |
| per_family | 1.0037407777316818, 0.9988778431721022, 0.9777640392906036, 0.9762899136822032, 1.0974142412044186, 0.9870090456669605, 0.999058366405194, 1.0033477923404939 |
| additive | False |
| band | 0.8, 1.2 |
| ci95 | 0.3385925068318777, 0.43482877191004377 |
| degenerate_families | 0.00000 |
| degenerate_unit_contexts | 0.00000 |
| mean | 0.38600 |
| mean_in_band | False |
| n_families | 8.00000 |
| passed | True |
| per_family | 0.40257384754351627, 0.3575713274062889, 0.4410618975818962, 0.3329231447774973, 0.46117517929889973, 0.2961356538128427, 0.49517451103897975, 0.3013464336142865 |
| additive | False |
| band | 0.8, 1.2 |
| ci95 | 0.6883179950646812, 4.865035784528495 |
| degenerate_families | 0.00000 |
| degenerate_unit_contexts | 0.00000 |
| mean | 2.40851 |
| mean_in_band | False |
| n_families | 8.00000 |
| passed | True |
| per_family | 1.4067794666161384, 0.780008050346997, 1.397582113423546, 10.333240537348573, 3.9963857166717527, 0.8357738393114177, 0.28404352815939077, 0.2342699063411775 |
| additive | False |
| band | 0.8, 1.2 |
| ci95 | 0.9406778853071298, 1.4238945345250678 |
| degenerate_families | 0.00000 |
| degenerate_unit_contexts | 0.00000 |
| mean | 1.14085 |
| mean_in_band | True |
| n_families | 8.00000 |
| passed | True |
| per_family | 1.1261952257787906, 2.0319593188616767, 1.1221856236271552, 1.0028196530582512, 0.906108542490808, 0.7857925001058936, 1.2346780534391204, 0.9170849569525351 |
| additive | False |
| band | 0.8, 1.2 |
| ci95 | 0.8148799004908315, 1.3752199930145146 |
| degenerate_families | 0.00000 |
| degenerate_unit_contexts | 0.00000 |
| mean | 1.04127 |
| mean_in_band | True |
| n_families | 8.00000 |
| passed | True |
| per_family | 0.7703957988118348, 0.700282028761066, 1.0180438192723884, 0.8889257514823684, 0.83020514281015, 0.8393914876700594, 2.12582297569582, 1.1570684236043152 |
| additive | False |
| band | 0.8, 1.2 |
| ci95 | 0.9670501954999862, 1.2631735902191417 |
| degenerate_families | 0.00000 |
| degenerate_unit_contexts | 0.00000 |
| mean | 1.07868 |
| mean_in_band | True |
| n_families | 8.00000 |
| passed | True |
| per_family | 0.9861082950091133, 0.9415060018268224, 0.9970042894530782, 1.008425529713734, 0.9165398025209736, 1.0619850702769575, 1.023808131733179, 1.6940810986785886 |
| additive | False |
| band | 0.8, 1.2 |
| ci95 | -0.07505154083882751, 1.153885622950925 |
| degenerate_families | 0.00000 |
| degenerate_unit_contexts | 0.00000 |
| mean | 0.70884 |
| mean_in_band | False |
| n_families | 8.00000 |
| passed | False |
| per_family | 1.032543467839692, 1.0192153757731126, 0.9954495139036542, -1.9350922307176712, 1.167087956544512, 1.0536169809616587, 1.3598533551967205, 0.9780083395933568 |
| additive | True |
| band | 0.8, 1.2 |
| ci95 | 0.9749814287789508, 1.0016470600399623 |
| degenerate_families | 0.00000 |
| degenerate_unit_contexts | 0.00000 |
| mean | 0.98777 |
| mean_in_band | True |
| n_families | 8.00000 |
| passed | True |
| per_family | 0.9861082950091133, 0.9992791325407853, 0.97047828982952, 1.024341880166534, 0.9854896520558528, 0.9626275967231718, 0.969994627673559, 1.0038595772293049 |
| additive | True |
| band | 0.8, 1.2 |
| ci95 | 0.9818951547279838, 1.016919117532654 |
| degenerate_families | 0.00000 |
| degenerate_unit_contexts | 0.00000 |
| mean | 1.00034 |
| mean_in_band | True |
| n_families | 8.00000 |
| passed | True |
| per_family | 0.9829065967974526, 1.033753240204618, 1.004848335478481, 0.9510634619549244, 1.0180964643210388, 1.0034503394081236, 1.0258021346129444, 0.9827677197925011 |
| primary | mean|d_push, residual|d_follow, full|d_follow |
| additive | True |
| band | 0.8, 1.2 |
| cache | full |
| ci95 | 0.8144900937735422, 1.0116470487177702 |
| degenerate_families | 0.00000 |
| degenerate_unit_contexts | 0.00000 |
| mean | 0.92376 |
| mean_in_band | True |
| n_families | 8.00000 |
| object | full |
| passed | True |
| per_family | 0.9496797747393055, 0.9876481287869974, 0.9010305869109774, 1.034335823604613, 0.902893078384587, 1.1208377340655973, 0.5957066847055252, 0.8979271544670309 |
| readout | d_answer |
| revert_target | mean |
| additive | True |
| band | 0.8, 1.2 |
| cache | full |
| ci95 | 0.9772443187104832, 1.007871462942623 |
| degenerate_families | 0.00000 |
| degenerate_unit_contexts | 0.00000 |
| mean | 0.99049 |
| mean_in_band | True |
| n_families | 8.00000 |
| object | full |
| passed | True |
| per_family | 0.9920893562581018, 0.9906450002362275, 0.9721076016694365, 0.9877061171227176, 1.0432595426727576, 0.9651657583609279, 0.975960532694148, 0.9969529898443577 |
| readout | d_follow |
| revert_target | mean |
| additive | False |
| band | 0.8, 1.2 |
| cache | mean |
| ci95 | 0.5407454021521045, 2.627779218542649 |
| degenerate_families | 0.00000 |
| degenerate_unit_contexts | 0.00000 |
| mean | 1.39725 |
| mean_in_band | False |
| n_families | 8.00000 |
| object | mean |
| passed | True |
| per_family | 0.9046766570798275, 0.5687896888766428, 0.919322005502721, 5.333081841063036, 2.228780447985326, 0.5659547465621302, 0.38960901959918526, 0.267808169977732 |
| readout | d_answer |
| revert_target | base |
| additive | False |
| band | 0.8, 1.2 |
| cache | mean |
| ci95 | 0.924789767570885, 1.2972020778326572 |
| degenerate_families | 0.00000 |
| degenerate_unit_contexts | 0.00000 |
| mean | 1.09106 |
| mean_in_band | True |
| n_families | 8.00000 |
| object | mean |
| passed | True |
| per_family | 0.9482955122953128, 1.3661206738113711, 1.0701147214497717, 0.9458727022703098, 0.868156842650479, 0.8125919938879766, 1.6802505145674702, 1.037076690278425 |
| readout | d_push |
| revert_target | base |
| additive | False |
| band | 0.8, 1.2 |
| cache | residual |
| ci95 | 0.4806927707688605, 1.1534615315385435 |
| degenerate_families | 0.00000 |
| degenerate_unit_contexts | 0.00000 |
| mean | 0.89376 |
| mean_in_band | True |
| n_families | 8.00000 |
| object | residual |
| passed | True |
| per_family | 1.0093258814244028, 0.9803606887999676, 0.9962269016783663, -0.46333335050196867, 1.0418138795327427, 1.057801025619308, 1.1918307434649495, 1.3360447191359726 |
| readout | d_answer |
| revert_target | base |
| additive | True |
| band | 0.8, 1.2 |
| cache | residual |
| ci95 | 0.9875252954336389, 1.0018454704905897 |
| degenerate_families | 0.00000 |
| degenerate_unit_contexts | 0.00000 |
| mean | 0.99405 |
| mean_in_band | True |
| n_families | 8.00000 |
| object | residual |
| passed | True |
| per_family | 0.984507445903283, 1.0165161863727015, 0.9876633126540004, 0.9877026710607291, 1.0017930581884458, 0.9830389680656477, 0.9978983811432516, 0.993313648510903 |
| readout | d_follow |
| revert_target | base |
| full | mean |
| mean | base |
| residual | base |

Summary: not reported, passed not reported.

The measured total effect on `d_push`: 2.27646 [2.06644, 2.46555], against a sum over 0 pooled cells.

Regions overlap: `tail8` sits inside `ending`, so the last eight positions of every layer and part are counted twice by the sum; the artifact carries no pooled cell to quantify that share: not reported.

Cell effects: not reported.

## Separation

A3: the overlap between the `d_push` carrier set and the `d_follow` carrier set. An empty overlap supports S3's O1 (the two effects read different cells); a full one supports S3's O2.

Read from `A3`.

| Field | Value |
| --- | --- |
| d_follow | 21/k/ending, 21/k/options |
| d_push | 10 entries |
| mean_push | none |
| n_overlap | 0.00000 |
| overlap | none |
| residual_follow | none |
| full_follow | 21/k/ending, 21/k/options |
| jaccard | 0.00000 |
| mean_push | 10 entries |
| n_full_follow | 2.00000 |
| n_mean_push | 10.00000 |
| n_overlap | 0.00000 |
| n_residual_follow | 2.00000 |
| overlap_mean_push_vs_full_follow | none |
| overlap_mean_push_vs_residual_follow | none |
| overlap_residual_vs_full | 21/k/ending, 21/k/options |
| passed | True |
| residual_follow | 21/k/ending, 21/k/options |
| rule | cumulative (R4.4) |
| supports | O1 of S3 |
| verdict | O1 |

`d_push` carriers: 10 cell(s): 14/v/ending, 5/v/ending, 3/v/ending, 6/v/ending, 16/k/tail8, 2/v/ending, 1/v/ending, 19/k/tail8, 14/v/tail8, 18/v/ending

`d_follow` carriers: 2 cell(s): 21/k/ending, 21/k/options

A2 as ANALYSIS.json reports it:

Read from `A2`.

| Field | Value |
| --- | --- |
| full|d_answer | distributed |
| full|d_follow | distributed |
| mean|d_answer | distributed |
| mean|d_push | distributed |
| residual|d_answer | distributed |
| residual|d_follow | distributed |
| full|d_answer | none |
| full|d_follow | none |
| mean|d_answer | none |
| mean|d_push | none |
| residual|d_answer | none |
| residual|d_follow | none |
| ci95 | 0.0, 0.0 |
| mean | 0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00000 |
| ci95 | 0.0, 0.0 |
| mean | 0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00000 |
| ci95 | 0.0, 0.0 |
| mean | 0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00000 |
| ci95 | 0.0, 0.0 |
| mean | 0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00000 |
| ci95 | -5.458667874336243e-05, 6.909482181072235e-05 |
| mean | 0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00001 |
| ci95 | -6.053503602743149e-05, 2.402178943157208e-05 |
| mean | -0.00002 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00002 |
| ci95 | -9.925011545419693e-05, 2.703070640563965e-05 |
| mean | -0.00003 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00003 |
| ci95 | -3.335811197757721e-05, 6.574299186468124e-05 |
| mean | 0.00002 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00002 |
| ci95 | -3.83574515581131e-05, 1.8961727619171143e-06 |
| mean | -0.00002 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00002 |
| ci95 | -7.778406143188477e-06, 8.843839168548584e-06 |
| mean | 0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00000 |
| ci95 | -8.588656783103943e-06, 1.2421049177646637e-05 |
| mean | 0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00000 |
| ci95 | -1.2821587733924388e-05, 5.793757736682892e-06 |
| mean | -0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00000 |
| ci95 | -2.985447645187378e-05, 0.00022618845105171204 |
| mean | 0.00008 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00008 |
| ci95 | -7.270090281963348e-05, 0.00014308870304375904 |
| mean | 0.00004 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00004 |
| ci95 | -3.705732524394989e-05, 0.00014946050941944122 |
| mean | 0.00004 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00004 |
| ci95 | -1.164805144071579e-05, 0.0001248326152563095 |
| mean | 0.00005 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00005 |
| ci95 | -0.00013280846178531647, 0.00011399225331842912 |
| mean | -0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00001 |
| ci95 | -6.943941116333008e-05, 5.844980478286743e-05 |
| mean | 0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00000 |
| ci95 | -9.861774742603302e-05, 7.926113903522491e-05 |
| mean | -0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00001 |
| ci95 | -9.837839752435684e-05, 5.753990262746811e-05 |
| mean | -0.00003 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00003 |
| ci95 | -0.00017392542213201523, -3.791879862546921e-05 |
| mean | -0.00011 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00011 |
| ci95 | -0.00013807788491249084, 0.0001805922714993358 |
| mean | 0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00001 |
| ci95 | -0.00029623787850141525, 0.00010983459651470184 |
| mean | -0.00009 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00009 |
| ci95 | -0.000128195621073246, 6.403215229511261e-05 |
| mean | -0.00003 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00003 |
| ci95 | -0.0001290924847126007, 0.00027513597160577774 |
| mean | 0.00007 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00007 |
| ci95 | -0.00013667531311511993, 6.577186286449432e-05 |
| mean | -0.00004 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00004 |
| ci95 | -0.0006017396226525307, 0.00022951755672693256 |
| mean | -0.00017 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00017 |
| ci95 | -6.138533353805542e-05, 5.773082375526428e-05 |
| mean | -0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00001 |
| ci95 | -0.0002755960449576378, 0.00045122019946575165 |
| mean | 0.00007 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00007 |
| ci95 | -0.00025637634098529816, 0.0003252783790230751 |
| mean | 0.00005 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00005 |
| ci95 | -0.0011605769395828247, 0.0009529069066047668 |
| mean | -0.00011 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00011 |
| ci95 | -6.712973117828369e-06, 0.00018399115651845932 |
| mean | 0.00009 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00009 |
| ci95 | -0.0001779906451702118, 0.00032016076147556305 |
| mean | 0.00008 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00008 |
| ci95 | -5.678040906786783e-07, 0.00043138395994901657 |
| mean | 0.00021 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00021 |
| ci95 | -0.00029433146119117737, 0.0002596229314804077 |
| mean | -0.00003 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00003 |
| ci95 | -2.201274037361145e-05, 0.00012450478971004486 |
| mean | 0.00005 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00005 |
| ci95 | 2.6192516088485718e-05, 0.0006446922197937965 |
| mean | 0.00032 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00032 |
| ci95 | -0.0005692678038030863, 0.0004137009382247925 |
| mean | -0.00010 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00010 |
| ci95 | -0.000630074692890048, 0.0009733010083436966 |
| mean | 0.00017 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00017 |
| ci95 | -2.0180828869342804e-05, 0.00010703227017074839 |
| mean | 0.00004 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00004 |
| ci95 | -0.0004487447440624237, 0.0004075048491358757 |
| mean | -0.00004 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00004 |
| ci95 | -0.0003104396164417267, 0.0004373602569103241 |
| mean | 0.00007 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00007 |
| ci95 | -0.0003612646833062172, 0.0003935983404517174 |
| mean | 0.00007 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00007 |
| ci95 | -0.0003501689061522484, 8.275173604488373e-05 |
| mean | -0.00013 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00013 |
| ci95 | -0.0010171793401241302, 0.00012950412929058075 |
| mean | -0.00043 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00043 |
| ci95 | -0.00048117712140083313, 0.0009643873199820518 |
| mean | 0.00025 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00025 |
| ci95 | -0.00027550384402275085, 0.000531456433236599 |
| mean | 0.00013 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00013 |
| ci95 | -0.00021377205848693848, 0.0002054646611213684 |
| mean | 0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00000 |
| ci95 | -0.0004071500152349472, 0.00015189964324235916 |
| mean | -0.00011 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00011 |
| ci95 | -0.0008954005315899849, 0.00018644651863724022 |
| mean | -0.00032 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00032 |
| ci95 | -0.0001503676176071167, 0.0003264751285314561 |
| mean | 0.00007 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00007 |
| ci95 | -0.00019402708858251572, 0.00016401526518166113 |
| mean | -0.00002 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00002 |
| ci95 | -0.0005295909941196442, 0.0008748620748519897 |
| mean | 0.00015 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00015 |
| ci95 | -0.001451568678021431, -7.078051567077637e-08 |
| mean | -0.00065 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00065 |
| ci95 | -0.0004583951085805893, 0.0002469941973686218 |
| mean | -0.00008 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00008 |
| ci95 | -9.798817336559296e-05, 0.000485406257212162 |
| mean | 0.00014 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00014 |
| ci95 | -0.0009849835187196732, -7.821992039680481e-05 |
| mean | -0.00050 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00050 |
| ci95 | -0.00649068970233202, -0.0010515954345464706 |
| mean | -0.00345 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00345 |
| ci95 | -0.0007595513015985489, 0.0011174343526363373 |
| mean | 0.00025 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00025 |
| ci95 | -9.37366858124733e-05, 8.852686733007431e-05 |
| mean | -0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00001 |
| ci95 | -0.0006154673174023628, 3.0918046832084656e-05 |
| mean | -0.00026 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00026 |
| ci95 | -0.0015000682324171066, 0.0005080848932266235 |
| mean | -0.00043 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00043 |
| ci95 | -0.0007201489061117172, 0.00034993328154087067 |
| mean | -0.00018 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00018 |
| ci95 | -0.0001273173838853836, 7.876753807067871e-05 |
| mean | -0.00002 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00002 |
| ci95 | -0.0011428046505898232, 0.0010571489110589027 |
| mean | 0.00012 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00012 |
| ci95 | -0.0029810452833771706, -0.000337185338139534 |
| mean | -0.00148 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00148 |
| ci95 | -0.0015893131494522095, 0.001391613855957985 |
| mean | -0.00012 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00012 |
| ci95 | 5.503743886947632e-05, 0.0008301073685288429 |
| mean | 0.00045 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00045 |
| ci95 | -0.0018941722810268402, 0.000335007905960083 |
| mean | -0.00081 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00081 |
| ci95 | -0.0006379261612892151, 0.0006609717383980751 |
| mean | -0.00004 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00004 |
| ci95 | -0.0026641786098480225, 0.0021533742547035217 |
| mean | -0.00020 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00020 |
| ci95 | -0.00014487653970718384, 0.00038467906415462494 |
| mean | 0.00012 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00012 |
| ci95 | -0.008963515050709248, -0.0020484384149312973 |
| mean | -0.00545 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00545 |
| ci95 | -0.012406740337610245, -0.00033984892070293427 |
| mean | -0.00561 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00561 |
| ci95 | -0.001512099988758564, 0.002770642749965191 |
| mean | 0.00065 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00065 |
| ci95 | -0.00048662349581718445, 0.0003993576392531395 |
| mean | -0.00005 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00005 |
| ci95 | -0.0008322726935148239, 0.00027787312865257263 |
| mean | -0.00027 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00027 |
| ci95 | -0.0006943289190530777, 0.00020438339561223984 |
| mean | -0.00025 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00025 |
| ci95 | 0.0006287470459938049, 0.005821089260280132 |
| mean | 0.00339 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00339 |
| ci95 | -0.0001235632225871086, 8.182507008314133e-05 |
| mean | -0.00002 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00002 |
| ci95 | -0.0022414233535528183, 0.0018181921914219856 |
| mean | -0.00019 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00019 |
| ci95 | -0.006170386448502541, 0.0007110928650945432 |
| mean | -0.00267 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00267 |
| ci95 | -0.00040979310870170593, -6.194226443767548e-05 |
| mean | -0.00023 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00023 |
| ci95 | -5.127768963575363e-05, 0.0013666143640875816 |
| mean | 0.00076 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00076 |
| ci95 | -0.0015284083783626556, 0.0003254096955060959 |
| mean | -0.00060 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00060 |
| ci95 | -0.0004456605296581983, 0.0011942442506551743 |
| mean | 0.00035 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00035 |
| ci95 | -0.0007286667823791504, -0.00015334412455558777 |
| mean | -0.00043 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00043 |
| ci95 | -0.0003073187544941902, 0.0002469010651111603 |
| mean | -0.00004 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00004 |
| ci95 | -0.0001905889715999364, 0.00039833784103393555 |
| mean | 0.00011 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00011 |
| ci95 | -0.0018322933465242386, 0.0023075705394148827 |
| mean | 0.00009 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00009 |
| ci95 | -0.0003164215013384819, 4.035327583551407e-05 |
| mean | -0.00013 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00013 |
| ci95 | -0.0002686167135834694, 0.0003962703049182892 |
| mean | 0.00006 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00006 |
| ci95 | -0.0006366018205881119, 2.46390700340271e-05 |
| mean | -0.00030 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00030 |
| ci95 | -0.0012769363820552826, 0.00047517940402030945 |
| mean | -0.00040 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00040 |
| ci95 | -0.0001844707876443863, 0.0001369323581457138 |
| mean | -0.00004 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00004 |
| ci95 | -0.0003502862760797143, -2.2057443857192993e-05 |
| mean | -0.00019 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00019 |
| ci95 | -2.859160304069519e-05, 3.33636999130249e-05 |
| mean | 0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00000 |
| ci95 | -9.017996490001678e-06, 7.236609235405935e-07 |
| mean | -0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00000 |
| ci95 | -0.00014517195522785185, 1.7292797565460205e-05 |
| mean | -0.00006 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00006 |
| ci95 | -3.093616105616092e-05, 2.255663275718689e-05 |
| mean | -0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00000 |
| ci95 | -0.0001339949667453766, 0.00029844797682017127 |
| mean | 0.00007 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00007 |
| ci95 | -8.676557336002588e-05, 6.368570029735565e-05 |
| mean | -0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00001 |
| ci95 | -0.00023510493338108063, 0.0004363921936601403 |
| mean | 0.00009 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00009 |
| ci95 | -3.327801823616028e-05, 0.00023990124464035034 |
| mean | 0.00011 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00011 |
| ci95 | -0.0019216220825910568, 0.00038594924844801435 |
| mean | -0.00065 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00065 |
| ci95 | -0.0028975941240787506, 0.0009682523086667061 |
| mean | -0.00091 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00091 |
| ci95 | -0.000320152728818357, 0.00034859776496887207 |
| mean | 0.00006 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00006 |
| ci95 | -0.00031454022973775864, 0.000512072816491127 |
| mean | 0.00013 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00013 |
| ci95 | -0.00017705766949802638, 0.0005705971270799637 |
| mean | 0.00020 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00020 |
| ci95 | -0.00010772107634693373, 0.001007929956540466 |
| mean | 0.00042 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00042 |
| ci95 | -0.00015688524581491944, 6.732717156410217e-05 |
| mean | -0.00005 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00005 |
| ci95 | -0.0001911204308271408, 7.677450776100159e-05 |
| mean | -0.00005 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00005 |
| ci95 | -0.027832599356770515, -0.010925183072686195 |
| mean | -0.01989 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.01989 |
| ci95 | -0.05596255883574486, 0.009388295002281666 |
| mean | -0.02208 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.02208 |
| ci95 | -0.00039770733565092087, 0.0005200337618589401 |
| mean | 0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00001 |
| ci95 | -6.285791750997304e-05, 0.0002810126170516014 |
| mean | 0.00008 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00008 |
| ci95 | -0.0010404568165540695, -0.0001864088233560321 |
| mean | -0.00063 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00063 |
| ci95 | -0.0008749790489673614, -0.0001580687239766121 |
| mean | -0.00051 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00051 |
| ci95 | -0.0003865612670779228, 0.00020965654402971268 |
| mean | -0.00010 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00010 |
| ci95 | -4.8833899199962616e-05, 7.203873246908188e-05 |
| mean | 0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00001 |
| ci95 | -0.0117161450907588, -0.0013338671997189522 |
| mean | -0.00626 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00626 |
| ci95 | -0.005345962010324001, 2.6891008019447327e-05 |
| mean | -0.00230 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00230 |
| ci95 | -0.00021410919725894928, 0.00044594332575798035 |
| mean | 0.00013 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00013 |
| ci95 | -0.00016025546938180923, -7.49342143535614e-06 |
| mean | -0.00008 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00008 |
| ci95 | -0.00048250705003738403, 0.00043588317930698395 |
| mean | 0.00002 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00002 |
| ci95 | -0.0006358275422826408, 0.0007279571145772934 |
| mean | 0.00003 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00003 |
| ci95 | 3.464799374341965e-05, 0.0001425873488187791 |
| mean | 0.00008 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00008 |
| ci95 | -1.6093254089355469e-06, 0.00016972515732049942 |
| mean | 0.00009 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00009 |
| ci95 | -0.0004035215824842453, 8.440576493740082e-06 |
| mean | -0.00019 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00019 |
| ci95 | -3.015529364347458e-05, 0.00045789964497089386 |
| mean | 0.00021 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00021 |
| ci95 | -0.0001939535140991211, 0.00015676114708185196 |
| mean | -0.00003 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00003 |
| ci95 | -8.098222315311432e-05, 5.8684172108769506e-05 |
| mean | -0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00001 |
| ci95 | -7.572583854198456e-05, 0.00015474297106266022 |
| mean | 0.00004 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00004 |
| ci95 | -0.00041214190423488617, 0.0003177104517817497 |
| mean | -0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00001 |
| ci95 | -0.00012488996144384144, 0.00015216832980513603 |
| mean | 0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00001 |
| ci95 | -4.362314939498901e-06, 2.4339300580322803e-05 |
| mean | 0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00001 |
| ci95 | 8.018128573894501e-05, 0.0006366272456943997 |
| mean | 0.00039 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00039 |
| ci95 | -0.0008817780762910843, 0.0005825213622301817 |
| mean | -0.00017 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00017 |
| ci95 | -8.59629362821579e-05, 6.742030382156372e-05 |
| mean | -0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00001 |
| ci95 | -8.479412645101545e-06, 0.00016148202121257782 |
| mean | 0.00007 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00007 |
| ci95 | -3.6364421248435944e-06, 0.0002785632386803627 |
| mean | 0.00014 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00014 |
| ci95 | -0.00022777912672609086, 0.0004900619387626648 |
| mean | 0.00010 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00010 |
| ci95 | -0.00019807182252407074, 0.0004288116469979286 |
| mean | 0.00010 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00010 |
| ci95 | -1.1650845408439636e-05, 5.5429525673389435e-05 |
| mean | 0.00002 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00002 |
| ci95 | 3.098137676715851e-05, 0.00033263224177062514 |
| mean | 0.00018 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00018 |
| ci95 | -0.00027471408247947693, 7.924996316432953e-05 |
| mean | -0.00008 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00008 |
| ci95 | -6.975606083869934e-07, 0.00019133277237415314 |
| mean | 0.00012 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00012 |
| ci95 | -8.439645171165466e-06, 0.00012160558253526688 |
| mean | 0.00005 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00005 |
| ci95 | -5.5573089048266385e-05, 0.00019561219960451126 |
| mean | 0.00007 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00007 |
| ci95 | -9.513460099697113e-05, 0.00024372991174459457 |
| mean | 0.00009 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00009 |
| ci95 | -0.00040838122367858887, 0.0009101033210754395 |
| mean | 0.00027 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00027 |
| ci95 | -4.61433082818985e-05, 4.4172629714012146e-05 |
| mean | 0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00000 |
| ci95 | -3.0044466257095337e-05, 0.0013276776298880577 |
| mean | 0.00063 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00063 |
| ci95 | -0.001349317841231823, 0.0002881539985537529 |
| mean | -0.00051 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00051 |
| ci95 | -0.00012698397040367126, 0.00014837831258773804 |
| mean | 0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00001 |
| ci95 | -1.0166084393858891e-05, 0.0002797618508338928 |
| mean | 0.00013 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00013 |
| ci95 | -0.001126270741224289, -0.00010100193321704865 |
| mean | -0.00057 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00057 |
| ci95 | -0.0003409888595342636, 0.0003624027594923973 |
| mean | 0.00005 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00005 |
| ci95 | -0.0003921611234545707, 0.0002343449741601944 |
| mean | -0.00005 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00005 |
| ci95 | -7.992330938577652e-05, 3.8294121623039246e-05 |
| mean | -0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00001 |
| ci95 | -9.074900299310684e-05, 0.0006202904507517819 |
| mean | 0.00026 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00026 |
| ci95 | -0.00011658575385808945, 4.161521792411804e-05 |
| mean | -0.00004 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00004 |
| ci95 | -4.224758595228195e-05, 4.279282875359066e-05 |
| mean | 0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00000 |
| ci95 | -5.613639950752258e-05, 9.6932053565979e-05 |
| mean | 0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00001 |
| ci95 | -6.728991866111755e-05, 0.0002605076879262924 |
| mean | 0.00010 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00010 |
| ci95 | -2.800486981868744e-05, 2.6074051856994672e-05 |
| mean | -0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00000 |
| ci95 | -5.625938065350056e-05, 4.628300666809082e-05 |
| mean | -0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00000 |
| ci95 | -1.3392418622970581e-05, 3.324635326862335e-05 |
| mean | 0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00001 |
| ci95 | -5.483254790306091e-05, 1.749582588672638e-05 |
| mean | -0.00002 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00002 |
| ci95 | -1.712702214717865e-05, 3.3657997846603394e-06 |
| mean | -0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00001 |
| ci95 | -2.3749656975269318e-05, 1.6164034605026245e-05 |
| mean | -0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00000 |
| ci95 | -5.5246055126190186e-05, 3.7439167499542236e-06 |
| mean | -0.00003 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00003 |
| ci95 | -3.6456622183322906e-05, 0.00010533630847930908 |
| mean | 0.00003 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00003 |
| ci95 | -5.950033664703369e-05, 8.73766839504242e-06 |
| mean | -0.00003 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00003 |
| ci95 | -9.425915777683258e-05, 4.8080459237098694e-05 |
| mean | -0.00003 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00003 |
| ci95 | -5.399342626333237e-05, 3.4516677260398865e-05 |
| mean | -0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00001 |
| ci95 | -1.864507794380188e-05, 7.084570825099945e-06 |
| mean | -0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00000 |
| ci95 | -3.339722752571106e-06, 2.532266080379486e-06 |
| mean | -0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00000 |
| ci95 | -3.6582350730895996e-06, 1.1038035154342651e-05 |
| mean | 0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00000 |
| ci95 | -1.3457611203193665e-05, 9.123235940933228e-06 |
| mean | -0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00000 |
| ci95 | -0.00015097670257091522, 8.191540837287903e-05 |
| mean | -0.00004 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00004 |
| ci95 | -2.345442771911621e-05, 4.401057958602905e-05 |
| mean | 0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00001 |
| ci95 | -2.741999924182892e-05, 0.00022136461921036266 |
| mean | 0.00008 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00008 |
| ci95 | -8.669446688145398e-05, 5.289632827043533e-05 |
| mean | -0.00002 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00002 |
| ci95 | -3.813300281763077e-05, -7.667951285839048e-06 |
| mean | -0.00002 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00002 |
| ci95 | -1.4146789908409119e-06, 2.566725015640259e-06 |
| mean | 0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00000 |
| ci95 | -9.204261004924774e-06, 1.1333264410495758e-05 |
| mean | 0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00000 |
| ci95 | -3.429611679166555e-05, -3.3779069781303406e-06 |
| mean | -0.00002 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00002 |
| ci95 | 1.4923512935638428e-05, 6.5620057284832e-05 |
| mean | 0.00004 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00004 |
| ci95 | -2.145031467080116e-05, 1.7733313143253326e-05 |
| mean | -0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00000 |
| ci95 | -0.00013771280646324158, 3.073564730584644e-05 |
| mean | -0.00005 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00005 |
| ci95 | 2.7855858206748962e-06, 6.452389061450958e-05 |
| mean | 0.00003 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00003 |
| ci95 | 6.661750376224518e-06, 0.00047554634511470795 |
| mean | 0.00018 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00018 |
| ci95 | 1.7890706658363342e-06, 1.0737217962741852e-05 |
| mean | 0.00001 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00001 |
| ci95 | -7.274746894836426e-05, 1.736357808113098e-05 |
| mean | -0.00003 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00003 |
| ci95 | -1.5071593225002289e-05, 4.253443330526352e-05 |
| mean | 0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00001 |
| ci95 | -0.0002419985830783844, 0.00023559480905532837 |
| mean | -0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00000 |
| ci95 | -0.0001682732254266739, 0.00012811832129955292 |
| mean | -0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00001 |
| ci95 | -0.00023275893181562424, 0.0005370229482650757 |
| mean | 0.00014 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00014 |
| ci95 | -1.54813751578331e-05, 0.0001612640917301178 |
| mean | 0.00007 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00007 |
| ci95 | 3.0640512704849243e-06, 0.0001058671623468399 |
| mean | 0.00005 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00005 |
| ci95 | -1.9917264580726624e-05, 1.4074286445975312e-05 |
| mean | -0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00000 |
| ci95 | -1.6830861568450928e-05, 4.664994776248932e-05 |
| mean | 0.00002 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00002 |
| ci95 | -1.692958176136017e-05, 6.888250354677444e-05 |
| mean | 0.00002 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00002 |
| ci95 | -8.051376789808273e-05, 0.00013388507068157196 |
| mean | 0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00001 |
| ci95 | -4.484972450882196e-05, 9.017996490001678e-05 |
| mean | 0.00003 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00003 |
| ci95 | -0.0001365736126899719, 0.0002602236345410347 |
| mean | 0.00008 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00008 |
| ci95 | -6.746314465999603e-05, 9.11373645067215e-05 |
| mean | 0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00000 |
| ci95 | -0.0001688040792942047, 6.27320259809494e-05 |
| mean | -0.00004 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00004 |
| ci95 | -6.925314664840698e-05, 5.864538252353668e-05 |
| mean | -0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00001 |
| ci95 | 1.928769052028656e-06, 0.00019533373415470123 |
| mean | 0.00010 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00010 |
| ci95 | -3.419257700443268e-05, 6.089545786380768e-05 |
| mean | 0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00001 |
| ci95 | -0.000429641455411911, -4.8862770199775696e-05 |
| mean | -0.00023 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00023 |
| ci95 | -0.0001427866518497467, 0.00017446489073336124 |
| mean | 0.00002 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00002 |
| ci95 | -4.84175980091095e-05, 0.00048137642443180084 |
| mean | 0.00018 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00018 |
| ci95 | -0.0001806272193789482, -4.7478824853897095e-06 |
| mean | -0.00010 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00010 |
| ci95 | -6.515546701848506e-05, 0.00012921872548758993 |
| mean | 0.00003 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00003 |
| ci95 | -0.00020842351950705048, 0.00021226424723863602 |
| mean | 0.00002 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00002 |
| ci95 | -9.299535304307938e-05, 0.00024372991174459457 |
| mean | 0.00006 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00006 |
| ci95 | -1.397356390953064e-05, 5.1898881793022156e-05 |
| mean | 0.00002 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00002 |
| ci95 | -8.945539593696594e-05, 0.00015848875045776367 |
| mean | 0.00002 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00002 |
| ci95 | -0.00019082706421613693, 4.432012792676689e-05 |
| mean | -0.00007 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00007 |
| ci95 | -0.000713826692663133, 0.0007865987718105316 |
| mean | 0.00006 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00006 |
| ci95 | -3.655068576335907e-05, 8.032843470573425e-05 |
| mean | 0.00002 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00002 |
| ci95 | 0.0, 0.0 |
| mean | 0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00000 |
| ci95 | 0.0, 0.0 |
| mean | 0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00000 |
| ci95 | 0.0, 0.0 |
| mean | 0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00000 |
| ci95 | 0.0, 0.0 |
| mean | 0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00000 |
| ci95 | -9.142793715000153e-05, -1.650303602218628e-06 |
| mean | -0.00005 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00005 |
| ci95 | -5.637574940919876e-05, 4.9262307584285736e-05 |
| mean | -0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00000 |
| ci95 | -3.790855407714844e-05, 0.00010099741630256193 |
| mean | 0.00003 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00003 |
| ci95 | -9.241700172424316e-05, -7.880572229623724e-06 |
| mean | -0.00005 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00005 |
| ci95 | -2.6578083634376526e-05, 2.4099182337522523e-05 |
| mean | -0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00000 |
| ci95 | -2.4419277906417847e-05, 4.956498742103577e-06 |
| mean | -0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00001 |
| ci95 | -1.952052116394043e-05, 4.766508936882019e-06 |
| mean | -0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00001 |
| ci95 | -2.5880523025989532e-05, 1.5837140381336212e-05 |
| mean | -0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00001 |
| ci95 | -0.00018127262592315674, 3.6189961247146166e-05 |
| mean | -0.00006 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00006 |
| ci95 | -9.667221456766129e-05, 0.00019100308418273926 |
| mean | 0.00002 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00002 |
| ci95 | -0.0001301094889640808, 3.8390979170799255e-05 |
| mean | -0.00004 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00004 |
| ci95 | -0.00010349228978157043, 4.2115338146686554e-05 |
| mean | -0.00002 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00002 |
| ci95 | -0.00014890264719724655, 0.00013331566005945252 |
| mean | -0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00001 |
| ci95 | -6.674062460660934e-05, 6.679631769657135e-05 |
| mean | -0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00000 |
| ci95 | -0.00013100635260343552, 7.271301001310349e-05 |
| mean | -0.00003 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00003 |
| ci95 | -5.348823033273219e-05, 0.00013530836440622807 |
| mean | 0.00004 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00004 |
| ci95 | 0.00010832492262125015, 0.00024908408522605896 |
| mean | 0.00017 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00017 |
| ci95 | -0.00021111126989126205, 0.0001638159155845642 |
| mean | -0.00002 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00002 |
| ci95 | -0.00012117251753807068, 0.0002493578940629959 |
| mean | 0.00004 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00004 |
| ci95 | -4.079707432538269e-05, 0.00018091313540935516 |
| mean | 0.00007 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00007 |
| ci95 | -0.0002056742087006569, 0.00034801941365003586 |
| mean | 0.00005 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00005 |
| ci95 | -8.295457810163495e-05, 8.959323167800903e-05 |
| mean | 0.00002 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00002 |
| ci95 | -8.75638797879219e-05, 0.0005596131086349487 |
| mean | 0.00025 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00025 |
| ci95 | -7.109323050826787e-05, 0.00010900571942329407 |
| mean | 0.00003 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00003 |
| ci95 | -0.0003823898732662201, 0.00020840216893702745 |
| mean | -0.00008 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00008 |
| ci95 | -0.0001781899482011795, 0.0002455068752169609 |
| mean | 0.00003 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00003 |
| ci95 | -0.0006165914237499237, 0.0014767255634069443 |
| mean | 0.00044 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00044 |
| ci95 | -0.0001827632077038288, 2.1190382540225983e-05 |
| mean | -0.00009 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00009 |
| ci95 | -0.000635078176856041, 0.00012457743287086487 |
| mean | -0.00024 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00024 |
| ci95 | -0.0005356892943382263, -7.737427949905396e-06 |
| mean | -0.00027 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00027 |
| ci95 | -0.00016020145267248154, 0.00029413215816020966 |
| mean | 0.00007 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00007 |
| ci95 | -0.0001328885555267334, 0.00010415352880954742 |
| mean | -0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00000 |
| ci95 | -0.0007171891629695892, -0.00010976381599903107 |
| mean | -0.00041 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00041 |
| ci95 | 0.00017939507961273193, 0.0009699612855911255 |
| mean | 0.00054 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00054 |
| ci95 | -0.0009243320673704147, 0.0006345250178128487 |
| mean | -0.00018 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00018 |
| ci95 | -8.345209062099457e-05, 7.423851639032364e-05 |
| mean | 0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00000 |
| ci95 | -0.001182858645915985, -0.0004248805344104767 |
| mean | -0.00079 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00079 |
| ci95 | -0.0020685605704784393, -6.952323019504547e-05 |
| mean | -0.00093 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00093 |
| ci95 | -0.00019304174929857254, 0.000475933775305748 |
| mean | 0.00011 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00011 |
| ci95 | -0.00026287680957466365, 3.780890256166458e-05 |
| mean | -0.00011 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00011 |
| ci95 | 0.00010308995842933655, 0.0013876762241125107 |
| mean | 0.00077 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00077 |
| ci95 | -0.0020229285582900047, -0.00026094354689121246 |
| mean | -0.00119 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00119 |
| ci95 | -0.00014033447951078415, 0.0006721438840031624 |
| mean | 0.00025 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00025 |
| ci95 | -6.319768726825714e-05, 0.00021393224596977234 |
| mean | 0.00007 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00007 |
| ci95 | -0.00038920436054468155, 0.0003298679366707802 |
| mean | -0.00004 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00004 |
| ci95 | 9.213481098413467e-05, 0.001093236729502678 |
| mean | 0.00056 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00056 |
| ci95 | -0.00039413943886756897, 0.000523722730576992 |
| mean | 0.00010 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00010 |
| ci95 | -0.0002708323299884796, 0.00013292673975229263 |
| mean | -0.00008 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00008 |
| ci95 | -0.0008903238922357559, 0.00042831525206565857 |
| mean | -0.00012 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00012 |
| ci95 | -0.0003018490970134735, 0.001592818554490805 |
| mean | 0.00065 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00065 |
| ci95 | -0.0004400797188282013, 0.0005561942234635353 |
| mean | 0.00006 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00006 |
| ci95 | -0.000527992844581604, 0.0001368420198559761 |
| mean | -0.00015 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00015 |
| ci95 | 0.00037314463406801224, 0.001289835199713707 |
| mean | 0.00083 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00083 |
| ci95 | 0.004688785411417484, 0.009637410519644623 |
| mean | 0.00701 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00701 |
| ci95 | -0.0005912277847528458, 0.0018267780542373657 |
| mean | 0.00046 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00046 |
| ci95 | -0.00011936482042074203, 2.0730309188365936e-05 |
| mean | -0.00005 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00005 |
| ci95 | 0.00022895168513059616, 0.0007442077621817589 |
| mean | 0.00046 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00046 |
| ci95 | -0.00046667642891407013, 0.0018888771533966079 |
| mean | 0.00067 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00067 |
| ci95 | -0.0020777336554601788, 0.0009408826008439064 |
| mean | -0.00055 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00055 |
| ci95 | -8.584614843130111e-05, 0.00010718777775764465 |
| mean | 0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00000 |
| ci95 | -0.0007031243294477463, 0.0014088619500398636 |
| mean | 0.00029 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00029 |
| ci95 | 0.0023809513077139854, 0.005042139440774918 |
| mean | 0.00353 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00353 |
| ci95 | -0.0010350663214921951, 0.002618109807372093 |
| mean | 0.00079 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00079 |
| ci95 | -0.0007669520331546664, -5.112122744321823e-05 |
| mean | -0.00041 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00041 |
| ci95 | -0.000250350683927536, 0.0026512686163187027 |
| mean | 0.00119 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00119 |
| ci95 | -0.0005875853821635246, 0.0007252853130921725 |
| mean | 0.00010 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00010 |
| ci95 | -0.003982646390795708, 0.0029545221477746964 |
| mean | -0.00031 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00031 |
| ci95 | -0.00029765469953417777, 0.0001924943644553424 |
| mean | -0.00006 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00006 |
| ci95 | 0.005707954056560993, 0.013488397933542728 |
| mean | 0.00978 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00978 |
| ci95 | 0.011496108956634998, 0.02641128934919834 |
| mean | 0.01859 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.01859 |
| ci95 | -0.002716049551963806, 0.002252631122246385 |
| mean | -0.00005 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00005 |
| ci95 | -0.00011679902672767639, 0.000546538271009922 |
| mean | 0.00022 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00022 |
| ci95 | 0.00021441655699163713, 0.0010020546615123749 |
| mean | 0.00061 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00061 |
| ci95 | 0.0003203321248292923, 0.002216174267232418 |
| mean | 0.00137 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00137 |
| ci95 | -0.0039015542715787888, 0.003358441055752343 |
| mean | -0.00031 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00031 |
| ci95 | -6.295160856097933e-05, 0.00019192881882190704 |
| mean | 0.00006 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00006 |
| ci95 | -0.00017991436179727314, 0.003672124817967415 |
| mean | 0.00196 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00196 |
| ci95 | 0.009792380034923553, 0.013938543386757374 |
| mean | 0.01192 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.01192 |
| ci95 | -0.00011384300887584686, 0.00041028764098882675 |
| mean | 0.00012 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00012 |
| ci95 | -0.0019158288603648543, -0.0007739569991827011 |
| mean | -0.00141 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00141 |
| ci95 | -0.0007536355406045914, 0.0012611113488674164 |
| mean | 0.00022 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00022 |
| ci95 | 0.00014512548223137868, 0.0017410274595022202 |
| mean | 0.00098 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00098 |
| ci95 | -0.0003562364727258682, 0.00034694699570536624 |
| mean | 0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00001 |
| ci95 | -0.0004826011136174202, 0.00027330871671438217 |
| mean | -0.00010 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00010 |
| ci95 | -0.0008660890161991119, 0.000616852194070816 |
| mean | -0.00016 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00016 |
| ci95 | -0.001307329698465764, 0.0015304973348975182 |
| mean | -0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00001 |
| ci95 | 8.758623152971268e-05, 0.00040091201663017273 |
| mean | 0.00025 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00025 |
| ci95 | -0.0006953543052077293, 0.00025372765958309174 |
| mean | -0.00024 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00024 |
| ci95 | 0.00011764094233512878, 0.0012033265084028244 |
| mean | 0.00074 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00074 |
| ci95 | 0.0005386676639318466, 0.003096015192568302 |
| mean | 0.00168 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00168 |
| ci95 | -0.00015865173190832138, 0.00019318889826536179 |
| mean | 0.00003 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00003 |
| ci95 | 0.0002495376393198967, 0.0008031493052840233 |
| mean | 0.00054 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00054 |
| ci95 | -4.635206423699856e-05, 2.4563167244195965e-05 |
| mean | -0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00001 |
| ci95 | -1.2954697012901306e-06, 1.1747702956199646e-05 |
| mean | 0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00000 |
| ci95 | -8.162111043930054e-06, 0.0001775640994310379 |
| mean | 0.00007 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00007 |
| ci95 | -2.9206275939941406e-05, 2.1258369088172913e-05 |
| mean | -0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00000 |
| ci95 | -0.00044769328087568283, 0.00013015326112508774 |
| mean | -0.00013 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00013 |
| ci95 | -7.090498693287372e-05, -1.821480691432953e-05 |
| mean | -0.00004 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00004 |
| ci95 | -3.0782073736190796e-05, 0.00029993802309036255 |
| mean | 0.00013 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00013 |
| ci95 | -0.00015858933329582214, 6.583440117537982e-05 |
| mean | -0.00005 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00005 |
| ci95 | 0.0007066335529088974, 0.0035186558961868286 |
| mean | 0.00205 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00205 |
| ci95 | 0.00015890225768089294, 0.004468146711587906 |
| mean | 0.00230 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00230 |
| ci95 | -0.0001669321209192276, 0.0003675438463687897 |
| mean | 0.00007 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00007 |
| ci95 | -0.0005600964650511742, 0.00040626712143421173 |
| mean | -0.00011 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00011 |
| ci95 | -0.0009947624057531357, -0.0003667892888188362 |
| mean | -0.00070 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00070 |
| ci95 | -0.00010379590094089508, 0.0006997836753726006 |
| mean | 0.00031 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00031 |
| ci95 | -3.816387616097926e-05, 0.00021124444901943207 |
| mean | 0.00009 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00009 |
| ci95 | -0.00012464262545108795, 0.00010152999311685562 |
| mean | -0.00002 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00002 |
| ci95 | 0.05031400267034769, 0.1279332833364606 |
| mean | 0.08739 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.08739 |
| ci95 | 0.04379946179687977, 0.10285601671785116 |
| mean | 0.07236 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.07236 |
| ci95 | -0.00030532106757164, 0.0006007887423038483 |
| mean | 0.00013 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00013 |
| ci95 | 7.165595889091492e-06, 0.0002614324912428856 |
| mean | 0.00013 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00013 |
| ci95 | -3.376416862010956e-05, 0.0011584426742047094 |
| mean | 0.00059 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00059 |
| ci95 | 0.0004989868029952049, 0.0014124130830168724 |
| mean | 0.00095 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00095 |
| ci95 | -0.0002679983153939247, 9.929295629262924e-05 |
| mean | -0.00009 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00009 |
| ci95 | -0.00022919748444110154, -8.59210267663002e-05 |
| mean | -0.00016 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00016 |
| ci95 | 0.006780359894037247, 0.018560176715254787 |
| mean | 0.01253 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.01253 |
| ci95 | 0.009368403814733028, 0.012335879728198051 |
| mean | 0.01084 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.01084 |
| ci95 | -0.00035222400911152365, 0.00010356307029724121 |
| mean | -0.00011 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00011 |
| ci95 | 0.0001033300766721368, 0.0003850438864901663 |
| mean | 0.00024 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00024 |
| ci95 | -0.0006067901849746704, 0.0006611216813325882 |
| mean | 0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00001 |
| ci95 | -0.0009880634024739265, 0.001510661095380783 |
| mean | 0.00033 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00033 |
| ci95 | -0.00013870559632778168, 2.3727305233478546e-05 |
| mean | -0.00006 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00006 |
| ci95 | -0.00044455379247665405, -0.0002477703848853707 |
| mean | -0.00035 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00035 |
| ci95 | -0.00015704985707998276, 0.0004461343167349702 |
| mean | 0.00013 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00013 |
| ci95 | -0.0009955416433513164, -0.0005311546847224236 |
| mean | -0.00079 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00079 |
| ci95 | -0.0002705352380871773, 0.000261133536696434 |
| mean | 0.00002 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00002 |
| ci95 | -6.201863288879395e-05, 0.00010304814204573648 |
| mean | 0.00002 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00002 |
| ci95 | -0.000368291512131691, -2.138689160346985e-05 |
| mean | -0.00020 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00020 |
| ci95 | -0.00016366411000490189, 0.0006579291075468063 |
| mean | 0.00025 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00025 |
| ci95 | -0.00021690130233764648, 0.00013661505654454293 |
| mean | -0.00004 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00004 |
| ci95 | -3.918446600437164e-05, 2.0897947251796722e-05 |
| mean | -0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00001 |
| ci95 | -0.00036231428384780884, 0.0002995319664478302 |
| mean | -0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00001 |
| ci95 | 5.69317489862442e-06, 0.002219708636403084 |
| mean | 0.00105 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00105 |
| ci95 | -6.813276559114455e-05, 0.00012557115405797958 |
| mean | 0.00002 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00002 |
| ci95 | -0.00024892762303352356, 6.70040026307106e-05 |
| mean | -0.00008 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00008 |
| ci95 | -0.00045967288315296173, 3.434903919696808e-05 |
| mean | -0.00022 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00022 |
| ci95 | -0.0005940180271863937, 0.00020123696886003103 |
| mean | -0.00018 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00018 |
| ci95 | -0.0003764024004340172, 0.00046730227768421173 |
| mean | 0.00002 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00002 |
| ci95 | -8.288957178592682e-05, -2.5744549930095673e-05 |
| mean | -0.00006 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00006 |
| ci95 | -0.0004500465234741568, 1.4903745613992744e-05 |
| mean | -0.00022 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00022 |
| ci95 | -0.00029159151017665863, 0.0001694057136774063 |
| mean | -0.00006 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00006 |
| ci95 | -0.00015766764990985394, 0.00014788729604333655 |
| mean | -0.00003 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00003 |
| ci95 | -0.00031011365354061127, -1.3887882232666016e-05 |
| mean | -0.00016 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00016 |
| ci95 | -0.00038525648415088654, -7.975287735462189e-05 |
| mean | -0.00023 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00023 |
| ci95 | -0.000370953232049942, 1.2479722499847412e-05 |
| mean | -0.00018 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00018 |
| ci95 | -0.0015394818037748337, 0.00013436563313007355 |
| mean | -0.00061 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00061 |
| ci95 | -0.00013812631368637085, 3.1832605600357056e-05 |
| mean | -0.00005 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00005 |
| ci95 | -0.0016813362017273903, 0.00014542881399393082 |
| mean | -0.00073 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00073 |
| ci95 | 0.0016824230551719666, 0.0028507495298981667 |
| mean | 0.00227 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00227 |
| ci95 | -0.00017100200057029724, 0.00011387467384338379 |
| mean | -0.00003 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00003 |
| ci95 | -0.0004238160327076912, -0.00013270415365695953 |
| mean | -0.00028 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00028 |
| ci95 | 0.0012030694633722305, 0.002208871766924858 |
| mean | 0.00179 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00179 |
| ci95 | -0.0005472023040056229, 0.00012119109742343566 |
| mean | -0.00022 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00022 |
| ci95 | -8.979812264442444e-05, 0.000548897311091423 |
| mean | 0.00021 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00021 |
| ci95 | 6.364751607179642e-05, 0.0001640803879126907 |
| mean | 0.00011 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00011 |
| ci95 | -0.0014626188203692436, 0.0002834007842466237 |
| mean | -0.00045 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00045 |
| ci95 | 8.868053555488586e-06, 0.0002797872060909869 |
| mean | 0.00014 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00014 |
| ci95 | -3.699399530887604e-05, 2.3395754396915436e-05 |
| mean | -0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00001 |
| ci95 | 0.0001467682421207428, 0.0002956874668598175 |
| mean | 0.00021 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00021 |
| ci95 | -0.000282018631696701, 0.00019274838268756866 |
| mean | -0.00006 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00006 |
| ci95 | -4.636123776435852e-06, 5.4457224905490875e-05 |
| mean | 0.00002 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00002 |
| ci95 | -3.794301301240921e-05, 5.0785019993782043e-05 |
| mean | 0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00000 |
| ci95 | -1.655095256865024e-05, 4.788488149642944e-05 |
| mean | 0.00002 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00002 |
| ci95 | -3.982614725828171e-05, 2.324860543012619e-05 |
| mean | -0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00001 |
| ci95 | -2.9377639293670634e-06, 7.3891133069992065e-06 |
| mean | 0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00000 |
| ci95 | -9.379349648952484e-06, 2.258550375699997e-05 |
| mean | 0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00001 |
| ci95 | -1.9857659935951233e-05, 2.736598253250122e-05 |
| mean | 0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00000 |
| ci95 | 5.1138922572135925e-06, 9.556766599416733e-05 |
| mean | 0.00005 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00005 |
| ci95 | -1.6546295955777166e-05, 7.407460361719131e-05 |
| mean | 0.00003 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00003 |
| ci95 | -4.3276697397232056e-05, 9.134504944086075e-05 |
| mean | 0.00002 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00002 |
| ci95 | 2.6354333385825157e-05, 0.0001171919284388424 |
| mean | 0.00007 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00007 |
| ci95 | -2.0684674382209778e-05, 1.2772483751177807e-05 |
| mean | -0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00000 |
| ci95 | -4.240311682224274e-06, 3.0919909477233887e-06 |
| mean | -0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00000 |
| ci95 | -7.031485438346863e-06, 2.7222558856010437e-06 |
| mean | -0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00000 |
| ci95 | -2.5163800455629825e-05, 1.6260892152786255e-05 |
| mean | -0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00000 |
| ci95 | -7.777474820613861e-05, 0.00015078671276569366 |
| mean | 0.00005 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00005 |
| ci95 | -2.586469054222107e-05, 3.1130388379096985e-05 |
| mean | 0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00000 |
| ci95 | -0.0001908726990222931, 6.319768726825714e-05 |
| mean | -0.00005 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00005 |
| ci95 | -4.251766949892044e-05, 8.185207843780518e-05 |
| mean | 0.00002 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00002 |
| ci95 | 1.0795891284942627e-05, 5.236547440290451e-05 |
| mean | 0.00003 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00003 |
| ci95 | -2.0815059542655945e-06, 1.3718381524085999e-06 |
| mean | -0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00000 |
| ci95 | -1.2779608368873596e-05, 1.658499240875244e-05 |
| mean | 0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00000 |
| ci95 | 2.5173649191856384e-06, 4.620733670890335e-05 |
| mean | 0.00002 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00002 |
| ci95 | -5.103740841150284e-05, 8.31112265586853e-06 |
| mean | -0.00002 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00002 |
| ci95 | -8.448027074337006e-06, 1.86040997505188e-05 |
| mean | 0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00001 |
| ci95 | -1.8887221813201904e-05, 0.00011686049401760101 |
| mean | 0.00005 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00005 |
| ci95 | -4.407763481140137e-05, 1.6996636986732483e-05 |
| mean | -0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00001 |
| ci95 | -5.314871668815613e-05, 4.133209586143494e-06 |
| mean | -0.00002 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00002 |
| ci95 | -6.554648280143738e-06, 1.666136085987091e-06 |
| mean | -0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00000 |
| ci95 | -2.2700056433677673e-05, 7.952935993671417e-05 |
| mean | 0.00003 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00003 |
| ci95 | -3.368780016899109e-05, 1.230090856552124e-05 |
| mean | -0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00001 |
| ci95 | -0.00036636553704738617, 0.00014012493193149567 |
| mean | -0.00012 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00012 |
| ci95 | -8.195079863071442e-05, 0.0001852056011557579 |
| mean | 0.00004 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00004 |
| ci95 | -0.0005107427015900611, 0.0006085336208343506 |
| mean | 0.00005 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00005 |
| ci95 | -0.0001636836677789688, 5.393940955400467e-05 |
| mean | -0.00007 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00007 |
| ci95 | -0.00012338347733020782, -2.3264437913894653e-05 |
| mean | -0.00007 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00007 |
| ci95 | -2.0728446543216705e-05, 1.1780299246311188e-05 |
| mean | -0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00000 |
| ci95 | -5.204789340496063e-05, 1.492723822593689e-05 |
| mean | -0.00002 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00002 |
| ci95 | -8.353963494300842e-05, -3.91155481338501e-05 |
| mean | -0.00006 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00006 |
| ci95 | -6.560608744621277e-05, 0.00019615795463323593 |
| mean | 0.00008 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00008 |
| ci95 | -0.000104549340903759, 3.299303352832794e-05 |
| mean | -0.00004 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00004 |
| ci95 | -0.00025318749248981476, 0.00017618853598833084 |
| mean | -0.00007 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00007 |
| ci95 | -5.4989010095596313e-05, 0.00014724768698215485 |
| mean | 0.00005 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00005 |
| ci95 | -0.00014756899327039719, 0.00013001449406147003 |
| mean | -0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00001 |
| ci95 | -7.42841511964798e-05, 0.00012326324358582502 |
| mean | 0.00003 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00003 |
| ci95 | -0.0002352902665734291, 0.00012315623462200165 |
| mean | -0.00005 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00005 |
| ci95 | -8.203648030757904e-05, 4.764646291732788e-05 |
| mean | -0.00002 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00002 |
| ci95 | -5.4990872740745544e-05, 0.00036362651735544205 |
| mean | 0.00016 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00016 |
| ci95 | -0.00014551915228366852, 0.0001679128035902977 |
| mean | 0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00001 |
| ci95 | -0.0004997178912162781, 0.00010335911065340042 |
| mean | -0.00018 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00018 |
| ci95 | -2.326399553567168e-05, 0.00023313332349061966 |
| mean | 0.00011 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00011 |
| ci95 | -0.0001961085945367813, 0.0001468360424041748 |
| mean | -0.00003 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00003 |
| ci95 | -0.0001584179699420929, 0.0001485086977481842 |
| mean | -0.00002 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00002 |
| ci95 | -0.000246585113927722, -4.425644874572754e-06 |
| mean | -0.00011 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00011 |
| ci95 | -8.141342550516129e-05, 3.4504127688706004e-05 |
| mean | -0.00002 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00002 |
| ci95 | -5.911290645599365e-05, 0.00019739195704460144 |
| mean | 0.00006 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00006 |
| ci95 | -6.136670708656311e-05, 0.00019395013805478814 |
| mean | 0.00008 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00008 |
| ci95 | -0.0005364520475268364, 0.000957276439294223 |
| mean | 0.00015 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00015 |
| ci95 | -3.919098526239395e-05, 3.3511780202388763e-05 |
| mean | -0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00000 |
| ci95 | 0.0, 0.0 |
| mean | 0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00000 |
| ci95 | 0.0, 0.0 |
| mean | 0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00000 |
| ci95 | 0.0, 0.0 |
| mean | 0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00000 |
| ci95 | 0.0, 0.0 |
| mean | 0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00000 |
| ci95 | -0.025902589084580537, -0.01468631997704506 |
| mean | -0.02027 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.02027 |
| ci95 | -0.005612128414213657, -0.001029972918331623 |
| mean | -0.00320 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00320 |
| ci95 | -0.006463181227445602, -0.0015253163874149323 |
| mean | -0.00378 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00378 |
| ci95 | -0.01636752486228943, -0.007251880131661892 |
| mean | -0.01195 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.01195 |
| ci95 | 0.00028611160814762115, 0.00244978629052639 |
| mean | 0.00127 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00127 |
| ci95 | -0.0003895969362929463, 2.675037831068039e-05 |
| mean | -0.00018 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00018 |
| ci95 | -0.0035325928824022413, -0.001378275454044342 |
| mean | -0.00239 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00239 |
| ci95 | 0.00011693406850099564, 0.0026671942323446274 |
| mean | 0.00133 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00133 |
| ci95 | -0.03938298672437668, -0.014293748885393143 |
| mean | -0.02725 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.02725 |
| ci95 | -0.004412070708349347, 0.005535603500902653 |
| mean | 0.00065 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00065 |
| ci95 | -0.005113406106829643, 0.008775844238698483 |
| mean | 0.00215 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00215 |
| ci95 | -0.021168366074562073, -0.0034553036093711853 |
| mean | -0.01235 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.01235 |
| ci95 | -0.016079390421509743, -0.004660638980567455 |
| mean | -0.01026 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.01026 |
| ci95 | -0.0012767994776368141, 0.0015260661020874977 |
| mean | 0.00011 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00011 |
| ci95 | 0.0027836309745907784, 0.011292519979178905 |
| mean | 0.00721 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00721 |
| ci95 | -0.029936512000858784, -0.014569205208681518 |
| mean | -0.02262 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.02262 |
| ci95 | 0.007979514705948532, 0.01401916278991849 |
| mean | 0.01097 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.01097 |
| ci95 | -0.0027052555233240128, 0.0025701234117150307 |
| mean | -0.00011 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00011 |
| ci95 | 0.010339917615056038, 0.023032313212752342 |
| mean | 0.01683 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.01683 |
| ci95 | 0.0037441663444042206, 0.013110637664794922 |
| mean | 0.00831 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00831 |
| ci95 | 0.021323399618268013, 0.045864385552704334 |
| mean | 0.03338 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.03338 |
| ci95 | -0.00025653932243585587, 0.004183749668300152 |
| mean | 0.00188 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00188 |
| ci95 | -0.0015131495893001556, 0.008092580479569744 |
| mean | 0.00289 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00289 |
| ci95 | -0.006096499972045422, 0.0006161462515592575 |
| mean | -0.00257 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00257 |
| ci95 | 0.007554646581411362, 0.02554456889629364 |
| mean | 0.01677 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.01677 |
| ci95 | 0.005883145146071911, 0.0117920758202672 |
| mean | 0.00864 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00864 |
| ci95 | -0.02430321741849184, -0.0027527017518877983 |
| mean | -0.01348 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.01348 |
| ci95 | 0.00108846346847713, 0.006979092257097364 |
| mean | 0.00413 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00413 |
| ci95 | -0.019682605750858784, 0.0028772884979844093 |
| mean | -0.00826 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00826 |
| ci95 | 0.0011988570913672447, 0.005190815776586533 |
| mean | 0.00313 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00313 |
| ci95 | -0.042176127294078464, -0.02250067889690399 |
| mean | -0.03210 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.03210 |
| ci95 | 0.0026932554319500923, 0.018976698629558086 |
| mean | 0.01094 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.01094 |
| ci95 | -0.014117070473730564, 0.03773963078856468 |
| mean | 0.01220 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.01220 |
| ci95 | -0.0010611619800329208, 0.004989567119628191 |
| mean | 0.00206 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00206 |
| ci95 | -0.022593182511627674, -0.004636113531887531 |
| mean | -0.01324 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.01324 |
| ci95 | 0.00025277119129896164, 0.013017772696912289 |
| mean | 0.00680 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00680 |
| ci95 | -0.013094937428832054, 0.0062828678637743 |
| mean | -0.00282 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00282 |
| ci95 | 0.009125941433012486, 0.017224902287125587 |
| mean | 0.01302 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.01302 |
| ci95 | -0.0031408397480845447, 0.002777244313620032 |
| mean | 0.00009 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00009 |
| ci95 | -0.0015537068247795105, 0.0035800719633698463 |
| mean | 0.00075 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00075 |
| ci95 | -0.02733874786645174, 0.016879224218428135 |
| mean | -0.00694 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00694 |
| ci95 | -0.021743737161159515, 0.0006826259195804596 |
| mean | -0.01089 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.01089 |
| ci95 | -0.00508445780724287, 0.014835198409855366 |
| mean | 0.00372 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00372 |
| ci95 | -0.006809757091104984, 0.010305055417120457 |
| mean | 0.00162 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00162 |
| ci95 | -0.016662664711475372, 0.0011688480153679848 |
| mean | -0.00773 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00773 |
| ci95 | 0.001162378117442131, 0.003179401159286499 |
| mean | 0.00208 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00208 |
| ci95 | -0.009171519428491592, -0.0004659993574023247 |
| mean | -0.00462 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00462 |
| ci95 | -0.015623361035250126, -0.0028509441763162613 |
| mean | -0.00949 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00949 |
| ci95 | -0.09595878701657057, -0.04579608514904976 |
| mean | -0.06951 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.06951 |
| ci95 | -0.01930002961307764, -0.0051119692623615145 |
| mean | -0.01264 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.01264 |
| ci95 | -0.03147848881781101, -0.0027702117338776265 |
| mean | -0.01831 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.01831 |
| ci95 | -0.03671641368418932, -0.017898301477544006 |
| mean | -0.02708 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.02708 |
| ci95 | 0.007305808365345001, 0.025897158309817314 |
| mean | 0.01618 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.01618 |
| ci95 | -0.017086765728890896, 0.007981676608324051 |
| mean | -0.00387 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00387 |
| ci95 | -0.002856265753507614, 0.03449498862028122 |
| mean | 0.01757 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.01757 |
| ci95 | 0.00031736772507429123, 0.008164837956428528 |
| mean | 0.00445 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00445 |
| ci95 | -0.031825779005885124, -0.004669323563575745 |
| mean | -0.01948 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.01948 |
| ci95 | -0.017473850143142042, 0.01235811784863472 |
| mean | -0.00429 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00429 |
| ci95 | -0.058158768340945244, -0.040188591997139145 |
| mean | -0.04917 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.04917 |
| ci95 | -0.007898570969700813, 0.0018848050385713577 |
| mean | -0.00326 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00326 |
| ci95 | -0.0016990900039672852, 0.05777049995958805 |
| mean | 0.02832 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.02832 |
| ci95 | -0.010639588348567486, 0.008490315824747087 |
| mean | -0.00070 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00070 |
| ci95 | 0.00028572138398885727, 0.010277899913489819 |
| mean | 0.00520 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00520 |
| ci95 | -0.04284105263650417, 0.0012717638164758682 |
| mean | -0.02245 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.02245 |
| ci95 | -0.09656327404081821, -0.04161189589649439 |
| mean | -0.06830 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.06830 |
| ci95 | -0.018287484953179955, -0.005365082062780857 |
| mean | -0.01225 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.01225 |
| ci95 | -0.08052436169236898, -0.055985850282013416 |
| mean | -0.06869 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.06869 |
| ci95 | -0.034672707319259644, -0.0032628020271658897 |
| mean | -0.01859 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.01859 |
| ci95 | -0.0224841380957514, -0.0031925978604703943 |
| mean | -0.01349 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.01349 |
| ci95 | -0.06653333827853203, -0.0038694310933351517 |
| mean | -0.03441 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.03441 |
| ci95 | -0.01633935049176216, 0.0058734603226184845 |
| mean | -0.00524 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00524 |
| ci95 | -0.00854537789709866, 0.0047726985067129135 |
| mean | -0.00221 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00221 |
| ci95 | -0.0010454468429088593, 0.03531309403479099 |
| mean | 0.01637 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.01637 |
| ci95 | -0.0129502173513174, 0.04615033655427398 |
| mean | 0.01573 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.01573 |
| ci95 | -0.054813788272440434, 0.01235705055296421 |
| mean | -0.01980 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.01980 |
| ci95 | -0.005662832409143448, 0.009326324798166752 |
| mean | 0.00190 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00190 |
| ci95 | -0.07715184334665537, -0.04844232928007841 |
| mean | -0.06324 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.06324 |
| ci95 | -0.006966864690184593, 0.014672846533358097 |
| mean | 0.00385 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00385 |
| ci95 | -0.018838070333003998, -0.005294056609272957 |
| mean | -0.01188 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.01188 |
| ci95 | -0.06523529905825853, -0.03674483485519886 |
| mean | -0.05087 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.05087 |
| ci95 | -0.15267284959554672, -0.07736629992723465 |
| mean | -0.11354 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.11354 |
| ci95 | -0.03367367573082447, 0.002123519778251648 |
| mean | -0.01510 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.01510 |
| ci95 | -0.10249682273715734, -0.06663263030350208 |
| mean | -0.08297 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.08297 |
| ci95 | -0.09590818174183369, -0.047194041311740875 |
| mean | -0.07049 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.07049 |
| ci95 | -0.03890535980463028, 0.0022932272404432297 |
| mean | -0.01886 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.01886 |
| ci95 | -0.011068778112530708, 0.013804122805595398 |
| mean | 0.00098 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00098 |
| ci95 | -0.0002491241320967674, 0.03471858240664005 |
| mean | 0.01765 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.01765 |
| ci95 | -0.08903209306299686, -0.05005353316664696 |
| mean | -0.06904 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.06904 |
| ci95 | -0.08156583830714226, -0.03499647509306669 |
| mean | -0.05912 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.05912 |
| ci95 | -0.06948771513998507, -0.015104441903531551 |
| mean | -0.04269 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.04269 |
| ci95 | -0.08776708033401519, -0.054817787697538665 |
| mean | -0.07193 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.07193 |
| ci95 | -0.046537059242837124, 0.004109590360894806 |
| mean | -0.02217 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.02217 |
| ci95 | -0.004237206652760506, -0.000775389350019395 |
| mean | -0.00265 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00265 |
| ci95 | -0.0007095690816640854, -0.0003493204712867737 |
| mean | -0.00052 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00052 |
| ci95 | -0.0028927763924002647, 0.0038084005936980247 |
| mean | 0.00068 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00068 |
| ci95 | 8.378643542528152e-05, 0.001089857891201973 |
| mean | 0.00060 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00060 |
| ci95 | -0.04460705444216728, -0.017830508062615973 |
| mean | -0.03173 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.03173 |
| ci95 | -0.0038501014932990074, -0.0006507625803351402 |
| mean | -0.00232 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00232 |
| ci95 | 0.002384081482887268, 0.010159856639802456 |
| mean | 0.00613 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00613 |
| ci95 | -0.017611084505915642, -0.004806889221072197 |
| mean | -0.01090 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.01090 |
| ci95 | -0.014029506593942642, 0.0007309392094612122 |
| mean | -0.00672 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00672 |
| ci95 | -0.036205898970365524, -0.010335832834243774 |
| mean | -0.02341 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.02341 |
| ci95 | -0.0195782408118248, 0.009403819218277931 |
| mean | -0.00583 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00583 |
| ci95 | -0.017200885340571404, -0.0011292025446891785 |
| mean | -0.01008 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.01008 |
| ci95 | -0.03062519244849682, -0.009195376187562943 |
| mean | -0.02072 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.02072 |
| ci95 | -0.0547160705551505, -0.000624452717602253 |
| mean | -0.02858 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.02858 |
| ci95 | -0.035504911094903946, 0.00754920206964016 |
| mean | -0.01333 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.01333 |
| ci95 | -0.0028259344398975372, 0.005493511445820332 |
| mean | 0.00146 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00146 |
| ci95 | -0.013583817519247532, 0.03183110936079177 |
| mean | 0.00807 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00807 |
| ci95 | 0.05205066129565239, 0.13358484022319317 |
| mean | 0.09471 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.09471 |
| ci95 | -0.03569731488823891, -0.013979146257042885 |
| mean | -0.02490 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.02490 |
| ci95 | -0.009840486571192741, -0.004231294617056847 |
| mean | -0.00715 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00715 |
| ci95 | -0.008513304404914379, 0.03008054383099079 |
| mean | 0.00923 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00923 |
| ci95 | -0.03431172017008066, -0.009695208631455898 |
| mean | -0.02166 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.02166 |
| ci95 | -0.01740611344575882, -0.0005429070442914963 |
| mean | -0.00876 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00876 |
| ci95 | -0.004935640841722488, 0.00400740560144186 |
| mean | -0.00075 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00075 |
| ci95 | -0.0022566779050976005, 0.028776464634574964 |
| mean | 0.01391 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.01391 |
| ci95 | 0.013209416531026363, 0.05405097361654043 |
| mean | 0.03523 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.03523 |
| ci95 | -0.002130581997334957, 0.010897254571318626 |
| mean | 0.00430 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00430 |
| ci95 | 0.004735755734145641, 0.011602086946368217 |
| mean | 0.00783 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00783 |
| ci95 | -0.03020845726132393, -0.0066904304549098015 |
| mean | -0.02010 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.02010 |
| ci95 | 0.02268530335277319, 0.053658196702599525 |
| mean | 0.03732 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.03732 |
| ci95 | -0.013340539531782268, 0.0046913959085941315 |
| mean | -0.00436 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00436 |
| ci95 | -0.015464968979358673, -0.003860246972180897 |
| mean | -0.01056 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.01056 |
| ci95 | 0.01920913909561932, 0.03492536395788193 |
| mean | 0.02675 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.02675 |
| ci95 | -0.0010113324970006943, 0.005146856326609851 |
| mean | 0.00184 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00184 |
| ci95 | -0.0020476486533880234, 0.011924372054636478 |
| mean | 0.00516 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00516 |
| ci95 | -0.004437742754817009, 0.0022276907227933426 |
| mean | -0.00115 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00115 |
| ci95 | -0.01666000853292644, -0.006990574277006076 |
| mean | -0.01196 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.01196 |
| ci95 | -0.044359310530126095, -0.029662690940313003 |
| mean | -0.03702 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.03702 |
| ci95 | -0.025785312987864017, -0.011948969191871581 |
| mean | -0.01866 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.01866 |
| ci95 | -0.00593007355928421, 0.00037996936589479446 |
| mean | -0.00263 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00263 |
| ci95 | -0.004411202855408192, 0.015460899099707603 |
| mean | 0.00539 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00539 |
| ci95 | -0.051979346200823784, -0.022876184713095424 |
| mean | -0.03663 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.03663 |
| ci95 | -0.02059178054332733, -0.011990329250693321 |
| mean | -0.01635 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.01635 |
| ci95 | -0.009749696590006351, 0.003640829585492611 |
| mean | -0.00261 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00261 |
| ci95 | -0.022809914615936577, -0.007036571390926838 |
| mean | -0.01385 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.01385 |
| ci95 | -0.04219312213826924, -0.02252192050218582 |
| mean | -0.03218 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.03218 |
| ci95 | -0.045291815884411335, -0.025524339638650417 |
| mean | -0.03498 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.03498 |
| ci95 | -0.017488759011030197, -0.003429679200053215 |
| mean | -0.00964 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00964 |
| ci95 | -0.005070355720818043, 0.005113019607961178 |
| mean | 0.00027 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00027 |
| ci95 | 0.0002654297277331352, 0.010387866781093182 |
| mean | 0.00562 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00562 |
| ci95 | -0.0024424707517027855, 0.0064273010939359665 |
| mean | 0.00198 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00198 |
| ci95 | -0.0015910100191831589, 0.0012782476842403412 |
| mean | -0.00024 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00024 |
| ci95 | -0.011236702091991901, -0.0004732822999358177 |
| mean | -0.00530 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00530 |
| ci95 | -0.013699225150048733, -0.005478270351886749 |
| mean | -0.00978 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00978 |
| ci95 | -0.038017766550183296, -0.015161236748099327 |
| mean | -0.02451 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.02451 |
| ci95 | -0.007501301355659962, -0.00013335328549146652 |
| mean | -0.00342 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00342 |
| ci95 | 0.004042726941406727, 0.020542820915579796 |
| mean | 0.01172 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.01172 |
| ci95 | -0.004749702289700508, 0.010315338149666786 |
| mean | 0.00268 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00268 |
| ci95 | -0.007836798205971718, -0.002303995192050934 |
| mean | -0.00502 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00502 |
| ci95 | -0.012605692259967327, -0.00938727892935276 |
| mean | -0.01105 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.01105 |
| ci95 | -0.017961034551262856, -0.0006402833387255669 |
| mean | -0.00919 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00919 |
| ci95 | 0.001225009560585022, 0.011416700785048318 |
| mean | 0.00662 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00662 |
| ci95 | 0.0023969518020749104, 0.01190814096480608 |
| mean | 0.00734 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00734 |
| ci95 | -0.014448363333940506, -0.003758871741592883 |
| mean | -0.00887 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00887 |
| ci95 | 0.00018279626965522766, 0.007160468026995659 |
| mean | 0.00350 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00350 |
| ci95 | -0.0004925169050693512, 0.0003283284604549408 |
| mean | -0.00007 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00007 |
| ci95 | -0.026157546788454056, -0.011174418032169342 |
| mean | -0.01812 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.01812 |
| ci95 | 0.0007657650858163834, 0.00842789001762867 |
| mean | 0.00425 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00425 |
| ci95 | -0.02244475670158863, -0.00797012634575367 |
| mean | -0.01512 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.01512 |
| ci95 | -0.0034851599484682083, -0.0014697983860969543 |
| mean | -0.00240 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00240 |
| ci95 | -0.07160097826272249, -0.03922817297279835 |
| mean | -0.05466 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.05466 |
| ci95 | -0.004310627467930317, 0.0020975572988390923 |
| mean | -0.00125 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00125 |
| ci95 | -0.0015696771442890167, 0.00028683245182037354 |
| mean | -0.00067 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00067 |
| ci95 | -0.0006982330232858658, -0.0002931179478764534 |
| mean | -0.00050 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00050 |
| ci95 | -0.0005732886493206024, 0.0006224289536476135 |
| mean | 0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00000 |
| ci95 | -9.256787598133087e-05, 0.0007873428985476494 |
| mean | 0.00037 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00037 |
| ci95 | -0.06032458506524563, -0.03284093923866749 |
| mean | -0.04624 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.04624 |
| ci95 | -0.004996601492166519, -0.0026812050491571426 |
| mean | -0.00375 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00375 |
| ci95 | -0.009496111422777176, -0.0019553974270820618 |
| mean | -0.00601 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00601 |
| ci95 | -0.038162121549248695, -0.022526643238961697 |
| mean | -0.02979 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.02979 |
| ci95 | 0.0010707341134548187, 0.002024262212216854 |
| mean | 0.00156 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00156 |
| ci95 | 7.428508251905441e-05, 0.00014207055792212487 |
| mean | 0.00011 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00011 |
| ci95 | 0.0011657441966235638, 0.001985316164791584 |
| mean | 0.00155 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00155 |
| ci95 | -0.00014065485447645187, 0.001242753118276596 |
| mean | 0.00059 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00059 |
| ci95 | -0.008247312763705848, 0.0018386952579021454 |
| mean | -0.00323 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00323 |
| ci95 | 0.00026851333677768707, 0.0006624497473239899 |
| mean | 0.00047 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00047 |
| ci95 | -0.002322917804121971, 0.004236500710248947 |
| mean | 0.00076 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00076 |
| ci95 | -0.006486476399004459, 0.0015103574842214584 |
| mean | -0.00229 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00229 |
| ci95 | -6.0359644703567e-05, 0.0022016940638422966 |
| mean | 0.00097 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00097 |
| ci95 | -2.68714502453804e-05, 5.008559674024582e-05 |
| mean | 0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00001 |
| ci95 | 0.0004991799825802446, 0.0012753643095493317 |
| mean | 0.00090 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00090 |
| ci95 | 0.0007529491558670998, 0.002284483052790165 |
| mean | 0.00152 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00152 |
| ci95 | -0.07220975123345852, -0.04068949446082115 |
| mean | -0.05682 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.05682 |
| ci95 | -0.00017537083476781845, 0.0005049565806984901 |
| mean | 0.00013 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00013 |
| ci95 | -0.015099544078111649, -0.006324224546551689 |
| mean | -0.01104 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.01104 |
| ci95 | -0.049944850616157055, -0.029266532510519028 |
| mean | -0.03950 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.03950 |
| ci95 | 0.004187125712633133, 0.008238129317760468 |
| mean | 0.00632 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00632 |
| ci95 | -3.2961368560791016e-05, 0.0001794528216123581 |
| mean | 0.00007 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00007 |
| ci95 | -0.005788594484329224, -0.001641436479985714 |
| mean | -0.00374 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00374 |
| ci95 | -0.00048638572916388513, 0.002958466298878193 |
| mean | 0.00127 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00127 |
| ci95 | -0.04092234745621681, -0.006318291649222374 |
| mean | -0.02355 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.02355 |
| ci95 | -0.00809854578692466, -0.0029576318338513374 |
| mean | -0.00565 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00565 |
| ci95 | -0.024976438842713833, -0.001954268128611094 |
| mean | -0.01370 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.01370 |
| ci95 | -0.02211030703037977, 0.003005117177963257 |
| mean | -0.00930 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00930 |
| ci95 | -0.01134142093360424, -0.004350690171122551 |
| mean | -0.00787 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00787 |
| ci95 | -0.00047538336366415024, -3.755930811166763e-05 |
| mean | -0.00027 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00027 |
| ci95 | -0.0007540732622146606, 0.0024722516536712646 |
| mean | 0.00072 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00072 |
| ci95 | -0.012709014117717743, -0.00623044278472662 |
| mean | -0.00965 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00965 |
| ci95 | -0.011714338324964046, 0.005808485671877861 |
| mean | -0.00329 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00329 |
| ci95 | 0.0003156997263431549, 0.0018374007195234299 |
| mean | 0.00105 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00105 |
| ci95 | -0.009446939453482628, 0.002865137532353401 |
| mean | -0.00327 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00327 |
| ci95 | 0.0010911161080002785, 0.012711282819509506 |
| mean | 0.00717 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00717 |
| ci95 | 0.0014117229729890823, 0.011598041281104088 |
| mean | 0.00662 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00662 |
| ci95 | 0.0015115700662136078, 0.0030685383826494217 |
| mean | 0.00228 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00228 |
| ci95 | -0.006567651405930519, 0.0019268534611910605 |
| mean | -0.00237 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00237 |
| ci95 | 0.00011183507740497589, 0.004622643813490868 |
| mean | 0.00235 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00235 |
| ci95 | 0.008175416849553585, 0.0265231145080179 |
| mean | 0.01680 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.01680 |
| ci95 | -0.0009238710626959801, 0.0034166211262345314 |
| mean | 0.00160 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00160 |
| ci95 | -0.0003402587026357651, 0.009184606373310089 |
| mean | 0.00406 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00406 |
| ci95 | -0.006547113880515099, 0.003938475949689769 |
| mean | -0.00159 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00159 |
| ci95 | -0.01043243573512882, -0.0008218409493565559 |
| mean | -0.00557 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00557 |
| ci95 | 0.0007666321471333504, 0.004285619594156742 |
| mean | 0.00250 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00250 |
| ci95 | -0.003920555114746094, 0.009138180874288082 |
| mean | 0.00287 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00287 |
| ci95 | -0.011259359307587147, 0.0026402296498417854 |
| mean | -0.00429 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00429 |
| ci95 | -0.029647430102340878, -0.01092330738902092 |
| mean | -0.02055 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.02055 |
| ci95 | -0.007398571819067001, 0.0006828410550951958 |
| mean | -0.00352 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00352 |
| ci95 | -0.002719794400036335, 0.012742934748530388 |
| mean | 0.00491 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00491 |
| ci95 | -0.005114180967211723, 0.003922538831830025 |
| mean | -0.00071 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00071 |
| ci95 | 0.0, 0.0 |
| mean | 0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00000 |
| ci95 | 0.0, 0.0 |
| mean | 0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00000 |
| ci95 | 0.0, 0.0 |
| mean | 0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00000 |
| ci95 | 0.0, 0.0 |
| mean | 0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00000 |
| ci95 | 0.051825029775500256, 0.06497387339671454 |
| mean | 0.05859 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.05859 |
| ci95 | 0.00465121679008005, 0.010771744263668823 |
| mean | 0.00778 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00778 |
| ci95 | 0.016491411253809915, 0.021915111690759694 |
| mean | 0.01899 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.01899 |
| ci95 | 0.048532538604922536, 0.05967453576934829 |
| mean | 0.05427 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.05427 |
| ci95 | -0.0033573700735967105, -0.0009662197902799006 |
| mean | -0.00209 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00209 |
| ci95 | 0.0008769035339355122, 0.0014404790475964705 |
| mean | 0.00116 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00116 |
| ci95 | 0.0015874231855074195, 0.005034967015186943 |
| mean | 0.00326 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00326 |
| ci95 | -0.0007442045335967994, 0.0016011384626229488 |
| mean | 0.00053 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00053 |
| ci95 | 0.09226309259732561, 0.11483460851013663 |
| mean | 0.10324 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.10324 |
| ci95 | -0.02728500372419755, -0.011933948534230451 |
| mean | -0.01971 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.01971 |
| ci95 | -0.021650888025760727, -0.004318253447612171 |
| mean | -0.01294 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.01294 |
| ci95 | 0.07934373153063155, 0.10252126120030872 |
| mean | 0.09104 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.09104 |
| ci95 | 0.007291106507182184, 0.020697067476188137 |
| mean | 0.01408 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.01408 |
| ci95 | -0.0006112527723113742, 0.004038121388293793 |
| mean | 0.00178 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00178 |
| ci95 | -0.019119061840077257, -0.014753402940308052 |
| mean | -0.01699 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.01699 |
| ci95 | 0.040660433781643614, 0.05774178231755888 |
| mean | 0.04938 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.04938 |
| ci95 | 0.03487818315625188, 0.05258989520370953 |
| mean | 0.04314 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.04314 |
| ci95 | 0.013659043858448655, 0.02553847059607498 |
| mean | 0.01994 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.01994 |
| ci95 | -0.026725669081012482, -0.016087233748597475 |
| mean | -0.02180 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.02180 |
| ci95 | -0.004306063366432959, 0.010555453264775394 |
| mean | 0.00356 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00356 |
| ci95 | -0.06313737016171214, -0.040906048861021796 |
| mean | -0.05304 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.05304 |
| ci95 | 0.0017465744167566369, 0.004989993036724719 |
| mean | 0.00332 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00332 |
| ci95 | 0.016536050786574594, 0.023121325299143743 |
| mean | 0.01970 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.01970 |
| ci95 | -0.006673895753920106, 0.003259754118820013 |
| mean | -0.00184 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00184 |
| ci95 | 0.028917433694005047, 0.046180103657146296 |
| mean | 0.03788 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.03788 |
| ci95 | 0.012930694657067442, 0.02269128354576728 |
| mean | 0.01784 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.01784 |
| ci95 | 0.06799377594143152, 0.08982956968247893 |
| mean | 0.07870 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.07870 |
| ci95 | -0.002161193018158279, 0.011307061339418084 |
| mean | 0.00439 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00439 |
| ci95 | -0.07559968096514548, -0.035134062481423235 |
| mean | -0.05584 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.05584 |
| ci95 | 0.001662952204545362, 0.009205612664421409 |
| mean | 0.00505 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00505 |
| ci95 | 0.006044178269803489, 0.029569224896840808 |
| mean | 0.01735 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.01735 |
| ci95 | -0.06292667581389355, -0.03194393745313087 |
| mean | -0.04798 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.04798 |
| ci95 | -0.06830262610067923, -0.03302771846453345 |
| mean | -0.05043 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.05043 |
| ci95 | -0.010409011815985067, -0.0023930687457323283 |
| mean | -0.00634 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00634 |
| ci95 | -0.037070991160968986, -0.006174007430672673 |
| mean | -0.02170 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.02170 |
| ci95 | -0.02909308730158964, -0.019532754085958032 |
| mean | -0.02458 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.02458 |
| ci95 | -0.027507263546188702, -0.013731918918589783 |
| mean | -0.01937 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.01937 |
| ci95 | -0.010631515334049844, 0.005166517399872311 |
| mean | -0.00260 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00260 |
| ci95 | 0.017775729570227352, 0.02881940826773638 |
| mean | 0.02306 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.02306 |
| ci95 | 0.007482563766340357, 0.019216932853062953 |
| mean | 0.01294 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.01294 |
| ci95 | 0.04249266907572747, 0.10084747492025299 |
| mean | 0.07356 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.07356 |
| ci95 | 0.013616369105875513, 0.037216114501158325 |
| mean | 0.02477 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.02477 |
| ci95 | 0.04863521410928423, 0.09569823897133267 |
| mean | 0.07312 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.07312 |
| ci95 | 0.0033826868360241, 0.02362417497206482 |
| mean | 0.01411 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.01411 |
| ci95 | -0.006278005739053127, 0.0056416286776462266 |
| mean | 0.00012 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00012 |
| ci95 | -0.0063564479351044395, 0.0033144379655519612 |
| mean | -0.00124 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00124 |
| ci95 | 0.015010152012109729, 0.02978250943124288 |
| mean | 0.02247 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.02247 |
| ci95 | -0.014211858312288987, 0.002618176552156598 |
| mean | -0.00547 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00547 |
| ci95 | 0.13026561712225274, 0.18750005556891355 |
| mean | 0.15809 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.15809 |
| ci95 | 0.021136064392824998, 0.03335976414382455 |
| mean | 0.02685 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.02685 |
| ci95 | 0.011306836580236727, 0.03833866864442824 |
| mean | 0.02528 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.02528 |
| ci95 | 0.07140309549868107, 0.12131639507909617 |
| mean | 0.09717 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.09717 |
| ci95 | 0.01976905390620229, 0.04683401311437291 |
| mean | 0.03337 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.03337 |
| ci95 | -0.0227545652383318, 0.0027401776363451674 |
| mean | -0.01076 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.01076 |
| ci95 | -0.07561835393620037, -0.022279223504786675 |
| mean | -0.04830 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.04830 |
| ci95 | 0.024532241746783222, 0.0311304051429033 |
| mean | 0.02788 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.02788 |
| ci95 | 0.045308331648508705, 0.0603817844142516 |
| mean | 0.05221 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.05221 |
| ci95 | 0.029176576683918612, 0.039766880862104316 |
| mean | 0.03398 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.03398 |
| ci95 | 0.07264514143268268, 0.1080880593508482 |
| mean | 0.09049 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.09049 |
| ci95 | 0.015817384328693156, 0.033460791533192064 |
| mean | 0.02520 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.02520 |
| ci95 | 0.04291340894997117, 0.0689194233467181 |
| mean | 0.05542 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.05542 |
| ci95 | -0.0019364276280005865, 0.007946515766282816 |
| mean | 0.00282 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00282 |
| ci95 | -0.008186779916286469, 0.011246885173022712 |
| mean | 0.00107 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00107 |
| ci95 | 0.0960958973194162, 0.11737365337709585 |
| mean | 0.10727 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.10727 |
| ci95 | -0.08922133470575018, -0.06383889975647133 |
| mean | -0.07630 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.07630 |
| ci95 | 0.0020996692279974666, 0.0194892870883146 |
| mean | 0.01098 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.01098 |
| ci95 | -0.05769032333046198, -0.03223924525082114 |
| mean | -0.04422 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.04422 |
| ci95 | -0.06817364972084768, -0.05543063239504893 |
| mean | -0.06131 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.06131 |
| ci95 | -0.034521598368883105, -0.013065865046034256 |
| mean | -0.02404 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.02404 |
| ci95 | -0.11521215600272015, -0.08785978394250077 |
| mean | -0.10098 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.10098 |
| ci95 | 0.011607584853967005, 0.036904698237776715 |
| mean | 0.02516 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.02516 |
| ci95 | -0.01325416161368291, -0.00130296184991803 |
| mean | -0.00758 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00758 |
| ci95 | -0.020134431930879756, 0.021743626023332213 |
| mean | 0.00065 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00065 |
| ci95 | -0.04149045453717308, -0.016468462223807948 |
| mean | -0.03064 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.03064 |
| ci95 | -0.13488221665223438, -0.07869145628064869 |
| mean | -0.10495 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.10495 |
| ci95 | -0.0018173617621262822, 0.017153281718492425 |
| mean | 0.00779 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00779 |
| ci95 | -0.04924572693804901, -0.016149713036914662 |
| mean | -0.03225 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.03225 |
| ci95 | -0.03187770272294687, -0.006497402985890723 |
| mean | -0.02009 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.02009 |
| ci95 | -0.0020054411143064846, 0.01907308422960344 |
| mean | 0.00857 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00857 |
| ci95 | -0.03416811271260176, -0.022510250409444175 |
| mean | -0.02825 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.02825 |
| ci95 | 0.0666016076381008, 0.12756165179113552 |
| mean | 0.09682 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.09682 |
| ci95 | 0.050890568954249225, 0.07095377650888017 |
| mean | 0.06081 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.06081 |
| ci95 | 0.06443195759008326, 0.08972053912778696 |
| mean | 0.07723 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.07723 |
| ci95 | 0.04105084917197623, 0.057348301013310746 |
| mean | 0.04931 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.04931 |
| ci95 | -0.04303719884095095, -0.021962414185206135 |
| mean | -0.03229 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.03229 |
| ci95 | -0.049005186852688606, -0.023286910673292957 |
| mean | -0.03621 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.03621 |
| ci95 | -0.10316959799577798, -0.07700455623368421 |
| mean | -0.09059 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.09059 |
| ci95 | 0.08717183768749237, 0.10952867195010182 |
| mean | 0.09858 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.09858 |
| ci95 | 0.03402882472922406, 0.05361933478464681 |
| mean | 0.04357 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.04357 |
| ci95 | 0.041098480733732345, 0.0564809624726574 |
| mean | 0.04950 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.04950 |
| ci95 | -0.03620147674034038, -0.015624345590670947 |
| mean | -0.02624 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.02624 |
| ci95 | 0.06049833962072928, 0.07799175898544494 |
| mean | 0.06897 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.06897 |
| ci95 | 0.005889354894558559, 0.012136336726446893 |
| mean | 0.00887 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00887 |
| ci95 | 0.0004083160310983658, 0.0009051973155389111 |
| mean | 0.00066 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00066 |
| ci95 | -0.005920973606407663, -0.00011212378740309281 |
| mean | -0.00345 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00345 |
| ci95 | 0.0013491188486416533, 0.004763610661029809 |
| mean | 0.00311 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00311 |
| ci95 | 0.09103369961182269, 0.11872792864839236 |
| mean | 0.10481 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.10481 |
| ci95 | -0.015439139368633455, -0.008855643682181849 |
| mean | -0.01234 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.01234 |
| ci95 | -0.016980673186481, -0.0016619199886918207 |
| mean | -0.00841 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00841 |
| ci95 | 0.04009676910936826, 0.058417350674668855 |
| mean | 0.04886 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.04886 |
| ci95 | 0.025872661421696357, 0.0444356103738149 |
| mean | 0.03528 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.03528 |
| ci95 | -0.08063592234005529, -0.06371215078979732 |
| mean | -0.07245 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.07245 |
| ci95 | 0.04489211303492388, 0.06613405312721936 |
| mean | 0.05514 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.05514 |
| ci95 | 0.031550139499207326, 0.0397418662905693 |
| mean | 0.03569 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.03569 |
| ci95 | 0.029748955431083857, 0.04583204723894595 |
| mean | 0.03684 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.03684 |
| ci95 | -0.0028909770771861354, 0.010512069178124223 |
| mean | 0.00469 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00469 |
| ci95 | -0.03783891626323265, -0.01846892014145851 |
| mean | -0.02857 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.02857 |
| ci95 | 0.003213704563677311, 0.011291176391144582 |
| mean | 0.00710 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00710 |
| ci95 | -0.04759302207579225, -0.01341286798318235 |
| mean | -0.03045 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.03045 |
| ci95 | -0.004805143301685667, 0.03795043130715686 |
| mean | 0.01836 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.01836 |
| ci95 | 0.017110571886102308, 0.029799632728099837 |
| mean | 0.02377 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.02377 |
| ci95 | 0.019469128921628026, 0.022172393005651686 |
| mean | 0.02080 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.02080 |
| ci95 | 0.06986201119919613, 0.09318455153455336 |
| mean | 0.08122 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.08122 |
| ci95 | 0.011497947076956408, 0.034249768902858066 |
| mean | 0.02288 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.02288 |
| ci95 | -0.012992751163740955, 0.002306578991313764 |
| mean | -0.00547 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00547 |
| ci95 | 0.03438824632515506, 0.038173507518755846 |
| mean | 0.03629 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.03629 |
| ci95 | 0.0040794561306635585, 0.02876853818694753 |
| mean | 0.01684 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.01684 |
| ci95 | -0.08437856752425435, -0.06500455519805358 |
| mean | -0.07563 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.07563 |
| ci95 | 0.036741087213158566, 0.04865624910841386 |
| mean | 0.04261 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.04261 |
| ci95 | -0.011773853260092448, -0.00343383972843489 |
| mean | -0.00755 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00755 |
| ci95 | 0.0778498184246321, 0.08294589600215357 |
| mean | 0.08045 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.08045 |
| ci95 | -0.04725007216135663, -0.033382104088862746 |
| mean | -0.03998 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.03998 |
| ci95 | -0.030875840534766594, -0.005053542554378496 |
| mean | -0.01866 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.01866 |
| ci95 | 0.04354161893328027, 0.050401845015585395 |
| mean | 0.04695 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.04695 |
| ci95 | -0.036439076376458025, -0.018027702346444158 |
| mean | -0.02706 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.02706 |
| ci95 | -0.020195747787753737, -0.014177358942106397 |
| mean | -0.01690 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.01690 |
| ci95 | -0.033481013340254606, -0.022594225592911278 |
| mean | -0.02831 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.02831 |
| ci95 | -0.00811944349358481, -0.004726482244829279 |
| mean | -0.00645 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00645 |
| ci95 | -0.0036470641692479683, 0.004494308804472304 |
| mean | 0.00016 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00016 |
| ci95 | 0.060260480580230556, 0.06366830170154579 |
| mean | 0.06203 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.06203 |
| ci95 | -0.05147796627134087, -0.03279456837723651 |
| mean | -0.04221 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.04221 |
| ci95 | -0.01478596093753972, -0.010873510812719638 |
| mean | -0.01292 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.01292 |
| ci95 | 0.01172577310353512, 0.022167271313567945 |
| mean | 0.01625 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.01625 |
| ci95 | 0.0034347170343001707, 0.02776925934012977 |
| mean | 0.01475 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.01475 |
| ci95 | 0.026075594748059837, 0.03573472611606118 |
| mean | 0.03074 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.03074 |
| ci95 | -0.0003843810409307896, 0.00664281789213422 |
| mean | 0.00304 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00304 |
| ci95 | 0.022638276219367988, 0.03524293750524519 |
| mean | 0.02891 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.02891 |
| ci95 | 0.013848041184246561, 0.01981144398450848 |
| mean | 0.01660 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.01660 |
| ci95 | 0.03890833072364329, 0.04779270850121976 |
| mean | 0.04334 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.04334 |
| ci95 | 0.00416640823241324, 0.011466334573924528 |
| mean | 0.00783 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00783 |
| ci95 | -0.00935497134923937, -0.002884549399216972 |
| mean | -0.00586 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00586 |
| ci95 | -0.019436011090874714, -0.016136827878654045 |
| mean | -0.01780 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.01780 |
| ci95 | -0.004246944538317612, -0.0004362370663633396 |
| mean | -0.00231 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00231 |
| ci95 | -0.005272187603016704, -0.001132499737044164 |
| mean | -0.00338 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00338 |
| ci95 | -0.03400824218988419, -0.0252012669419249 |
| mean | -0.02998 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.02998 |
| ci95 | -0.0011451654136180808, 0.007551620714366457 |
| mean | 0.00333 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00333 |
| ci95 | -0.03209559153765441, -0.007664515947302178 |
| mean | -0.01985 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.01985 |
| ci95 | -0.010860423867901169, -0.003430830935637147 |
| mean | -0.00738 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00738 |
| ci95 | 0.0458932391678293, 0.058453221184511954 |
| mean | 0.05179 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.05179 |
| ci95 | -0.00675894408486785, 0.0023593803246815467 |
| mean | -0.00212 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00212 |
| ci95 | 0.0002449620515107623, 0.003948151444395365 |
| mean | 0.00209 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00209 |
| ci95 | 0.017635855202873515, 0.024374383812149313 |
| mean | 0.02086 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.02086 |
| ci95 | -0.005275900747316586, 0.007528455307086318 |
| mean | 0.00125 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00125 |
| ci95 | -0.07805644348263749, -0.06895646235595145 |
| mean | -0.07331 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.07331 |
| ci95 | -0.10346683673560625, -0.08964118784448752 |
| mean | -0.09688 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.09688 |
| ci95 | 0.011714380544920779, 0.020010777438680308 |
| mean | 0.01566 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.01566 |
| ci95 | -0.015795554965734517, -0.01066259533787769 |
| mean | -0.01306 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.01306 |
| ci95 | -0.0035828584805130473, -0.0023561138659715652 |
| mean | -0.00294 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00294 |
| ci95 | -0.0004935658847292079, 0.014334836268487097 |
| mean | 0.00648 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00648 |
| ci95 | -0.0038263870946441954, -0.0009248366657023655 |
| mean | -0.00233 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00233 |
| ci95 | 0.01680743197600041, 0.02617747709155082 |
| mean | 0.02153 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.02153 |
| ci95 | 0.0012638817230860508, 0.0034041981523235143 |
| mean | 0.00232 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00232 |
| ci95 | 0.046108942044277956, 0.07869959808886048 |
| mean | 0.06188 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.06188 |
| ci95 | 0.00350957851236062, 0.005177516606636281 |
| mean | 0.00436 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00436 |
| ci95 | 0.000735171760121972, 0.0027348808944225103 |
| mean | 0.00178 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00178 |
| ci95 | 0.0011695232242345463, 0.0020037535578012466 |
| mean | 0.00160 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00160 |
| ci95 | 0.001617133306960214, 0.003139941332240874 |
| mean | 0.00228 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00228 |
| ci95 | 0.0001722949867447518, 0.0022839782759547025 |
| mean | 0.00125 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00125 |
| ci95 | 0.10798301858206585, 0.12900190955648816 |
| mean | 0.11825 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.11825 |
| ci95 | 0.006309237331151879, 0.00930073950439686 |
| mean | 0.00777 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00777 |
| ci95 | 0.018702135483423754, 0.026618833343187924 |
| mean | 0.02242 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.02242 |
| ci95 | 0.03388395967582856, 0.04404386878013609 |
| mean | 0.03915 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.03915 |
| ci95 | -0.01030758837393177, -0.0073238924456140095 |
| mean | -0.00880 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00880 |
| ci95 | -0.00034920498728753524, -0.00021450780332085695 |
| mean | -0.00028 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00028 |
| ci95 | -0.003658683349688871, -0.0020097558697065206 |
| mean | -0.00284 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00284 |
| ci95 | -0.009534182026982412, -0.006831350115438332 |
| mean | -0.00822 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00822 |
| ci95 | 0.010208566983540883, 0.02188607295975081 |
| mean | 0.01583 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.01583 |
| ci95 | -0.0016711071754495418, -0.0008023828268051217 |
| mean | -0.00123 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00123 |
| ci95 | 0.000642079549531091, 0.00622946310322729 |
| mean | 0.00348 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00348 |
| ci95 | 0.014369141000012527, 0.024296348604063142 |
| mean | 0.01924 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.01924 |
| ci95 | -0.000698129646480139, 0.0013603397334614534 |
| mean | 0.00031 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00031 |
| ci95 | -0.00019014999270438454, -7.295887917279503e-05 |
| mean | -0.00013 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00013 |
| ci95 | -0.005314188272071357, -0.00416761605689929 |
| mean | -0.00479 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00479 |
| ci95 | -0.0031438637214402736, -0.00131332719077671 |
| mean | -0.00226 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00226 |
| ci95 | 0.12040885258466, 0.17881017178297043 |
| mean | 0.15024 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.15024 |
| ci95 | 0.0018581290729343888, 0.0029075931136806274 |
| mean | 0.00240 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00240 |
| ci95 | 0.03500310145318504, 0.05029108699721592 |
| mean | 0.04264 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.04264 |
| ci95 | 0.0658603034292658, 0.10170361648003257 |
| mean | 0.08419 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.08419 |
| ci95 | -0.00792162741223977, -0.004698746527234718 |
| mean | -0.00626 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00626 |
| ci95 | 9.026316305005277e-05, 0.0002640555147081504 |
| mean | 0.00018 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00018 |
| ci95 | 0.003046469142039619, 0.009528504684567472 |
| mean | 0.00640 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00640 |
| ci95 | -0.0015518158596630482, 0.002055319026112473 |
| mean | 0.00025 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00025 |
| ci95 | 0.08110783187051615, 0.15193685578803223 |
| mean | 0.11787 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.11787 |
| ci95 | -0.0017336684589584715, 0.008717425167560577 |
| mean | 0.00362 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00362 |
| ci95 | 0.028293385170400184, 0.06412334312529613 |
| mean | 0.04645 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.04645 |
| ci95 | 0.03468119539320472, 0.07948222305470459 |
| mean | 0.05769 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.05769 |
| ci95 | 0.00947933085262772, 0.0176614802330732 |
| mean | 0.01351 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.01351 |
| ci95 | 0.0002343254163861483, 0.0008825323622052861 |
| mean | 0.00056 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00056 |
| ci95 | 0.0013444380213816567, 0.003235315283139535 |
| mean | 0.00233 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00233 |
| ci95 | 0.009937047647933121, 0.016275973059236983 |
| mean | 0.01293 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.01293 |
| ci95 | 0.014442442916333662, 0.045196151981751094 |
| mean | 0.02935 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.02935 |
| ci95 | 0.00026174946688116587, 0.0029145001744229856 |
| mean | 0.00145 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00145 |
| ci95 | 0.015025454573333284, 0.03419900747636953 |
| mean | 0.02397 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.02397 |
| ci95 | -0.008395515382289893, 0.01027613841773314 |
| mean | 0.00094 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00094 |
| ci95 | -0.01852618406216306, -0.011737891783316953 |
| mean | -0.01509 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.01509 |
| ci95 | -0.010199541846911159, -0.007423414538303995 |
| mean | -0.00857 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00857 |
| ci95 | 0.015070222939054148, 0.035588846852381985 |
| mean | 0.02535 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.02535 |
| ci95 | -0.008716614296038996, -0.004848642895619142 |
| mean | -0.00663 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00663 |
| ci95 | -0.046516344572107064, -0.02271419794609153 |
| mean | -0.03424 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.03424 |
| ci95 | -0.0005137429883082731, 0.006854618589083296 |
| mean | 0.00316 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00316 |
| ci95 | 0.02662673344214752, 0.03272024231652418 |
| mean | 0.02961 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.02961 |
| ci95 | -0.02681101392954586, -0.017089426517486628 |
| mean | -0.02165 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.02165 |
| ci95 | 0.005211578992505857, 0.013874706191321244 |
| mean | 0.00929 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00929 |
| ci95 | -0.010235382243990912, -0.005945911079955602 |
| mean | -0.00808 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00808 |
| ci95 | -0.04274651360077166, -0.023479232564568582 |
| mean | -0.03289 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.03289 |
| ci95 | -0.030601470420757962, -0.009921579311291388 |
| mean | -0.02024 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.02024 |
| ci95 | 0.03873875209440782, 0.06405893713235852 |
| mean | 0.05074 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.05074 |
| ci95 | 0.013124612625688243, 0.01861152611672879 |
| mean | 0.01601 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.01601 |
| ci95 | -0.006804861128330245, 0.007877266034483889 |
| mean | 0.00007 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00007 |
| ci95 | 0.009660944653054102, 0.025755515942970902 |
| mean | 0.01792 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.01792 |
| ci95 | 0.0, 0.0 |
| mean | 0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00000 |
| ci95 | 0.0, 0.0 |
| mean | 0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00000 |
| ci95 | 0.0, 0.0 |
| mean | 0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00000 |
| ci95 | 0.0, 0.0 |
| mean | 0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00000 |
| ci95 | -0.000425840393290855, 0.00014127591093711115 |
| mean | -0.00017 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00017 |
| ci95 | -7.289013592526317e-05, 0.0003325239825244358 |
| mean | 0.00013 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00013 |
| ci95 | -0.001066625615749217, 0.00016650658326398417 |
| mean | -0.00040 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00040 |
| ci95 | -0.00047139214439084753, -3.591297718230635e-05 |
| mean | -0.00027 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00027 |
| ci95 | -5.0222075515193865e-05, 0.00019454148423392326 |
| mean | 0.00008 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00008 |
| ci95 | -3.386623302503722e-05, 0.00011332014400977641 |
| mean | 0.00003 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00003 |
| ci95 | -3.195817407686263e-05, 2.9399650338746198e-05 |
| mean | -0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00000 |
| ci95 | -5.031860200688243e-05, 0.0001848789761424996 |
| mean | 0.00007 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00007 |
| ci95 | -0.0002990067732753232, 0.0020170958305243403 |
| mean | 0.00078 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00078 |
| ci95 | -0.0003928287151211407, 6.548733654199168e-05 |
| mean | -0.00015 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00015 |
| ci95 | -0.0008491217759001302, 0.0007410294629153213 |
| mean | -0.00004 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00004 |
| ci95 | -0.00025694926307551214, 0.0014722145900123006 |
| mean | 0.00057 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00057 |
| ci95 | -0.00034061623591696844, 0.0003565162391169 |
| mean | 0.00002 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00002 |
| ci95 | -9.568822315486614e-05, 0.00012433956544555258 |
| mean | 0.00002 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00002 |
| ci95 | -0.0003733923776962911, 8.502870332449675e-05 |
| mean | -0.00015 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00015 |
| ci95 | -0.00027100321394755154, 0.00018712538440013304 |
| mean | -0.00003 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00003 |
| ci95 | -0.0006294636038546741, 0.00028050160472048447 |
| mean | -0.00018 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00018 |
| ci95 | -0.00015190927297226153, 0.00020200594735797495 |
| mean | 0.00003 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00003 |
| ci95 | -0.00017691076209302992, 0.0007671747007407248 |
| mean | 0.00029 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00029 |
| ci95 | -0.00013150852100807242, 0.00030404487188206986 |
| mean | 0.00008 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00008 |
| ci95 | -0.0011296795273665339, 0.001080745782928716 |
| mean | -0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00001 |
| ci95 | -0.0001764874323271215, 0.0006051110540283844 |
| mean | 0.00019 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00019 |
| ci95 | -0.0009193314563162858, 4.7292931412814064e-05 |
| mean | -0.00046 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00046 |
| ci95 | -0.00015225828246911988, 0.00015793905549799092 |
| mean | 0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00001 |
| ci95 | -0.0014599086080124835, 0.0020516253816822427 |
| mean | 0.00021 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00021 |
| ci95 | -0.0010385276495981086, 0.0011599851750361267 |
| mean | 0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00001 |
| ci95 | -0.0032477065669809235, 0.0014124441314834289 |
| mean | -0.00100 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00100 |
| ci95 | -0.0003522309824802505, 0.0006079558611418182 |
| mean | 0.00010 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00010 |
| ci95 | -0.001592020485895773, 0.0009411195617758516 |
| mean | -0.00034 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00034 |
| ci95 | -0.000786909251473844, 0.00038893560122232884 |
| mean | -0.00018 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00018 |
| ci95 | -0.0004836736789002316, 0.00022191939197000482 |
| mean | -0.00014 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00014 |
| ci95 | -0.00021538038490689356, 0.00017651860525802476 |
| mean | -0.00002 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00002 |
| ci95 | -0.0015346860927820671, 0.001663571074459469 |
| mean | 0.00017 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00017 |
| ci95 | -0.0008716912561794743, 0.0013247828646854032 |
| mean | 0.00034 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00034 |
| ci95 | -0.0009775997059477959, 0.0012656920735025778 |
| mean | 0.00003 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00003 |
| ci95 | 4.2559567009448105e-05, 0.0003948477897210978 |
| mean | 0.00021 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00021 |
| ci95 | -0.003703985738866322, 0.0006952846142667113 |
| mean | -0.00151 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00151 |
| ci95 | -0.00027890624273823017, 0.003112885751761496 |
| mean | 0.00146 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00146 |
| ci95 | -9.566032531438395e-05, 0.0007363342738244683 |
| mean | 0.00030 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00030 |
| ci95 | -0.00032954571815935196, 0.0006366664425513594 |
| mean | 0.00018 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00018 |
| ci95 | -0.010743152364739217, 0.0006883677142468514 |
| mean | -0.00494 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00494 |
| ci95 | -0.0027759188878917485, 0.005335187655873597 |
| mean | 0.00141 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00141 |
| ci95 | -0.0020996040548197925, 0.0033568887161891346 |
| mean | 0.00066 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00066 |
| ci95 | -0.0006842121951194712, 0.0007664404357001335 |
| mean | 0.00004 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00004 |
| ci95 | -0.003046783733452685, 0.0005327941398718394 |
| mean | -0.00133 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00133 |
| ci95 | -0.0005792262199975085, 0.0012675776633841451 |
| mean | 0.00034 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00034 |
| ci95 | -0.0024581395746281487, 0.00026527440968493465 |
| mean | -0.00097 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00097 |
| ci95 | -0.0003691861859124401, 0.00019719306965271244 |
| mean | -0.00008 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00008 |
| ci95 | -0.0008155457180691883, 0.002533550366933923 |
| mean | 0.00079 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00079 |
| ci95 | -0.004889885927696014, 2.615075936773792e-05 |
| mean | -0.00239 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00239 |
| ci95 | -0.00245844766322989, 0.0007687103789066896 |
| mean | -0.00085 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00085 |
| ci95 | 0.00011046236777474406, 0.0010123427509824978 |
| mean | 0.00055 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00055 |
| ci95 | -0.004310483818517241, 0.0015410111518576741 |
| mean | -0.00133 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00133 |
| ci95 | -0.011638231902225016, -0.003401759756343381 |
| mean | -0.00713 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00713 |
| ci95 | -0.0028919069227413274, -7.828048364899587e-05 |
| mean | -0.00150 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00150 |
| ci95 | 0.0002843564780050656, 0.000594418355058224 |
| mean | 0.00043 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00043 |
| ci95 | -0.002706485824091942, -0.0005305777303874493 |
| mean | -0.00156 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00156 |
| ci95 | -0.001273091314942576, 0.0035236883039033314 |
| mean | 0.00091 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00091 |
| ci95 | -0.002541152593767038, 0.003238920005969703 |
| mean | 0.00030 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00030 |
| ci95 | -0.0006834850646555424, 0.00030081032127782237 |
| mean | -0.00021 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00021 |
| ci95 | -0.013818924707265978, 0.011145355164330796 |
| mean | -0.00003 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00003 |
| ci95 | -0.009102934702241328, -0.002570374112110585 |
| mean | -0.00621 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00621 |
| ci95 | -0.01012963201628736, -0.004082875800190775 |
| mean | -0.00707 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00707 |
| ci95 | -0.0005215303772274638, 0.001612163716708893 |
| mean | 0.00059 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00059 |
| ci95 | -0.031481883505875885, 0.007150384638407559 |
| mean | -0.01209 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.01209 |
| ci95 | -0.0003000059314217651, 0.003375668225862686 |
| mean | 0.00151 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00151 |
| ci95 | 0.0012538546507130377, 0.006101582685005269 |
| mean | 0.00355 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00355 |
| ci95 | -0.001262251171283424, 0.0014751626495126402 |
| mean | -0.00007 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00007 |
| ci95 | -0.06156790286695468, -0.006037670250225342 |
| mean | -0.03321 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.03321 |
| ci95 | -0.059293609098858724, -0.021138547846931033 |
| mean | -0.04027 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.04027 |
| ci95 | -0.004572638004901819, 0.0025389284446646343 |
| mean | -0.00102 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00102 |
| ci95 | -0.0016558101488044485, 0.002746462429058738 |
| mean | 0.00056 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00056 |
| ci95 | -0.004839453416025208, 3.376595122972503e-05 |
| mean | -0.00228 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00228 |
| ci95 | -0.0018262149219253842, 0.0018310643645236269 |
| mean | -0.00005 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00005 |
| ci95 | -0.0030032349459361285, 0.0008735765812161898 |
| mean | -0.00087 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00087 |
| ci95 | -0.0007706319684075424, 0.00016234600298048463 |
| mean | -0.00030 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00030 |
| ci95 | -0.0060645742541964864, 0.0038255925119301537 |
| mean | -0.00071 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00071 |
| ci95 | -0.008761734534346033, -0.0056701797802816145 |
| mean | -0.00731 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00731 |
| ci95 | -0.00047182609978335677, 0.0002809568104567006 |
| mean | -0.00007 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00007 |
| ci95 | 0.0002663202620169616, 0.0031791819710633717 |
| mean | 0.00184 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00184 |
| ci95 | -0.003340023973396455, 0.0018617837122292258 |
| mean | -0.00082 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00082 |
| ci95 | -0.0005318043301031138, 0.0009976723813451827 |
| mean | 0.00022 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00022 |
| ci95 | -0.0004679970588767901, 0.0003008370085808565 |
| mean | -0.00004 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00004 |
| ci95 | -0.0009321122597611975, 0.0011289641879557166 |
| mean | 0.00011 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00011 |
| ci95 | -0.00862096839955484, -0.00029810383239237126 |
| mean | -0.00424 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00424 |
| ci95 | -0.0038269247706921306, 0.0008222901942644967 |
| mean | -0.00162 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00162 |
| ci95 | -0.00025990088033722714, 0.00017133057008322794 |
| mean | -0.00002 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00002 |
| ci95 | -0.0003399177385290386, 0.0009215474467055179 |
| mean | 0.00030 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00030 |
| ci95 | -0.0026606345709296875, -6.257769564399496e-05 |
| mean | -0.00137 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00137 |
| ci95 | -0.0035655397062555492, 6.356665107887238e-05 |
| mean | -0.00177 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00177 |
| ci95 | -0.0001433872093912214, 2.6628618024915397e-05 |
| mean | -0.00006 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00006 |
| ci95 | -0.0005975636377115734, 0.00023899642837932333 |
| mean | -0.00021 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00021 |
| ci95 | -0.0002239747263956815, 0.00012896672560600583 |
| mean | -0.00004 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00004 |
| ci95 | -6.50220645184163e-05, 2.921264967881143e-05 |
| mean | -0.00002 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00002 |
| ci95 | -0.00019202387920813635, 0.00011538877333805431 |
| mean | -0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00001 |
| ci95 | -0.0002038238053501118, 9.750282333698124e-05 |
| mean | -0.00005 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00005 |
| ci95 | -0.0014112019580352353, 0.0008144069097397733 |
| mean | -0.00044 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00044 |
| ci95 | -0.00024208520428601327, 0.00029979742248542607 |
| mean | 0.00004 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00004 |
| ci95 | -0.0004959626767231384, 0.0007478760089725256 |
| mean | 0.00009 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00009 |
| ci95 | -0.0012147335992267472, 0.0006449410211644135 |
| mean | -0.00038 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00038 |
| ci95 | -0.0029990229440954863, 0.00042835897843360876 |
| mean | -0.00112 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00112 |
| ci95 | -0.003302456490928307, -0.000534057068057334 |
| mean | -0.00186 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00186 |
| ci95 | -0.0004875798513239715, 0.00011663540135486983 |
| mean | -0.00014 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00014 |
| ci95 | -0.00030554448767361464, 0.0007678993870285922 |
| mean | 0.00027 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00027 |
| ci95 | -0.0012243976965237379, 0.0005245532993285451 |
| mean | -0.00029 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00029 |
| ci95 | 0.00011590844951570034, 0.0020192487055055615 |
| mean | 0.00102 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00102 |
| ci95 | -0.00015741509530471374, 4.584477574098855e-05 |
| mean | -0.00005 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00005 |
| ci95 | -0.0001986765710171312, 0.00016297709316859255 |
| mean | -0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00001 |
| ci95 | -0.1550579259510414, -0.0447212223743918 |
| mean | -0.10331 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.10331 |
| ci95 | -0.12312555735115893, -0.01513582729967311 |
| mean | -0.06497 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.06497 |
| ci95 | -0.0003118178292425, 0.000329127689474263 |
| mean | 0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00000 |
| ci95 | 0.0006168735513710999, 0.001387324278766755 |
| mean | 0.00101 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00101 |
| ci95 | -0.0018431528405926656, 0.00019968307969975285 |
| mean | -0.00079 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00079 |
| ci95 | -0.003299418680398958, 0.00040404568426311016 |
| mean | -0.00117 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00117 |
| ci95 | -0.0005088808875370887, 8.20074747025501e-05 |
| mean | -0.00022 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00022 |
| ci95 | -0.00023927196889417246, 0.000135758840769995 |
| mean | -0.00004 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00004 |
| ci95 | -0.02112374060379807, -0.00044237985275685787 |
| mean | -0.01029 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.01029 |
| ci95 | -0.010476680803003546, 0.003787554433074547 |
| mean | -0.00348 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00348 |
| ci95 | -8.998011167022923e-05, 0.00017753732936398592 |
| mean | 0.00005 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00005 |
| ci95 | -0.000540720735443756, 0.00021959434343443718 |
| mean | -0.00019 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00019 |
| ci95 | -0.0015565913272439502, 0.0005249036803434137 |
| mean | -0.00030 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00030 |
| ci95 | -0.002778981412120629, 0.001715503676678054 |
| mean | -0.00051 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00051 |
| ci95 | 4.476850062928861e-05, 0.0003473507531452924 |
| mean | 0.00020 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00020 |
| ci95 | 0.00010626933544699568, 0.0004698959528468549 |
| mean | 0.00027 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00027 |
| ci95 | -0.002028746501309797, 0.002008855374879204 |
| mean | -0.00019 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00019 |
| ci95 | -0.00024078646674752235, 0.0009464282338740304 |
| mean | 0.00037 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00037 |
| ci95 | -0.0003473201213637367, 8.01522483016015e-05 |
| mean | -0.00013 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00013 |
| ci95 | -0.0003045114690394257, 0.00012815949139621807 |
| mean | -0.00008 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00008 |
| ci95 | -0.000475026455205807, 0.0006802699312174814 |
| mean | 0.00012 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00012 |
| ci95 | -0.0009046647511922856, 0.00042969256173819304 |
| mean | -0.00023 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00023 |
| ci95 | -0.00025991904658440035, 0.00010976650810334849 |
| mean | -0.00007 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00007 |
| ci95 | -3.13329746859381e-05, 0.00010077367187477648 |
| mean | 0.00004 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00004 |
| ci95 | -0.0015805195580469444, 0.0007102758336259285 |
| mean | -0.00039 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00039 |
| ci95 | -0.0014890802121954039, 0.000733935631615168 |
| mean | -0.00043 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00043 |
| ci95 | -0.0001373682416669908, 0.00013926179963164032 |
| mean | 0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00001 |
| ci95 | -6.512596155516803e-05, 0.0006015747403580463 |
| mean | 0.00025 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00025 |
| ci95 | -0.0009472711426496971, 0.0001602279007784091 |
| mean | -0.00039 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00039 |
| ci95 | -0.0003580589040666382, 0.000766650315199513 |
| mean | 0.00019 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00019 |
| ci95 | -8.003981838555774e-05, 6.412093352992088e-05 |
| mean | -0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00001 |
| ci95 | 4.5388369471766055e-05, 0.00018447784532327205 |
| mean | 0.00011 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00011 |
| ci95 | -0.0009508402545179706, 0.0014094544706949835 |
| mean | 0.00029 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00029 |
| ci95 | -0.0003909455681423424, -2.9790331609547138e-05 |
| mean | -0.00024 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00024 |
| ci95 | -0.00022757174156140536, 2.3323336790781468e-05 |
| mean | -0.00010 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00010 |
| ci95 | -9.861456783255562e-05, 8.954850636655465e-05 |
| mean | -0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00000 |
| ci95 | -0.0013250038746264181, -0.0004132419708184898 |
| mean | -0.00085 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00085 |
| ci95 | -0.0002752420859906124, 0.00011808191516138383 |
| mean | -0.00008 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00008 |
| ci95 | -0.0001931662836796022, 0.00017314657452516258 |
| mean | -0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00001 |
| ci95 | -9.93294634099584e-07, 0.00016058035544119775 |
| mean | 0.00008 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00008 |
| ci95 | 0.0009666568228112737, 0.0020618448334062123 |
| mean | 0.00153 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00153 |
| ci95 | -0.0010895218038058374, 0.0009510070376563817 |
| mean | -0.00005 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00005 |
| ci95 | -0.00011006674321833998, 6.17061959928833e-05 |
| mean | -0.00004 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00004 |
| ci95 | 2.4010685365283787e-06, 0.0002785634860629216 |
| mean | 0.00014 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00014 |
| ci95 | -0.0012463933953767992, -0.0003157561586704105 |
| mean | -0.00082 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00082 |
| ci95 | -7.883051052886e-05, 0.0003437610012042569 |
| mean | 0.00014 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00014 |
| ci95 | -3.5845208913087845e-05, 3.0466377211269073e-05 |
| mean | -0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00000 |
| ci95 | -0.00030588326626457274, 0.00011291430564597249 |
| mean | -0.00009 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00009 |
| ci95 | -0.0002978858838105225, 0.00035151250631315634 |
| mean | 0.00002 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00002 |
| ci95 | -6.599520020245109e-06, 1.3342243619263172e-05 |
| mean | 0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00000 |
| ci95 | -1.2081973181921057e-05, 1.1486903531476855e-05 |
| mean | -0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00000 |
| ci95 | -0.0003177979106112616, 0.00011450609054008964 |
| mean | -0.00010 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00010 |
| ci95 | -0.00018233935588796157, 7.742343404970597e-05 |
| mean | -0.00006 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00006 |
| ci95 | -4.510366125032306e-06, 1.7289130482822657e-07 |
| mean | -0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00000 |
| ci95 | -1.6615667846053839e-06, 4.285902832634747e-06 |
| mean | 0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00000 |
| ci95 | -2.9709815862588584e-05, 5.960491944279056e-05 |
| mean | 0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00001 |
| ci95 | -0.00012474404866225086, 0.00011494274258438963 |
| mean | -0.00002 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00002 |
| ci95 | -3.3549787985975854e-05, 1.7110245607909746e-05 |
| mean | -0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00001 |
| ci95 | -1.4251461834646761e-05, 4.445906961336732e-05 |
| mean | 0.00002 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00002 |
| ci95 | -0.00011697192530846223, 8.321667701238766e-05 |
| mean | -0.00002 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00002 |
| ci95 | -0.0002786463537631789, 0.0007648901846550871 |
| mean | 0.00020 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00020 |
| ci95 | -8.27723641123157e-05, 2.291715645696968e-05 |
| mean | -0.00003 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00003 |
| ci95 | -0.00039237023884197697, 4.526097472989932e-05 |
| mean | -0.00019 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00019 |
| ci95 | -5.6468879847670905e-06, 0.000768972939113155 |
| mean | 0.00033 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00033 |
| ci95 | -8.626579347037477e-05, 0.00016836565919220448 |
| mean | 0.00004 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00004 |
| ci95 | -1.4101136912358925e-05, 7.72428211348597e-06 |
| mean | -0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00000 |
| ci95 | 1.2036871339660144e-06, 3.2590276532573625e-05 |
| mean | 0.00002 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00002 |
| ci95 | -9.37973709369544e-05, 0.0001894392044050619 |
| mean | 0.00005 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00005 |
| ci95 | -0.0009548228117637336, -7.647649908903986e-07 |
| mean | -0.00046 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00046 |
| ci95 | -5.868290827493183e-06, 0.00011312365131743718 |
| mean | 0.00005 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00005 |
| ci95 | -0.00032434339336759874, 0.00014756552445760462 |
| mean | -0.00008 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00008 |
| ci95 | -0.0008843040632200427, -2.1460058633238077e-05 |
| mean | -0.00043 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00043 |
| ci95 | -3.906355232174974e-05, 1.9990418877569027e-05 |
| mean | -0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00001 |
| ci95 | -9.74016438703984e-06, 6.548654937432731e-06 |
| mean | -0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00000 |
| ci95 | -3.8963305996730924e-05, 1.307958609686466e-05 |
| mean | -0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00001 |
| ci95 | -4.571340741676977e-05, 3.363101131981239e-05 |
| mean | -0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00001 |
| ci95 | -0.00025621644454076886, 5.701753161702072e-05 |
| mean | -0.00010 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00010 |
| ci95 | -9.405790478922427e-06, 0.0001290533493829571 |
| mean | 0.00005 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00005 |
| ci95 | -0.00017971168927033432, 0.00032381037453887984 |
| mean | 0.00006 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00006 |
| ci95 | -0.00023421321384375915, 8.15883122413652e-05 |
| mean | -0.00007 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00007 |
| ci95 | -0.00013245176523923874, 0.00027324908660375513 |
| mean | 0.00006 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00006 |
| ci95 | -7.720196663285606e-06, 2.390405279584229e-05 |
| mean | 0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00001 |
| ci95 | -9.001112630357966e-05, 7.287722200999269e-05 |
| mean | -0.00002 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00002 |
| ci95 | -0.00010849629325093701, 0.00011298834579065442 |
| mean | 0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00001 |
| ci95 | -0.00061888692289358, 0.001257880517368904 |
| mean | 0.00027 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00027 |
| ci95 | -0.0007198297622380776, 0.00021559265314863296 |
| mean | -0.00021 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00021 |
| ci95 | 0.000678261581924744, 0.0016439321156212832 |
| mean | 0.00112 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00112 |
| ci95 | -0.0005071421837783419, 0.0005216328246206123 |
| mean | -0.00005 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00005 |
| ci95 | -0.0002730430005613016, 0.00015394207046028912 |
| mean | -0.00004 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00004 |
| ci95 | -7.448934411513619e-07, 4.5874642637500074e-05 |
| mean | 0.00002 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00002 |
| ci95 | -8.7912761955522e-05, 8.88197246240452e-06 |
| mean | -0.00004 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00004 |
| ci95 | -0.00016114243771880865, 0.00020953284547431394 |
| mean | 0.00002 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00002 |
| ci95 | -0.0004204458527965471, 0.00039537830161862075 |
| mean | -0.00002 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00002 |
| ci95 | -0.00022756587168260012, 0.0002234949617559324 |
| mean | 0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00001 |
| ci95 | -0.000709240986907389, 0.0005564908704172923 |
| mean | 0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00001 |
| ci95 | -0.0002804364748953958, 0.0003450331041676691 |
| mean | 0.00004 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00004 |
| ci95 | 5.30755505678826e-05, 0.0006871286168461666 |
| mean | 0.00037 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00037 |
| ci95 | -0.00017243349429918453, 8.840027294354513e-05 |
| mean | -0.00004 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00004 |
| ci95 | -0.00011882793478434905, 0.000501959952089237 |
| mean | 0.00017 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00017 |
| ci95 | -4.5044410398986656e-05, 0.0004685695994339767 |
| mean | 0.00022 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00022 |
| ci95 | -0.0005787013287772425, 0.0003277993564552162 |
| mean | -0.00011 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00011 |
| ci95 | -0.0007843647617846727, 5.2862364100292325e-05 |
| mean | -0.00033 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00033 |
| ci95 | -0.0021117375921221536, 0.0007023374864729703 |
| mean | -0.00052 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00052 |
| ci95 | -0.0004857165977227851, 0.000313579905196093 |
| mean | -0.00012 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00012 |
| ci95 | -0.000390177634471911, 0.0006652352749370039 |
| mean | 0.00010 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00010 |
| ci95 | -0.0005691189362551086, 0.0002566447692515794 |
| mean | -0.00014 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00014 |
| ci95 | -0.00039992057554627536, 0.00011639234162430512 |
| mean | -0.00013 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00013 |
| ci95 | -0.00018444388842908666, 0.00038200346898520365 |
| mean | 0.00012 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00012 |
| ci95 | -0.00043428310164017603, 0.000540605406058603 |
| mean | 0.00010 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00010 |
| ci95 | -0.00035957111686002463, 0.00030224283545976505 |
| mean | -0.00006 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00006 |
| ci95 | 9.304200648330152e-05, 0.0014678662482765503 |
| mean | 0.00079 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00079 |
| ci95 | -0.00018089813238475472, 0.0004296026163501665 |
| mean | 0.00014 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00014 |
| ci95 | 0.0, 0.0 |
| mean | 0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00000 |
| ci95 | 0.0, 0.0 |
| mean | 0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00000 |
| ci95 | 0.0, 0.0 |
| mean | 0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00000 |
| ci95 | 0.0, 0.0 |
| mean | 0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00000 |
| ci95 | -7.8174052760005e-05, 0.0004855074512306601 |
| mean | 0.00021 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00021 |
| ci95 | -0.00044769935939257264, 0.0001173765049315989 |
| mean | -0.00015 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00015 |
| ci95 | -0.0001880877316580154, 0.00073998734842462 |
| mean | 0.00024 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00024 |
| ci95 | 5.42748166481033e-05, 0.0004338672079029493 |
| mean | 0.00026 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00026 |
| ci95 | -0.00027935423713643104, 4.277078251107057e-05 |
| mean | -0.00012 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00012 |
| ci95 | -0.000109796819742769, 2.9871217520849314e-05 |
| mean | -0.00003 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00003 |
| ci95 | -2.6041995624837e-05, 2.9360367852859972e-05 |
| mean | 0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00000 |
| ci95 | -0.0002751350330072455, 4.39383220509626e-05 |
| mean | -0.00012 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00012 |
| ci95 | -0.0011543959968093986, 0.00029124653428880265 |
| mean | -0.00046 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00046 |
| ci95 | 0.00011741129856090993, 0.0005895998725463871 |
| mean | 0.00037 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00037 |
| ci95 | -0.0005371931474655867, 0.0006753267743988545 |
| mean | 0.00006 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00006 |
| ci95 | -0.0010823638222063892, 0.00013008092355448753 |
| mean | -0.00049 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00049 |
| ci95 | -0.0005700796318706125, 0.0001916131514008157 |
| mean | -0.00019 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00019 |
| ci95 | -0.0001355298882117495, 3.570650005713105e-05 |
| mean | -0.00005 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00005 |
| ci95 | -0.00019865889862558106, 0.00018922302988357869 |
| mean | -0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00000 |
| ci95 | -0.0004671841779781971, 9.640373173169792e-05 |
| mean | -0.00019 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00019 |
| ci95 | -0.00017979377535084479, 0.0006816352761234157 |
| mean | 0.00026 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00026 |
| ci95 | -0.00021777552319690585, 0.0001176993318949826 |
| mean | -0.00005 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00005 |
| ci95 | -0.0004954470659868093, 0.00024668148398632184 |
| mean | -0.00011 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00011 |
| ci95 | -0.00024560025563005186, 0.0002853636833606288 |
| mean | 0.00003 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00003 |
| ci95 | -0.0007438291941070929, 0.0008057225468292017 |
| mean | 0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00001 |
| ci95 | -0.00048317159235011786, 0.00014862595708109438 |
| mean | -0.00016 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00016 |
| ci95 | 0.0001861343698692508, 0.0010774793772725388 |
| mean | 0.00063 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00063 |
| ci95 | -0.00017472908439231105, 0.0002659080892044585 |
| mean | 0.00003 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00003 |
| ci95 | -0.0018432135755574563, 0.0006798909398639807 |
| mean | -0.00050 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00050 |
| ci95 | -0.0009258743521058932, 0.0009489416525866553 |
| mean | 0.00002 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00002 |
| ci95 | -0.0013023736864852253, 0.001357146519740127 |
| mean | 0.00012 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00012 |
| ci95 | -0.0006108453817432746, 0.00036614028431358747 |
| mean | -0.00011 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00011 |
| ci95 | -0.0011467378899396863, 0.0006333595665637404 |
| mean | -0.00027 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00027 |
| ci95 | -0.0006766417063772678, 0.00038214171945583075 |
| mean | -0.00011 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00011 |
| ci95 | -0.00028203445253893733, 0.00045853498704673257 |
| mean | 0.00011 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00011 |
| ci95 | -0.00010343357157580612, 0.0003034254104932188 |
| mean | 0.00011 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00011 |
| ci95 | -0.0011288404457445722, 0.0015019412773654046 |
| mean | 0.00015 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00015 |
| ci95 | -0.0020217597775626928, -0.00036948061460861936 |
| mean | -0.00123 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00123 |
| ci95 | -0.0018819862089003436, 0.0007219047620310448 |
| mean | -0.00053 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00053 |
| ci95 | -0.00010425371510791592, 0.0001917539157147985 |
| mean | 0.00004 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00004 |
| ci95 | -0.0010277972060066531, 0.004838433521877056 |
| mean | 0.00184 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00184 |
| ci95 | -0.003830728733237265, -0.0012375506139505887 |
| mean | -0.00254 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00254 |
| ci95 | -0.00027510822837939486, 0.0005903213168494403 |
| mean | 0.00012 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00012 |
| ci95 | -0.0006671412847936153, 0.0002991659403051017 |
| mean | -0.00016 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00016 |
| ci95 | 0.0015128189224924427, 0.01369644590158714 |
| mean | 0.00739 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00739 |
| ci95 | -0.00394732545230454, 0.003468412758593331 |
| mean | -0.00035 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00035 |
| ci95 | -0.0014262164040701464, 0.0017597562036826275 |
| mean | 0.00004 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00004 |
| ci95 | -0.0006281667174334871, 0.0003518568119034171 |
| mean | -0.00013 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00013 |
| ci95 | 0.0014531879835431027, 0.0036232890561450413 |
| mean | 0.00256 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00256 |
| ci95 | -0.0009712338760436978, 0.0011154536568938056 |
| mean | 0.00014 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00014 |
| ci95 | -0.00035308339283801615, 0.0010444164072396234 |
| mean | 0.00040 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00040 |
| ci95 | -0.00017626190219743876, 0.00023534753472631564 |
| mean | 0.00002 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00002 |
| ci95 | -0.002703941312574898, -0.000680738466439831 |
| mean | -0.00179 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00179 |
| ci95 | 0.0014562894121809232, 0.006324242258415325 |
| mean | 0.00392 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00392 |
| ci95 | -0.0007649617036804557, 0.0016063718576333486 |
| mean | 0.00045 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00045 |
| ci95 | -0.001032939224387519, -0.00031705475885246306 |
| mean | -0.00068 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00068 |
| ci95 | 0.0012532986256701406, 0.005690869020327227 |
| mean | 0.00359 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00359 |
| ci95 | 0.004959771104040556, 0.01896462807781063 |
| mean | 0.01181 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.01181 |
| ci95 | -6.575897896254901e-05, 0.002604212575897692 |
| mean | 0.00126 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00126 |
| ci95 | -0.0006506260067908442, -9.65470553637715e-06 |
| mean | -0.00032 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00032 |
| ci95 | 0.00010095706966239959, 0.002871335149393417 |
| mean | 0.00141 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00141 |
| ci95 | -0.0029754232382401824, 0.0014767966931685805 |
| mean | -0.00062 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00062 |
| ci95 | -0.0019615009125118375, 0.002776717534288764 |
| mean | 0.00039 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00039 |
| ci95 | -0.00021748479593952652, 0.0005381959053920582 |
| mean | 0.00015 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00015 |
| ci95 | -0.008829367987345904, 0.011258531404564565 |
| mean | 0.00147 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00147 |
| ci95 | 0.0074632005707826465, 0.010623077148920856 |
| mean | 0.00903 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00903 |
| ci95 | 0.004084309262907482, 0.009254780877199664 |
| mean | 0.00656 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00656 |
| ci95 | -0.0014798750980844488, 7.379865019174758e-05 |
| mean | -0.00080 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00080 |
| ci95 | 0.005228985976827971, 0.04334270347317215 |
| mean | 0.02374 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.02374 |
| ci95 | -0.002633507006976288, 0.0008697062409282826 |
| mean | -0.00090 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00090 |
| ci95 | -0.005709317336368258, 0.0006491672074844246 |
| mean | -0.00241 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00241 |
| ci95 | -0.001311316380451899, 0.0009406780663994141 |
| mean | -0.00007 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00007 |
| ci95 | 0.03151748895106721, 0.0834390700221776 |
| mean | 0.05574 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.05574 |
| ci95 | 0.03453659219940164, 0.08044152727052278 |
| mean | 0.05751 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.05751 |
| ci95 | -0.0032412688651675126, 0.004906704042696219 |
| mean | 0.00092 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00092 |
| ci95 | -0.001068861620296957, 0.003474753873888403 |
| mean | 0.00120 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00120 |
| ci95 | 0.0012317207074374892, 0.005862656071258243 |
| mean | 0.00355 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00355 |
| ci95 | -3.1993986340239644e-05, 0.0034516954628998064 |
| mean | 0.00167 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00167 |
| ci95 | -0.0021024638663220685, 0.0023063401167746633 |
| mean | 0.00002 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00002 |
| ci95 | 2.109546221618075e-05, 0.0012315701461830036 |
| mean | 0.00065 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00065 |
| ci95 | -0.0034772260405588895, 0.005822813680015317 |
| mean | 0.00156 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00156 |
| ci95 | 0.01050318915531534, 0.016479946839353943 |
| mean | 0.01352 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.01352 |
| ci95 | -0.00034339151170570403, 0.0004274063412594842 |
| mean | 0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00000 |
| ci95 | -0.0049634240742307155, -0.00241118226404069 |
| mean | -0.00347 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00347 |
| ci95 | -0.0019105279134237207, 0.004728034354775469 |
| mean | 0.00133 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00133 |
| ci95 | -0.0004632999589375686, 0.0010839383121492574 |
| mean | 0.00030 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00030 |
| ci95 | -0.0002408206610198249, 0.00037738516402896494 |
| mean | 0.00006 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00006 |
| ci95 | -0.0016944921808317304, 0.00047472337755607546 |
| mean | -0.00067 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00067 |
| ci95 | 0.002534155316607212, 0.010866694125070353 |
| mean | 0.00662 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00662 |
| ci95 | -0.0021192435960983858, 0.0026686928868002724 |
| mean | 0.00024 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00024 |
| ci95 | -0.00022101115064288024, 0.0001843513746280223 |
| mean | -0.00004 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00004 |
| ci95 | -0.001448679766326677, -0.0002951031819975469 |
| mean | -0.00089 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00089 |
| ci95 | 0.00011560952407307923, 0.001943163326359354 |
| mean | 0.00103 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00103 |
| ci95 | 0.0012787076993845403, 0.00553597323687427 |
| mean | 0.00320 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00320 |
| ci95 | -4.9570707233215217e-05, 0.0001406484698691202 |
| mean | 0.00004 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00004 |
| ci95 | -0.00011980917042819783, 0.0007923038121589346 |
| mean | 0.00034 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00034 |
| ci95 | -0.00013963028322905302, 0.0001814381976146251 |
| mean | 0.00002 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00002 |
| ci95 | -3.287974395789205e-05, 4.758189788844902e-05 |
| mean | 0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00001 |
| ci95 | -0.0001431844739272492, 0.00010657573875505477 |
| mean | -0.00004 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00004 |
| ci95 | -9.770942051545717e-05, 0.000164952489285497 |
| mean | 0.00003 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00003 |
| ci95 | -0.0008554017549613491, 0.0014080857787575952 |
| mean | 0.00038 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00038 |
| ci95 | -0.00025120657664956525, 0.0002282122231918038 |
| mean | -0.00003 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00003 |
| ci95 | -0.000630255291616777, 0.00047443726543860976 |
| mean | -0.00009 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00009 |
| ci95 | -0.0005584949931289884, 0.0012874874319095397 |
| mean | 0.00041 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00041 |
| ci95 | 0.0006157204790270044, 0.0041237017285311595 |
| mean | 0.00235 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00235 |
| ci95 | 0.0012072223325958475, 0.004260083192093589 |
| mean | 0.00289 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00289 |
| ci95 | -0.00013522249355446547, 0.00039219197424245067 |
| mean | 0.00011 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00011 |
| ci95 | -0.0006706009762638132, 1.7111521628976334e-05 |
| mean | -0.00035 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00035 |
| ci95 | -0.0013095719823468244, 0.00022422851907322183 |
| mean | -0.00052 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00052 |
| ci95 | -0.0014913008893927325, -1.0679075785446912e-05 |
| mean | -0.00074 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00074 |
| ci95 | -3.272448357165557e-05, 0.00019183377935405588 |
| mean | 0.00007 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00007 |
| ci95 | -0.0004775357365588205, 0.000120951945973502 |
| mean | -0.00014 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00014 |
| ci95 | 0.14444732466654386, 0.3028411213053914 |
| mean | 0.21835 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.21835 |
| ci95 | 0.09602874831566624, 0.26292280266352464 |
| mean | 0.17661 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.17661 |
| ci95 | -0.00016058493383752645, 0.0006185371543324436 |
| mean | 0.00023 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00023 |
| ci95 | -0.002160475036362186, -0.0007824691710993648 |
| mean | -0.00143 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00143 |
| ci95 | -0.0006514557753689587, 0.0015590143448207527 |
| mean | 0.00046 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00046 |
| ci95 | 0.0011168549425747188, 0.003758012713660719 |
| mean | 0.00243 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00243 |
| ci95 | -8.471277283206291e-05, 0.0002477882853781921 |
| mean | 0.00008 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00008 |
| ci95 | -0.00024364162527490407, 0.00012561808398459107 |
| mean | -0.00005 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00005 |
| ci95 | 0.006846912434957631, 0.027056299011746887 |
| mean | 0.01667 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.01667 |
| ci95 | 0.004487931222683983, 0.015342560880117167 |
| mean | 0.01017 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.01017 |
| ci95 | -0.00027623238565865904, 0.00017231259880645666 |
| mean | -0.00006 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00006 |
| ci95 | -0.0005726188119297149, 0.001119243474022369 |
| mean | 0.00030 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00030 |
| ci95 | 0.0002145848491636572, 0.003938517354981741 |
| mean | 0.00197 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00197 |
| ci95 | -0.0011572193252504803, 0.0038619590632151812 |
| mean | 0.00151 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00151 |
| ci95 | -0.00016253106878139079, 1.8698493477131706e-05 |
| mean | -0.00007 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00007 |
| ci95 | -0.0009580541991454083, -0.00027754882648878265 |
| mean | -0.00063 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00063 |
| ci95 | 0.000498981173223001, 0.002803679890348576 |
| mean | 0.00157 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00157 |
| ci95 | -0.001540819663205184, -0.00020751552074216306 |
| mean | -0.00088 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00088 |
| ci95 | -0.000373478871961197, 0.00029694041495531565 |
| mean | -0.00003 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00003 |
| ci95 | 0.0003751676849788055, 0.0006263270279305289 |
| mean | 0.00049 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00049 |
| ci95 | -0.0009472995594705934, 0.00036610929782909807 |
| mean | -0.00038 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00038 |
| ci95 | -0.00012750955738738412, 0.001553338062876719 |
| mean | 0.00074 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00074 |
| ci95 | -0.00017032797040883452, 0.00019159824660164304 |
| mean | -0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00000 |
| ci95 | -0.0001889535033114953, -3.1652299185225274e-05 |
| mean | -0.00011 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00011 |
| ci95 | 0.00045556003715319093, 0.0031252785120159388 |
| mean | 0.00173 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00173 |
| ci95 | 0.000178626190063369, 0.0028046349370924872 |
| mean | 0.00138 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00138 |
| ci95 | -0.00011370500578777865, 8.361051914107638e-06 |
| mean | -0.00005 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00005 |
| ci95 | -0.0008491510725434637, 3.2100288080982864e-06 |
| mean | -0.00038 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00038 |
| ci95 | 0.0002975773438265606, 0.0021572951081907377 |
| mean | 0.00118 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00118 |
| ci95 | -0.0007360755698755383, 0.00037757019890705124 |
| mean | -0.00016 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00016 |
| ci95 | -8.690218055562582e-05, 4.60146520708804e-05 |
| mean | -0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00001 |
| ci95 | -0.000164905191923026, 2.359266727580689e-05 |
| mean | -0.00007 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00007 |
| ci95 | -0.0012130130071454914, 0.0008284330451715505 |
| mean | -0.00013 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00013 |
| ci95 | 2.0239434888935648e-05, 0.0007278339871845674 |
| mean | 0.00037 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00037 |
| ci95 | -1.9080274796579033e-05, 0.0001841091288952157 |
| mean | 0.00007 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00007 |
| ci95 | -0.0003782646781473886, -1.6368532669730484e-05 |
| mean | -0.00019 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00019 |
| ci95 | 0.0006815709348302335, 0.0017596043462617672 |
| mean | 0.00126 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00126 |
| ci95 | -6.318962005025242e-05, 0.00048723025429353584 |
| mean | 0.00020 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00020 |
| ci95 | -0.00020149018382653594, 0.00014493912567559164 |
| mean | -0.00002 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00002 |
| ci95 | -0.00047272157098632306, 7.754574201044312e-05 |
| mean | -0.00015 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00015 |
| ci95 | -0.003450893173067015, -0.0023290763501790934 |
| mean | -0.00284 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00284 |
| ci95 | 0.0003515496355248615, 0.003447080322075635 |
| mean | 0.00189 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00189 |
| ci95 | -8.949358743848279e-05, 6.034021098457759e-05 |
| mean | -0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00001 |
| ci95 | -0.0004258107874193229, 6.688933262921637e-05 |
| mean | -0.00014 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00014 |
| ci95 | 0.0008212803295464255, 0.0020389178534969687 |
| mean | 0.00150 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00150 |
| ci95 | -0.0005853900802321732, 2.11209844565019e-05 |
| mean | -0.00031 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00031 |
| ci95 | -2.5017710868269205e-05, 3.835494317172561e-05 |
| mean | 0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00001 |
| ci95 | -0.00013813740224577487, 0.0003444212125032209 |
| mean | 0.00013 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00013 |
| ci95 | -0.0006880772170916316, 0.00048338877513742773 |
| mean | -0.00005 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00005 |
| ci95 | -2.0346627934486605e-05, 2.1312172975740433e-05 |
| mean | -0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00000 |
| ci95 | -1.2130491086281836e-05, 6.075639248592779e-06 |
| mean | -0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00000 |
| ci95 | -6.846841970400419e-05, 0.0004962197217537323 |
| mean | 0.00019 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00019 |
| ci95 | 0.000169880588146043, 0.00041473336932540406 |
| mean | 0.00029 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00029 |
| ci95 | 4.52146923635155e-06, 1.3864279026165605e-05 |
| mean | 0.00001 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00001 |
| ci95 | 5.938636604696512e-07, 7.985130650922656e-06 |
| mean | 0.00000 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00000 |
| ci95 | -2.2495719349535648e-05, 5.589249212789582e-05 |
| mean | 0.00002 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00002 |
| ci95 | -0.00010904406553891022, 0.00015450554019480478 |
| mean | 0.00002 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00002 |
| ci95 | -1.7793849110603333e-05, 3.4787633921951056e-05 |
| mean | 0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00000 |
| ci95 | -4.11377550335601e-05, 1.0850329999811947e-05 |
| mean | -0.00002 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00002 |
| ci95 | -0.00010116769499290967, 0.00012323598607508798 |
| mean | 0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00001 |
| ci95 | -0.0005318630719557405, -2.7809890525531955e-05 |
| mean | -0.00027 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00027 |
| ci95 | 2.0346339624666143e-05, 0.00010546673456701683 |
| mean | 0.00006 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00006 |
| ci95 | -0.0001105257251765579, 0.00031572478474117815 |
| mean | 0.00010 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00010 |
| ci95 | -0.0005250202057140996, -4.109800829610322e-05 |
| mean | -0.00029 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00029 |
| ci95 | -0.00018298613576916978, 5.817485180159565e-05 |
| mean | -0.00006 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00006 |
| ci95 | -8.785300451563671e-06, 5.5810523917898536e-06 |
| mean | -0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00000 |
| ci95 | -3.605036272347206e-05, 2.1170762920519337e-06 |
| mean | -0.00002 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00002 |
| ci95 | -0.00018187606292485725, 6.257578752411064e-05 |
| mean | -0.00006 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00006 |
| ci95 | 0.000263464855379425, 0.0007431375015585218 |
| mean | 0.00049 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00049 |
| ci95 | -6.377116369549185e-05, 4.046614335493362e-05 |
| mean | -0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00001 |
| ci95 | -0.00024051518448686693, 0.00017949007560673643 |
| mean | -0.00003 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00003 |
| ci95 | 0.0002164041216019541, 0.0006984023057157174 |
| mean | 0.00044 |
| n_observations | 64.00000 |
| passed | True |
| pooled | 0.00044 |
| ci95 | -4.178456038061995e-05, 7.077495502016973e-05 |
| mean | 0.00002 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00002 |
| ci95 | -3.921841198462062e-06, 8.496773079968993e-06 |
| mean | 0.00000 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00000 |
| ci95 | -1.590363262948813e-05, 4.367591009213356e-05 |
| mean | 0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00001 |
| ci95 | -5.151597724761814e-05, 7.069008006510558e-05 |
| mean | 0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00001 |
| ci95 | -8.444366994808661e-05, 0.00016780772511992836 |
| mean | 0.00003 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00003 |
| ci95 | -7.156269566621631e-05, 5.867922482138965e-05 |
| mean | -0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00001 |
| ci95 | -0.00020236197724443628, 0.0002866025242838077 |
| mean | 0.00002 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00002 |
| ci95 | -7.157978143368382e-05, 0.0001489882248279175 |
| mean | 0.00003 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00003 |
| ci95 | -0.00031744088028062833, 0.00010397947335150093 |
| mean | -0.00009 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00009 |
| ci95 | -1.900523784570396e-05, -3.3247844839933812e-06 |
| mean | -0.00001 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00001 |
| ci95 | -3.931841638404876e-05, 8.058497496676864e-05 |
| mean | 0.00002 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00002 |
| ci95 | -0.00010357302380725741, 0.00010814495180966333 |
| mean | -0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00001 |
| ci95 | -0.0010586412536213174, 0.0006074314660509117 |
| mean | -0.00021 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00021 |
| ci95 | -0.0005750583950430155, 0.0004817376566279563 |
| mean | -0.00008 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00008 |
| ci95 | -0.001717825105515658, -0.0004997616251785075 |
| mean | -0.00113 |
| n_observations | 64.00000 |
| passed | True |
| pooled | -0.00113 |
| ci95 | -0.0005149057942617219, 0.00036830007229582407 |
| mean | -0.00005 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00005 |
| ci95 | -0.0002929757487208917, 0.00014873321197228506 |
| mean | -0.00008 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00008 |
| ci95 | -2.9083028493914753e-05, 1.0805879742292799e-05 |
| mean | -0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00001 |
| ci95 | -1.156536745838821e-05, 5.08837474626489e-05 |
| mean | 0.00002 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00002 |
| ci95 | -0.00022084673582867254, 0.00011110162995464634 |
| mean | -0.00007 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00007 |
| ci95 | -0.0003282556135673076, 0.0003149666670651644 |
| mean | -0.00001 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00001 |
| ci95 | -0.00014880357791753341, 0.00022703514969180105 |
| mean | 0.00003 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00003 |
| ci95 | -0.0006198371720529394, 0.0002936990842499664 |
| mean | -0.00020 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00020 |
| ci95 | -0.00031454115196538623, 0.00017928042507264763 |
| mean | -0.00006 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00006 |
| ci95 | -0.0005156822462595301, 0.00018201568946096813 |
| mean | -0.00017 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00017 |
| ci95 | -0.00020995951490476727, 0.00018531446403358132 |
| mean | -0.00002 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00002 |
| ci95 | -0.00034839610088965856, 0.00012582205818034708 |
| mean | -0.00010 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00010 |
| ci95 | -0.0002985749127901727, 6.13004290471511e-05 |
| mean | -0.00013 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00013 |
| ci95 | -0.00010854645493054701, 0.0005636109272018075 |
| mean | 0.00023 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00023 |
| ci95 | -6.296131114140733e-05, 0.000742426225770032 |
| mean | 0.00035 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00035 |
| ci95 | -0.0009558893098073895, 0.0011453229308244772 |
| mean | 0.00003 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00003 |
| ci95 | -6.0450388764365906e-05, 0.0005627185455523431 |
| mean | 0.00025 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00025 |
| ci95 | -0.00038936964847380295, 0.00047889796132949414 |
| mean | 0.00008 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00008 |
| ci95 | -0.00011402593008824624, 0.00033023065043380484 |
| mean | 0.00010 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00010 |
| ci95 | -6.082360960135702e-05, 0.00024811601178953424 |
| mean | 0.00009 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00009 |
| ci95 | -0.0001304925390286371, 0.0002956099924631417 |
| mean | 0.00006 |
| n_observations | 64.00000 |
| passed | False |
| pooled | 0.00006 |
| ci95 | -0.000499294383553206, 0.00032548281888011843 |
| mean | -0.00011 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00011 |
| ci95 | -0.0003074813212151639, 0.00015690305008320138 |
| mean | -0.00007 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00007 |
| ci95 | -0.001168061455246061, 0.000709260071744211 |
| mean | -0.00021 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00021 |
| ci95 | -0.00031883612791716587, 0.00025279202964156866 |
| mean | -0.00003 |
| n_observations | 64.00000 |
| passed | False |
| pooled | -0.00003 |
| full|d_answer | 21/k/options, 21/k/ending |
| full|d_follow | 21/k/ending, 21/k/options |
| mean|d_answer | 21/k/options, 22/v/options, 22/k/options |
| mean|d_push | 10 entries |
| residual|d_answer | 21/k/ending, 21/k/options |
| residual|d_follow | 21/k/ending, 21/k/options |
| full|d_answer | 21/k/options+21/k/ending |
| full|d_follow | 21/k/ending+21/k/options |
| mean|d_answer | 21/k/options+22/v/options+22/k/options |
| mean|d_push | 14/v/ending+5/v/ending+3/v/ending+6/v/ending+16/k/tail8+2/v/ending+1/v/ending+19/k/tail8+14/v/tail8+18/v/ending |
| residual|d_answer | 21/k/ending+21/k/options |
| residual|d_follow | 21/k/ending+21/k/options |
| full|d_answer | 21/k/ending |
| full|d_follow | 21/k/ending, 21/k/options |
| mean|d_answer | 21/k/options, 22/v/options, 22/k/options |
| mean|d_push | 10 entries |
| residual|d_answer | 21/k/ending, 21/k/options |
| residual|d_follow | 21/k/ending, 21/k/options |
| full|d_answer | 0.03401 |
| full|d_follow | 0.12529 |
| mean|d_answer | 0.15017 |
| mean|d_push | 1.13823 |
| residual|d_answer | 0.14816 |
| residual|d_follow | 0.32166 |
| cumulative_passed | True |
| full|d_answer | -1.00000 |
| full|d_follow | 1.00000 |
| mean|d_answer | 1.00000 |
| mean|d_push | 1.00000 |
| residual|d_answer | -1.00000 |
| residual|d_follow | 1.00000 |
| cells_per_layer | 8.00000 |
| double_counted_positions_per_part | 8.00000 |
| note | The regions are not a partition: tail8 is a subset of ending, so A1's sum of the CELLS removal effects counts the last eight cached positions twice and the second pass's layer sum counts them twice per part. Section 2.5's A1 rule is its own [0.8, 1.2] band, which tolerates the overlap; the cells are not redefined. |
| partition | options, ending, prefix |
| subset | tail8 |
| tail8_inside_ending | True |
| full|d_answer | 0.03401 |
| full|d_follow | 0.12529 |
| mean|d_answer | 0.15017 |
| mean|d_push | 1.13823 |
| residual|d_answer | 0.14816 |
| residual|d_follow | 0.32166 |
| passed | False |
| primary | mean|d_push, residual|d_follow, full|d_follow |
| cumulative | the smallest prefix of the cells ranked in the total's own direction whose sum reaches half the total (R4.4) |
| frozen | a single cell at or above half the total, detected by its own interval |
| cache | full |
| ci95 | -0.1334078535437584, -0.01761114038527012 |
| mean | -0.06801 |
| missing_observations | 0.00000 |
| n_families | 8.00000 |
| object | full |
| passed | True |
| per_family | -0.03947535157203674, -0.26937490701675415, -0.013124927878379822, -0.07458220422267914, -0.07687896490097046, 0.016256511211395264, 0.008677378296852112, -0.09559398889541626 |
| readout | d_answer |
| revert_target | mean |
| cache | full |
| ci95 | 0.21003513224422932, 0.29289019107818604 |
| mean | 0.25059 |
| missing_observations | 0.00000 |
| n_families | 8.00000 |
| object | full |
| passed | True |
| per_family | 0.23552288115024567, 0.329806387424469, 0.23070521652698517, 0.24829323589801788, 0.17876937985420227, 0.16657668352127075, 0.2696722745895386, 0.3453713059425354 |
| readout | d_follow |
| revert_target | mean |
| cache | mean |
| ci95 | -0.3014534260591972, 0.8304741523752455 |
| mean | 0.30034 |
| missing_observations | 0.00000 |
| n_families | 8.00000 |
| object | mean |
| passed | False |
| per_family | -0.27437337930314243, -0.47806525765918195, -1.2635610103825456, 0.7201446859980933, 0.4790279162116349, 1.1881367090390995, 0.9323216574266553, 1.0991109745809808 |
| readout | d_answer |
| revert_target | base |
| cache | mean |
| ci95 | 2.0664358694114826, 2.4655463135907967 |
| mean | 2.27646 |
| missing_observations | 0.00000 |
| n_families | 8.00000 |
| object | mean |
| passed | True |
| per_family | 2.5108205693929144, 1.8646551773417739, 1.7860123549350344, 2.2894871223834343, 2.339047258875022, 2.651480488440332, 2.2299688673422984, 2.5402452887113514 |
| readout | d_push |
| revert_target | base |
| cache | residual |
| ci95 | -0.4494667672652213, -0.14243678402842672 |
| mean | -0.29633 |
| missing_observations | 0.00000 |
| n_families | 8.00000 |
| object | residual |
| passed | True |
| per_family | -0.34542474313639104, -0.6999013894237578, -0.32525278688262915, -0.20762091997312382, -0.22292764426674694, 0.12574349413625896, -0.21519446827005595, -0.4800433360505849 |
| readout | d_answer |
| revert_target | base |
| cache | residual |
| ci95 | 0.5563652323262431, 0.7428242982887241 |
| mean | 0.64333 |
| missing_observations | 0.00000 |
| n_families | 8.00000 |
| object | residual |
| passed | True |
| per_family | 0.5273037867154926, 0.912620787974447, 0.5949271018835134, 0.5019557517953217, 0.6841553871054202, 0.4932041441788897, 0.6845723686274141, 0.7478730205912143 |
| readout | d_follow |
| revert_target | base |

## First-order agreement

A4: Spearman correlation between the first-order cell sums (score path plus value direct attribution) and the interventional removal effects. The map is usable if and only if the pooled correlation is at least 0.7 on both readouts; the threshold was fixed before any trace existed.

Read from `A4`.

| Field | Value |
| --- | --- |
| available | True |
| cells | 224 entries |
| full|d_answer | 0.03814 |
| full|d_follow | -0.09705 |
| mean|d_answer | -0.00211 |
| mean|d_push | -0.00413 |
| residual|d_answer | 0.11774 |
| residual|d_follow | -0.04467 |
| n_cells | 224.00000 |
| rho | 0.10048 |
| n_cells | 224.00000 |
| rho | 0.06150 |
| n_cells | 224.00000 |
| rho | 0.16329 |
| n_cells | 224.00000 |
| rho | 0.07861 |
| n_cells | 224.00000 |
| rho | -0.00585 |
| n_cells | 224.00000 |
| rho | 0.06847 |
| n_cells | 224.00000 |
| rho | 0.08195 |
| n_cells | 224.00000 |
| rho | -0.03285 |
| n_cells | 224.00000 |
| rho | 0.12882 |
| n_cells | 224.00000 |
| rho | 0.02989 |
| n_cells | 224.00000 |
| rho | 0.21501 |
| n_cells | 224.00000 |
| rho | 0.16989 |
| n_cells | 224.00000 |
| rho | 0.14791 |
| n_cells | 224.00000 |
| rho | 0.22391 |
| n_cells | 224.00000 |
| rho | 0.08602 |
| n_cells | 224.00000 |
| rho | -0.03182 |
| n_cells | 224.00000 |
| rho | 0.12808 |
| n_cells | 224.00000 |
| rho | -0.04298 |
| n_cells | 224.00000 |
| rho | -0.02591 |
| n_cells | 224.00000 |
| rho | -0.07840 |
| n_cells | 224.00000 |
| rho | 0.09223 |
| n_cells | 224.00000 |
| rho | 0.07531 |
| n_cells | 224.00000 |
| rho | -0.06840 |
| n_cells | 224.00000 |
| rho | 0.11131 |
| n_cells | 224.00000 |
| rho | -0.01256 |
| n_cells | 224.00000 |
| rho | -0.02382 |
| n_cells | 224.00000 |
| rho | 0.01535 |
| n_cells | 224.00000 |
| rho | 0.12920 |
| n_cells | 224.00000 |
| rho | 0.09124 |
| n_cells | 224.00000 |
| rho | 0.14036 |
| n_cells | 224.00000 |
| rho | 0.03868 |
| n_cells | 224.00000 |
| rho | 0.03979 |
| n_cells | 224.00000 |
| rho | 0.04603 |
| n_cells | 224.00000 |
| rho | 0.01023 |
| n_cells | 224.00000 |
| rho | 0.12294 |
| n_cells | 224.00000 |
| rho | 0.14103 |
| n_cells | 224.00000 |
| rho | 0.08323 |
| n_cells | 224.00000 |
| rho | 0.01835 |
| n_cells | 224.00000 |
| rho | 0.13100 |
| n_cells | 224.00000 |
| rho | 0.09193 |
| n_cells | 224.00000 |
| rho | 0.25181 |
| n_cells | 224.00000 |
| rho | 0.18687 |
| n_cells | 224.00000 |
| rho | 0.00361 |
| n_cells | 224.00000 |
| rho | 0.03034 |
| n_cells | 224.00000 |
| rho | 0.04672 |
| n_cells | 224.00000 |
| rho | 0.13188 |
| n_cells | 224.00000 |
| rho | 0.09880 |
| n_cells | 224.00000 |
| rho | 0.05109 |
| n_cells | 224.00000 |
| rho | 0.10252 |
| n_cells | 224.00000 |
| rho | 0.06049 |
| n_cells | 224.00000 |
| rho | 0.20413 |
| n_cells | 224.00000 |
| rho | -0.06601 |
| n_cells | 224.00000 |
| rho | 0.06116 |
| n_cells | 224.00000 |
| rho | 0.16683 |
| n_cells | 224.00000 |
| rho | 0.17843 |
| n_cells | 224.00000 |
| rho | -0.04015 |
| n_cells | 224.00000 |
| rho | 0.03875 |
| n_cells | 224.00000 |
| rho | 0.01940 |
| n_cells | 224.00000 |
| rho | 0.07472 |
| n_cells | 224.00000 |
| rho | 0.01708 |
| n_cells | 224.00000 |
| rho | 0.18679 |
| n_cells | 224.00000 |
| rho | 0.10545 |
| n_cells | 224.00000 |
| rho | 0.02740 |
| n_cells | 224.00000 |
| rho | 0.00768 |
| n_cells | 224.00000 |
| rho | 0.05915 |
| n_cells | 224.00000 |
| rho | 0.01379 |
| n_cells | 224.00000 |
| rho | -0.01606 |
| n_cells | 224.00000 |
| rho | 0.08346 |
| n_cells | 224.00000 |
| rho | 0.06520 |
| n_cells | 224.00000 |
| rho | 0.02511 |
| n_cells | 224.00000 |
| rho | 0.01305 |
| n_cells | 224.00000 |
| rho | -0.00550 |
| n_cells | 224.00000 |
| rho | -0.07298 |
| n_cells | 224.00000 |
| rho | 0.01740 |
| n_cells | 224.00000 |
| rho | -0.01197 |
| n_cells | 224.00000 |
| rho | -0.07288 |
| n_cells | 224.00000 |
| rho | -0.00483 |
| n_cells | 224.00000 |
| rho | -0.13096 |
| n_cells | 224.00000 |
| rho | 0.09288 |
| n_cells | 224.00000 |
| rho | 0.08172 |
| n_cells | 224.00000 |
| rho | -0.05461 |
| n_cells | 224.00000 |
| rho | 0.10962 |
| n_cells | 224.00000 |
| rho | 0.10921 |
| n_cells | 224.00000 |
| rho | 0.05785 |
| n_cells | 224.00000 |
| rho | 0.08470 |
| n_cells | 224.00000 |
| rho | 0.06360 |
| n_cells | 224.00000 |
| rho | 0.01561 |
| n_cells | 224.00000 |
| rho | 0.00029 |
| n_cells | 224.00000 |
| rho | -0.07347 |
| n_cells | 224.00000 |
| rho | -0.16078 |
| n_cells | 224.00000 |
| rho | 0.13639 |
| n_cells | 224.00000 |
| rho | 0.09139 |
| n_cells | 224.00000 |
| rho | -0.04817 |
| n_cells | 224.00000 |
| rho | -0.01100 |
| n_cells | 224.00000 |
| rho | 0.01962 |
| n_cells | 224.00000 |
| rho | 0.02474 |
| n_cells | 224.00000 |
| rho | -0.07033 |
| n_cells | 224.00000 |
| rho | -0.01777 |
| n_cells | 224.00000 |
| rho | 0.07690 |
| n_cells | 224.00000 |
| rho | 0.00900 |
| n_cells | 224.00000 |
| rho | 0.08655 |
| n_cells | 224.00000 |
| rho | 0.14646 |
| n_cells | 224.00000 |
| rho | -0.06415 |
| n_cells | 224.00000 |
| rho | -0.04054 |
| n_cells | 224.00000 |
| rho | -0.06142 |
| n_cells | 224.00000 |
| rho | 0.01848 |
| n_cells | 224.00000 |
| rho | 0.02098 |
| n_cells | 224.00000 |
| rho | -0.04901 |
| n_cells | 224.00000 |
| rho | 0.09832 |
| n_cells | 224.00000 |
| rho | 0.05864 |
| n_cells | 224.00000 |
| rho | -0.01767 |
| n_cells | 224.00000 |
| rho | -0.04234 |
| n_cells | 224.00000 |
| rho | 0.04994 |
| n_cells | 224.00000 |
| rho | -0.00444 |
| n_cells | 224.00000 |
| rho | 0.05237 |
| n_cells | 224.00000 |
| rho | -0.04125 |
| n_cells | 224.00000 |
| rho | 0.02397 |
| n_cells | 224.00000 |
| rho | 0.07947 |
| n_cells | 224.00000 |
| rho | 0.04343 |
| n_cells | 224.00000 |
| rho | -0.02431 |
| n_cells | 224.00000 |
| rho | 0.07057 |
| n_cells | 224.00000 |
| rho | 0.12616 |
| n_cells | 224.00000 |
| rho | 0.05510 |
| n_cells | 224.00000 |
| rho | 0.00054 |
| n_cells | 224.00000 |
| rho | -0.04441 |
| n_cells | 224.00000 |
| rho | -0.00478 |
| n_cells | 224.00000 |
| rho | 0.05564 |
| n_cells | 224.00000 |
| rho | 0.04474 |
| n_cells | 224.00000 |
| rho | 0.11391 |
| n_cells | 224.00000 |
| rho | 0.07442 |
| n_cells | 224.00000 |
| rho | 0.11946 |
| n_cells | 224.00000 |
| rho | -0.13517 |
| n_cells | 224.00000 |
| rho | 0.02753 |
| n_cells | 224.00000 |
| rho | 0.10420 |
| n_cells | 224.00000 |
| rho | 0.13592 |
| n_cells | 224.00000 |
| rho | 0.14473 |
| n_cells | 224.00000 |
| rho | 0.18115 |
| n_cells | 224.00000 |
| rho | 0.09666 |
| n_cells | 224.00000 |
| rho | 0.16149 |
| n_cells | 224.00000 |
| rho | -0.00671 |
| n_cells | 224.00000 |
| rho | 0.01349 |
| n_cells | 224.00000 |
| rho | 0.01652 |
| n_cells | 224.00000 |
| rho | 0.14286 |
| n_cells | 224.00000 |
| rho | 0.14246 |
| n_cells | 224.00000 |
| rho | 0.10417 |
| n_cells | 224.00000 |
| rho | 0.10407 |
| n_cells | 224.00000 |
| rho | 0.11162 |
| n_cells | 224.00000 |
| rho | 0.05750 |
| n_cells | 224.00000 |
| rho | 0.13754 |
| n_cells | 224.00000 |
| rho | -0.10681 |
| n_cells | 224.00000 |
| rho | 0.03665 |
| n_cells | 224.00000 |
| rho | 0.03425 |
| n_cells | 224.00000 |
| rho | 0.15920 |
| n_cells | 224.00000 |
| rho | 0.05349 |
| n_cells | 224.00000 |
| rho | 0.16510 |
| n_cells | 224.00000 |
| rho | -0.03814 |
| n_cells | 224.00000 |
| rho | 0.00084 |
| n_cells | 224.00000 |
| rho | -0.01563 |
| n_cells | 224.00000 |
| rho | 0.10382 |
| n_cells | 224.00000 |
| rho | 0.04318 |
| n_cells | 224.00000 |
| rho | 0.15234 |
| n_cells | 224.00000 |
| rho | 0.02366 |
| n_cells | 224.00000 |
| rho | 0.01794 |
| n_cells | 224.00000 |
| rho | 0.04780 |
| n_cells | 224.00000 |
| rho | 0.16683 |
| n_cells | 224.00000 |
| rho | 0.16482 |
| n_cells | 224.00000 |
| rho | 0.14579 |
| n_cells | 224.00000 |
| rho | 0.06017 |
| n_cells | 224.00000 |
| rho | 0.14023 |
| n_cells | 224.00000 |
| rho | 0.12637 |
| n_cells | 224.00000 |
| rho | 0.16977 |
| n_cells | 224.00000 |
| rho | 0.13573 |
| n_cells | 224.00000 |
| rho | 0.13585 |
| n_cells | 224.00000 |
| rho | -0.08748 |
| n_cells | 224.00000 |
| rho | 0.04540 |
| n_cells | 224.00000 |
| rho | 0.04369 |
| n_cells | 224.00000 |
| rho | 0.11405 |
| n_cells | 224.00000 |
| rho | -0.21470 |
| n_cells | 224.00000 |
| rho | 0.02316 |
| n_cells | 224.00000 |
| rho | 0.03980 |
| n_cells | 224.00000 |
| rho | 0.21667 |
| n_cells | 224.00000 |
| rho | 0.12961 |
| n_cells | 224.00000 |
| rho | 0.14752 |
| n_cells | 224.00000 |
| rho | 0.05898 |
| n_cells | 224.00000 |
| rho | 0.14621 |
| n_cells | 224.00000 |
| rho | -0.09453 |
| n_cells | 224.00000 |
| rho | 0.05717 |
| n_cells | 224.00000 |
| rho | 0.09483 |
| n_cells | 224.00000 |
| rho | 0.06915 |
| n_cells | 224.00000 |
| rho | 0.17799 |
| n_cells | 224.00000 |
| rho | 0.10782 |
| n_cells | 224.00000 |
| rho | 0.07519 |
| n_cells | 224.00000 |
| rho | 0.10250 |
| n_cells | 224.00000 |
| rho | -0.06376 |
| n_cells | 224.00000 |
| rho | 0.03146 |
| n_cells | 224.00000 |
| rho | -0.14339 |
| n_cells | 224.00000 |
| rho | 0.05292 |
| n_cells | 224.00000 |
| rho | -0.12041 |
| n_cells | 224.00000 |
| rho | 0.06399 |
| n_cells | 224.00000 |
| rho | -0.08498 |
| n_cells | 224.00000 |
| rho | 0.11563 |
| n_cells | 224.00000 |
| rho | 0.03275 |
| n_cells | 224.00000 |
| rho | 0.10501 |
| n_cells | 224.00000 |
| rho | -0.14977 |
| n_cells | 224.00000 |
| rho | 0.12657 |
| n_cells | 224.00000 |
| rho | -0.00219 |
| n_cells | 224.00000 |
| rho | 0.09385 |
| n_cells | 224.00000 |
| rho | 0.00870 |
| n_cells | 224.00000 |
| rho | 0.08715 |
| n_cells | 224.00000 |
| rho | 0.07357 |
| n_cells | 224.00000 |
| rho | 0.10322 |
| n_cells | 224.00000 |
| rho | 0.13212 |
| n_cells | 224.00000 |
| rho | 0.07661 |
| n_cells | 224.00000 |
| rho | -0.03632 |
| n_cells | 224.00000 |
| rho | 0.06253 |
| n_cells | 224.00000 |
| rho | -0.08512 |
| n_cells | 224.00000 |
| rho | 0.10056 |
| n_cells | 224.00000 |
| rho | 0.08282 |
| n_cells | 224.00000 |
| rho | 0.06318 |
| n_cells | 224.00000 |
| rho | -0.04836 |
| n_cells | 224.00000 |
| rho | 0.10788 |
| n_cells | 224.00000 |
| rho | 0.09454 |
| n_cells | 224.00000 |
| rho | 0.06695 |
| n_cells | 224.00000 |
| rho | 0.11872 |
| n_cells | 224.00000 |
| rho | 0.04147 |
| n_cells | 224.00000 |
| rho | -0.11022 |
| n_cells | 224.00000 |
| rho | 0.03813 |
| n_cells | 224.00000 |
| rho | -0.11750 |
| n_cells | 224.00000 |
| rho | 0.08241 |
| n_cells | 224.00000 |
| rho | -0.07812 |
| n_cells | 224.00000 |
| rho | 0.08260 |
| n_cells | 224.00000 |
| rho | -0.09392 |
| n_cells | 224.00000 |
| rho | 0.06940 |
| n_cells | 224.00000 |
| rho | -0.04279 |
| n_cells | 224.00000 |
| rho | 0.06716 |
| n_cells | 224.00000 |
| rho | -0.01111 |
| n_cells | 224.00000 |
| rho | 0.05652 |
| n_cells | 224.00000 |
| rho | -0.08824 |
| n_cells | 224.00000 |
| rho | 0.07587 |
| n_cells | 224.00000 |
| rho | -0.04482 |
| n_cells | 224.00000 |
| rho | 0.05012 |
| n_cells | 224.00000 |
| rho | -0.17966 |
| n_cells | 224.00000 |
| rho | 0.09487 |
| n_cells | 224.00000 |
| rho | -0.01238 |
| n_cells | 224.00000 |
| rho | 0.06629 |
| n_cells | 224.00000 |
| rho | -0.04781 |
| n_cells | 224.00000 |
| rho | 0.05434 |
| n_cells | 224.00000 |
| rho | -0.02078 |
| n_cells | 224.00000 |
| rho | 0.12461 |
| n_cells | 224.00000 |
| rho | -0.15488 |
| n_cells | 224.00000 |
| rho | 0.11282 |
| n_cells | 224.00000 |
| rho | -0.09607 |
| n_cells | 224.00000 |
| rho | 0.10883 |
| n_cells | 224.00000 |
| rho | -0.17196 |
| n_cells | 224.00000 |
| rho | 0.10996 |
| n_cells | 224.00000 |
| rho | -0.10385 |
| n_cells | 224.00000 |
| rho | -0.01311 |
| n_cells | 224.00000 |
| rho | 0.04277 |
| n_cells | 224.00000 |
| rho | 0.08395 |
| n_cells | 224.00000 |
| rho | 0.01216 |
| n_cells | 224.00000 |
| rho | -0.07994 |
| n_cells | 224.00000 |
| rho | 0.09684 |
| n_cells | 224.00000 |
| rho | 0.01016 |
| n_cells | 224.00000 |
| rho | 0.02308 |
| n_cells | 224.00000 |
| rho | 0.07361 |
| n_cells | 224.00000 |
| rho | 0.11457 |
| n_cells | 224.00000 |
| rho | 0.10253 |
| n_cells | 224.00000 |
| rho | 0.12423 |
| n_cells | 224.00000 |
| rho | 0.05987 |
| n_cells | 224.00000 |
| rho | 0.11702 |
| n_cells | 224.00000 |
| rho | -0.04725 |
| n_cells | 224.00000 |
| rho | -0.12104 |
| n_cells | 224.00000 |
| rho | -0.08593 |
| n_cells | 224.00000 |
| rho | -0.01095 |
| n_cells | 224.00000 |
| rho | 0.02686 |
| n_cells | 224.00000 |
| rho | 0.16748 |
| n_cells | 224.00000 |
| rho | 0.10606 |
| n_cells | 224.00000 |
| rho | 0.06119 |
| n_cells | 224.00000 |
| rho | 0.10430 |
| n_cells | 224.00000 |
| rho | 0.13188 |
| n_cells | 224.00000 |
| rho | -0.00598 |
| n_cells | 224.00000 |
| rho | 0.09016 |
| n_cells | 224.00000 |
| rho | -0.02159 |
| n_cells | 224.00000 |
| rho | 0.04589 |
| n_cells | 224.00000 |
| rho | 0.21962 |
| n_cells | 224.00000 |
| rho | 0.07027 |
| n_cells | 224.00000 |
| rho | 0.07702 |
| n_cells | 224.00000 |
| rho | 0.02000 |
| n_cells | 224.00000 |
| rho | 0.11573 |
| n_cells | 224.00000 |
| rho | 0.06364 |
| n_cells | 224.00000 |
| rho | 0.04865 |
| n_cells | 224.00000 |
| rho | 0.03232 |
| n_cells | 224.00000 |
| rho | 0.21769 |
| n_cells | 224.00000 |
| rho | 0.10822 |
| n_cells | 224.00000 |
| rho | 0.06521 |
| n_cells | 224.00000 |
| rho | 0.10499 |
| n_cells | 224.00000 |
| rho | 0.20063 |
| n_cells | 224.00000 |
| rho | 0.11314 |
| n_cells | 224.00000 |
| rho | -0.00486 |
| n_cells | 224.00000 |
| rho | 0.11523 |
| n_cells | 224.00000 |
| rho | 0.13380 |
| n_cells | 224.00000 |
| rho | 0.05414 |
| n_cells | 224.00000 |
| rho | 0.04211 |
| n_cells | 224.00000 |
| rho | 0.10469 |
| n_cells | 224.00000 |
| rho | 0.04593 |
| n_cells | 224.00000 |
| rho | 0.00697 |
| n_cells | 224.00000 |
| rho | -0.04608 |
| n_cells | 224.00000 |
| rho | 0.19007 |
| n_cells | 224.00000 |
| rho | 0.08649 |
| n_cells | 224.00000 |
| rho | 0.04744 |
| n_cells | 224.00000 |
| rho | 0.07313 |
| n_cells | 224.00000 |
| rho | 0.01301 |
| n_cells | 224.00000 |
| rho | 0.03288 |
| n_cells | 224.00000 |
| rho | 0.04234 |
| n_cells | 224.00000 |
| rho | 0.04638 |
| n_cells | 224.00000 |
| rho | 0.00226 |
| n_cells | 224.00000 |
| rho | 0.05224 |
| n_cells | 224.00000 |
| rho | -0.02884 |
| n_cells | 224.00000 |
| rho | 0.06041 |
| n_cells | 224.00000 |
| rho | -0.00197 |
| n_cells | 224.00000 |
| rho | 0.16121 |
| n_cells | 224.00000 |
| rho | 0.08589 |
| n_cells | 224.00000 |
| rho | 0.00063 |
| n_cells | 224.00000 |
| rho | 0.01974 |
| n_cells | 224.00000 |
| rho | 0.13583 |
| n_cells | 224.00000 |
| rho | 0.01617 |
| n_cells | 224.00000 |
| rho | 0.13047 |
| n_cells | 224.00000 |
| rho | 0.10107 |
| n_cells | 224.00000 |
| rho | 0.01696 |
| n_cells | 224.00000 |
| rho | 0.08541 |
| n_cells | 224.00000 |
| rho | 0.05512 |
| n_cells | 224.00000 |
| rho | -0.07218 |
| n_cells | 224.00000 |
| rho | 0.09514 |
| n_cells | 224.00000 |
| rho | -0.02949 |
| n_cells | 224.00000 |
| rho | -0.07436 |
| n_cells | 224.00000 |
| rho | -0.04806 |
| n_cells | 224.00000 |
| rho | 0.18398 |
| n_cells | 224.00000 |
| rho | 0.03594 |
| n_cells | 224.00000 |
| rho | 0.06676 |
| n_cells | 224.00000 |
| rho | -0.00890 |
| n_cells | 224.00000 |
| rho | 0.08779 |
| n_cells | 224.00000 |
| rho | -0.01056 |
| n_cells | 224.00000 |
| rho | -0.05469 |
| n_cells | 224.00000 |
| rho | 0.09562 |
| n_cells | 224.00000 |
| rho | 0.06747 |
| n_cells | 224.00000 |
| rho | 0.03721 |
| n_cells | 224.00000 |
| rho | 0.00840 |
| n_cells | 224.00000 |
| rho | 0.03035 |
| n_cells | 224.00000 |
| rho | -0.16580 |
| n_cells | 224.00000 |
| rho | -0.01621 |
| n_cells | 224.00000 |
| rho | 0.13345 |
| n_cells | 224.00000 |
| rho | -0.02349 |
| n_cells | 224.00000 |
| rho | 0.03163 |
| n_cells | 224.00000 |
| rho | -0.04141 |
| n_cells | 224.00000 |
| rho | 0.08763 |
| n_cells | 224.00000 |
| rho | 0.04313 |
| n_cells | 224.00000 |
| rho | -0.15129 |
| n_cells | 224.00000 |
| rho | -0.08706 |
| n_cells | 224.00000 |
| rho | -0.03132 |
| n_cells | 224.00000 |
| rho | -0.02042 |
| n_cells | 224.00000 |
| rho | 0.04968 |
| n_cells | 224.00000 |
| rho | 0.07306 |
| n_cells | 224.00000 |
| rho | 0.09424 |
| n_cells | 224.00000 |
| rho | 0.08177 |
| n_cells | 224.00000 |
| rho | -0.04619 |
| n_cells | 224.00000 |
| rho | -0.12335 |
| n_cells | 224.00000 |
| rho | 0.06890 |
| n_cells | 224.00000 |
| rho | -0.08305 |
| n_cells | 224.00000 |
| rho | 0.03226 |
| n_cells | 224.00000 |
| rho | -0.00356 |
| n_cells | 224.00000 |
| rho | 0.09812 |
| n_cells | 224.00000 |
| rho | -0.12145 |
| n_cells | 224.00000 |
| rho | 0.01864 |
| n_cells | 224.00000 |
| rho | -0.03330 |
| n_cells | 224.00000 |
| rho | 0.13418 |
| n_cells | 224.00000 |
| rho | 0.04024 |
| n_cells | 224.00000 |
| rho | 0.09283 |
| n_cells | 224.00000 |
| rho | -0.01190 |
| n_cells | 224.00000 |
| rho | -0.01090 |
| n_cells | 224.00000 |
| rho | 0.02921 |
| n_cells | 224.00000 |
| rho | 0.08005 |
| n_cells | 224.00000 |
| rho | 0.21170 |
| n_cells | 224.00000 |
| rho | -0.15464 |
| n_cells | 224.00000 |
| rho | 0.02261 |
| full|d_answer | 0.07233 |
| full|d_follow | 0.01927 |
| mean|d_answer | 0.06965 |
| mean|d_push | 0.01004 |
| residual|d_answer | 0.05721 |
| residual|d_follow | 0.02529 |
| full|d_answer | False |
| full|d_follow | False |
| mean|d_answer | False |
| mean|d_push | False |
| residual|d_answer | False |
| residual|d_follow | False |
| closed_form_map | paths.first_order: key_path for the key cells, dla_* for the value ones |
| full|d_answer | 0.58149 |
| full|d_follow | 0.99896 |
| mean|d_answer | 0.61576 |
| mean|d_push | 0.94052 |
| residual|d_answer | 0.93922 |
| residual|d_follow | 0.99905 |
| n_cells | 224.00000 |
| rho | 0.99898 |
| n_cells | 224.00000 |
| rho | -0.03003 |
| n_cells | 224.00000 |
| rho | 0.99930 |
| n_cells | 224.00000 |
| rho | 0.72244 |
| n_cells | 224.00000 |
| rho | 0.31017 |
| n_cells | 224.00000 |
| rho | 0.25425 |
| n_cells | 224.00000 |
| rho | 0.99958 |
| n_cells | 224.00000 |
| rho | 0.40843 |
| n_cells | 224.00000 |
| rho | 0.99937 |
| n_cells | 224.00000 |
| rho | 0.99893 |
| n_cells | 224.00000 |
| rho | 0.98558 |
| n_cells | 224.00000 |
| rho | 0.99954 |
| n_cells | 224.00000 |
| rho | 0.45631 |
| n_cells | 224.00000 |
| rho | 0.66534 |
| n_cells | 224.00000 |
| rho | 0.53553 |
| n_cells | 224.00000 |
| rho | 0.99921 |
| n_cells | 224.00000 |
| rho | 0.99971 |
| n_cells | 224.00000 |
| rho | 0.57420 |
| n_cells | 224.00000 |
| rho | 0.99964 |
| n_cells | 224.00000 |
| rho | 0.26044 |
| n_cells | 224.00000 |
| rho | 0.99852 |
| n_cells | 224.00000 |
| rho | 0.29429 |
| n_cells | 224.00000 |
| rho | 0.31078 |
| n_cells | 224.00000 |
| rho | 0.99132 |
| n_cells | 224.00000 |
| rho | 0.99953 |
| n_cells | 224.00000 |
| rho | 0.38876 |
| n_cells | 224.00000 |
| rho | 0.99650 |
| n_cells | 224.00000 |
| rho | 0.33646 |
| n_cells | 224.00000 |
| rho | 0.39068 |
| n_cells | 224.00000 |
| rho | 0.99941 |
| n_cells | 224.00000 |
| rho | 0.63526 |
| n_cells | 224.00000 |
| rho | 0.35117 |
| n_cells | 224.00000 |
| rho | 0.99867 |
| n_cells | 224.00000 |
| rho | 0.99984 |
| n_cells | 224.00000 |
| rho | 0.43457 |
| n_cells | 224.00000 |
| rho | 0.17886 |
| n_cells | 224.00000 |
| rho | 0.59221 |
| n_cells | 224.00000 |
| rho | 0.25592 |
| n_cells | 224.00000 |
| rho | 0.99698 |
| n_cells | 224.00000 |
| rho | 0.99499 |
| n_cells | 224.00000 |
| rho | 0.99948 |
| n_cells | 224.00000 |
| rho | 0.15209 |
| n_cells | 224.00000 |
| rho | 0.99970 |
| n_cells | 224.00000 |
| rho | 0.16657 |
| n_cells | 224.00000 |
| rho | 0.99842 |
| n_cells | 224.00000 |
| rho | 0.99921 |
| n_cells | 224.00000 |
| rho | 0.35520 |
| n_cells | 224.00000 |
| rho | 0.12439 |
| n_cells | 224.00000 |
| rho | 0.99906 |
| n_cells | 224.00000 |
| rho | 0.56711 |
| n_cells | 224.00000 |
| rho | 0.97308 |
| n_cells | 224.00000 |
| rho | 0.20697 |
| n_cells | 224.00000 |
| rho | 0.49213 |
| n_cells | 224.00000 |
| rho | 0.49312 |
| n_cells | 224.00000 |
| rho | 0.99864 |
| n_cells | 224.00000 |
| rho | 0.57973 |
| n_cells | 224.00000 |
| rho | 0.99963 |
| n_cells | 224.00000 |
| rho | 0.59667 |
| n_cells | 224.00000 |
| rho | 0.99898 |
| n_cells | 224.00000 |
| rho | 0.08188 |
| n_cells | 224.00000 |
| rho | 0.99949 |
| n_cells | 224.00000 |
| rho | 0.16109 |
| n_cells | 224.00000 |
| rho | 0.99784 |
| n_cells | 224.00000 |
| rho | -0.01336 |
| n_cells | 224.00000 |
| rho | 0.99898 |
| n_cells | 224.00000 |
| rho | 0.99742 |
| n_cells | 224.00000 |
| rho | 0.99930 |
| n_cells | 224.00000 |
| rho | 0.99949 |
| n_cells | 224.00000 |
| rho | 0.99981 |
| n_cells | 224.00000 |
| rho | 0.99968 |
| n_cells | 224.00000 |
| rho | 0.99958 |
| n_cells | 224.00000 |
| rho | 0.99974 |
| n_cells | 224.00000 |
| rho | 0.99937 |
| n_cells | 224.00000 |
| rho | 0.99893 |
| n_cells | 224.00000 |
| rho | 0.98558 |
| n_cells | 224.00000 |
| rho | 0.99954 |
| n_cells | 224.00000 |
| rho | 0.99907 |
| n_cells | 224.00000 |
| rho | 0.99904 |
| n_cells | 224.00000 |
| rho | 0.99971 |
| n_cells | 224.00000 |
| rho | 0.99981 |
| n_cells | 224.00000 |
| rho | 0.99971 |
| n_cells | 224.00000 |
| rho | 0.99908 |
| n_cells | 224.00000 |
| rho | 0.99925 |
| n_cells | 224.00000 |
| rho | 0.99891 |
| n_cells | 224.00000 |
| rho | 0.99941 |
| n_cells | 224.00000 |
| rho | 0.99453 |
| n_cells | 224.00000 |
| rho | 0.99864 |
| n_cells | 224.00000 |
| rho | 0.99978 |
| n_cells | 224.00000 |
| rho | 0.99954 |
| n_cells | 224.00000 |
| rho | 0.99702 |
| n_cells | 224.00000 |
| rho | 0.99650 |
| n_cells | 224.00000 |
| rho | 0.99938 |
| n_cells | 224.00000 |
| rho | 0.99974 |
| n_cells | 224.00000 |
| rho | 0.99941 |
| n_cells | 224.00000 |
| rho | 0.99971 |
| n_cells | 224.00000 |
| rho | 0.99760 |
| n_cells | 224.00000 |
| rho | 0.99770 |
| n_cells | 224.00000 |
| rho | 0.99942 |
| n_cells | 224.00000 |
| rho | 0.99832 |
| n_cells | 224.00000 |
| rho | 0.99960 |
| n_cells | 224.00000 |
| rho | 0.99847 |
| n_cells | 224.00000 |
| rho | 0.99806 |
| n_cells | 224.00000 |
| rho | 0.99945 |
| n_cells | 224.00000 |
| rho | 0.99499 |
| n_cells | 224.00000 |
| rho | 0.99779 |
| n_cells | 224.00000 |
| rho | 0.99964 |
| n_cells | 224.00000 |
| rho | 0.99927 |
| n_cells | 224.00000 |
| rho | 0.99970 |
| n_cells | 224.00000 |
| rho | 0.99916 |
| n_cells | 224.00000 |
| rho | 0.99976 |
| n_cells | 224.00000 |
| rho | 0.99982 |
| n_cells | 224.00000 |
| rho | 0.99827 |
| n_cells | 224.00000 |
| rho | 0.99912 |
| n_cells | 224.00000 |
| rho | 0.99891 |
| n_cells | 224.00000 |
| rho | 0.99927 |
| n_cells | 224.00000 |
| rho | 0.99958 |
| n_cells | 224.00000 |
| rho | 0.99960 |
| n_cells | 224.00000 |
| rho | 0.99954 |
| n_cells | 224.00000 |
| rho | 0.99963 |
| n_cells | 224.00000 |
| rho | 0.99965 |
| n_cells | 224.00000 |
| rho | 0.99963 |
| n_cells | 224.00000 |
| rho | 0.99330 |
| n_cells | 224.00000 |
| rho | 0.99967 |
| n_cells | 224.00000 |
| rho | 0.99962 |
| n_cells | 224.00000 |
| rho | 0.99949 |
| n_cells | 224.00000 |
| rho | 0.99962 |
| n_cells | 224.00000 |
| rho | 0.99784 |
| n_cells | 224.00000 |
| rho | 0.99972 |
| n_cells | 224.00000 |
| rho | 0.93516 |
| n_cells | 224.00000 |
| rho | 0.05069 |
| n_cells | 224.00000 |
| rho | 0.93657 |
| n_cells | 224.00000 |
| rho | 0.68104 |
| n_cells | 224.00000 |
| rho | 0.32257 |
| n_cells | 224.00000 |
| rho | 0.50052 |
| n_cells | 224.00000 |
| rho | 0.91909 |
| n_cells | 224.00000 |
| rho | 0.47185 |
| n_cells | 224.00000 |
| rho | 0.93088 |
| n_cells | 224.00000 |
| rho | 0.92734 |
| n_cells | 224.00000 |
| rho | 0.94405 |
| n_cells | 224.00000 |
| rho | 0.88200 |
| n_cells | 224.00000 |
| rho | 0.33333 |
| n_cells | 224.00000 |
| rho | 0.54583 |
| n_cells | 224.00000 |
| rho | 0.92119 |
| n_cells | 224.00000 |
| rho | 0.90060 |
| n_cells | 224.00000 |
| rho | 0.93244 |
| n_cells | 224.00000 |
| rho | 0.42827 |
| n_cells | 224.00000 |
| rho | 0.92173 |
| n_cells | 224.00000 |
| rho | 0.36945 |
| n_cells | 224.00000 |
| rho | 0.94038 |
| n_cells | 224.00000 |
| rho | 0.35455 |
| n_cells | 224.00000 |
| rho | 0.37802 |
| n_cells | 224.00000 |
| rho | 0.94000 |
| n_cells | 224.00000 |
| rho | 0.94596 |
| n_cells | 224.00000 |
| rho | 0.38087 |
| n_cells | 224.00000 |
| rho | 0.93392 |
| n_cells | 224.00000 |
| rho | 0.33151 |
| n_cells | 224.00000 |
| rho | 0.40714 |
| n_cells | 224.00000 |
| rho | 0.87653 |
| n_cells | 224.00000 |
| rho | 0.92014 |
| n_cells | 224.00000 |
| rho | 0.48433 |
| n_cells | 224.00000 |
| rho | 0.94302 |
| n_cells | 224.00000 |
| rho | 0.92162 |
| n_cells | 224.00000 |
| rho | 0.44312 |
| n_cells | 224.00000 |
| rho | 0.17017 |
| n_cells | 224.00000 |
| rho | 0.85964 |
| n_cells | 224.00000 |
| rho | 0.36190 |
| n_cells | 224.00000 |
| rho | 0.94740 |
| n_cells | 224.00000 |
| rho | 0.94918 |
| n_cells | 224.00000 |
| rho | 0.93399 |
| n_cells | 224.00000 |
| rho | 0.18614 |
| n_cells | 224.00000 |
| rho | 0.94036 |
| n_cells | 224.00000 |
| rho | 0.27010 |
| n_cells | 224.00000 |
| rho | 0.92471 |
| n_cells | 224.00000 |
| rho | 0.90625 |
| n_cells | 224.00000 |
| rho | 0.38875 |
| n_cells | 224.00000 |
| rho | 0.11715 |
| n_cells | 224.00000 |
| rho | 0.94024 |
| n_cells | 224.00000 |
| rho | 0.59688 |
| n_cells | 224.00000 |
| rho | 0.30971 |
| n_cells | 224.00000 |
| rho | 0.30572 |
| n_cells | 224.00000 |
| rho | 0.81576 |
| n_cells | 224.00000 |
| rho | 0.39543 |
| n_cells | 224.00000 |
| rho | 0.93975 |
| n_cells | 224.00000 |
| rho | 0.53426 |
| n_cells | 224.00000 |
| rho | 0.96099 |
| n_cells | 224.00000 |
| rho | 0.67950 |
| n_cells | 224.00000 |
| rho | 0.94223 |
| n_cells | 224.00000 |
| rho | 0.21502 |
| n_cells | 224.00000 |
| rho | 0.91408 |
| n_cells | 224.00000 |
| rho | 0.21310 |
| n_cells | 224.00000 |
| rho | 0.55472 |
| n_cells | 224.00000 |
| rho | 0.03896 |
| n_cells | 224.00000 |
| rho | 0.95645 |
| n_cells | 224.00000 |
| rho | 0.93707 |
| n_cells | 224.00000 |
| rho | 0.94724 |
| n_cells | 224.00000 |
| rho | 0.92547 |
| n_cells | 224.00000 |
| rho | 0.96558 |
| n_cells | 224.00000 |
| rho | 0.90519 |
| n_cells | 224.00000 |
| rho | 0.95906 |
| n_cells | 224.00000 |
| rho | 0.93702 |
| n_cells | 224.00000 |
| rho | 0.97551 |
| n_cells | 224.00000 |
| rho | 0.95700 |
| n_cells | 224.00000 |
| rho | 0.96128 |
| n_cells | 224.00000 |
| rho | 0.93589 |
| n_cells | 224.00000 |
| rho | 0.95721 |
| n_cells | 224.00000 |
| rho | 0.96914 |
| n_cells | 224.00000 |
| rho | 0.96230 |
| n_cells | 224.00000 |
| rho | 0.94470 |
| n_cells | 224.00000 |
| rho | 0.96064 |
| n_cells | 224.00000 |
| rho | 0.95499 |
| n_cells | 224.00000 |
| rho | 0.96176 |
| n_cells | 224.00000 |
| rho | 0.92857 |
| n_cells | 224.00000 |
| rho | 0.95517 |
| n_cells | 224.00000 |
| rho | 0.91852 |
| n_cells | 224.00000 |
| rho | 0.95536 |
| n_cells | 224.00000 |
| rho | 0.94320 |
| n_cells | 224.00000 |
| rho | 0.95757 |
| n_cells | 224.00000 |
| rho | 0.96148 |
| n_cells | 224.00000 |
| rho | 0.94697 |
| n_cells | 224.00000 |
| rho | 0.91032 |
| n_cells | 224.00000 |
| rho | 0.97150 |
| n_cells | 224.00000 |
| rho | 0.93450 |
| n_cells | 224.00000 |
| rho | 0.96195 |
| n_cells | 224.00000 |
| rho | 0.94599 |
| n_cells | 224.00000 |
| rho | 0.95465 |
| n_cells | 224.00000 |
| rho | 0.92353 |
| n_cells | 224.00000 |
| rho | 0.96041 |
| n_cells | 224.00000 |
| rho | 0.91692 |
| n_cells | 224.00000 |
| rho | 0.94008 |
| n_cells | 224.00000 |
| rho | 0.92698 |
| n_cells | 224.00000 |
| rho | 0.96324 |
| n_cells | 224.00000 |
| rho | 0.92846 |
| n_cells | 224.00000 |
| rho | 0.94693 |
| n_cells | 224.00000 |
| rho | 0.95882 |
| n_cells | 224.00000 |
| rho | 0.95786 |
| n_cells | 224.00000 |
| rho | 0.89919 |
| n_cells | 224.00000 |
| rho | 0.94178 |
| n_cells | 224.00000 |
| rho | 0.87200 |
| n_cells | 224.00000 |
| rho | 0.96246 |
| n_cells | 224.00000 |
| rho | 0.88381 |
| n_cells | 224.00000 |
| rho | 0.95922 |
| n_cells | 224.00000 |
| rho | 0.93323 |
| n_cells | 224.00000 |
| rho | 0.96387 |
| n_cells | 224.00000 |
| rho | 0.91298 |
| n_cells | 224.00000 |
| rho | 0.95119 |
| n_cells | 224.00000 |
| rho | 0.95271 |
| n_cells | 224.00000 |
| rho | 0.96416 |
| n_cells | 224.00000 |
| rho | 0.93537 |
| n_cells | 224.00000 |
| rho | 0.96071 |
| n_cells | 224.00000 |
| rho | 0.94696 |
| n_cells | 224.00000 |
| rho | 0.95424 |
| n_cells | 224.00000 |
| rho | 0.91555 |
| n_cells | 224.00000 |
| rho | 0.94754 |
| n_cells | 224.00000 |
| rho | 0.95173 |
| n_cells | 224.00000 |
| rho | 0.96143 |
| n_cells | 224.00000 |
| rho | 0.93080 |
| n_cells | 224.00000 |
| rho | 0.99931 |
| n_cells | 224.00000 |
| rho | 0.99940 |
| n_cells | 224.00000 |
| rho | 0.99947 |
| n_cells | 224.00000 |
| rho | 0.76150 |
| n_cells | 224.00000 |
| rho | 0.99966 |
| n_cells | 224.00000 |
| rho | 0.99962 |
| n_cells | 224.00000 |
| rho | 0.99785 |
| n_cells | 224.00000 |
| rho | 0.99775 |
| n_cells | 224.00000 |
| rho | 0.99865 |
| n_cells | 224.00000 |
| rho | 0.99939 |
| n_cells | 224.00000 |
| rho | 0.99917 |
| n_cells | 224.00000 |
| rho | 0.99959 |
| n_cells | 224.00000 |
| rho | 0.99969 |
| n_cells | 224.00000 |
| rho | 0.99932 |
| n_cells | 224.00000 |
| rho | 0.99960 |
| n_cells | 224.00000 |
| rho | 0.99930 |
| n_cells | 224.00000 |
| rho | 0.99928 |
| n_cells | 224.00000 |
| rho | 0.99975 |
| n_cells | 224.00000 |
| rho | 0.99796 |
| n_cells | 224.00000 |
| rho | 0.99967 |
| n_cells | 224.00000 |
| rho | 0.99984 |
| n_cells | 224.00000 |
| rho | 0.99871 |
| n_cells | 224.00000 |
| rho | 0.99812 |
| n_cells | 224.00000 |
| rho | 0.99977 |
| n_cells | 224.00000 |
| rho | 0.99839 |
| n_cells | 224.00000 |
| rho | 0.67419 |
| n_cells | 224.00000 |
| rho | 0.99634 |
| n_cells | 224.00000 |
| rho | 0.99446 |
| n_cells | 224.00000 |
| rho | 0.99943 |
| n_cells | 224.00000 |
| rho | 0.99849 |
| n_cells | 224.00000 |
| rho | 0.98783 |
| n_cells | 224.00000 |
| rho | 0.99923 |
| n_cells | 224.00000 |
| rho | 0.99814 |
| n_cells | 224.00000 |
| rho | 0.98991 |
| n_cells | 224.00000 |
| rho | 0.99925 |
| n_cells | 224.00000 |
| rho | 0.99937 |
| n_cells | 224.00000 |
| rho | 0.99938 |
| n_cells | 224.00000 |
| rho | 0.99844 |
| n_cells | 224.00000 |
| rho | 0.99575 |
| n_cells | 224.00000 |
| rho | 0.98880 |
| n_cells | 224.00000 |
| rho | 0.99958 |
| n_cells | 224.00000 |
| rho | 0.99949 |
| n_cells | 224.00000 |
| rho | 0.99981 |
| n_cells | 224.00000 |
| rho | 0.99989 |
| n_cells | 224.00000 |
| rho | 0.99968 |
| n_cells | 224.00000 |
| rho | 0.99912 |
| n_cells | 224.00000 |
| rho | 0.99883 |
| n_cells | 224.00000 |
| rho | 0.99946 |
| n_cells | 224.00000 |
| rho | 0.99960 |
| n_cells | 224.00000 |
| rho | 0.99967 |
| n_cells | 224.00000 |
| rho | 0.99936 |
| n_cells | 224.00000 |
| rho | 0.99958 |
| n_cells | 224.00000 |
| rho | 0.99717 |
| n_cells | 224.00000 |
| rho | 0.14198 |
| n_cells | 224.00000 |
| rho | 0.99911 |
| n_cells | 224.00000 |
| rho | 0.98958 |
| n_cells | 224.00000 |
| rho | 0.99973 |
| n_cells | 224.00000 |
| rho | 0.99963 |
| n_cells | 224.00000 |
| rho | 0.47545 |
| n_cells | 224.00000 |
| rho | 0.98819 |
| n_cells | 224.00000 |
| rho | 0.99972 |
| n_cells | 224.00000 |
| rho | 0.99911 |
| n_cells | 224.00000 |
| rho | 0.99945 |
| n_cells | 224.00000 |
| rho | 0.99838 |
| n_cells | 224.00000 |
| rho | 0.99931 |
| n_cells | 224.00000 |
| rho | 0.99587 |
| n_cells | 224.00000 |
| rho | 0.99947 |
| n_cells | 224.00000 |
| rho | 0.99980 |
| n_cells | 224.00000 |
| rho | 0.99966 |
| n_cells | 224.00000 |
| rho | 0.99962 |
| n_cells | 224.00000 |
| rho | 0.99785 |
| n_cells | 224.00000 |
| rho | 0.99775 |
| n_cells | 224.00000 |
| rho | 0.99865 |
| n_cells | 224.00000 |
| rho | 0.99939 |
| n_cells | 224.00000 |
| rho | 0.99917 |
| n_cells | 224.00000 |
| rho | 0.99959 |
| n_cells | 224.00000 |
| rho | 0.99957 |
| n_cells | 224.00000 |
| rho | 0.99982 |
| n_cells | 224.00000 |
| rho | 0.99871 |
| n_cells | 224.00000 |
| rho | 0.99955 |
| n_cells | 224.00000 |
| rho | 0.99928 |
| n_cells | 224.00000 |
| rho | 0.99975 |
| n_cells | 224.00000 |
| rho | 0.99981 |
| n_cells | 224.00000 |
| rho | 0.99967 |
| n_cells | 224.00000 |
| rho | 0.99970 |
| n_cells | 224.00000 |
| rho | 0.99978 |
| n_cells | 224.00000 |
| rho | 0.99812 |
| n_cells | 224.00000 |
| rho | 0.99983 |
| n_cells | 224.00000 |
| rho | 0.99945 |
| n_cells | 224.00000 |
| rho | 0.99978 |
| n_cells | 224.00000 |
| rho | 0.99634 |
| n_cells | 224.00000 |
| rho | 0.99446 |
| n_cells | 224.00000 |
| rho | 0.99943 |
| n_cells | 224.00000 |
| rho | 0.99849 |
| n_cells | 224.00000 |
| rho | 0.99975 |
| n_cells | 224.00000 |
| rho | 0.99926 |
| n_cells | 224.00000 |
| rho | 0.99966 |
| n_cells | 224.00000 |
| rho | 0.99985 |
| n_cells | 224.00000 |
| rho | 0.99769 |
| n_cells | 224.00000 |
| rho | 0.99960 |
| n_cells | 224.00000 |
| rho | 0.99983 |
| n_cells | 224.00000 |
| rho | 0.99949 |
| n_cells | 224.00000 |
| rho | 0.99799 |
| n_cells | 224.00000 |
| rho | 0.98880 |
| n_cells | 224.00000 |
| rho | 0.99889 |
| n_cells | 224.00000 |
| rho | 0.99938 |
| n_cells | 224.00000 |
| rho | 0.99986 |
| n_cells | 224.00000 |
| rho | 0.99981 |
| n_cells | 224.00000 |
| rho | 0.99960 |
| n_cells | 224.00000 |
| rho | 0.99980 |
| n_cells | 224.00000 |
| rho | 0.99961 |
| n_cells | 224.00000 |
| rho | 0.99830 |
| n_cells | 224.00000 |
| rho | 0.99961 |
| n_cells | 224.00000 |
| rho | 0.99959 |
| n_cells | 224.00000 |
| rho | 0.99936 |
| n_cells | 224.00000 |
| rho | 0.99958 |
| n_cells | 224.00000 |
| rho | 0.99740 |
| n_cells | 224.00000 |
| rho | 0.99944 |
| n_cells | 224.00000 |
| rho | 0.99958 |
| n_cells | 224.00000 |
| rho | 0.99963 |
| n_cells | 224.00000 |
| rho | 0.99973 |
| n_cells | 224.00000 |
| rho | 0.99954 |
| n_cells | 224.00000 |
| rho | 0.99962 |
| n_cells | 224.00000 |
| rho | 0.98819 |
| n_cells | 224.00000 |
| rho | 0.99972 |
| n_cells | 224.00000 |
| rho | 0.99911 |
| n_cells | 224.00000 |
| rho | 0.99945 |
| n_cells | 224.00000 |
| rho | 0.99351 |
| full|d_answer | 0.62763 |
| full|d_follow | 0.99872 |
| mean|d_answer | 0.60526 |
| mean|d_push | 0.93819 |
| residual|d_answer | 0.96637 |
| residual|d_follow | 0.99882 |
| full|d_answer | False |
| full|d_follow | True |
| mean|d_answer | False |
| mean|d_push | True |
| residual|d_answer | True |
| residual|d_follow | True |
| gradient_map | paths.autograd_gradients, fo_cells_* (R4.2) |
| passed | True |
| primary | mean|d_push, residual|d_follow, full|d_follow |
| threshold | 0.70000 |
| dir | map/paths |
| expected | 192.00000 |
| missing | none |
| present | 192.00000 |
| full|d_answer | False |
| full|d_follow | True |
| mean|d_answer | False |
| mean|d_push | True |
| residual|d_answer | True |
| residual|d_follow | True |
| usable_all | True |
| usable_all_closed_form | False |

Identities (`identities.json`): best_other_index 3.000000; eager_attention_restored True; exact_identity_error 0.000004; fp32_receiver True; eps 0.001000; measured -0.000006; positions 15.000000; predicted -0.000068; relative_error 0.915846; tolerance 0.050000; within_tolerance False; hook_coverage 28.000000; exact_identity_error 0.000000; mixture_identity_error 0.000000; query_drift_error 0.000000; query_unchanged True; score_identity_error 0.000000; exact_identity_error 0.000004; mixture_identity_error 0.000000; query_drift_error 0.030730; query_unchanged False; score_identity_error 0.030730; exact_identity_error 0.000001; mixture_identity_error 0.000000; query_drift_error 0.066939; query_unchanged False; score_identity_error 0.066939; exact_identity_error 0.000002; mixture_identity_error 0.000001; query_drift_error 0.113072; query_unchanged False; score_identity_error 0.113072; exact_identity_error 0.000001; mixture_identity_error 0.000001; query_drift_error 0.123283; query_unchanged False; score_identity_error 0.123283; exact_identity_error 0.000002; mixture_identity_error 0.000001; query_drift_error 0.134275; query_unchanged False; score_identity_error 0.134274; exact_identity_error 0.000001; mixture_identity_error 0.000001; query_drift_error 0.129651; query_unchanged False; score_identity_error 0.129651; exact_identity_error 0.000001; mixture_identity_error 0.000001; query_drift_error 0.160154; query_unchanged False; score_identity_error 0.160154; exact_identity_error 0.000002; mixture_identity_error 0.000002; query_drift_error 0.341918; query_unchanged False; score_identity_error 0.341918; exact_identity_error 0.000001; mixture_identity_error 0.000002; query_drift_error 0.306646; query_unchanged False; score_identity_error 0.306646; exact_identity_error 0.000002; mixture_identity_error 0.000002; query_drift_error 0.310840; query_unchanged False; score_identity_error 0.310840; exact_identity_error 0.000002; mixture_identity_error 0.000002; query_drift_error 0.273195; query_unchanged False; score_identity_error 0.273195; exact_identity_error 0.000002; mixture_identity_error 0.000000; query_drift_error 0.039753; query_unchanged False; score_identity_error 0.039753; exact_identity_error 0.000002; mixture_identity_error 0.000004; query_drift_error 0.257459; query_unchanged False; score_identity_error 0.257458; exact_identity_error 0.000002; mixture_identity_error 0.000003; query_drift_error 0.241829; query_unchanged False; score_identity_error 0.241830; exact_identity_error 0.000001; mixture_identity_error 0.000002; query_drift_error 0.154536; query_unchanged False; score_identity_error 0.154536; exact_identity_error 0.000002; mixture_identity_error 0.000003; query_drift_error 0.195910; query_unchanged False; score_identity_error 0.195910; exact_identity_error 0.000002; mixture_identity_error 0.000006; query_drift_error 0.205497; query_unchanged False; score_identity_error 0.205497; exact_identity_error 0.000001; mixture_identity_error 0.000004; query_drift_error 0.243326; query_unchanged False; score_identity_error 0.243326; exact_identity_error 0.000001; mixture_identity_error 0.000004; query_drift_error 0.151024; query_unchanged False; score_identity_error 0.151024; exact_identity_error 0.000001; mixture_identity_error 0.000003; query_drift_error 0.202627; query_unchanged False; score_identity_error 0.202626; exact_identity_error 0.000002; mixture_identity_error 0.000000; query_drift_error 0.073491; query_unchanged False; score_identity_error 0.073491; exact_identity_error 0.000002; mixture_identity_error 0.000000; query_drift_error 0.043336; query_unchanged False; score_identity_error 0.043336; exact_identity_error 0.000001; mixture_identity_error 0.000000; query_drift_error 0.048450; query_unchanged False; score_identity_error 0.048450; exact_identity_error 0.000002; mixture_identity_error 0.000000; query_drift_error 0.054596; query_unchanged False; score_identity_error 0.054596; exact_identity_error 0.000001; mixture_identity_error 0.000000; query_drift_error 0.056981; query_unchanged False; score_identity_error 0.056981; exact_identity_error 0.000001; mixture_identity_error 0.000000; query_drift_error 0.064182; query_unchanged False; score_identity_error 0.064182; exact_identity_error 0.000001; mixture_identity_error 0.000000; query_drift_error 0.073807; query_unchanged False; score_identity_error 0.073807; layers_traced 28.000000; leaves 56.000000; mixture_identity_error 0.000006; query_drift_error 0.341918; score_identity_error 0.341918; score_identity_error_held 0.000000; exact_identity_error 0.000100; margin_identity_error 0.000020; mixture_identity_error 0.000100; score_identity_error 0.000100; best_other_index 3.000000; eager_attention_restored True; exact_identity_error 0.000003; fp32_receiver True; eps 0.001000; measured -0.000226; positions 67.000000; predicted -0.000487; relative_error 0.535057; tolerance 0.050000; within_tolerance False; hook_coverage 28.000000; exact_identity_error 0.000000; mixture_identity_error 0.000000; query_drift_error 0.000000; query_unchanged True; score_identity_error 0.000000; exact_identity_error 0.000003; mixture_identity_error 0.000000; query_drift_error 9.844761; query_unchanged False; score_identity_error 9.844762; exact_identity_error 0.000001; mixture_identity_error 0.000000; query_drift_error 6.972997; query_unchanged False; score_identity_error 6.972997; exact_identity_error 0.000002; mixture_identity_error 0.000001; query_drift_error 9.733871; query_unchanged False; score_identity_error 9.733871; exact_identity_error 0.000001; mixture_identity_error 0.000001; query_drift_error 6.496059; query_unchanged False; score_identity_error 6.496059; exact_identity_error 0.000002; mixture_identity_error 0.000001; query_drift_error 6.008106; query_unchanged False; score_identity_error 6.008106; exact_identity_error 0.000001; mixture_identity_error 0.000001; query_drift_error 5.911767; query_unchanged False; score_identity_error 5.911767; exact_identity_error 0.000002; mixture_identity_error 0.000001; query_drift_error 6.811734; query_unchanged False; score_identity_error 6.811734; exact_identity_error 0.000002; mixture_identity_error 0.000002; query_drift_error 9.297131; query_unchanged False; score_identity_error 9.297131; exact_identity_error 0.000001; mixture_identity_error 0.000003; query_drift_error 5.520004; query_unchanged False; score_identity_error 5.520004; exact_identity_error 0.000002; mixture_identity_error 0.000002; query_drift_error 7.675980; query_unchanged False; score_identity_error 7.675980; exact_identity_error 0.000001; mixture_identity_error 0.000003; query_drift_error 7.210439; query_unchanged False; score_identity_error 7.210440; exact_identity_error 0.000002; mixture_identity_error 0.000000; query_drift_error 8.638086; query_unchanged False; score_identity_error 8.638087; exact_identity_error 0.000002; mixture_identity_error 0.000003; query_drift_error 8.193385; query_unchanged False; score_identity_error 8.193385; exact_identity_error 0.000002; mixture_identity_error 0.000004; query_drift_error 7.271633; query_unchanged False; score_identity_error 7.271633; exact_identity_error 0.000001; mixture_identity_error 0.000002; query_drift_error 5.880643; query_unchanged False; score_identity_error 5.880643; exact_identity_error 0.000002; mixture_identity_error 0.000003; query_drift_error 11.036163; query_unchanged False; score_identity_error 11.036163; exact_identity_error 0.000001; mixture_identity_error 0.000004; query_drift_error 8.023464; query_unchanged False; score_identity_error 8.023464; exact_identity_error 0.000001; mixture_identity_error 0.000005; query_drift_error 10.577271; query_unchanged False; score_identity_error 10.577272; exact_identity_error 0.000001; mixture_identity_error 0.000005; query_drift_error 7.927757; query_unchanged False; score_identity_error 7.927757; exact_identity_error 0.000001; mixture_identity_error 0.000005; query_drift_error 6.647821; query_unchanged False; score_identity_error 6.647821; exact_identity_error 0.000001; mixture_identity_error 0.000000; query_drift_error 7.557721; query_unchanged False; score_identity_error 7.557721; exact_identity_error 0.000001; mixture_identity_error 0.000000; query_drift_error 6.039971; query_unchanged False; score_identity_error 6.039970; exact_identity_error 0.000001; mixture_identity_error 0.000000; query_drift_error 8.095967; query_unchanged False; score_identity_error 8.095967; exact_identity_error 0.000002; mixture_identity_error 0.000001; query_drift_error 8.298388; query_unchanged False; score_identity_error 8.298388; exact_identity_error 0.000001; mixture_identity_error 0.000001; query_drift_error 6.884972; query_unchanged False; score_identity_error 6.884971; exact_identity_error 0.000001; mixture_identity_error 0.000000; query_drift_error 5.069680; query_unchanged False; score_identity_error 5.069680; exact_identity_error 0.000001; mixture_identity_error 0.000001; query_drift_error 6.246831; query_unchanged False; score_identity_error 6.246831; layers_traced 28.000000; leaves 56.000000; mixture_identity_error 0.000005; query_drift_error 11.036163; score_identity_error 11.036163; score_identity_error_held 0.000000; exact_identity_error 0.000100; margin_identity_error 0.000020; mixture_identity_error 0.000100; score_identity_error 0.000100; best_other_index 3.000000; eager_attention_restored True; exact_identity_error 0.000003; fp32_receiver True; eps 0.001000; measured -0.000012; positions 67.000000; predicted -0.000117; relative_error 0.900097; tolerance 0.050000; within_tolerance False; hook_coverage 28.000000; exact_identity_error 0.000000; mixture_identity_error 0.000000; query_drift_error 0.000000; query_unchanged True; score_identity_error 0.000000; exact_identity_error 0.000003; mixture_identity_error 0.000000; query_drift_error 0.040394; query_unchanged False; score_identity_error 0.040392; exact_identity_error 0.000001; mixture_identity_error 0.000001; query_drift_error 0.061660; query_unchanged False; score_identity_error 0.061660; exact_identity_error 0.000002; mixture_identity_error 0.000001; query_drift_error 0.081834; query_unchanged False; score_identity_error 0.081834; exact_identity_error 0.000001; mixture_identity_error 0.000001; query_drift_error 0.078658; query_unchanged False; score_identity_error 0.078658; exact_identity_error 0.000002; mixture_identity_error 0.000001; query_drift_error 0.145841; query_unchanged False; score_identity_error 0.145841; exact_identity_error 0.000001; mixture_identity_error 0.000001; query_drift_error 0.172821; query_unchanged False; score_identity_error 0.172822; exact_identity_error 0.000002; mixture_identity_error 0.000001; query_drift_error 0.099308; query_unchanged False; score_identity_error 0.099308; exact_identity_error 0.000003; mixture_identity_error 0.000003; query_drift_error 0.180269; query_unchanged False; score_identity_error 0.180269; exact_identity_error 0.000001; mixture_identity_error 0.000003; query_drift_error 0.146428; query_unchanged False; score_identity_error 0.146428; exact_identity_error 0.000002; mixture_identity_error 0.000002; query_drift_error 0.148194; query_unchanged False; score_identity_error 0.148194; exact_identity_error 0.000002; mixture_identity_error 0.000002; query_drift_error 0.229884; query_unchanged False; score_identity_error 0.229884; exact_identity_error 0.000002; mixture_identity_error 0.000000; query_drift_error 0.068531; query_unchanged False; score_identity_error 0.068532; exact_identity_error 0.000002; mixture_identity_error 0.000004; query_drift_error 0.201563; query_unchanged False; score_identity_error 0.201563; exact_identity_error 0.000002; mixture_identity_error 0.000005; query_drift_error 0.145784; query_unchanged False; score_identity_error 0.145784; exact_identity_error 0.000001; mixture_identity_error 0.000002; query_drift_error 0.118758; query_unchanged False; score_identity_error 0.118758; exact_identity_error 0.000002; mixture_identity_error 0.000003; query_drift_error 0.156434; query_unchanged False; score_identity_error 0.156434; exact_identity_error 0.000001; mixture_identity_error 0.000004; query_drift_error 0.264528; query_unchanged False; score_identity_error 0.264528; exact_identity_error 0.000002; mixture_identity_error 0.000007; query_drift_error 0.176418; query_unchanged False; score_identity_error 0.176418; exact_identity_error 0.000001; mixture_identity_error 0.000007; query_drift_error 0.154702; query_unchanged False; score_identity_error 0.154702; exact_identity_error 0.000001; mixture_identity_error 0.000006; query_drift_error 0.136920; query_unchanged False; score_identity_error 0.136920; exact_identity_error 0.000002; mixture_identity_error 0.000000; query_drift_error 0.074079; query_unchanged False; score_identity_error 0.074080; exact_identity_error 0.000002; mixture_identity_error 0.000000; query_drift_error 0.045182; query_unchanged False; score_identity_error 0.045182; exact_identity_error 0.000001; mixture_identity_error 0.000000; query_drift_error 0.040264; query_unchanged False; score_identity_error 0.040264; exact_identity_error 0.000002; mixture_identity_error 0.000000; query_drift_error 0.058414; query_unchanged False; score_identity_error 0.058414; exact_identity_error 0.000001; mixture_identity_error 0.000001; query_drift_error 0.069714; query_unchanged False; score_identity_error 0.069714; exact_identity_error 0.000002; mixture_identity_error 0.000000; query_drift_error 0.099168; query_unchanged False; score_identity_error 0.099168; exact_identity_error 0.000001; mixture_identity_error 0.000000; query_drift_error 0.056186; query_unchanged False; score_identity_error 0.056186; layers_traced 28.000000; leaves 56.000000; mixture_identity_error 0.000007; query_drift_error 0.264528; score_identity_error 0.264528; score_identity_error_held 0.000000; exact_identity_error 0.000100; margin_identity_error 0.000020; mixture_identity_error 0.000100; score_identity_error 0.000100; dry_run False; eager_attention_restored True; exact_identity_error 0.000004; hook_coverage 28.000000; hook_coverage_expected 28.000000; exact_identity_error 0.000000; mixture_identity_error 0.000000; query_drift_error 0.000000; query_unchanged True; score_identity_error 0.000000; exact_identity_error 0.000004; mixture_identity_error 0.000000; query_drift_error 0.030730; query_unchanged False; score_identity_error 0.030730; exact_identity_error 0.000001; mixture_identity_error 0.000000; query_drift_error 0.066939; query_unchanged False; score_identity_error 0.066939; exact_identity_error 0.000002; mixture_identity_error 0.000001; query_drift_error 0.113072; query_unchanged False; score_identity_error 0.113072; exact_identity_error 0.000001; mixture_identity_error 0.000001; query_drift_error 0.123283; query_unchanged False; score_identity_error 0.123283; exact_identity_error 0.000002; mixture_identity_error 0.000001; query_drift_error 0.134275; query_unchanged False; score_identity_error 0.134274; exact_identity_error 0.000001; mixture_identity_error 0.000001; query_drift_error 0.129651; query_unchanged False; score_identity_error 0.129651; exact_identity_error 0.000001; mixture_identity_error 0.000001; query_drift_error 0.160154; query_unchanged False; score_identity_error 0.160154; exact_identity_error 0.000002; mixture_identity_error 0.000002; query_drift_error 0.341918; query_unchanged False; score_identity_error 0.341918; exact_identity_error 0.000001; mixture_identity_error 0.000002; query_drift_error 0.306646; query_unchanged False; score_identity_error 0.306646; exact_identity_error 0.000002; mixture_identity_error 0.000002; query_drift_error 0.310840; query_unchanged False; score_identity_error 0.310840; exact_identity_error 0.000002; mixture_identity_error 0.000002; query_drift_error 0.273195; query_unchanged False; score_identity_error 0.273195; exact_identity_error 0.000002; mixture_identity_error 0.000000; query_drift_error 0.039753; query_unchanged False; score_identity_error 0.039753; exact_identity_error 0.000002; mixture_identity_error 0.000004; query_drift_error 0.257459; query_unchanged False; score_identity_error 0.257458; exact_identity_error 0.000002; mixture_identity_error 0.000003; query_drift_error 0.241829; query_unchanged False; score_identity_error 0.241830; exact_identity_error 0.000001; mixture_identity_error 0.000002; query_drift_error 0.154536; query_unchanged False; score_identity_error 0.154536; exact_identity_error 0.000002; mixture_identity_error 0.000003; query_drift_error 0.195910; query_unchanged False; score_identity_error 0.195910; exact_identity_error 0.000002; mixture_identity_error 0.000006; query_drift_error 0.205497; query_unchanged False; score_identity_error 0.205497; exact_identity_error 0.000001; mixture_identity_error 0.000004; query_drift_error 0.243326; query_unchanged False; score_identity_error 0.243326; exact_identity_error 0.000001; mixture_identity_error 0.000004; query_drift_error 0.151024; query_unchanged False; score_identity_error 0.151024; exact_identity_error 0.000001; mixture_identity_error 0.000003; query_drift_error 0.202627; query_unchanged False; score_identity_error 0.202626; exact_identity_error 0.000002; mixture_identity_error 0.000000; query_drift_error 0.073491; query_unchanged False; score_identity_error 0.073491; exact_identity_error 0.000002; mixture_identity_error 0.000000; query_drift_error 0.043336; query_unchanged False; score_identity_error 0.043336; exact_identity_error 0.000001; mixture_identity_error 0.000000; query_drift_error 0.048450; query_unchanged False; score_identity_error 0.048450; exact_identity_error 0.000002; mixture_identity_error 0.000000; query_drift_error 0.054596; query_unchanged False; score_identity_error 0.054596; exact_identity_error 0.000001; mixture_identity_error 0.000000; query_drift_error 0.056981; query_unchanged False; score_identity_error 0.056981; exact_identity_error 0.000001; mixture_identity_error 0.000000; query_drift_error 0.064182; query_unchanged False; score_identity_error 0.064182; exact_identity_error 0.000001; mixture_identity_error 0.000000; query_drift_error 0.073807; query_unchanged False; score_identity_error 0.073807; layers_traced 28.000000; margin_identity_error 0.000001; margin_identity_error_all_readouts 0.000001; margin_identity_error_readouts 676.000000; mixture_identity_error 0.000006; mixture_identity_holds True; query_drift_error 0.341918; readouts 43264.000000; score_identity_error 0.341918; score_identity_error_held 0.000000; score_identity_holds True; exact_identity_error 0.000100; margin_identity_error 0.000020; mixture_identity_error 0.000100; score_identity_error 0.000100.

### A5 query drift (descriptive)

Read from `A5`.

| Field | Value |
| --- | --- |
| available | True |
| full | 28 entries |
| mean | 28 entries |
| residual | 28 entries |
| dir | map/paths |
| expected | 192.00000 |
| missing | none |
| present | 192.00000 |

The pure key path explains the observed score change only where the query did not move; the gap between the two is the query-drift term, recorded per layer as `score_identity_error` against `exact_identity_error` in `identities.json` (`PROTOCOL.md`, `Identities and tolerances`).

## Per-head pass

Second pass: the three layers with the largest pooled removal effect on each readout, keys and values reverted per KV head and region, on the `strict` units of the first 4 families.

| Readout | Layer | Heads reported | Largest head | Its share of the layer | Its pooled effect |
| --- | ---: | ---: | ---: | ---: | ---: |
| d_follow | 16 | 8 | 2 | 0.31300 | 0.02410 |
| d_follow | 17 | 8 | 4 | 0.84182 | 0.10524 |
| d_follow | 21 | 8 | 6 | 0.65336 | 0.20141 |
| d_follow | 22 | 8 | 4 | 0.52218 | 0.01652 |
| d_push | 5 | 8 | 2 | 0.82757 | 0.24306 |
| d_push | 6 | 8 | 6 | 0.22597 | 0.09192 |
| d_push | 14 | 8 | 2 | 0.60041 | 0.26945 |

The share is the head's pooled effect summed over its parts and regions divided by the same sum over all heads of the layer; it is descriptive and decides nothing (`PROTOCOL.md`, `Contrasts`, `A6`).

`A6` as ANALYSIS.json reports it (read from `A6`): largest head share not reported; compared with the layer 21 KV head 6 result of S2 and the key-routing study.

## Interpretation

The pre-registered branch is `NOT_ADDITIVE`, selected from the fixed sentence table by A1's additivity, A2's carriers, A3's separation and A4's agreement, in that precedence. The map is a map of cells of this interface on S3's own objects: 32 units and 64 unit-contexts, 43008 removal readouts of the 53952 rows `grid.expected_counts` gives the `map` stage. It shows which cells the letter push and the answer support read, whether their effects sum to the total effect within the pre-registered band, whether the two read different cells, and whether a first-order map from one traced forward ranks them. It does not show that any of it transfers to another interface, task or model pair, and it does not measure the receiver's generated text: the readout is the next-token decision S3 scored. `A5` and `A6` are descriptive and decide nothing. The recomputed caches matched S3's recorded digests at not reported, so whether it is a map of the S3 operation is not reported. Skipped slots: 0.

## Ranked limitations

1. The 224 cells are not disjoint. `tail8` is a subset of `ending`, so a removal of `ending` and a removal of `tail8` move the same eight positions and A1's sum double-counts them; every layer and part contributes its tail slice twice. Pooled cells carried: 0 of 224.
2. The map is one interface, one model pair and one task. Nothing here is evidence about another bridge, another receiver or another layout, and the pushed letter is fixed at `B` because the layout-dependence of the pushed letter was never resolved.
3. The second pass runs per KV head on one context and 4 families (16 unit-contexts), so `A6` is a concentration reading on a subset and not a per-head map of the stage.
4. The first-order map is first-order. The pure key path omits the query-drift term wherever the query moved; `identities.json` records both forms so the omission is visible rather than assumed (best_other_index 3.000000; eager_attention_restored True; exact_identity_error 0.000004; fp32_receiver True; eps 0.001000; measured -0.000006; positions 15.000000; predicted -0.000068; relative_error 0.915846; tolerance 0.050000; within_tolerance False; hook_coverage 28.000000; exact_identity_error 0.000000; mixture_identity_error 0.000000; query_drift_error 0.000000; query_unchanged True; score_identity_error 0.000000; exact_identity_error 0.000004; mixture_identity_error 0.000000; query_drift_error 0.030730; query_unchanged False; score_identity_error 0.030730; exact_identity_error 0.000001; mixture_identity_error 0.000000; query_drift_error 0.066939; query_unchanged False; score_identity_error 0.066939; exact_identity_error 0.000002; mixture_identity_error 0.000001; query_drift_error 0.113072; query_unchanged False; score_identity_error 0.113072; exact_identity_error 0.000001; mixture_identity_error 0.000001; query_drift_error 0.123283; query_unchanged False; score_identity_error 0.123283; exact_identity_error 0.000002; mixture_identity_error 0.000001; query_drift_error 0.134275; query_unchanged False; score_identity_error 0.134274; exact_identity_error 0.000001; mixture_identity_error 0.000001; query_drift_error 0.129651; query_unchanged False; score_identity_error 0.129651; exact_identity_error 0.000001; mixture_identity_error 0.000001; query_drift_error 0.160154; query_unchanged False; score_identity_error 0.160154; exact_identity_error 0.000002; mixture_identity_error 0.000002; query_drift_error 0.341918; query_unchanged False; score_identity_error 0.341918; exact_identity_error 0.000001; mixture_identity_error 0.000002; query_drift_error 0.306646; query_unchanged False; score_identity_error 0.306646; exact_identity_error 0.000002; mixture_identity_error 0.000002; query_drift_error 0.310840; query_unchanged False; score_identity_error 0.310840; exact_identity_error 0.000002; mixture_identity_error 0.000002; query_drift_error 0.273195; query_unchanged False; score_identity_error 0.273195; exact_identity_error 0.000002; mixture_identity_error 0.000000; query_drift_error 0.039753; query_unchanged False; score_identity_error 0.039753; exact_identity_error 0.000002; mixture_identity_error 0.000004; query_drift_error 0.257459; query_unchanged False; score_identity_error 0.257458; exact_identity_error 0.000002; mixture_identity_error 0.000003; query_drift_error 0.241829; query_unchanged False; score_identity_error 0.241830; exact_identity_error 0.000001; mixture_identity_error 0.000002; query_drift_error 0.154536; query_unchanged False; score_identity_error 0.154536; exact_identity_error 0.000002; mixture_identity_error 0.000003; query_drift_error 0.195910; query_unchanged False; score_identity_error 0.195910; exact_identity_error 0.000002; mixture_identity_error 0.000006; query_drift_error 0.205497; query_unchanged False; score_identity_error 0.205497; exact_identity_error 0.000001; mixture_identity_error 0.000004; query_drift_error 0.243326; query_unchanged False; score_identity_error 0.243326; exact_identity_error 0.000001; mixture_identity_error 0.000004; query_drift_error 0.151024; query_unchanged False; score_identity_error 0.151024; exact_identity_error 0.000001; mixture_identity_error 0.000003; query_drift_error 0.202627; query_unchanged False; score_identity_error 0.202626; exact_identity_error 0.000002; mixture_identity_error 0.000000; query_drift_error 0.073491; query_unchanged False; score_identity_error 0.073491; exact_identity_error 0.000002; mixture_identity_error 0.000000; query_drift_error 0.043336; query_unchanged False; score_identity_error 0.043336; exact_identity_error 0.000001; mixture_identity_error 0.000000; query_drift_error 0.048450; query_unchanged False; score_identity_error 0.048450; exact_identity_error 0.000002; mixture_identity_error 0.000000; query_drift_error 0.054596; query_unchanged False; score_identity_error 0.054596; exact_identity_error 0.000001; mixture_identity_error 0.000000; query_drift_error 0.056981; query_unchanged False; score_identity_error 0.056981; exact_identity_error 0.000001; mixture_identity_error 0.000000; query_drift_error 0.064182; query_unchanged False; score_identity_error 0.064182; exact_identity_error 0.000001; mixture_identity_error 0.000000; query_drift_error 0.073807; query_unchanged False; score_identity_error 0.073807; layers_traced 28.000000; leaves 56.000000; mixture_identity_error 0.000006; query_drift_error 0.341918; score_identity_error 0.341918; score_identity_error_held 0.000000; exact_identity_error 0.000100; margin_identity_error 0.000020; mixture_identity_error 0.000100; score_identity_error 0.000100; best_other_index 3.000000; eager_attention_restored True; exact_identity_error 0.000003; fp32_receiver True; eps 0.001000; measured -0.000226; positions 67.000000; predicted -0.000487; relative_error 0.535057; tolerance 0.050000; within_tolerance False; hook_coverage 28.000000; exact_identity_error 0.000000; mixture_identity_error 0.000000; query_drift_error 0.000000; query_unchanged True; score_identity_error 0.000000; exact_identity_error 0.000003; mixture_identity_error 0.000000; query_drift_error 9.844761; query_unchanged False; score_identity_error 9.844762; exact_identity_error 0.000001; mixture_identity_error 0.000000; query_drift_error 6.972997; query_unchanged False; score_identity_error 6.972997; exact_identity_error 0.000002; mixture_identity_error 0.000001; query_drift_error 9.733871; query_unchanged False; score_identity_error 9.733871; exact_identity_error 0.000001; mixture_identity_error 0.000001; query_drift_error 6.496059; query_unchanged False; score_identity_error 6.496059; exact_identity_error 0.000002; mixture_identity_error 0.000001; query_drift_error 6.008106; query_unchanged False; score_identity_error 6.008106; exact_identity_error 0.000001; mixture_identity_error 0.000001; query_drift_error 5.911767; query_unchanged False; score_identity_error 5.911767; exact_identity_error 0.000002; mixture_identity_error 0.000001; query_drift_error 6.811734; query_unchanged False; score_identity_error 6.811734; exact_identity_error 0.000002; mixture_identity_error 0.000002; query_drift_error 9.297131; query_unchanged False; score_identity_error 9.297131; exact_identity_error 0.000001; mixture_identity_error 0.000003; query_drift_error 5.520004; query_unchanged False; score_identity_error 5.520004; exact_identity_error 0.000002; mixture_identity_error 0.000002; query_drift_error 7.675980; query_unchanged False; score_identity_error 7.675980; exact_identity_error 0.000001; mixture_identity_error 0.000003; query_drift_error 7.210439; query_unchanged False; score_identity_error 7.210440; exact_identity_error 0.000002; mixture_identity_error 0.000000; query_drift_error 8.638086; query_unchanged False; score_identity_error 8.638087; exact_identity_error 0.000002; mixture_identity_error 0.000003; query_drift_error 8.193385; query_unchanged False; score_identity_error 8.193385; exact_identity_error 0.000002; mixture_identity_error 0.000004; query_drift_error 7.271633; query_unchanged False; score_identity_error 7.271633; exact_identity_error 0.000001; mixture_identity_error 0.000002; query_drift_error 5.880643; query_unchanged False; score_identity_error 5.880643; exact_identity_error 0.000002; mixture_identity_error 0.000003; query_drift_error 11.036163; query_unchanged False; score_identity_error 11.036163; exact_identity_error 0.000001; mixture_identity_error 0.000004; query_drift_error 8.023464; query_unchanged False; score_identity_error 8.023464; exact_identity_error 0.000001; mixture_identity_error 0.000005; query_drift_error 10.577271; query_unchanged False; score_identity_error 10.577272; exact_identity_error 0.000001; mixture_identity_error 0.000005; query_drift_error 7.927757; query_unchanged False; score_identity_error 7.927757; exact_identity_error 0.000001; mixture_identity_error 0.000005; query_drift_error 6.647821; query_unchanged False; score_identity_error 6.647821; exact_identity_error 0.000001; mixture_identity_error 0.000000; query_drift_error 7.557721; query_unchanged False; score_identity_error 7.557721; exact_identity_error 0.000001; mixture_identity_error 0.000000; query_drift_error 6.039971; query_unchanged False; score_identity_error 6.039970; exact_identity_error 0.000001; mixture_identity_error 0.000000; query_drift_error 8.095967; query_unchanged False; score_identity_error 8.095967; exact_identity_error 0.000002; mixture_identity_error 0.000001; query_drift_error 8.298388; query_unchanged False; score_identity_error 8.298388; exact_identity_error 0.000001; mixture_identity_error 0.000001; query_drift_error 6.884972; query_unchanged False; score_identity_error 6.884971; exact_identity_error 0.000001; mixture_identity_error 0.000000; query_drift_error 5.069680; query_unchanged False; score_identity_error 5.069680; exact_identity_error 0.000001; mixture_identity_error 0.000001; query_drift_error 6.246831; query_unchanged False; score_identity_error 6.246831; layers_traced 28.000000; leaves 56.000000; mixture_identity_error 0.000005; query_drift_error 11.036163; score_identity_error 11.036163; score_identity_error_held 0.000000; exact_identity_error 0.000100; margin_identity_error 0.000020; mixture_identity_error 0.000100; score_identity_error 0.000100; best_other_index 3.000000; eager_attention_restored True; exact_identity_error 0.000003; fp32_receiver True; eps 0.001000; measured -0.000012; positions 67.000000; predicted -0.000117; relative_error 0.900097; tolerance 0.050000; within_tolerance False; hook_coverage 28.000000; exact_identity_error 0.000000; mixture_identity_error 0.000000; query_drift_error 0.000000; query_unchanged True; score_identity_error 0.000000; exact_identity_error 0.000003; mixture_identity_error 0.000000; query_drift_error 0.040394; query_unchanged False; score_identity_error 0.040392; exact_identity_error 0.000001; mixture_identity_error 0.000001; query_drift_error 0.061660; query_unchanged False; score_identity_error 0.061660; exact_identity_error 0.000002; mixture_identity_error 0.000001; query_drift_error 0.081834; query_unchanged False; score_identity_error 0.081834; exact_identity_error 0.000001; mixture_identity_error 0.000001; query_drift_error 0.078658; query_unchanged False; score_identity_error 0.078658; exact_identity_error 0.000002; mixture_identity_error 0.000001; query_drift_error 0.145841; query_unchanged False; score_identity_error 0.145841; exact_identity_error 0.000001; mixture_identity_error 0.000001; query_drift_error 0.172821; query_unchanged False; score_identity_error 0.172822; exact_identity_error 0.000002; mixture_identity_error 0.000001; query_drift_error 0.099308; query_unchanged False; score_identity_error 0.099308; exact_identity_error 0.000003; mixture_identity_error 0.000003; query_drift_error 0.180269; query_unchanged False; score_identity_error 0.180269; exact_identity_error 0.000001; mixture_identity_error 0.000003; query_drift_error 0.146428; query_unchanged False; score_identity_error 0.146428; exact_identity_error 0.000002; mixture_identity_error 0.000002; query_drift_error 0.148194; query_unchanged False; score_identity_error 0.148194; exact_identity_error 0.000002; mixture_identity_error 0.000002; query_drift_error 0.229884; query_unchanged False; score_identity_error 0.229884; exact_identity_error 0.000002; mixture_identity_error 0.000000; query_drift_error 0.068531; query_unchanged False; score_identity_error 0.068532; exact_identity_error 0.000002; mixture_identity_error 0.000004; query_drift_error 0.201563; query_unchanged False; score_identity_error 0.201563; exact_identity_error 0.000002; mixture_identity_error 0.000005; query_drift_error 0.145784; query_unchanged False; score_identity_error 0.145784; exact_identity_error 0.000001; mixture_identity_error 0.000002; query_drift_error 0.118758; query_unchanged False; score_identity_error 0.118758; exact_identity_error 0.000002; mixture_identity_error 0.000003; query_drift_error 0.156434; query_unchanged False; score_identity_error 0.156434; exact_identity_error 0.000001; mixture_identity_error 0.000004; query_drift_error 0.264528; query_unchanged False; score_identity_error 0.264528; exact_identity_error 0.000002; mixture_identity_error 0.000007; query_drift_error 0.176418; query_unchanged False; score_identity_error 0.176418; exact_identity_error 0.000001; mixture_identity_error 0.000007; query_drift_error 0.154702; query_unchanged False; score_identity_error 0.154702; exact_identity_error 0.000001; mixture_identity_error 0.000006; query_drift_error 0.136920; query_unchanged False; score_identity_error 0.136920; exact_identity_error 0.000002; mixture_identity_error 0.000000; query_drift_error 0.074079; query_unchanged False; score_identity_error 0.074080; exact_identity_error 0.000002; mixture_identity_error 0.000000; query_drift_error 0.045182; query_unchanged False; score_identity_error 0.045182; exact_identity_error 0.000001; mixture_identity_error 0.000000; query_drift_error 0.040264; query_unchanged False; score_identity_error 0.040264; exact_identity_error 0.000002; mixture_identity_error 0.000000; query_drift_error 0.058414; query_unchanged False; score_identity_error 0.058414; exact_identity_error 0.000001; mixture_identity_error 0.000001; query_drift_error 0.069714; query_unchanged False; score_identity_error 0.069714; exact_identity_error 0.000002; mixture_identity_error 0.000000; query_drift_error 0.099168; query_unchanged False; score_identity_error 0.099168; exact_identity_error 0.000001; mixture_identity_error 0.000000; query_drift_error 0.056186; query_unchanged False; score_identity_error 0.056186; layers_traced 28.000000; leaves 56.000000; mixture_identity_error 0.000007; query_drift_error 0.264528; score_identity_error 0.264528; score_identity_error_held 0.000000; exact_identity_error 0.000100; margin_identity_error 0.000020; mixture_identity_error 0.000100; score_identity_error 0.000100; dry_run False; eager_attention_restored True; exact_identity_error 0.000004; hook_coverage 28.000000; hook_coverage_expected 28.000000; exact_identity_error 0.000000; mixture_identity_error 0.000000; query_drift_error 0.000000; query_unchanged True; score_identity_error 0.000000; exact_identity_error 0.000004; mixture_identity_error 0.000000; query_drift_error 0.030730; query_unchanged False; score_identity_error 0.030730; exact_identity_error 0.000001; mixture_identity_error 0.000000; query_drift_error 0.066939; query_unchanged False; score_identity_error 0.066939; exact_identity_error 0.000002; mixture_identity_error 0.000001; query_drift_error 0.113072; query_unchanged False; score_identity_error 0.113072; exact_identity_error 0.000001; mixture_identity_error 0.000001; query_drift_error 0.123283; query_unchanged False; score_identity_error 0.123283; exact_identity_error 0.000002; mixture_identity_error 0.000001; query_drift_error 0.134275; query_unchanged False; score_identity_error 0.134274; exact_identity_error 0.000001; mixture_identity_error 0.000001; query_drift_error 0.129651; query_unchanged False; score_identity_error 0.129651; exact_identity_error 0.000001; mixture_identity_error 0.000001; query_drift_error 0.160154; query_unchanged False; score_identity_error 0.160154; exact_identity_error 0.000002; mixture_identity_error 0.000002; query_drift_error 0.341918; query_unchanged False; score_identity_error 0.341918; exact_identity_error 0.000001; mixture_identity_error 0.000002; query_drift_error 0.306646; query_unchanged False; score_identity_error 0.306646; exact_identity_error 0.000002; mixture_identity_error 0.000002; query_drift_error 0.310840; query_unchanged False; score_identity_error 0.310840; exact_identity_error 0.000002; mixture_identity_error 0.000002; query_drift_error 0.273195; query_unchanged False; score_identity_error 0.273195; exact_identity_error 0.000002; mixture_identity_error 0.000000; query_drift_error 0.039753; query_unchanged False; score_identity_error 0.039753; exact_identity_error 0.000002; mixture_identity_error 0.000004; query_drift_error 0.257459; query_unchanged False; score_identity_error 0.257458; exact_identity_error 0.000002; mixture_identity_error 0.000003; query_drift_error 0.241829; query_unchanged False; score_identity_error 0.241830; exact_identity_error 0.000001; mixture_identity_error 0.000002; query_drift_error 0.154536; query_unchanged False; score_identity_error 0.154536; exact_identity_error 0.000002; mixture_identity_error 0.000003; query_drift_error 0.195910; query_unchanged False; score_identity_error 0.195910; exact_identity_error 0.000002; mixture_identity_error 0.000006; query_drift_error 0.205497; query_unchanged False; score_identity_error 0.205497; exact_identity_error 0.000001; mixture_identity_error 0.000004; query_drift_error 0.243326; query_unchanged False; score_identity_error 0.243326; exact_identity_error 0.000001; mixture_identity_error 0.000004; query_drift_error 0.151024; query_unchanged False; score_identity_error 0.151024; exact_identity_error 0.000001; mixture_identity_error 0.000003; query_drift_error 0.202627; query_unchanged False; score_identity_error 0.202626; exact_identity_error 0.000002; mixture_identity_error 0.000000; query_drift_error 0.073491; query_unchanged False; score_identity_error 0.073491; exact_identity_error 0.000002; mixture_identity_error 0.000000; query_drift_error 0.043336; query_unchanged False; score_identity_error 0.043336; exact_identity_error 0.000001; mixture_identity_error 0.000000; query_drift_error 0.048450; query_unchanged False; score_identity_error 0.048450; exact_identity_error 0.000002; mixture_identity_error 0.000000; query_drift_error 0.054596; query_unchanged False; score_identity_error 0.054596; exact_identity_error 0.000001; mixture_identity_error 0.000000; query_drift_error 0.056981; query_unchanged False; score_identity_error 0.056981; exact_identity_error 0.000001; mixture_identity_error 0.000000; query_drift_error 0.064182; query_unchanged False; score_identity_error 0.064182; exact_identity_error 0.000001; mixture_identity_error 0.000000; query_drift_error 0.073807; query_unchanged False; score_identity_error 0.073807; layers_traced 28.000000; margin_identity_error 0.000001; margin_identity_error_all_readouts 0.000001; margin_identity_error_readouts 676.000000; mixture_identity_error 0.000006; mixture_identity_holds True; query_drift_error 0.341918; readouts 43264.000000; score_identity_error 0.341918; score_identity_error_held 0.000000; score_identity_holds True; exact_identity_error 0.000100; margin_identity_error 0.000020; mixture_identity_error 0.000100; score_identity_error 0.000100).
5. The readout is the next-token decision at the position S3 scored, not the receiver's generated text, and `d_push`'s letter is a fixed constant of the grid rather than a measured outcome.
6. The families are 32 confirmation units of S3's first 8 secondary families. They are S3's own objects, so the independence of this map from S3's run is the digest check's, at not reported.
7. Sufficiency caches are scored for the 8 largest cells per readout only, so a cell outside that set is reported by its removal effect alone.
8. The design measures no intervention on the receiver's write beyond cell-level reversions to `base`: a cell's effect is a difference of two forwards on caches S4 built, and the complement checks bound what moved, not what the effect means causally beyond this interface.
## Verification and retention

Counts: smoke carries 7896 rows, `grid.expected_counts` gives 7896 rows (of which removal 5376, sufficiency 192, head removal 2304, total 24), 224 cells, 4 units, 8 unit-contexts, 7904 forwards. VERIFICATION.json passed True.
Counts: map carries 53952 rows, `grid.expected_counts` gives 53952 rows (of which removal 43008, sufficiency 1536, head removal 9216, total 192), 224 cells, 32 units, 64 unit-contexts, 54016 forwards. VERIFICATION.json passed True.
Replay: smoke re-ran the frozen analyze.py over its own cells and reproduced ANALYSIS.json and VERIFICATION.json structurally: analysis exact True, verification exact True, worst float relative 0.00000 (tolerance 1e-12); every non-float leaf matched exactly. The call form was `keyword`.
Replay: map re-ran the frozen analyze.py over its own cells and reproduced ANALYSIS.json and VERIFICATION.json structurally: analysis exact True, verification exact True, worst float relative 0.00000 (tolerance 1e-12); every non-float leaf matched exactly. The call form was `keyword`.
Counts source: smoke from LINKS.json `stages.smoke.expected_counts` (recorded by construct_links.py); map from LINKS.json `stages.map.expected_counts` (recorded by construct_links.py). grid.expected_counts cannot read this record: KeyError: 'families' grid.expected_counts cannot read this record: KeyError: 'families' `grid.expected_counts` is the single source of counts this study is written against; the recorded counts are used because the artifact carries them and the reason is named here rather than a number printed as `not reported`.
Freeze: FREEZE.json (operation archive) checked True; reporting freeze preserved True (finalize.py against REPORTING_FREEZE.json). Link record LINKS.json at 0 families and 32 units, from S3 operation /Users/jonathangorbachev/dev/9d-learnability-research/c2c_causal_audit/common_effect/operations/c2c-s3-20260921-012257.
Identities: best_other_index 3.000000; eager_attention_restored True; exact_identity_error 0.000004; fp32_receiver True; eps 0.001000; measured -0.000006; positions 15.000000; predicted -0.000068; relative_error 0.915846; tolerance 0.050000; within_tolerance False; hook_coverage 28.000000; exact_identity_error 0.000000; mixture_identity_error 0.000000; query_drift_error 0.000000; query_unchanged True; score_identity_error 0.000000; exact_identity_error 0.000004; mixture_identity_error 0.000000; query_drift_error 0.030730; query_unchanged False; score_identity_error 0.030730; exact_identity_error 0.000001; mixture_identity_error 0.000000; query_drift_error 0.066939; query_unchanged False; score_identity_error 0.066939; exact_identity_error 0.000002; mixture_identity_error 0.000001; query_drift_error 0.113072; query_unchanged False; score_identity_error 0.113072; exact_identity_error 0.000001; mixture_identity_error 0.000001; query_drift_error 0.123283; query_unchanged False; score_identity_error 0.123283; exact_identity_error 0.000002; mixture_identity_error 0.000001; query_drift_error 0.134275; query_unchanged False; score_identity_error 0.134274; exact_identity_error 0.000001; mixture_identity_error 0.000001; query_drift_error 0.129651; query_unchanged False; score_identity_error 0.129651; exact_identity_error 0.000001; mixture_identity_error 0.000001; query_drift_error 0.160154; query_unchanged False; score_identity_error 0.160154; exact_identity_error 0.000002; mixture_identity_error 0.000002; query_drift_error 0.341918; query_unchanged False; score_identity_error 0.341918; exact_identity_error 0.000001; mixture_identity_error 0.000002; query_drift_error 0.306646; query_unchanged False; score_identity_error 0.306646; exact_identity_error 0.000002; mixture_identity_error 0.000002; query_drift_error 0.310840; query_unchanged False; score_identity_error 0.310840; exact_identity_error 0.000002; mixture_identity_error 0.000002; query_drift_error 0.273195; query_unchanged False; score_identity_error 0.273195; exact_identity_error 0.000002; mixture_identity_error 0.000000; query_drift_error 0.039753; query_unchanged False; score_identity_error 0.039753; exact_identity_error 0.000002; mixture_identity_error 0.000004; query_drift_error 0.257459; query_unchanged False; score_identity_error 0.257458; exact_identity_error 0.000002; mixture_identity_error 0.000003; query_drift_error 0.241829; query_unchanged False; score_identity_error 0.241830; exact_identity_error 0.000001; mixture_identity_error 0.000002; query_drift_error 0.154536; query_unchanged False; score_identity_error 0.154536; exact_identity_error 0.000002; mixture_identity_error 0.000003; query_drift_error 0.195910; query_unchanged False; score_identity_error 0.195910; exact_identity_error 0.000002; mixture_identity_error 0.000006; query_drift_error 0.205497; query_unchanged False; score_identity_error 0.205497; exact_identity_error 0.000001; mixture_identity_error 0.000004; query_drift_error 0.243326; query_unchanged False; score_identity_error 0.243326; exact_identity_error 0.000001; mixture_identity_error 0.000004; query_drift_error 0.151024; query_unchanged False; score_identity_error 0.151024; exact_identity_error 0.000001; mixture_identity_error 0.000003; query_drift_error 0.202627; query_unchanged False; score_identity_error 0.202626; exact_identity_error 0.000002; mixture_identity_error 0.000000; query_drift_error 0.073491; query_unchanged False; score_identity_error 0.073491; exact_identity_error 0.000002; mixture_identity_error 0.000000; query_drift_error 0.043336; query_unchanged False; score_identity_error 0.043336; exact_identity_error 0.000001; mixture_identity_error 0.000000; query_drift_error 0.048450; query_unchanged False; score_identity_error 0.048450; exact_identity_error 0.000002; mixture_identity_error 0.000000; query_drift_error 0.054596; query_unchanged False; score_identity_error 0.054596; exact_identity_error 0.000001; mixture_identity_error 0.000000; query_drift_error 0.056981; query_unchanged False; score_identity_error 0.056981; exact_identity_error 0.000001; mixture_identity_error 0.000000; query_drift_error 0.064182; query_unchanged False; score_identity_error 0.064182; exact_identity_error 0.000001; mixture_identity_error 0.000000; query_drift_error 0.073807; query_unchanged False; score_identity_error 0.073807; layers_traced 28.000000; leaves 56.000000; mixture_identity_error 0.000006; query_drift_error 0.341918; score_identity_error 0.341918; score_identity_error_held 0.000000; exact_identity_error 0.000100; margin_identity_error 0.000020; mixture_identity_error 0.000100; score_identity_error 0.000100; best_other_index 3.000000; eager_attention_restored True; exact_identity_error 0.000003; fp32_receiver True; eps 0.001000; measured -0.000226; positions 67.000000; predicted -0.000487; relative_error 0.535057; tolerance 0.050000; within_tolerance False; hook_coverage 28.000000; exact_identity_error 0.000000; mixture_identity_error 0.000000; query_drift_error 0.000000; query_unchanged True; score_identity_error 0.000000; exact_identity_error 0.000003; mixture_identity_error 0.000000; query_drift_error 9.844761; query_unchanged False; score_identity_error 9.844762; exact_identity_error 0.000001; mixture_identity_error 0.000000; query_drift_error 6.972997; query_unchanged False; score_identity_error 6.972997; exact_identity_error 0.000002; mixture_identity_error 0.000001; query_drift_error 9.733871; query_unchanged False; score_identity_error 9.733871; exact_identity_error 0.000001; mixture_identity_error 0.000001; query_drift_error 6.496059; query_unchanged False; score_identity_error 6.496059; exact_identity_error 0.000002; mixture_identity_error 0.000001; query_drift_error 6.008106; query_unchanged False; score_identity_error 6.008106; exact_identity_error 0.000001; mixture_identity_error 0.000001; query_drift_error 5.911767; query_unchanged False; score_identity_error 5.911767; exact_identity_error 0.000002; mixture_identity_error 0.000001; query_drift_error 6.811734; query_unchanged False; score_identity_error 6.811734; exact_identity_error 0.000002; mixture_identity_error 0.000002; query_drift_error 9.297131; query_unchanged False; score_identity_error 9.297131; exact_identity_error 0.000001; mixture_identity_error 0.000003; query_drift_error 5.520004; query_unchanged False; score_identity_error 5.520004; exact_identity_error 0.000002; mixture_identity_error 0.000002; query_drift_error 7.675980; query_unchanged False; score_identity_error 7.675980; exact_identity_error 0.000001; mixture_identity_error 0.000003; query_drift_error 7.210439; query_unchanged False; score_identity_error 7.210440; exact_identity_error 0.000002; mixture_identity_error 0.000000; query_drift_error 8.638086; query_unchanged False; score_identity_error 8.638087; exact_identity_error 0.000002; mixture_identity_error 0.000003; query_drift_error 8.193385; query_unchanged False; score_identity_error 8.193385; exact_identity_error 0.000002; mixture_identity_error 0.000004; query_drift_error 7.271633; query_unchanged False; score_identity_error 7.271633; exact_identity_error 0.000001; mixture_identity_error 0.000002; query_drift_error 5.880643; query_unchanged False; score_identity_error 5.880643; exact_identity_error 0.000002; mixture_identity_error 0.000003; query_drift_error 11.036163; query_unchanged False; score_identity_error 11.036163; exact_identity_error 0.000001; mixture_identity_error 0.000004; query_drift_error 8.023464; query_unchanged False; score_identity_error 8.023464; exact_identity_error 0.000001; mixture_identity_error 0.000005; query_drift_error 10.577271; query_unchanged False; score_identity_error 10.577272; exact_identity_error 0.000001; mixture_identity_error 0.000005; query_drift_error 7.927757; query_unchanged False; score_identity_error 7.927757; exact_identity_error 0.000001; mixture_identity_error 0.000005; query_drift_error 6.647821; query_unchanged False; score_identity_error 6.647821; exact_identity_error 0.000001; mixture_identity_error 0.000000; query_drift_error 7.557721; query_unchanged False; score_identity_error 7.557721; exact_identity_error 0.000001; mixture_identity_error 0.000000; query_drift_error 6.039971; query_unchanged False; score_identity_error 6.039970; exact_identity_error 0.000001; mixture_identity_error 0.000000; query_drift_error 8.095967; query_unchanged False; score_identity_error 8.095967; exact_identity_error 0.000002; mixture_identity_error 0.000001; query_drift_error 8.298388; query_unchanged False; score_identity_error 8.298388; exact_identity_error 0.000001; mixture_identity_error 0.000001; query_drift_error 6.884972; query_unchanged False; score_identity_error 6.884971; exact_identity_error 0.000001; mixture_identity_error 0.000000; query_drift_error 5.069680; query_unchanged False; score_identity_error 5.069680; exact_identity_error 0.000001; mixture_identity_error 0.000001; query_drift_error 6.246831; query_unchanged False; score_identity_error 6.246831; layers_traced 28.000000; leaves 56.000000; mixture_identity_error 0.000005; query_drift_error 11.036163; score_identity_error 11.036163; score_identity_error_held 0.000000; exact_identity_error 0.000100; margin_identity_error 0.000020; mixture_identity_error 0.000100; score_identity_error 0.000100; best_other_index 3.000000; eager_attention_restored True; exact_identity_error 0.000003; fp32_receiver True; eps 0.001000; measured -0.000012; positions 67.000000; predicted -0.000117; relative_error 0.900097; tolerance 0.050000; within_tolerance False; hook_coverage 28.000000; exact_identity_error 0.000000; mixture_identity_error 0.000000; query_drift_error 0.000000; query_unchanged True; score_identity_error 0.000000; exact_identity_error 0.000003; mixture_identity_error 0.000000; query_drift_error 0.040394; query_unchanged False; score_identity_error 0.040392; exact_identity_error 0.000001; mixture_identity_error 0.000001; query_drift_error 0.061660; query_unchanged False; score_identity_error 0.061660; exact_identity_error 0.000002; mixture_identity_error 0.000001; query_drift_error 0.081834; query_unchanged False; score_identity_error 0.081834; exact_identity_error 0.000001; mixture_identity_error 0.000001; query_drift_error 0.078658; query_unchanged False; score_identity_error 0.078658; exact_identity_error 0.000002; mixture_identity_error 0.000001; query_drift_error 0.145841; query_unchanged False; score_identity_error 0.145841; exact_identity_error 0.000001; mixture_identity_error 0.000001; query_drift_error 0.172821; query_unchanged False; score_identity_error 0.172822; exact_identity_error 0.000002; mixture_identity_error 0.000001; query_drift_error 0.099308; query_unchanged False; score_identity_error 0.099308; exact_identity_error 0.000003; mixture_identity_error 0.000003; query_drift_error 0.180269; query_unchanged False; score_identity_error 0.180269; exact_identity_error 0.000001; mixture_identity_error 0.000003; query_drift_error 0.146428; query_unchanged False; score_identity_error 0.146428; exact_identity_error 0.000002; mixture_identity_error 0.000002; query_drift_error 0.148194; query_unchanged False; score_identity_error 0.148194; exact_identity_error 0.000002; mixture_identity_error 0.000002; query_drift_error 0.229884; query_unchanged False; score_identity_error 0.229884; exact_identity_error 0.000002; mixture_identity_error 0.000000; query_drift_error 0.068531; query_unchanged False; score_identity_error 0.068532; exact_identity_error 0.000002; mixture_identity_error 0.000004; query_drift_error 0.201563; query_unchanged False; score_identity_error 0.201563; exact_identity_error 0.000002; mixture_identity_error 0.000005; query_drift_error 0.145784; query_unchanged False; score_identity_error 0.145784; exact_identity_error 0.000001; mixture_identity_error 0.000002; query_drift_error 0.118758; query_unchanged False; score_identity_error 0.118758; exact_identity_error 0.000002; mixture_identity_error 0.000003; query_drift_error 0.156434; query_unchanged False; score_identity_error 0.156434; exact_identity_error 0.000001; mixture_identity_error 0.000004; query_drift_error 0.264528; query_unchanged False; score_identity_error 0.264528; exact_identity_error 0.000002; mixture_identity_error 0.000007; query_drift_error 0.176418; query_unchanged False; score_identity_error 0.176418; exact_identity_error 0.000001; mixture_identity_error 0.000007; query_drift_error 0.154702; query_unchanged False; score_identity_error 0.154702; exact_identity_error 0.000001; mixture_identity_error 0.000006; query_drift_error 0.136920; query_unchanged False; score_identity_error 0.136920; exact_identity_error 0.000002; mixture_identity_error 0.000000; query_drift_error 0.074079; query_unchanged False; score_identity_error 0.074080; exact_identity_error 0.000002; mixture_identity_error 0.000000; query_drift_error 0.045182; query_unchanged False; score_identity_error 0.045182; exact_identity_error 0.000001; mixture_identity_error 0.000000; query_drift_error 0.040264; query_unchanged False; score_identity_error 0.040264; exact_identity_error 0.000002; mixture_identity_error 0.000000; query_drift_error 0.058414; query_unchanged False; score_identity_error 0.058414; exact_identity_error 0.000001; mixture_identity_error 0.000001; query_drift_error 0.069714; query_unchanged False; score_identity_error 0.069714; exact_identity_error 0.000002; mixture_identity_error 0.000000; query_drift_error 0.099168; query_unchanged False; score_identity_error 0.099168; exact_identity_error 0.000001; mixture_identity_error 0.000000; query_drift_error 0.056186; query_unchanged False; score_identity_error 0.056186; layers_traced 28.000000; leaves 56.000000; mixture_identity_error 0.000007; query_drift_error 0.264528; score_identity_error 0.264528; score_identity_error_held 0.000000; exact_identity_error 0.000100; margin_identity_error 0.000020; mixture_identity_error 0.000100; score_identity_error 0.000100; dry_run False; eager_attention_restored True; exact_identity_error 0.000004; hook_coverage 28.000000; hook_coverage_expected 28.000000; exact_identity_error 0.000000; mixture_identity_error 0.000000; query_drift_error 0.000000; query_unchanged True; score_identity_error 0.000000; exact_identity_error 0.000004; mixture_identity_error 0.000000; query_drift_error 0.030730; query_unchanged False; score_identity_error 0.030730; exact_identity_error 0.000001; mixture_identity_error 0.000000; query_drift_error 0.066939; query_unchanged False; score_identity_error 0.066939; exact_identity_error 0.000002; mixture_identity_error 0.000001; query_drift_error 0.113072; query_unchanged False; score_identity_error 0.113072; exact_identity_error 0.000001; mixture_identity_error 0.000001; query_drift_error 0.123283; query_unchanged False; score_identity_error 0.123283; exact_identity_error 0.000002; mixture_identity_error 0.000001; query_drift_error 0.134275; query_unchanged False; score_identity_error 0.134274; exact_identity_error 0.000001; mixture_identity_error 0.000001; query_drift_error 0.129651; query_unchanged False; score_identity_error 0.129651; exact_identity_error 0.000001; mixture_identity_error 0.000001; query_drift_error 0.160154; query_unchanged False; score_identity_error 0.160154; exact_identity_error 0.000002; mixture_identity_error 0.000002; query_drift_error 0.341918; query_unchanged False; score_identity_error 0.341918; exact_identity_error 0.000001; mixture_identity_error 0.000002; query_drift_error 0.306646; query_unchanged False; score_identity_error 0.306646; exact_identity_error 0.000002; mixture_identity_error 0.000002; query_drift_error 0.310840; query_unchanged False; score_identity_error 0.310840; exact_identity_error 0.000002; mixture_identity_error 0.000002; query_drift_error 0.273195; query_unchanged False; score_identity_error 0.273195; exact_identity_error 0.000002; mixture_identity_error 0.000000; query_drift_error 0.039753; query_unchanged False; score_identity_error 0.039753; exact_identity_error 0.000002; mixture_identity_error 0.000004; query_drift_error 0.257459; query_unchanged False; score_identity_error 0.257458; exact_identity_error 0.000002; mixture_identity_error 0.000003; query_drift_error 0.241829; query_unchanged False; score_identity_error 0.241830; exact_identity_error 0.000001; mixture_identity_error 0.000002; query_drift_error 0.154536; query_unchanged False; score_identity_error 0.154536; exact_identity_error 0.000002; mixture_identity_error 0.000003; query_drift_error 0.195910; query_unchanged False; score_identity_error 0.195910; exact_identity_error 0.000002; mixture_identity_error 0.000006; query_drift_error 0.205497; query_unchanged False; score_identity_error 0.205497; exact_identity_error 0.000001; mixture_identity_error 0.000004; query_drift_error 0.243326; query_unchanged False; score_identity_error 0.243326; exact_identity_error 0.000001; mixture_identity_error 0.000004; query_drift_error 0.151024; query_unchanged False; score_identity_error 0.151024; exact_identity_error 0.000001; mixture_identity_error 0.000003; query_drift_error 0.202627; query_unchanged False; score_identity_error 0.202626; exact_identity_error 0.000002; mixture_identity_error 0.000000; query_drift_error 0.073491; query_unchanged False; score_identity_error 0.073491; exact_identity_error 0.000002; mixture_identity_error 0.000000; query_drift_error 0.043336; query_unchanged False; score_identity_error 0.043336; exact_identity_error 0.000001; mixture_identity_error 0.000000; query_drift_error 0.048450; query_unchanged False; score_identity_error 0.048450; exact_identity_error 0.000002; mixture_identity_error 0.000000; query_drift_error 0.054596; query_unchanged False; score_identity_error 0.054596; exact_identity_error 0.000001; mixture_identity_error 0.000000; query_drift_error 0.056981; query_unchanged False; score_identity_error 0.056981; exact_identity_error 0.000001; mixture_identity_error 0.000000; query_drift_error 0.064182; query_unchanged False; score_identity_error 0.064182; exact_identity_error 0.000001; mixture_identity_error 0.000000; query_drift_error 0.073807; query_unchanged False; score_identity_error 0.073807; layers_traced 28.000000; margin_identity_error 0.000001; margin_identity_error_all_readouts 0.000001; margin_identity_error_readouts 676.000000; mixture_identity_error 0.000006; mixture_identity_holds True; query_drift_error 0.341918; readouts 43264.000000; score_identity_error 0.341918; score_identity_error_held 0.000000; score_identity_holds True; exact_identity_error 0.000100; margin_identity_error 0.000020; mixture_identity_error 0.000100; score_identity_error 0.000100. `hook_coverage` and `eager_attention_restored` are read from `identities.json` as they stand.
S3 digests: not reported match rate (not reported matched, not reported mismatched) against /Users/jonathangorbachev/dev/9d-learnability-research/c2c_causal_audit/common_effect/operations/c2c-s3-20260921-012257; the runner proceeded on the recomputed caches and the run is marked by the digest clause when the rate is below 1.
Stage reached: map; stages present smoke, map; stop none; skipped slots 0.
Cost and retention: Cost across every S4 allocation $4.1857 over 4 allocation(s) of the 4 allowed (this run $2.7487, earlier $1.4370); allocated compute 7572 s of the 9000 s ceiling at a $6 ceiling. The cost ledger line names the stage reached (S4 reader-path map: map). Retained locally: frozen sources, the link record, cells, analysis, verification, identities, environment, hardware, progress heartbeats and termination proof, bundled into S4_REPORTS.zip. Retrieved but not bundled: paths/ (the first-order tensors of both stages, about 1.3 MB per unit, context and cache), excluded by the `.gitignore` line S4 recommends. Kept on `c2c-r1-us-west-2` only: `writes/` (the per-unit, per-context `W` tensors at every cached position, BF16); no write tensor was copied to local disk.
Verification scope: Independent local arithmetic/hash replay; not independent model forwards.
