# S3 revision 8: post-hoc reading of C1 and P1; the frozen verdict is unchanged

Opened 2026-09-21 after both S3 runs completed and their outputs were seen. No frozen file
changes: `analyze.py`, `run.py`, `grid.py` and the manifests keep their digests, and the verdict
printed at the top of `COMPLETION.md` stays the verdict of the frozen rules. This revision records
why that verdict does not describe the rows, and the reading that does. Both readings are
printed in `COMPLETION.md`; the corrected one is labelled post hoc.

The reading is computed by `common_effect/post/corrected_reading.py` (outside the frozen set:
`launch.py`'s `frozen_paths()` globs `ROOT/*.py` non-recursively, and `enforce_freeze` compares the
listed files only) and written as `CORRECTED_READING.json` beside the confirmation `ANALYSIS.json` it
is read from. `finalize.py` renders it into the report when it is there and prints one line saying it
is not when it is not. The frozen analysis is not edited and is not re-run: `finalize.py` replays the
current `analyze.py` against every archived `ANALYSIS.json` to 1e-12, so a block added to the analyzer
would break the replay of both operations.

## The two rules, and what they measured

C1 (`PROTOCOL.md:509`) fires O3-norm "if either control removes". The shrunk control applies
`s * W_*` with `s = ||W_* - mu|| / ||W_*||` per layer and part (`run.py:467`). On these rows `s` is
0.01819 for keys and 0.02868 for values at every layer on average (0.01887 / 0.02808 over the
mapped layers 1 to 27; layer 0's key factor is exactly 0.0 because that gate is closed), because the
write is sender-independent to within two percent of its norm: `||mu|| / ||W_*||` is 0.99977 for keys
and 0.99956 for values, and `||W_* - mu|| / ||W_*||` is 0.01887 for keys with a per-layer range of
0.00927 to 0.02749. The shrunk control is therefore a near-zero write; its cell is the receiver alone
(accuracy 0.80208 against 0.80208, answer margin 3.24383 against 3.05240, letter B 0.22917 against
0.22917). It cannot separate a direction from a magnitude, and the rule should not have accepted it.
The random-direction control at the mean's norm did not remove the push (letter change
+0.03125 [-0.12500, +0.18750]) and produced degenerate output in 72.92 percent of units, which is
the control the rule actually fired on.

P1 (`PROTOCOL.md:508`) measures following against the receiver alone, so its natural value,
3.85277 nats, includes the common margin loss on the receiver's correct letter (about 3.1 nats).
Measured against the genuine-sender construction under the same composition, following is
0.71845 nats natural, 1.64282 after subtracting mu, 1.59614 after subtracting the mean-sender write
(strict; permissive 0.66566 -> 1.47498 and 1.42635; blind 0.28044 -> 0.84545 and 0.81991). The
difference the frozen rule reads with the genuine-sender construction as its reference is
+0.92437 [+0.82865, +1.02285] strict, so the frozen rule would still report a departure from
tolerance there: what it would no longer report is that the sender's support was destroyed, because
with the receiver-alone reference the natural value already contains the 3.1 nat common loss.

The R3 residual [+0.82408, +1.04381] is the margin above the receiver alone, not below it;
`MS2.answer_margin.removal_fraction` 1.23633 records the same over-restoration.

## The corrected reading

Outcome O1 (separable), with the margin over-restored rather than within tolerance, and O4 on the
letter and form endpoints (G1 passes on both rates; `mean_global` alone reproduces the push).
The common effect is 98 percent of the write, a fixed direction across units, the projector's
response to the receiver's own cache (MS1, MS3), carried at the eight assistant-turn tokens
(POS1 tail8 0.6875 of 0.71875), and removable while the sender's answer support survives:
subtracted, the bridge raises accuracy above the receiver alone (strict 0.80208 -> 0.86458,
permissive 0.78125 -> 0.81250 with `mean_global` 0.87500). Under the blind background the residual
alone gives nothing (0.25000 -> 0.25000, interval [0, 0]): the sender's answer information is read
only with the common write present (the full bridge 0.34375, `mean_unit` 0.31250, the residual
0.25000, against the receiver's 0.25000). That interaction is the object of S4's third map.

## What is and is not changed

Changed: `finalize.py` renders a labelled post-hoc section from `CORRECTED_READING.json` and adds it
to `BUNDLE_STAGE`; its O4 clause guard is rewritten in explicit form (below); `REPORTING_FREEZE.json`
moves from revision 7 to revision 8, from `finalize.py` `940df36b02af40d9` to `ec762928bbd44893`.
Unchanged: every frozen source, every manifest, every artifact under `operations/`, the verdict
sentence, and the branch.

## The O4 clause guard, and where this revision departs from the plan

`NEXT_STEPS_20260921.md` section 1.3 states that `verdict_branch` appended the O4 fixed-direction
clause **when G1 is not true**, and section 1.F asks for `values.get("g1") is not True` to become
`values.get("g1") is True`. Read against the file as it stands, that diagnosis is inverted and the
substitution would have introduced the defect it describes. The line at `finalize.py:1550` (before
this revision's edits) was

    sentence = VERDICT_O1 if values.get("g1") is not True else (VERDICT_O1 + " " + VERDICT_O4_CLAUSE)

which appends the clause when `g1` **is** true, exactly as `PROTOCOL.md` `Verdict rules` requires
("With the O4 clause when G1 passes"), because `g1_value` returns True when the letter, the form and
the margin intervals are all inside tolerance. Applying the plan's substitution literally would have
appended "The component is a fixed direction" to a run whose fixed-direction flag failed, which is a
false claim about direction and the opposite of the corrected reading the plan states in its section
1.4 ("O4 on the rate endpoints"). What this revision does instead is write the guard out so that the
reading is the code's:

    clause = (" " + VERDICT_O4_CLAUSE) if values.get("g1") is True else ""
    sentence = VERDICT_O1 + clause

The rewrite is behaviour-identical to the line it replaces for every value of the flag, including the
unread case (`g1` None, which still drops the clause and still prints "G1 could not be read, so the
O4 clause is not claimed"). The guard is latent in this run either way: the branch is O3-norm, which
returns before it. The change is recorded here rather than silently because the plan asked for a
different edit and the difference matters for any later run that reaches O1.

## Provenance

| item | value |
|---|---|
| reading | `common_effect/reports/corrected_reading/CORRECTED_READING.json`, post hoc, revision 8 |
| script | `common_effect/post/corrected_reading.py`, sha256 `f401988d98c10db8…` |
| rows read | `operations/c2c-s3-20260921-012257/retrieved/confirmation/records.jsonl.gz`, sha256 `a4fdf7d06785b1b7…`, 4,384 rows, 256 unit-contexts |
| manifest | `MANIFEST.json`, sha256 `162eec969ed48407…` (matches `CONSTRUCTION.json`) |
| bootstrap | 50,000 paired family draws, seed `2026091704`, percentile intervals (S3's frozen values) |
| frozen cross-check | `P1.natural.mean` recomputed 3.852769164829018 against ANALYSIS.json's 3.852769164829018; `R3.residual.ci95` [0.8240819, 1.0438075] against its [0.8240819, 1.0438075] |
| pre-amendment rows | `operations/c2c-s3-20260917-074120/retrieved/confirmation/` read the same way, 3,584 rows, no exception: every block that needs a mean-sender condition is `null` with a reason |
| tests | `common_effect/post/test_corrected_reading.py`, five planted cases over five families, each inverted in place and restored |
| finalizer | `common_effect/finalize.py`, new sha256 `ec762928bbd44893…`, pinned at revision 7 by `940df36b02af40d9…`; the re-pin to revision 8 is the one step of step 1 not yet applied |
| `REPORTING_FREEZE.json` | left at revision 7 (`ef50a6aa7dd8ab38…`) pending that re-pin; no frozen source is edited by the pending change, only the pin's record of the finalizer |

## Consequences

S5's licence (POS1 tail8, MS3) stands and is stronger. S4 maps the mean write and the
sender-specific remainder as separate objects (`reader_paths/REVISION_4.md`). The next protocol
that uses a shrinking control must require `s >= 0.5` or norm-match the control to the applied
delta rather than to the remainder; the next following contrast uses the genuine-sender
construction as its reference. And the two readings stay side by side in every document that
carries them: the frozen verdict first, the corrected one labelled post hoc.


## Correction (2026-09-23): the accuracy gain is population-dependent

The corrected reading above compares a strict residual gain measured on all 24 confirmation
families (+6.25 [1.04, 12.50] points, CORRECTED_READING.json) with blind and permissive readings
measured on the 8 secondary families, and it calls the blind null beside the strict gain an
interaction. The populations differ. On the same 8 families the strict receiver alone is at 90.62
percent and the residual at 90.62; the permissive residual is +3.12 points over native; the blind
residual equals native at 25.00 (reports/corrected_reading/MATCHED_CONTEXTS.json, with intervals).

What stands: the full bridge costs accuracy under both informed backgrounds (strict 90.62 -> 68.75,
permissive 78.12 -> 62.50 on the matched families; 80.21 -> 71.88 on all 24); subtracting the mean
removes that cost and returns the receiver to native accuracy or slightly above; sender-following
survives the subtraction (P1w). What is narrowed: "the purified bridge beats the receiver alone"
holds on the full strict population and not on the matched strict subset, and the strict-versus-blind
accuracy interaction is not demonstrated by the matched analysis (MATCHED_CONTEXTS.json,
cross_context). The blind residual's accuracy null is not "no information": its target
probability is 0.2548 against 0.2510 native, and the mean-only condition also moves blind accuracy
(31.25). The S4 interaction map (A7) is a separate result with its own intervals and is unaffected.

Source of the correction: the reconciliation packet of 2026-09-23 (REPORT.md, section S3), whose
sixteen cells were reproduced from the rows on 2026-09-23. The error is the plan author's
(NEXT_STEPS_20260921.md section 1.2 and 1.4), not the implementer's.

The paired intervals are now recorded in `common_effect/reports/corrected_reading/MATCHED_CONTEXTS.json`: the strict-minus-blind difference in the residual accuracy gain is 0.000 [0.000, 0.000] percentage points; every observed family contrast is zero. This degenerate interval does not establish equivalence beyond these families. The same paired difference in target probability is +0.043559 [+0.026848, +0.061694], a post-hoc probability-readout interaction on these eight families, not an identified internal mechanism. The intervals are not multiplicity-adjusted.
