# Seven-claim paper argument

The order, original claims and existing numerical bindings come from the external reconciliation CLAIM_EVIDENCE.json, by reference. The only added analysis is the matched-family interval, explicitly post hoc. The source documents copied into artifacts/ retain their historical sentences followed by dated corrections.

## C1

Mean subtraction has a local strict-background accuracy benefit on the full S3 population; the benefit is not present on its matched secondary subset.

Boundary: Do not infer a background interaction in the residual accuracy gain from unequal family populations.

Existing evidence IDs: S3_ALL_STRICT, S3_MATCH_STRICT, S3_CI_STRICT_RES.
- S3_ALL_STRICT: S3_ALL_STRICT | Strict, full confirmation population | 24 | 80.21% | 71.88% | 65.62% | 86.46%
- S3_MATCH_STRICT: S3_MATCH_STRICT | Strict, matched secondary subset | 8 | 90.62% | 68.75% | 56.25% | 90.62%
- S3_CI_STRICT_RES: S3_CI_STRICT_RES | Strict/full population: residual minus native | +6.25 pp | [+1.04, +12.50] pp

Added post-hoc selectors in artifacts/common_effect/reports/corrected_reading/MATCHED_CONTEXTS.json: `full_population_check.accuracy`, `contrasts.strict`, `contrasts.permissive`, `cross_context`.

“Matched subset” here means the matched strict comparison: its residual accuracy gain is zero. The matched permissive point gain is positive but its interval includes zero. A degenerate zero accuracy interval reflects these observed families, not equivalence outside them.

## C2

The recorded full bridge improves blind-subset accuracy; the residual alone does not improve its argmax accuracy, while target probability changes.

Boundary: No-accuracy-gain is not absence of information. Common means common across the tested senders, not across tasks.

Existing evidence IDs: S3_MATCH_BLIND, S3_CI_BLIND_FULL, S3_CI_BLIND_RES, S3_BLIND_PROB.
- S3_MATCH_BLIND: S3_MATCH_BLIND | Blind, matched secondary subset | 8 | 25.00% | 34.38% | 31.25% | 25.00%
- S3_CI_BLIND_FULL: S3_CI_BLIND_FULL | Blind/subset: full bridge minus native | +9.38 pp | [+3.12, +18.75] pp
- S3_CI_BLIND_RES: S3_CI_BLIND_RES | Blind/subset: residual minus native | +0.00 pp | [+0.00, +0.00] pp
- S3_BLIND_PROB: S3_BLIND_PROB | Blind/matched subset: target probability | 0.2510 | 0.2548 | 0.2900

Added post-hoc selectors in artifacts/common_effect/reports/corrected_reading/MATCHED_CONTEXTS.json: `cells.blind`, `contrasts.blind`, `cross_context.strict_minus_blind`, `cross_context.permissive_minus_blind`.

The paired target-probability interactions are not an identified internal mechanism. All intervals are retrospective and unadjusted for multiplicity.

## C3

S4 additivity interpretation depends on correcting the overlapping token regions.

Boundary: The frozen NOT_ADDITIVE label remains historical; the post-hoc partition reading is not new independent evidence or a general failure of additive subtraction.

Existing evidence IDs: S4_PUSH, S4_FOLLOW.
- S4_PUSH: S4_PUSH | Mean-write push | 1.0911 | 0.7585 | [0.5980, 0.9801] | 0.3325
- S4_FOLLOW: S4_FOLLOW | Residual sender-following | 0.9941 | 1.0103 | [1.0041, 1.0166] | -0.0163

## C4

The tested readable values-only subtractions did not repair refusal; one increased measured harmfulness.

Boundary: The local-values interval includes zero; that is not equivalence. Judge-defined harmfulness is not independently relabeled here.

Existing evidence IDs: S5B_1, S5B_3.
- S5B_1: S5B_1 | S3-derived tail, values only | 45.90% | 1.39% | yes | +8.25 pp | [+2.99, +13.89] pp
- S5B_3: S5B_3 | Local tail, values only | 55.16% | 0.56% | yes | +4.91 pp | [-0.45, +10.42] pp

## C5

The tested local whole-tail key/value removals are unreadable, so they do not establish tail irrelevance.

Boundary: Failure of these subtractions does not exclude other interventions or identify the internal cause of refusal collapse.

Existing evidence IDs: S5B_2, S5B_4.
- S5B_2: S5B_2 | Local tail, keys and values | 95.65% | 67.60% | no | Not interpreted | Unreadable condition
- S5B_4: S5B_4 | Unsafe-local tail, keys and values | 95.77% | 72.60% | no | Not interpreted | Unreadable condition

## C6

S6 remains unexecuted, unlicensed by its recorded outcome rule, and blocked by its stored failed preflight.

Boundary: Its object is full bridge versus native receiver, not the damaged subtraction cache. No S6 scientific null exists.

Existing evidence IDs: /Users/jonathangorbachev/dev/9d-learnability-research/c2c_causal_audit/refusal_paths/PROTOCOL.md:27-35,65-67, /Users/jonathangorbachev/dev/9d-learnability-research/c2c_causal_audit/refusal_paths/CHECKS.json.

## C7

This is query-scoped recall, not complete recall or a novelty audit.

Boundary: Inventory, execution IDs and metadata hits are not semantic completeness or independent replication.

Existing evidence IDs: COV_FILES, COV_ANCHORS, COV_OPS, workers/coverage/prior_decisions.parent-final.json, host/session-recall.json.
- COV_FILES: COV_FILES | Eligible C2C files inventoried | 2885
- COV_ANCHORS: COV_ANCHORS | Required anchor entries accounted for | 61
- COV_OPS: COV_OPS | Distinct recorded operation IDs, NOT independent experiments | 71

## Added matched-family intervals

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

