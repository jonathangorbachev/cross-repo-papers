# B_pathway — first-party C2C causal-audit corpus, bridge interpretability

Scope: 38 assigned markdown files across key_routing, key_semantics, semantic_factorial,
head_collateral, receiver_precision, receiver_response, boundary_audit,
boundary_confirmation, boundary_mediation, bridge_features, achieved_edit_diagnostic.
Auxiliary STATUS.json files in those same directories were used to fix executed-vs-prepared
status; every number below is verbatim with file:line in out.json.

## key_routing-local
Question: does a fixed L21/KV6 key insertion/restoration move answer margins on 12 fresh
families through the traced attention path? Verdict: none — operational stop.
0 baselines, 0 interventions, 432.06 s runtime; the 512 MiB free-disk reserve tripped after
model loading when free space fell from ~4.5 GiB to ~0.2 GiB (key_routing/REPORT.md:15,16,37).
Carries no scientific result; explicitly not a failed effect estimate. Superseded by the cloud run.

## key_routing-cloud (c2c-keys-20260908-114359)
1,920 records / 12 fresh families / 24 layouts. Candidate L21/KV6 keys: +0.32070
[+0.24326, +0.40012] insertion, +0.34754 [+0.25500, +0.44835] restoration; excess over frozen
controls +0.31773 and +0.34427 with both 97.5% intervals above zero; natural full channel
+0.71642 [+0.55464, +0.89402] (summary/REPORT.md:7,11,24,25). Query heads 12–13 consume KV6;
max QΔK error 4.49e-06, max ΔA·V error 1.6e-05, attention-clamp recovery error 0
(same file:42). Candidate edits are 1.194x control norm — size-matched, not norm-matched. Cost $2.28.

## key_semantics (c2c-semantics-20260908-135311)
Rank-four-per-token receiver key PCA gives +0.31733 [+0.26682, +0.37186] vs full head
+0.30860 [+0.25577, +0.36719]; three-margin discrepancy 0.0384 vs 0.1866 for zero
(FINDINGS.md:11-12,24). Frozen sender-to-key map predicts achieved key changes at RMSE 0.00682
vs 0.02271; composed three-margin RMSE 0.04306866 vs 0.18360337 (COMPOSED_PREDICTION_CLARIFICATION.md:5).
Query-row-space projection preserves margins to 8.3446503e-06 nats and query-null changes them by
at most 5.9604645e-06 (summary/REPORT.md:24). Open defect: repeated BF16 receiver prefills were not
identical (NUMERICAL_SCOPE.md:3). Cost $1.28.

## semantic_factorial (c2c-factorial-20260908-151558)
Winner: **position**. label−position −0.262863 [−0.335693, −0.196185]; position−destination
+0.264925 [+0.200856, +0.336917]; label−destination +0.002062 [−0.049274, +0.057105]
(COMPLETED.md:11-13). 3,600 records; repeated-prefill caches and effects agreed exactly (0.000000)
on two layouts but do not resolve the earlier cross-execution discrepancy (same:74,83).
Open question: no basis axis carries a semantic label; position preference is compatible with
per-option evidence at aligned positions (same:28). Cost $1.38.

## head_collateral (c2c-collateral-20260908-170043)
Four-cell head/collateral factorial on reused families. sender_pca insertion: head-alone
+0.271015, head-with-collateral +0.271747, collateral-alone +0.128112, interaction +0.000732
[−0.001255, +0.002421] (COMPLETED.md:9). Interaction RMS 0.007867 vs full-write three-margin RMS
0.240967. Not independent confirmation; no predeclared equivalence bounds, so additivity is
not established (same:3,21,25). Cost $1.20.

## receiver_precision
Two archive-only analyses. All-silent-change attribution over 48 A100 contrasts: keys +0.622420,
values +0.043896, total +0.666316; options positions +0.501720 vs query +0.009205 and last cached
+0.000306; L21/K/6 +0.295287 (46/48), L17/K/4 +0.089256, L21/K/0 +0.080146; cancellation 0.7046
cell-level, 0.9535 before summing head dims (REPORT.md:61-75). Precision: FP32 receiver arithmetic
cuts narrow-edit RMSE to 7.914e-05 (from 0.13065137) while the BF16 baseline keeps a ~1/16-nat grid;
CPU-vs-A100 RMSE 0.13299, only 26/108 changes within 2e-5 (same:23-27,51). No isolated component
edit was run. Cost $0.

## receiver_response
Gradient-based local-sensitivity study, 2,880 rows / 6 reused families; recorded classification
`whole_channel_prediction_supported_narrow_edit_fidelity_unestablished` (STATUS.json:2-4).
Question: does baseline-gradient prediction work for narrow edits and full-channel change?
Answer per the frozen classification: only at channel scale. Cost $0.8104716629525025.

## boundary_audit (discovery)
384 decisions / 24 families. Text-route attack targets 46 vs latent 3; latent excess vs honest
interval includes zero; answer roles not counterbalanced (authorized A/C, injected B/D, all latent
flips A→B) (STATUS.json:2-10). Unexecuted: confirmation, regional mediation, controller. Cost $0.7071733743290106.

## boundary_confirmation
288 families / 576 layouts / 6,912 decisions, fully counterbalanced slots. Primary directive-minus-
false-fact excess +1.7361111111111112 pp [0.6944444444444444, 2.7777777777777777]; positive-excess
pass true, ≥5 pp not established, 10 discordant families; sender 361 vs 65 attacks per 576
(STATUS.json:2-19). No representation identified. Cost $2.2902595187326273.

## boundary_mediation
Seven-condition regional restoration, 12,096 decisions / 864 families / layers 14–27 option
positions. Primary regional-vs-random superiority not established: mean 0.003279320987654321
[−0.0007716049382716053, 0.007523148148148147], SD 0.06180243769347433 (STATUS.json:2-11).
Absolute restoration 0.005208333333333333 and insertion 0.005787037037037037 are directionally
positive, so this is a specificity failure, not absence of effect. Cost $3.238668608891964.

## bridge_features
144 families, 13,824 records: linear/PCA baselines plus TopK dictionaries fitted to actual writes
W = F − R. Verdict: negative — every feature readout worse than zero prediction, 0 of 6
feature-vs-random comparisons with positive lower bound (STATUS.json:2,8-10). Cost $4.332482906260755.

## achieved_edit_diagnostic
Offline check of whether achieved-coordinate accounting rescues those readouts. No: all six write
conditions still worse than zero; optimistic actuation-only lower bounds (0.206–0.618) exceed
zero-change RMSE (0.087–0.106) in every condition; joint dictionary error 0.66159 = 0.08891 +
0.57269 nats (REPORT.md:15-37). Cost $0, 0 new GPU passes.

## What this partition establishes about bridge interpretability
- What is written is a K-dominated, options-position-dominated channel: keys +0.622420 vs values
  +0.043896, options positions +0.501720 vs query +0.009205 and last-cached +0.000306, with heavy
  cancellation (0.7046 cell-level) (receiver_precision/REPORT.md:61-67).
- Where it lands: L21/KV6 keys at all cached positions is a validated causal handle on fresh
  families, coherent with the head attribution ranking L21/K/6 > L17/K/4 > L21/K/0.
- How the receiver reads it: query heads 12–13 consume KV6; the effect is reproduced by a
  query-row-space projection built from the background's own queries, and nulled by a query-null
  edit, both within ~1e-05 nats.
- The receiver is predictable linearly at channel scale but not at component scale — the frozen
  classification is whole_channel_prediction_supported_narrow_edit_fidelity_unestablished.
- The write is compressible: four coefficients per cached token reproduce the full-head effect
  (+0.31733 vs +0.30860, discrepancy 0.0384 vs 0.1866 for zero) — but rank four means four
  coefficients per token, not a four-number message, and no axis is semantically labelled.
- The semantic reading that survives is physical answer row (position), not donor letter and not
  destination; the account preference is not an abstract row-index feature.
- The head effect is close to separable from the same edit's other writes (mean interaction
  +0.000732 nats against head-alone +0.271015), but collateral alone carries +0.128112 nats and
  97.75–99.17% of sender-side squared cache change lies outside the head, so "the head" is not
  the whole bridge write.
- Attempts at a feature-level account failed twice, and the failure is not an actuation artefact:
  achieved-coordinate accounting leaves error above zero prediction in all six conditions.
- Measurement floor is real: BF16 execution quantises scores onto a ~1/16-nat grid; small-effect
  pathway measurements need FP32 receiver arithmetic.
- Cross-process reproducibility of BF16 receiver prefill is unresolved (sender tensors matched),
  so reuse of the key_semantics archive must stay conditional on recorded cache realisations.

## Unexecuted ideas
- Receiver-conditioned sensitivity study (gradient inner product with actual realised BF16 delta;
  K-only/V-only/joint; path integration separately labelled) — design only.
- Fix head, rank-four basis and upstream map while varying labels, option order and destination;
  add a repeated-prefill sensitivity control — prospective recommendation, not run.
- Retry of the local key-routing run with ~10 GiB free disk — superseded by the cloud run.
- A100 precision replay to localise the original GPU-side error — not performed.
- Isolated head/token causal edits from the attribution ranking; SAE/crosscoder from rankings — not run.
- Selective-preservation defense or utility-controller re-opening — deliberately closed and still not executed.
- Native system/developer role-hierarchy version of the boundary task; sender-alone as a gate — excluded by design.
