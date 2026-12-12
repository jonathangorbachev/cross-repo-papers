---
type: synthesis
synthesis_id: SYN-LEARNABILITY-ABSOLUTE-EVIDENCE-AGGREGATE-20260903
title: "Learnability of a datapoint: provisional first-party evidence and pipeline aggregate"
created: 2026-09-03
updated: 2026-09-03
status: recall-gate-blocked-v4
provenance: mixed-first-party-live-worktrees-and-frozen-archive
corpus_snapshot_id: corpus-7ca780b83ff718e813410163
source_corpus_snapshot: corpus-7ca780b83ff718e813410163
verdict_extension_cut: 2026-09-03T17:15:22Z
lineage_reaudit_cut: 2026-09-03T17:54:25Z
scope_note_ids:
  - SYN-LEARNABILITY-PIPELINE-LAYER-MAP-20260902
  - EXP-LRN-BIF-QUERY-WIDE
  - EXP-LRN-ROBOTWIN-GROUP-TRUTH
methods:
  - read-only tmux audit
  - complete Git-index manifest
  - Python AST inventory
  - JSON status and result extraction
  - exact-byte and semantic-lineage deduplication
  - producer-result-verifier tracing
  - direct recomputation of selected statistics and semantic controls
  - post-cut cl pane capture and hash-bound Modal result audit
  - pi05_rmbench and rf_flev_lo implementation/history re-audit
  - read-only recovery of omitted TOWA score bytes from Modal
  - broad repository subagent retrieval attempts, timed out without verdicts
  - narrow final-ledger subagent fact checks, timed out without verdicts
  - vault verification
disagreement_state: adjudicated-against-original-files
recall_gate: RECALL_GATE_BLOCKED
resolved_by: SYN-LEARNABILITY-PRIOR-WORK-REGISTRY-20260903
claim_ceiling: source-specific-facts-only-no-completeness-or-new-spend-authorization
tags: [synthesis, learnability, datapoint-value, acquisition, curation, pipeline, robotics, vision, language]
---

# Learnability of a datapoint: provisional first-party evidence and pipeline aggregate

## 0. Completeness failure and experiment-prioritization block

**Terminal: `RECALL_GATE_BLOCKED`.** The earlier “absolute” coverage claim is revoked. This synthesis can support facts that are traced to the listed primary bytes, but its selected-source ledger is not a closed-world inventory of prior information, experiments, calculations, and verdicts. It must not authorize or prioritize new experimental spend.

Resolution note: this terminal is preserved as the historical failure state of this note. The denominator and six-row duplication chronology were subsequently verified in [[SYN-LEARNABILITY-PRIOR-WORK-REGISTRY-20260903]] at its recorded cuts. That registry clears the recall-construction gate but does not itself authorize a new experiment.

The decisive counterexample appeared after the 87-row correction. `I/research/build_advisor_pipeline_page.py:247-255` and its generated `advisor_pipeline_complete.html:205-222` already recorded `rf_flev_lo=0.792` versus random `0.222`, the five-seed setup, same-task label/deletion polarity calibration, absence of a second qualified task replication, Can-60 robustness, and Square's evaluator floor. Those earlier synthesis files are absent even from the corrected 87-source manifest. Prior session @session:default/20260901_152552_2c75a9 also shows that this advisor ledger was built before the present re-audit. The direct files, not session recall, are authoritative.

This is not another one-file omission to repair by incrementing `87` to `88`. It demonstrates that hashing a hand-selected source list cannot establish recall completeness. The process failed to reuse an existing experiment ledger before later experiment selection and interpretation. Which runs were avoidable, and how much time or spend they consumed, has not yet been reconstructed; inventing that attribution would repeat the same error.

Exit requires a denominator-bound candidate registry across all configured repositories, curated notes, prior sessions, authorized read-only pane histories, and incomplete cloud custody. Every plan, protocol, result, status, calculation, verdict, stop rule, advisor ledger, and active run must receive an included/excluded/duplicate/superseded/invalid/blocked/active disposition. Every proposed or active experiment must then map to `already answered`, `partially answered`, `unanswered`, `invalidated`, or `active`, with one explicit incremental unknown. Until that exists, no new follow-on experiment recommendation in this document is evidence-ready. Existing active work was not prompted, launched, stopped, or changed by this correction.

## Decision

The program has established that finite data effects are real, structured, and sometimes exploitable. It has **not** yet established the full product claim.

What is earned:

1. **P1-style subset selection works in bounded settings.** Fixed-budget curation beats matched random in planted CIFAR-10/ViT, natural CIFAR-10/ResNet-9, and RoboMimic Can. The strongest natural-robot result remains Can 50%: `rf_flev_lo` reaches `0.792` success versus random `0.222`; the paired-seed mean difference is `+0.570`. This is a large 14-arm, one-task discovery with a same-task budget extension—not a prospectively certified product result.
2. **An adapted, prospectively sealed selector polarity survives on full-policy π0.5/RoboTwin at screening depth.** Within-task PCA-20 feature leverage selected complementary 150-demo halves before child outcomes. Keep-low scored `35/80`, keep-high `18/80`, and the existing matched random `28/80`; low-minus-high was positive on all four tasks. The predeclared primary polarity passed, and an independent matched-scenario recomputation gives 24 low-only successes versus 7 high-only successes (`p=0.00333`, exact two-sided McNemar). With the four task contrasts as the unit, however, Student-t `p=0.08231` and the 95% interval is `[−0.0504,0.4754]`. This is one training seed: low-minus-random is only `+8.75` percentage points and remains unresolved (`p=0.26493`). E10 shares `rf_flev_lo`'s feature-typicality family and keep-low sign, but changes actor, feature sampling, task partition, projection, corpus, learner/update, and comparator. It is an adapted descendant, not a literal replication or direct transfer of the TOWA arm.
3. **One candidate's representation effect is predictable locally.** For one fixed CIFAR-10 ViT checkpoint and one exact one-update Adam operator, a candidate-conditioned MLP predicts a 176-dimensional representation-state change with normalized test RMSE `0.2336` versus class-mean `0.5982`, a 60.96% relative improvement.
4. **Exact finite truth is operational at several seams.** The code computes exact frozen-head group deletion, exact complete-demo deletion, exact query-conditioned deletion, matched finite class-batch addition, and full-policy subset retraining/rollout outcomes where the evaluator is qualified.
5. **Abstention is implemented and has fired correctly.** The valid CIFAR next-collection lane chose `COLLECT_NOTHING`; the RoboMIND and RoboTwin predictors abstained on every unresolved candidate/cell.
6. **The negative results localize the missing mechanism.** Pointwise magnitude, raw leverage, BIF, simple pair geometry, and final-head VLA-depth relations do not form a transferable value law. Group composition and correctly projected set geometry survive where pointwise signals do not.

What is not earned:

- **P2:** a frozen representation-aware predictor that prospectively estimates signed finite addition value for jointly unseen candidates and learner states, beats a frozen loss-only baseline, remains calibrated after selection, and retains exact-zero `collect_nothing`.
- A universal static score or four-feature law.
- A prospectively certified, label-free `rf_flev_lo` product. TOWA's scoring function is label-free, but its keep-low interpretation used same-task proficiency/group-deletion labels; the original proxy↔oracle gate failed for feature leverage, and code, 14-arm outcomes, and victory prose landed in one commit.
- Seed-robust transfer, random-subset robustness, statistically resolved superiority to random, or a universal rule from RoboMimic's post-hoc winning selector to π0.5/RoboTwin. E10 now supplies a valid one-seed polarity screen for an adapted child, not that confirmation.
- Exact per-demo full-policy value scored by rollout.
- A curriculum-ordering claim; almost all current results are static selection, addition, deletion, or replay.
- A production comparison of SIEVE, DemInf, epiplexity, CUPID, and ATHENA. Their adapters exist, but no accepted first-party candidate-row artifacts are present in the named worktrees.

The correct next scientific object is therefore not another static proxy bake-off. It is a **crossed learner-state × candidate finite-update corpus**, with replay separated from candidate residual, whole-trajectory/state holdout, loss-only as a mandatory comparator, and exact abstention. The drafted V2 representation-transition protocol points in this direction; its direct predictor must pass before any EBM is justified.

## 1. Exact question and claim ladder

Let `D` be the incumbent data, `S` a candidate point/group/batch, `A` the learner, `O` the update operator, `C` the compute budget and RNG contract, `E` the evaluator, and `P` the target distribution. The operative value is

\[
\Delta_Q(S \mid D,A,O,C,E,P)
= Q(A_{O,C}(D \cup S);E,P)-Q(A_{O,C}(D);E,P).
\]

Deletion, replay, retention, and acquisition are distinct interventions:

\[
\Delta_{\mathrm{del}}(S)=Q(A(D))-Q(A(D\setminus S)),
\]

\[
\Delta_{\mathrm{replay}}(S)=Q(O(A(D),S))-Q(A(D)),
\]

and acquisition additionally compares the finite gain against collection and training cost. A result does not transfer between these estimands without a new bridge.

The claim ladder used here is:

- **P0 — instrument qualification.** Identity, evaluator, reset, optimizer, exposure, pairing, and resolution gates work.
- **P1 — selection utility.** A pre-update score chooses a fixed-budget subset that matches or beats random/full comparators after a specified update.
- **P2 — prospective signed acquisition value.** A frozen predictor estimates finite addition value on jointly unseen candidate and learner state, beats loss-only, and remains calibrated with exact-zero abstention.

P1 does not imply P2. The same CIFAR family supplies the cleanest demonstration: selection is positive while exact source×query value prediction with four pair features is null (`p=0.50957`).

## 2. Scope and frozen provenance

### 2.1 Live worktree cut

The direct source cut is `2026-09-03T09:23:42Z`.

| Alias | Repository | Branch | HEAD | Indexed files | Python modules | Parsed JSON | Working state |
|---|---|---|---|---:|---:|---:|---|
| `R` | `/Users/jonathangorbachev/dev/9d-learnability-research` | `main` | `c2e1172e4f779e9100c96e3548de76311abd65e2` | 1,080 | 369 | 288 | 1,078 tracked; 2 untracked capture producers |
| `I` | `/Users/jonathangorbachev/dev/9d-learnability-integration` | `jonat-2` | `28e221324ff96bf2d215a3bf9dacd77c4051ee0b` | 1,159 | 362 | 347 | 1,060 tracked; 99 untracked, including acquisition V1–V2.2 |
| `T` | `/Users/jonathangorbachev/dev/9d-learnability-robotwin` | `jonat-robotwin` | `f59b37fab3f4fe3700c9cfe7c44541090cfcdfbf` | 762 | 276 | 195 | 691 tracked; 71 untracked; active backend modified |
| **Total** |  |  |  | **3,001** | **1,007** | **830** | count is file references, not independent evidence |

A verdict-only extension was captured from tmux pane `cl` at `2026-09-03T17:15:22Z` (`10:15:22 PDT`) and traced to the sealed Modal artifacts for E09/E10. It updates those empirical statuses and the next action; it does not regenerate or silently broaden the repository manifests above. A corrective lineage re-audit at `2026-09-03T17:54:25Z` then read the complete `pi05_rmbench.md`, traced every `rf_flev_lo` implementation and use, inspected the pre-result Git parent, recovered the omitted 81,489-byte TOWA score file from Modal read-only, and compared TOWA, E09, E10, and confirmation contracts field by field.

At the first extension, 79 of the original 80 primary-source paths still matched their original-cut bytes. The expected exception is `T/tools/toolkit/backends/pi05_closed_loop_modal.py`: active confirmation implementation changed it from frozen hash `55dc7f32…d3111`. The corrective audit adds seven `R` files that should have been first-class sources from the beginning; 86 of the corrected 87-file ledger match cut bytes, with the same backend as the sole expected drift. The §13 backend row deliberately retains the original-cut hash; later identities are separately receipted in §12.

The scan included tracked and untracked source/results and skipped credential-bearing contents. In particular, `I/vit_representation_cifar10/.env` was neither opened nor copied.

Eighty-seven selected primary claim-bearing files are traced from question/protocol through producer/result/verifier. All 87 existed at the original cut. The prior 80-file reduction was incomplete because it cited the TOWA result JSONs without elevating `pi05_rmbench.md`, the pre-run Tier-1 plan, or the five files that define feature extraction, value labels, selection, execution, and statistics. The later advisor-ledger counterexample proves that 87 is still not the full candidate denominator; it is retained only as the exact selected-source ledger behind the current source-specific claims.

### 2.2 External literature

The external field is already normalized in [[SYN-LEARNABILITY-PIPELINE-LAYER-MAP-20260902|the 137-entry learnability pipeline layer map]]. It links 137 literature/source entries to 130 canonical paper notes and separates metadata, abstract, and full-text evidence depth. That map is the external-method component of this aggregate; it is not duplicated here.

### 2.3 Exact-byte and semantic deduplication

Raw overlap is large:

- `R ↔ I`: 311 shared content hashes; 71 claim-bearing hash groups.
- `R ↔ T`: 311 shared content hashes; 71 claim-bearing hash groups.
- `I ↔ T`: 601 shared content hashes; 118 claim-bearing hash groups.

Four semantic lineages account for much of the apparent result volume:

1. **CIFAR-10 ViT V1.** Seventeen local artifacts consume checkpoint `02c7b70d971003dbb20456b6eda2d1818fa1107f8d58388a9364a3679846f431`. Representation audit, one-datapoint prediction, inverse design, and parts of next-collection are derivative analyses, not four independent trained-model replications.
2. **RoboMIND wide capture.** Seven result files consume capture `dab11698c54dcccd394251d6391537a325ec01fe1f55a16f82c2a15d38501517`: value model, BIF, BIF-query, group analysis, group interactions, split robustness, and one model-free capability record. They ask distinct questions over one representation/evaluator substrate.
3. **RoboTwin 21-cell matrix.** Layer-1, selector, Layer-2, mechanism, and query-conditioned analyses reuse target table `6c180c91708094d16a1ceabc8ef2827e1fbae22c4883284a69242504a6e21cb0`. There are 21 outcome cells but only six distinct dropped-group feature vectors.
4. **RoboMimic Tier-1.** `tier1_realfeat_v2_result.json`, `tier1_robustness_result.json`, and `tier1_ab_result.json` share datasets, policy family, and several arms. Robustness rows extend rather than independently replicate the original 14-arm bake-off.

Exact-byte equality establishes shared lineage, not copy direction or scientific dependence. The clusters above use IDs, checkpoint/capture hashes, target-table hashes, and reused arm names in addition to byte equality.

### 2.4 Subagent review boundary

Three broad repository workers each hit the 600-second ceiling after 33, 50, and 36 tool calls. They produced no final summaries or verdicts. Their partial retrieval logs were treated only as navigation candidates; every claim used here was re-opened in the original source by the primary audit. Three narrower, verdict-only fact checks were then dispatched against the finished A/B, C/D, and E ledgers. They also hit the 600-second ceiling, after 23, 31, and 50 tool calls respectively, and produced no final summaries or verdicts. No subagent review is therefore promoted as completed independent verification; these attempts are provenance metadata, not evidence for any scientific claim.

## 3. Evidence-status rules

Every family below has one status:

- **Claim-eligible positive:** executed, valid, and supports its bounded claim.
- **Claim-eligible negative:** executed, valid, and fails a declared scientific gate.
- **Descriptive:** executed but retrospective, underpowered, or outside the target estimand.
- **Mechanical only:** verifies reachability, identity, parity, or infrastructure—not a scientific value claim.
- **Blocked:** stopped before the relevant outcome.
- **Invalid:** outcomes may exist, but custody/instrument/protocol defects permanently bar the scientific claim.
- **Active:** sealed or running without a terminal outcome.
- **Proposed:** design/code exists without qualifying execution.
- **Superseded:** retained for provenance but replaced by a corrected attempt.

A recomputation verifier proves internal receipt consistency. It does not repair a semantically wrong instrument. This distinction matters for V2.2 below.

## 4. Target pipeline versus current pipeline

### 4.1 Target lab loop

```text
L0 identity + integrity + evaluator qualification + resolution/power
    ↓
L3 stratified exact finite interventions across the full score range
    ↓ labels
L1/L2 feature table: loss, gradients, influence, state, relations, groups
    ↓
learner-state × candidate × operator value model
    ↓ calibrated signed intervals + collect_nothing
set optimiser: predicted value + coverage − redundancy + interactions − cost
    ↓
matched downstream confirmation / aeSFT-style sequential certification
    ↓
receipts flow back as new labels; confirmation remains protected
```

### 4.2 Current implementation

| Component | Current state | Strongest evidence | Missing |
|---|---|---|---|
| Identity/provenance | Strong but fragmented | candidate IDs/hashes, role manifests, seals, volume receipts | Important acquisition/RoboTwin families remain untracked; no single experiment registry |
| Integrity/data-only gates | Implemented | complete-demo validation, anomaly and coverage tools | Natural-failure detection is near chance; no universal quality score |
| Evaluator qualification | Implemented and repeatedly useful | RoboTwin oracle-substrate; ManiSkill fail-closed gates | Power and pairing are not consistently sufficient after qualification |
| Model-conditioned features | Broad implementation | loss, EL2N, gradient cosine, leverage, BIF, state and pair geometry | No feature law survives across substrates/states |
| Exact finite truth | Strong at convex/frozen seams | exact ridge deletion/addition; matched ViT updates | Full-policy per-demo addition value with rollout is absent |
| Learned value predictor | Partial | local one-state representation predictor; RoboMIND group model | Jointly unseen learner-state×candidate P2 is absent |
| Interactions/query structure | Implemented retrospectively | 120×30 BIF query, group model, 3,600 CIFAR cells | No calibrated prospective relation model; no confirmed pair |
| Set selection | Implemented | deterministic selectors and subset manifests | TOWA score bytes/subset IDs were not committed; polarity calibration used same-task labels; no transferable L3 law |
| Closed-loop update/eval | Implemented for several backends | RoboMimic, ManiSkill, RoboTwin; E10 has terminal polarity outcomes | Expensive; E10 has one training seed and unresolved random superiority; confirmation measures training seeds against one fixed random subset, not random-subset variance |
| Feedback loop | Conceptually specified | exact labels feed isolated analyses | No durable cross-experiment learner that updates from receipts |
| External methods | Adapter layer only | SIEVE/DemInf/epiplexity/CUPID/ATHENA modules and schemas | No accepted first-party method artifacts or fair matched bake-off |
| Curriculum/order | Mostly absent | checkpoint/state analyses | Order-headroom test and adaptive schedule are not executed |
| Data/model/evaluator diagnosis | Partial | evaluator gates and one RoboTwin oracle probe | No full scaling probe or joint responsibility decomposition |

## 5. Canonical program-family ledger

These 57 rows are aggregation units, not independent studies. A family may contain thousands of runs, many dependent cells, or only a blocked protocol.

### 5.1 Inherited geometry, scaling, memory, and action lineage

| ID | Family | Role | Result | Status and boundary |
|---|---|---|---|---|
| A01 | Spectral alignment | L1/L2 mechanism | 27/27 bundled claims verify; curvature/gradient spectral transfer across CNN/ViT/transformer settings | Claim-eligible geometry; no data-value intervention |
| A02 | Kronecker spectral identity | L2 mechanism | 16/16 checks verify; MC correlations `0.919/0.815/0.853` across CNN/GPT-2/Mistral | Claim-eligible factorization; Stage-0 later shows K-FAC can fail influence ranking |
| A03 | Nonlinear KSI proof | Theory | all bundled Phase-0 checks verify; explicit `O(1/√d)` bridge | Theory/finite-width calibration; not point-value fidelity |
| A04 | Backward bottleneck | Theory/mechanism | verified low-rank compression on ResNet-18, ViT-Small, GPT-2 | Explains low-rank structure; does not identify valuable data |
| A05 | Spectral scaling law | Aggregate prediction | GPT-2 exponent prediction within about 5% in bundled verifier | Population learning curve, not finite candidate value |
| A06 | Cross-modality scaling | Aggregate prediction | 31/31 checks verify across code, weather, images, protein, DNA, chemistry | Cross-domain structural law; not model-relative datapoint transfer |
| A07 | Spectral PAC-Bayes | L0/generalization certificate | all checks verify; LLaMA-2-7B `r_eff=4,986`, non-vacuous bound | Post-hoc certificate, not derivative with respect to data |
| A08 | Spectral Newton | Optimizer research | manuscript/checkpoints only | Proposed/unfinished; no settled result |
| A09 | Field Guide memory/perception J-series | Representation operations | detection, reconstruction, temporal prediction, association, erasure across DINO/V-JEPA/language summaries | Historical source-summary; several raw Modal artifacts absent locally; not training-data value |
| A10 | V-JEPA 2-AC memory | Causal representation/action intervention | content-causal restoration on degraded within-episode plans; cross-episode transfer null | Bounded memory mechanism; not data addition/retraining |
| A11 | π0.5 RMBench memory | Causal input-memory intervention | one controlled scene: pooled `8/16` correct-region success versus `0/16` wrong/baseline; other apparent wins retract | Strong single-scene existence proof; not a broad class or training-data effect |
| A12 | LIBERO history-conditioned memory | Causal history/action intervention | real-retrieved override `23/29` versus floor `2/29`; difference `+0.724 [0.492,0.843]`; versus shuffled `+0.276 [0.031,0.480]` | Causal retrieval/consumption; correction memory is not a training subset value |
| A13 | FACT × GRIP spectral memory | Causal candidate-selection intervention | `7/20` full spectral versus `6/20` no-memory; all paired interval lower endpoints zero | Exploratory; frozen policy/no training; not population efficacy |
| A14 | EventVLA memory | Infrastructure/design | explicit memory seam identified | Proposed; no qualifying execution |

Primary archive map: `R/previous/field-guide/LEARNABILITY_INDEX.md`. Historical theory map: `R/previous/prior-results/INDEX.md`.

### 5.2 TOWA proof-of-life and RoboMimic

| ID | Family | Exact object | Result | Status and boundary |
|---|---|---|---|---|
| B01 | Stage-0 spectral influence gauntlet | synthetic group deletion/influence across ridge, logistic, MLP | G0/G1 pass; MLP KSI/KILL fail; influence-style ladder passes; sequential additivity fails | Mixed result; retires KSI-cheapness as universal valuation claim |
| B02 | CIFAR-10/ResNet-9 group truth and selection | fixed-compute group LOO plus subset retraining | class SNR `2.987`; envelope mean `+0.0107` vs random, minimum `+0.0022`; static features do not predict datamodel coefficients within budget | Claim-eligible P1; no P2 and no robust point law |
| B03 | Four-domain language proof-of-life | domain subset outcomes, 6-layer LM, fixed 4,000 steps | first/second-order datamodel `R²=0.607/0.858`, but no crossover and no robust selector | Claim-eligible negative for declared gate |
| B04 | Seven-domain “real” language proof-of-life | ArXiv/Books/C4/CommonCrawl/GitHub/StackExchange/Wikipedia subsets | datamodel `R²=0.689/0.908`; domain-balanced is best but final gate remains no-go | Claim-eligible negative; high in-distribution fit is not selection utility |
| B05 | RoboMimic Tier-1 curation | BC-RNN low-dimensional subset retraining and closed-loop success | Can 50% `rf_flev_lo=0.792` vs random `0.222`; Can 60% `0.825` vs `0.430`; high leverage at 60% `0.025` | Claim-eligible P1 discovery/within-task budget extension; 14-arm search, no immutable pre-outcome authorization, original proxy↔oracle gate failed, and declared two-task headline gate is unmet |
| B06 | `pi05_rmbench.md` 40-demo spectral assay | π0.5-base frozen `action_out_proj` exact ridge deletion/native loss on `observe_and_pickup/demo_clean` | oracle signal/noise ratio `0.421`; cheap-vs-retrain Spearman `−0.064`; one strong demo | Descriptive evaluator-resolution boundary for this last-layer-loss estimand; not full π0.5 training, closed-loop rollout value, or a universal leverage null |

For B05, repository `paired_z` is actually a sample-SD Student-t statistic and uses threshold `2.0` without a Student-t critical value. Direct recomputation of the flagship five paired deltas `[0.61,0.31,0.57,0.58,0.78]` gives mean `+0.57`, Student-t 95% interval `[0.3609,0.7791]`, two-sided `p=0.00163`; even a conservative 14-arm Bonferroni gives `p=0.02286`. The 60% extension gives `p=0.00975` unadjusted but `0.05850` under a six-arm Bonferroni. The flagship discovery is real; several `n=3` secondary “wins” do not inherit a 95% interpretation.

The exact TOWA `rf_flev_lo` contract is now first-class. A seed-1 full-pool Can BC-RNN anchor with zero closed-loop success emits the input to its last `nn.Linear` at every trajectory timestep; each demo is time-averaged, dead columns are removed, the `270×710` matrix is globally standardized, ridge leverage with `λ=0.01` is computed without PCA, and the lowest 135 demonstrations are retained. The omitted Modal score bytes were recovered read-only. Feature leverage ranges `0.91623…0.99629` with mean `0.97121`, population SD `0.01528`, and entropy effective rank `9.02`: less degenerate than E09, but still a `d/n=2.63` regularized hat matrix. The low/high ID hashes can now be reconstructed, but neither IDs nor hashes were stored in the committed result; the result names mutable HDF5 filter keys only.

TOWA's “certification” must be demoted. The pre-result Tier-1 plan declared `|Spearman(proxy, exact oracle)| ≥ 0.4` and required a headline survivor on at least two independent tasks. Feature leverage reaches only `|ρ|=0.0977` against the stored deletion target, and Lift did not supply a second learnable selector task. Worse, `certification_loo_value` is not 270 exact per-demo deletions: `rm_value.py` computes three leave-tier-out values, and `rm_remote.py` assigns every demo its tier's repeated value. The alternate `ρ=−0.278` polarity cue is against same-task proficiency ordinal labels. The score itself is label-free; polarity calibration was not. Code, all 14 arms, result, and victory prose first appear together in commit `c2e1172`; no immutable pre-outcome authorization was found. B05 is therefore strong discovery plus same-task budget robustness, not “certified first, confirmed second.”

The post-cut `T/research/SELECTION_NOT_PREDICTION.md` is useful as a hypothesis note but is not accepted as primary adjudication. Its phrase “true per-demo LOO value” is contradicted by `rm_value.py`/`rm_remote.py`, and its statement that TOWA leverage was “computed correctly” omits the uncommitted score/subset custody and near-saturated `d>n` geometry. Its selection-versus-prediction distinction survives; those stronger provenance/mechanism claims do not.

`pi05_rmbench.md` asks a different question. It measures exact individual-demo deletion under a frozen quadratic `action_out_proj` refit on 40 clean demonstrations and scores held-out flow-matching loss; E09/E10 train a full π0.5 VLA on 150-demo subsets and score closed-loop success. Its earned stop rule is not “leverage can never select data.” It is: do not repeat this clean last-layer-loss capture, because the oracle is below the noise floor (`0.421`), cheap and exact refits disagree (`ρ=−0.064`), and feature leverage cannot observe target/action corruption. Move to closed-loop success, a different checkpoint/data regime, or group value. E09/E10 obey that endpoint change, so neither negates the other and their numbers must not be pooled.

### 5.3 CIFAR/Fashion/KMNIST ViT families

| ID | Family | Exact object | Result | Status and boundary |
|---|---|---|---|---|
| C01 | ViT planted-corruption testbed | 15 mixed-source groups; frozen-head exact deletion plus final-block/head retraining | curated `0.874` vs random `0.814` and full `0.797`; arm/seed SNR `4.72` | Strong planted-control P1; receipt says SGD while executable/reproduction uses Adam |
| C02 | Fifteen-stage ViT representation audit | one 600-row historical model; descriptive and reversible post-encoder interventions | all stages complete; joint selected-atom ablation changes accuracy `−0.122` vs random controls `−0.0232…+0.0027` | Bounded causal representation evidence; explicitly no value predictor |
| C03 | One-datapoint representation prediction | one candidate replaces one batch slot for one Adam update at seed9137/epoch6 | MLP test normalized RMSE `0.2336` vs class mean `0.5982`; effect-norm Spearman `0.987`; shuffle damages RMSE by 244.9% | Strong local upstream positive; one learner state, no separate protocol/model-seal verifier, not utility |
| C04 | Inverse representation design | choose candidate transformation to target desired representation move | forward distance correlation `0.992`; E_F beats random but loses nearest-existing; joint EBM loses E_F | Claim-eligible negative: inverse recovery not earned |
| C05 | Prospective representation-change model | 18 fresh state×class batches; 36,000 sample rows and 180 batch rows | candidate ridge loses class mean at sample and batch level | Claim-eligible negative; no predictive evidence |
| C06 | Representation-transition EBM V1 | retrospective energy model over C05 corpus | optimized mode RMSE `0.9407` vs epoch×class mean `0.9399`; energy does not improve its proposal | Claim-eligible retrospective negative; `NO_ENERGY_DISCRIMINATION` |
| C07 | Prospective acquisition V1 | class-batch addition under finite frozen operator | terminal `ACQUISITION_GAIN_NOT_EARNED`; qualification misses required hit count | Valid bounded negative/abstention; no general impossibility claim |
| C08 | Prospective acquisition V2 | development/validation/confirmation addition | stored terminal `ABSTAIN_ALL` | Instrument-invalid: protected test opened early and calibration residuals reused; metrics cannot support P2 |
| C09 | Fashion-MNIST V2.1 | role-separated prospective acquisition attempts | three attempts fail receipt roles, local deserialization, and source-mount attestation | Permanently invalid; descriptive exact values only |
| C10 | KMNIST V2.2 | within-class candidate-arm acquisition | three attempts invalid; fourth stores `ACQUISITION_VALUE_NOT_EARNED` and recomputation verifier returns valid | **Instrument-invalid despite receipt consistency:** deficit `count_gap` sign contradicts its qualification semantics |
| C11 | CIFAR next collection | 64-image class acquisition, matched eight-step Adam continuation, multiple learner states | confirmation RMSE `0.01603` vs constant `0.01694`, Spearman `0.394`; current prediction `+0.00180`, lower bound `−0.03225`; action `COLLECT_NOTHING` | Valid ranking/abstention result; no signed P2 success and local replay needs original `/next` volume paths |
| C12 | CIFAR source×query pair features | 3,600 exact cells across 36 states; four pair/interference features | RMSE `0.1039` vs structure `0.1149`, but 100k block permutations give `p=0.50957` | Definitive negative for this four-feature family; not all model-aware estimators |
| C13 | `energy_transition.py` prototype | KMNIST MLP/EBM sketch | no durable result; test set enters learner-state/evaluation calculations; no custody barriers | Proposed prototype only; must not be cited as evidence |

#### V2.2 semantic instrument defect

The actual code at `I/vit_acquisition_v22/core.py` defines

```text
count_gap = incumbent_target_count − mean_class_count
```

so target underrepresentation is negative. `I/vit_acquisition_v22/run.py::_qualification` documents “count_gap is positive” and requires all twelve qualification episodes to be positive. A direct semantic probe against the live function returned:

```text
balanced_count_gap = 0.0
known_target_deficit_count_gap = -7.2
qualification_requires_positive = true
```

The protocol contains the same contradiction: it defines `count_gap` as target-minus-mean, then requires a planted target deficit to have the **largest** gap in 12/12 episodes. The existing suite checks role separation, determinism, shapes, and receipt recomputation but has no planted-deficit direction test. The fourth KMNIST receipt is therefore internally reproducible but scientifically invalid as a qualification run. Because outcomes are open, a correction requires new code identity, new role identities, a new run ID, and a fresh sealed attempt; it cannot relabel the old result.

### 5.4 Shared robotics benchmark families

| ID | Family | Exact object | Result | Status and boundary |
|---|---|---|---|---|
| D01 | Customer toolkit/closed-loop contracts | identity-bound packages, method adapters, selectors, matched arms, schemas | implementation and tests exist | Infrastructure only; no accepted SIEVE/DemInf/epiplexity/CUPID/ATHENA candidate rows in these worktrees |
| D02 | RoboMimic planted EL2N | transition-level membership in 15% Gaussian action-noise mixture | AUC `0.9999888 ± 0.0000066` over five seeds | Valid defect detector on deliberately bimodal planted corruption; not natural value |
| D03 | RoboMimic model-free bake-off | episode-level planted-noise detection | action isolation forest AUC `0.955`; state kNN `0.506`; VFD not evaluated | Valid triage comparison; unsigned and not training utility |
| D04 | ManiSkill-HAB competence/group truth | untouched π0.5 on official subtask environments | corrected run `0/924`; no measurable groups; powered matrix requires 65,565 rollouts at 3 seeds | Valid instrument/power failure; no group-value result |
| D05 | ManiSkill-HAB natural failures | dataset-authored terminal failure after prior success | pooled native EL2N AUC `0.4895`; all intervals span chance | Valid negative for these natural labels; not exact value |
| D06 | RoboMIND spectral 40-demo capture | fixed-head representation/native-loss LOO | residual effective rank `4.10`, value spread/noise ratio `14.46`; raw cosine correlation `0.321` | Descriptive exact convex-head result; separate from full-policy training |
| D07 | RoboMIND wide value model | 120 train/30 heldout demos, 15 tasks, exact convex-head complete-demo deletion | predictor RMSE gain `3.82%`, Spearman `0.262`, but all 120 intervals unresolved | Valid aggregate predictor plus universal abstention; no per-demo claim |
| D08 | RoboMIND BIF/pLLC | Gibbs-response approximations against exact convex-head deletion | BIF `ρ=0.117`, CI crosses zero; pLLC `ρ=−0.191` and worsens RMSE | Valid bounded negative; re-test only when the nonconvex backbone makes approximation necessary |
| D09 | RoboMIND query/segment BIF | exact 120×30 demo-query and 120×5×30 segment-query deletion | task-level signal; within-pair `ρ=0.070`; top bin `23.36%` vs 20% | Valid negative for operational subepisode gate |
| D10 | RoboMIND group analysis | task-stratified subset outcomes and exact whole-task removal | composition model RMSE gain `11.0%`; coefficient calibration `ρ=0.356`; five exact task effects resolve | Strong retrospective group-level evidence; fixed-head/native loss only |
| D11 | RoboMIND group interactions | 105 task pairs under complete-task subset design | pair model gain over main effects `0.060%`; zero familywise-confirmed pairs | Valid negative for confirmed pair claims |
| D12 | RoboMIND split robustness | 30 task-stratified random splits | point GradAlign collapses to mean `ρ=0.039`, interval crosses zero; group model mean `ρ=0.302`, 100% positive | Strong evidence to retire the per-demo survivor and keep group structure |
| D13 | Legacy π0.5 closed-loop selector pilot | end-to-end static subset selection, training, and RMBench evaluation | arms consumed only an early subset prefix; primary utility was `0.0` for every arm; only 4 rollout outcomes per budget/arm | Invalidated execution: `EVAL_INSTRUMENT_INVALID`, not evidence for or against selection |

### 5.5 RoboTwin full-policy and transfer families

| ID | Family | Exact object | Result | Status and boundary |
|---|---|---|---|---|
| E01 | Original task-disjoint group-truth design | requested unseen-task matrix | zero eligible disjoint tasks | Blocked/non-instantiable; no scientific outcome |
| E02 | Corrected 21-cell LOTO matrix | six source groups, four query tasks, mostly one training seed, 20 rollouts/cell | `Y_del` range `−0.45…+0.35`; only move_can_pot diagonal has 3 training seeds | Executed full-policy finite deletion; low effective N and shallow endpoint |
| E03 | RoboTwin Layer 1 | integrity/anomaly/coverage features against E02 | apparent `ρ≈−0.90` relations use only five groups; power requires about 14 groups even for `|ρ|=0.7` | Exploratory/low-power; no validated feature |
| E04 | Layer-1 selector regression | six distinct source feature vectors over 21 cells | RMSE `0.2128` loses mean `0.2113` and structural `0.1662`; all 21 abstain | Valid retrospective negative |
| E05 | Layer-2 selector regression | VLA/representation features plus Layer 1 | RMSE `0.1891`, beats mean by 10.5% but loses structural baseline by 13.8%; all abstain | Valid retrospective negative |
| E06 | Final-head mechanism analysis | outcome-blind representation/gradient geometry joined to E02 | no final-head conflict mechanism; primary ablation unexecuted | Retrospective negative; full-VLA causal claim blocked on data/approval |
| E07 | VLA depth trace | three predeclared depth relations versus structural baseline | depth RMSE `0.1347` vs structural `0.1278`; verdict null | Valid retrospective depth-relation negative |
| E08 | Query-conditioned selector | bounded relation features against E02 | relation RMSE `0.1464`; fails diagonal+query baseline `0.1278` and source permutation; all abstain | Retrospective lead only; prospective protocol is unexecuted and currently hash-stale |
| E09 | Raw feature-leverage family transfer | 300→150 within-task low/high/random; one π0.5 training seed and four queries | low `27/80`, high `25/80`, random `28/80`; low-minus-high task signs `0/+4/−4/+2` successes | Completed descriptive saturated-selector null; family/sign came from TOWA, but feature sampling, task partition, learner, and comparator already differed |
| E10 | PCA-20 leverage adapted descendant | complementary 25/task low/high; keep-low family/sign with post-E09 within-task PCA-20 adaptation; one seed, 5,000 updates, same 20 scenarios/query | low `35/80`, high `18/80`, random `28/80`; low-minus-high `+21.25` pp with positive signs on all four queries | Prospectively valid positive child-polarity screen; not literal `rf_flev_lo` replication; matched-scenario exact `p=0.00333`; low-minus-random `+8.75` pp is unresolved and learner-seed uncertainty is unmeasured |
| E11 | RoboTwin oracle-substrate probe | public RoboTwin-fine-tuned π0.5 on `click_alarmclock` in the project harness | first-party status ledger reports `5/6` success | L0 competence/evaluator evidence at source-summary depth; primary receipt is absent from the three named worktrees |

E02 includes a load-bearing qualification history rather than independent value replications. With `train_expert_only=true` (the VLM frozen), every task column remained at `0–1/20`; the working recipe set `train_expert_only=false`, trained 3,730,962,464 parameters for 5,000 updates, and brought four of six tasks into the measurable band. The first OpenPI exporter also wrote a stale `lm_head` alias instead of the trained `embed_tokens` bytes; corrected export receipts supersede it. A later `6/20` spot-check threshold was mis-specified against a point estimate after `5/20` had been observed and was amended back to the sealed `4/20` measurable-band rule. These are evaluator/training/export corrections, not evidence that a selector worked.

PCA-20 pre-outcome diagnostics are interpretable: per-task score SD `0.100–0.128`, Spearman against saturated parent `0.669–0.832`, global `0.518`, low/high overlap zero, exact 25 demonstrations per task. PCA-low preserves exactly `120/150` raw-low IDs, and PCA-high preserves `120/150` raw-high IDs. The projection changes the design from an inconsistent `+2.5` pp raw-leverage contrast to a consistent `+21.25` pp polarity contrast. It was selected after the raw parent null and saturation diagnosis, but sealed before E10 training or rollout outcomes; E10 is therefore prospective for the adapted child, not an untouched replication.

The exact-method crosswalk forbids the shorthand “`rf_flev_lo` replicated.” TOWA uses a RoboMimic BC-RNN, every timestep of each Can trajectory, one global `270×710` matrix, no projection, a 50% subset, retraining from scratch, and a different random subset for each training seed. E10 uses π0.5, one midpoint observation and 50 action-chunk hidden states per demo, six separate `50×1024` matrices, rank-20 projection, 25 demos per task pooled across six tasks, full-VLM fine-tuning, and one fixed random subset. What transfers is the **feature-typicality family and keep-low hypothesis**, after adaptation—not the original estimator identity.

E10 is evidence that non-saturated projected geometry ranks the two subset extremes on this learner/substrate. The exact scenario-level McNemar result (`p=0.00333`) is conditional on one trained policy per arm; treating the four task contrasts as the independent unit gives Student-t `p=0.08231` and 95% interval `[−0.0504,0.4754]`. It does **not** prove the pane's proposed mode-reduction mechanism: neither TOWA nor E10 measures behavior-mode labels, causally varies mode count, or ablates the proposed representation channel. With one training seed, E10 still cannot separate subset quality from policy-training luck. Reusing one fixed random subset across confirmation training seeds will measure learner-seed variation against that draw; it will not measure random-subset variance.

## 6. Cross-substrate result matrix

| Substrate | Exact finite target | Best positive | Best negative/limit | P1 | P2 |
|---|---|---|---|---|---|
| Synthetic ridge/logistic/MLP | deletion/influence | exact linear/logistic agreement | K-FAC fidelity and sequential additivity fail on MLP | partial | no |
| CIFAR-10 ResNet-9 | group deletion/subset training | budget envelope beats random | static measures do not predict datamodel coefficients | **yes** | no |
| Language 4/7 domains | subset heldout BPC | high subset-fit R² | no crossover/robust selection gate | no | no |
| CIFAR-10 ViT planted | group deletion/subset retraining | curated beats random/full | only planted corruption; optimizer metadata inconsistency | **yes** | no |
| CIFAR-10 ViT representation | one-point/state transitions | one-state candidate effect is predictable | multi-state candidate predictor and inverse design fail | n/a | representation only |
| CIFAR-10 next collection | finite class-batch addition | ranking beats constant; correct abstention | sign precision/recall zero; current lower bound negative | no action | no |
| Fashion/KMNIST acquisition | finite group addition | descriptive exact values | invalid custody/instrument, including count-gap direction | no | no |
| RoboMimic BC-RNN | subset retraining/rollout | Can low-leverage and quality/easy selectors beat random | 14-arm one-task discovery; original oracle gate and two-task headline gate fail; score/subset receipt not self-contained | **yes, bounded discovery** | no |
| ManiSkill-HAB π0.5 | intended subset retraining/rollout | none | evaluator floor and prohibitive power | no | no |
| RoboMIND π0.5 frozen head | exact deletion/native loss | group composition survives | every point unresolved; BIF/pairs/segments fail | group-retrospective | no |
| RoboTwin π0.5 full policy | task-group deletion and subset retraining/rollout | exact signed cells plus prospective PCA-20 low/high polarity | adapted rather than exact TOWA method; E10 one seed; random gain and random-subset variance unresolved; no value predictor qualifies | polarity-only | no |
| V-JEPA/LIBERO/FACT memory | state/history intervention | several content-causal restorations | not data training interventions | n/a | n/a |

## 7. What the aggregate says scientifically

### 7.1 Selection is easier than value prediction

The strongest repeated pattern is not “features work” or “features fail.” It is:

- ranking/cutting can improve a downstream model without predicting each finite value accurately;
- aggregate group models can work while pointwise predictors fail;
- a candidate's representation movement can be predictable while its downstream utility is not;
- exact `collect_nothing` can beat every acquisition when all additions are harmful.

A selector only needs useful order at one budget. P2 needs signed magnitude, uncertainty, selection-aware calibration, and a correct zero action across states. These are different statistical tasks.

### 7.2 Static score universality is falsified

- EL2N/action anomaly nearly perfectly detects planted Gaussian noise but is chance on natural robot failure.
- Easy/low-loss wins at low CIFAR budgets; hard/high-loss wins later.
- Low feature leverage is a strong post-hoc winner on RoboMimic Can; raw leverage saturates and fails on RoboTwin, while an adapted within-task PCA-20 descendant supplies a prospectively frozen low-over-high polarity signal.
- GradAlign appears at `ρ=0.298` on one RoboMIND split and collapses under repeated splits.
- Four CIFAR pair features improve point RMSE but fail the source-block permutation null.

The right function must condition on learner state, candidate, operator/history, target query/distribution, and budget. Static data-only scores remain constraints or baselines.

### 7.3 Group structure and projected set geometry are the surviving leads

RoboMIND's group composition model survives 30 split resamples; its pointwise GradAlign does not. E10 adds a different survivor: a hypothesis descended from RoboMimic's low-feature-leverage winner, but changed by a post-parent within-task PCA-20 projection, remains positive as a whole-set low/high intervention on RoboTwin. Calling that exact-method transfer would be false. It still does not predict point or group value, and one training seed prevents learner-level certification. RoboTwin has only six source groups, making a learned group law underidentified. The robotics program now has two separate leads—group-conditioned value models and projected set selection—and must not collapse them into one mechanism.

More demonstrations do help the PCA leverage estimator's `p≫n` geometry. They do not increase the independent sample size of a six-group value model.

### 7.4 Exact truth is plentiful at narrow seams and scarce where it matters commercially

The program can generate exact finite labels cheaply for convex heads and image classifiers. It cannot yet generate dense, powered, per-demo full-VLA rollout labels. This argues for a two-stage science program:

1. solve conditional prediction and calibration on cheap exact substrates;
2. spend full-policy rollouts only on prospectively frozen hypotheses whose expected effect exceeds a precomputed resolution floor.

### 7.5 EBM is not currently the missing component

Both representation-transition EBM variants fail their relevant direct baselines or energy-discrimination gate. The V2 protocol correctly makes EBM conditional on a direct predictor and evidence of conditional multimodality. Training a larger EBM before the direct state×candidate map is identified would add flexibility without adding information.

## 8. Code and provenance findings

### 8.1 Strong engineering assets

- Candidate-keyed joins and SHA-256 source bindings.
- Immutable seals, role manifests, custody barriers, and append-only invalidation.
- Exact frozen-head Woodbury/parity checks.
- Matched arm construction and stable tie-breaking.
- Explicit `collect_nothing` and abstention intervals.
- Exact Clopper-Pearson intervals in qualified robot gates.
- Separate producer/consumer method artifacts.
- Fail-closed evaluator, power, task-disjointness, and spend gates.
- Historical claim verifiers: all seven geometry/scaling suites executed here and exited zero.

### 8.2 Concrete implementation/provenance gaps

**Load-bearing meta-gap:** there is no denominator-bound prior-decision registry. The program had source manifests and an earlier advisor experiment ledger, but the aggregate selected evidence without classifying every prior plan/result/calculation/verdict. Therefore a clean hash audit could verify selected bytes while still missing decisions that should have changed experiment priority.

1. **V2.2 count-gap direction is wrong.** Receipt verification does not catch it.
2. **TOWA mislabels its value target.** `certification_loo_value` repeats one leave-tier-out value over every demo in that tier; it is not exact per-demo LOO. The original `|ρ|≥0.4` proxy↔oracle gate fails for feature leverage at `|ρ|=0.0977`.
3. **TOWA's prospective claim is not receipted.** Code, 14-arm outcomes, and victory prose land in one commit; no immutable pre-outcome authorization was found, and the declared two-independent-task headline gate is unmet.
4. **TOWA result custody is incomplete.** Per-demo score bytes and selected IDs/hashes are absent from Git; only mutable HDF5 filter-key names remain in the committed result. This audit recovered the score file from Modal, but recovery is not original custody.
5. **TOWA `paired_z` is misnamed and mis-thresholded.** It is a Student-t statistic, uses a z-like threshold, and lacks a standalone result verifier.
6. **E10 confirmation fixes only learner-seed variance.** Its random arm is one fixed subset across all seeds; multiple independently drawn random subsets are still required for comparator-selection variance.
7. **The ViT testbed optimizer identity conflicts.** Historical result metadata says SGD; executable/reproduction says Adam.
8. **The next-collection package is not locally self-contained.** Its verifier requires absolute `/next/...` volume files; the checked-in verification receipt passed at execution time, but this checkout cannot independently replay it.
9. **The integration `pyproject.toml` test group is incomplete.** Plain `uv run pytest` cannot import Pillow, Modal, jsonschema, Torch, or sklearn. The documented Conda interpreter passes all 439 tests.
10. **The RoboTwin backend is a monolith.** An unrelated active curator edit changes the whole-file hash and invalidates the separately sealed query-conditioned package. This is why two current tests fail closed.
11. **Most frontier result families are untracked.** Integration has 99 untracked files and RoboTwin 71; content hashes exist, but Git commit identity does not bind them.
12. **No global experiment registry exists.** Result identity, status, source hash, parent lineage, and claim ceiling must be reconstructed from directories and prose.
13. **Toolkit adapters lack accepted method artifacts.** Registry presence can be mistaken for executed method coverage.
14. **Several historical action results are summary-bound.** V-JEPA raw result JSONs live on old Modal volumes and are absent from this archive; local evidence depth is the source summary plus retained code.

### 8.3 Live verification results

- `I`: `439 passed` under `/Users/jonathangorbachev/miniconda3/bin/python`.
- `I`: plain declared `uv` test environment fails collection due missing test/runtime extras; after ephemeral Pillow/jsonschema/Modal, 428 pass and six remain blocked on Torch/sklearn.
- `T`: `351 passed, 2 failed`; both failures are the expected frozen query-package hash mismatch against the actively modified monolithic backend.
- At the corrective lineage audit, the expanded 87-source ledger has one expected live mismatch: the active RoboTwin backend versus its original-cut hash. The other 86 source paths match, including all seven restored TOWA/`pi05_rmbench` paths.
- `R`: seven historical `verify_claims.py` suites exited zero; no current TOWA pytest suite exists.
- `R`: direct re-analysis recovers the TOWA score range, reconstructs disjoint low/high ID hashes, recomputes proper Student-t intervals/p-values, and confirms the failed original proxy↔oracle and two-task gates. This is internal reconstruction, not independent replication.
- V2.2 result recomputation returns `valid=true`, then the independent semantic probe demonstrates the qualification-direction defect. The scientific status is invalid, not valid-negative.
- Local next-collection replay stops on missing `/next/vit_next_collection_cifar10/artifacts/features/seed9207_epoch1.json`; the checked-in execution-time verification receipt remains the authority.

## 9. Missing-cell matrix

| Gap | Existing nearest evidence | Why it is still open | Decisive next test |
|---|---|---|---|
| Joint unseen state×candidate finite value | C03 one-state positive; C05 multi-state negative | one varies candidate only; the other lacks enough candidate/state identification | crossed candidate reuse across whole learner trajectories with candidate residual separated from replay |
| Loss-only superiority | loss is a strong selector in CIFAR/RoboMimic | many learned models compare to mean/structure, not frozen loss-only under identical folds | mandatory loss-only predictor and selector in every development/confirmation split |
| Signed magnitude and exact zero | C11/D07/E04/E05 abstain | no positive calibrated P2 case | protected confirmation where predictor emits collect and `collect_nothing` actions under one rule |
| Selection-aware calibration | ordinary residual quantiles exist | choosing the maximum changes error distribution | calibrate the selected-action lower bound, not only per-row residuals |
| Addition rather than deletion/replay | ViT acquisition lanes exist but fail/invalid | robotics evidence is mostly deletion/subset selection | exact fresh-demo addition on a provably unseen incumbent/checkpoint |
| Interaction-aware value | D11 and C12 negative | insufficient independent groups or wrong feature family | crossed random-subset corpus with main+pair terms and whole-group uncertainty |
| Checkpoint indexing | C11/C05 vary states; RoboMIND is final-head | no predictor survives state holdout | early/mid/late states with whole-trajectory holdout and sign-flip reporting |
| Model/update-surface transfer | E10 prospectively tests an adapted descendant of the RoboMimic low-leverage hypothesis | polarity passed at one seed; estimator identity changed; random superiority, learner-seed robustness, and random-subset variance remain open | finish the sealed confirmation unchanged; then test frozen exact-method aliases, unseen tasks, and multiple random subset draws |
| Full-policy point value | E02 group outcomes | 20 rollouts and one seed are far below point resolution | power-qualified groups first; only descend to points if arithmetic permits |
| Query-conditioned “why” | D09/E08 | task structure but no episode-specific qualification | many independent source/query groups with disjoint scenarios and frozen relation law |
| Data vs model responsibility | one RoboTwin oracle-substrate probe | no shrunk/target/enlarged model factorial | three-arm full-data scaling probe before selling curation |
| Evaluator robustness | ManiSkill/RoboTwin failures | qualified nominal success may still memorize | same-prestate perturbation/generalization evaluator after nominal qualification |
| External-method benchmark | adapters only | no source-bound producer artifacts | choose a small comparator set and produce accepted artifacts before matched updates |
| Closed receipt feedback loop | isolated result analyses | no durable learner consumes receipts across projects | versioned evidence registry and model-training corpus with protected confirmation |

## 10. Provisional sequence blocked on prior-work recall

### 10.0 Clear the recall gate before new experimental spend

Do not use §§10.1–10.6 as authorization for a new run. First produce and verify:

1. a closed-world candidate manifest over all relevant plans, protocols, result/status files, calculations, verdicts, stop rules, synthesis/advisor artifacts, sessions, active runs, and remote-only receipts;
2. an alias/lineage table that joins renamed methods and distinctive metric/result fingerprints, not only exact filenames;
3. a chronology distinguishing pre-outcome commitments from retrospective calculations and explanations;
4. an `already answered / partially answered / unanswered / invalidated / active` matrix for every current or proposed experiment;
5. an avoidable-duplication ledger that identifies which work repeated known conclusions, which work answered a genuinely new incremental unknown, and which attribution remains unresolved;
6. a denominator-bound verification receipt showing every candidate has a disposition.

If any relevant candidate remains unclassified, retain `RECALL_GATE_BLOCKED`. The already-running E10 confirmation is outside this corrective action and was neither endorsed nor interrupted here.

### 10.1 Confirm, but do not reinterpret, the completed PCA-20 screen

E10 finished with terminal status `CURATOR_PCA20_POLARITY_SIGN_FLIP`. Its earned claim is that the prospectively frozen keep-low arm beats the keep-high falsifier across all four named queries at one training seed. Do not upgrade that to random superiority, learner-seed robustness, pointwise value prediction, or the pane's untested mode-collapse mechanism.

The separately sealed confirmation authorization binds source result `75df1055…9046f6f` and keeps two estimands distinct:

1. train low, high, and random at seeds `9138` and `9139`, then combine with seed `9137` as three paired learner-seed contrasts over the same 20 scenarios/query;
2. at seed `9137` only, extend low and random from 20 to 60 nested scenarios/query without retraining or resampling.

Do not pool those estimands. At the corrective re-audit, four local extension receipts were `BLOCKED_EVALUATION` before checkpoint load or rollout because the tier-1 optimization identity guard rejected the confirmation phase; the pane reports eight failed attempts preserved, the guard corrected and tested, and all eight cells relaunched. Five of six new trainings were running and one queued. No new confirmation outcome existed, so the blocked attempts are infrastructure history—not scientific nulls.

This confirmation holds one random subset fixed across training seeds. A pass would establish learner-seed robustness of low/high/random contrasts against that particular draw. It would not establish robustness to drawing the random comparator itself. Do not report “three-seed random superiority” without that qualifier.

### 10.2 Harden the measurement system before new scientific spend

No new cloud run should depend on the following until fixed and newly sealed:

1. reverse/rename V2.2 `count_gap` and add a known-deficit semantic test;
2. rotate V2.2 data identities, run ID, source image/app, and all protected roles;
3. replace `paired_z` with an explicit paired-t or declared paired bootstrap, use the correct small-N threshold, and add an independent Tier-1 verifier;
4. rename the TOWA target from per-demo LOO to repeated tier-deletion value, and forbid a “certified” status unless the original gate, direction, arm family, and timestamped authorization predate outcomes;
5. commit score bytes plus ordered selected demo IDs and content hashes; never rely on a mutable HDF5 filter-key name as subset custody;
6. version TOWA raw leverage, RoboTwin raw leverage, and RoboTwin PCA-20 as distinct method identities rather than one `rf_flev_lo` lineage;
7. split `pi05_closed_loop_modal.py` into experiment-versioned modules or hash the dedicated experiment module so unrelated additions do not stale sealed protocols;
8. make test dependencies reproducible from `pyproject.toml` and make independent verifiers path-remappable/self-contained;
9. bind current frontier artifacts to Git or a content-addressed immutable source receipt before publishing claims.

These are code/provenance changes and commits; they require an explicit implementation authorization separate from this read-only aggregate.

### 10.3 Run the smallest decisive P2 experiment on the cheap ViT substrate

Use `I/vit_representation_transition_ebm_cifar10/V2_DATA_GENERATION_PROTOCOL.md` as the conceptual contract, but obey its stop points:

1. verify four development trajectories for exact checkpoint/Adam/RNG reconstruction, CountSketch determinism, paired joins, and common-anchor repeatability;
2. generate development data with repeated candidate batches across multiple learner states and replay schedules;
3. predict `Y_z = R_treat − R_base` separately from `Y_replay = R_base − R_pre`;
4. hold out whole learner trajectories and candidate pools simultaneously;
5. compare against zero, epoch×class/composition mean, nearest state/candidate, standardized ridge, local-linear/Fisher response, and **loss-only**;
6. stop before calibration/confirmation if the direct model does not clear the 5% RMSE, whole-trajectory CI, and state/candidate shuffle gates;
7. consider an EBM only if the direct model passes and conditional multimodality is independently visible.

This directly tests the missing conditional map. Another static score sweep does not.

### 10.4 Convert RoboMimic P1 discovery into honest prospective transfer

First freeze distinct aliases for exact TOWA raw `rf_flev_lo`, RoboTwin raw within-task leverage, and RoboTwin within-task PCA-20 leverage. They are related hypotheses, not the same method. Do not reselect projection, rank, ridge, feature-time aggregation, partition, or polarity after opening outcomes. Evaluate each claimed transferable method unchanged on unseen tasks and, later, an unseen observation/policy class with:

- at least five paired training seeds;
- multiple independently seeded random subsets, crossed with training seeds rather than conflated with them;
- matched evaluation scenarios and at least 100 rollouts per flagship cell;
- Student-t/paired bootstrap reporting with the actual independent unit;
- random, high-polarity falsifier, full-data, and privileged quality controls;
- a predeclared criterion for method transfer rather than within-task rediscovery.

E10 now earns a one-seed prospective polarity signal for the PCA-20 child method. Its active three-seed/nested-scenario confirmation is the correct immediate bridge for that child, but even a pass is not random-subset replication, exact TOWA-method transfer, or the full five-seed contract above.

### 10.5 Rebuild robotics value around independent groups and power

Before another 21-cell regression:

1. increase independent source groups/tasks, not just demos per existing task;
2. measure training-seed variance on each primary query family;
3. compute required scenarios from the declared practical margin and familywise comparison count;
4. use exact task/group interventions first;
5. fit group and interaction models under source-group holdout;
6. only descend to per-demo or subepisode value where the resolution calculation says it is possible.

BIF/pLLC should be revisited only when the backbone/update surface is nonconvex and exact closed-form value is no longer available. At the convex head, exact truth dominates the approximation.

### 10.6 Make the product a diagnosis, not a selector

The customer-facing sequence should be:

```text
0 evaluator validity
1 oracle-substrate competence
2 data-effect resolution
3 shrunk / target / enlarged model scaling probe
4 value model + set selection
5 matched finite update and sequential certification
```

The output can then be “collect/curate,” “change the model/update budget,” “fix the evaluator,” or “unresolved.” A subset recommendation is one possible diagnosis, not the default.

## 11. Bottom line

The missing piece is no longer vague.

The program does **not** need more evidence that spectra exist, that data quality can matter, that curation can beat random somewhere, or that exact interventions can be measured. Those are established in bounded cells.

It needs one clean bridge:

> Given a legally pre-update learner state, candidate, history/operator, query distribution, and cost, predict the signed finite addition effect on a jointly unseen state×candidate pair; beat loss-only; calibrate the selected action; and abstain exactly when collection is not justified.

The strongest clue is now the combination of C03, D12, and E10: candidate-specific representation effects can be predictable locally; pointwise value signals collapse across states/splits while group structure survives; and projected set geometry can choose useful subset polarity without predicting item value. `pi05_rmbench.md` explains why those statements can coexist: a feature-side score cannot see target/action corruption, and a low-resolution last-layer loss oracle cannot adjudicate full-policy rollout selection. The next value model should therefore be **state-conditioned, candidate-conditioned, and group/relational**, trained from genuine exact finite labels—not repeated tier labels, a universal scalar, or an EBM-first system. In parallel, simple projected selectors deserve prospective confirmation under their exact identities rather than being relabeled as P2 or literal `rf_flev_lo` transfer.

## 12. Transient pane and active-run receipts

These files are non-durable local captures. They document the cut but are not repository evidence.

| Artifact | SHA-256 | Meaning |
|---|---|---|
| `/tmp/learnability-absolute-aggregate/research-manifest-current.json` | `85b976bfbe638eaade7bd561dfb17e73024d61b111aadfb8a546d604094ba2cd` | complete `R` Git-index/AST/JSON manifest |
| `/tmp/learnability-absolute-aggregate/integration-manifest-current.json` | `c36767a3c4fb0c6451bb3a8ec0b24441f9b017f13cd07131ddd2230a26144080` | complete `I` Git-index/AST/JSON manifest |
| `/tmp/learnability-absolute-aggregate/robotwin-manifest-current.json` | `e533e726edef4a3f700bbb036a32781f8fd5a7e68f384acdebc968bb15ab8a78` | complete `T` Git-index/AST/JSON manifest |
| `/tmp/learnability-absolute-aggregate/primary-artifacts.tsv` | `c409b29c1b77bdefd024e8f8b2467180f7d83b67a13a9c8594c3d5894fc2b01d` | superseded incomplete 80-row primary source reduction |
| `/tmp/learnability-absolute-aggregate/primary-artifacts-pi05-rf-flev-reaudit.tsv` | `f7707946d05eba718f11d305e8fa92fdb1f1a962857938bd2f7def6d2676db06` | corrected 87-row primary source reduction |
| `/tmp/learnability-absolute-aggregate/primary-artifacts-pi05-rf-flev-reaudit.verify.json` | `edc9804b5934a1862fe0a166d01c839249169205bdca25c4f09e44520bcae849` | 86 exact matches plus one expected backend drift to current hash `8a54d178…04ac5` |
| `/tmp/learnability-absolute-aggregate/RECALL_GATE_BLOCKED.json` | `81f46ad79a6318dd4b874db39a98322f4c3f69942a96a37be36a038ed1bd8625` | demonstrated completeness failure, counterexamples, impact, and exit criteria |
| `/tmp/pi05_rf_flev_lineage_audit.py` | `634b1e4daaba12ea6245eeee727a0aeb80ae5f494e403c847c952f1a8e73c150` | deterministic source/result/history comparison |
| `/tmp/pi05-rf-flev-lineage-audit.json` | `2ed4861c9d58a06f9eb9cee0448c968b6a2afe92ed356c38224acbf82680d113` | machine-readable corrected lineage verdict and statistics |
| `/tmp/towa-can-realfeat-current.json` | `e957702d666a0cd60a244e62ae44b9339d21d055bf570201abec763c5ad5dfbe` | 81,489-byte TOWA raw score artifact recovered read-only from Modal |
| `/tmp/curator-polarity.FGlhRu/subsets.json` | `6a680a43d32cacd3c98e3cb6d0a340b9b6f3bf6e588f9950cad7cb4cd0290af9` | E09 raw low/high/random subset identities and saturation ranges |
| `/tmp/cl-pi05-rfflev-reaudit.txt` | `df1a5fa94d719f493fa0b2e3bf0e6f912bda293bd636b85b563749c44a4bc60c` | full read-only `cl` capture for the corrective audit |
| `/tmp/learn-pi05-rfflev-reaudit.txt` | `46f9c5a20ab75f7d9827f1bbe670a80f706c1197b0b3a0c3939d7c226ab06504` | full read-only `learn` capture for confirmation status |
| `/tmp/aggregate-cl-final-meta.txt` | `866a8fa64ab348de7516d12f536fc4e7965cb98f64c85b6687c3e0342bccd4ce` | `cl` pane identity/time |
| `/tmp/aggregate-cl-final-pane.txt` | `f8e90d946aa3668fab6d03ae44fa04feb19089a6a46be1e7645ccf958495e87b` | final 400-line `cl` capture |
| `/tmp/aggregate-learn-final-meta.txt` | `084c15f8fb0761916d0b1d562de714937e7a40fa67f753783fb12f0ea1721bc9` | `learn` pane identity/time |
| `/tmp/aggregate-learn-final-pane.txt` | `a45b2f14df6c757166793a4dfa13332f46f8b580a6355784271fffe39f2014a0` | final 400-line `learn` capture |
| `/tmp/robotwin-pca20-curator-preflight/remote_subsets.json` | `b3ed5b201215c5e82f7a3edf575a89a5a3e88448ea40e8603dcd07b82ce2496a` | sealed PCA-20 subsets |
| `/tmp/robotwin-pca20-curator-preflight/remote_status.json` | `a4fec1fe057eb2512babfba2f861dcf79e55e1ef3afcf0bd4cf00be1b6425289` | seal/preflight status |
| `/tmp/robotwin-pca20-curator-preflight/low_training_status.json` | `6ad6bd788eefed1e07040834f07c23d80cca106c4c4a2b5c389bf585cc6bf7e3` | low-arm running receipt at earlier cut |
| `/tmp/robotwin-pca20-curator-preflight/high_training_status.json` | `4b76707a00471f57ef5e5372f06e6e784e7a84062a4845b77801c849265bc155` | high-arm running receipt at earlier cut |
| `/tmp/curator-terminal.WEyzYV/curator_feat_leverage_low_within_task_150.json` | `70a7103330e773ba9fd82bc8bdf14032d337ec5f19bef0441f24ae87738f1847` | raw low arm, `7/20` |
| `/tmp/curator-terminal.WEyzYV/curator_feat_leverage_high_within_task_150.json` | `7e51064d3acdc80cc290c8656befa5bf2ab10dd2fd166d08d047b77cf0556481` | raw high arm, `7/20` |
| `/tmp/aggregate-cl-verdict-meta.txt` | `f7fcc512e676f8b05e4d6d0eeb2e9b681d302686c5f0d5ce7c346105ececcf76` | UTC/local identity for the verdict-extension capture |
| `/tmp/aggregate-cl-verdict-pane.txt` | `1e4494fdcff1f29fc42a247082b814cd457da09dd8d5c123942efdc8fe6f6218` | full 1,887-line `cl` history at the verdict-extension cut |
| `/tmp/robotwin-curator-raw-evals-manifest.tsv` | `8e4d39d1800621378acbab731e17a92be0709df19d754b035babc899da74dff5` | 12-cell raw-leverage low/high/random terminal manifest |
| `/tmp/robotwin-curator-pca20-authorization-current.json` | `4c7ae7f2a25c2ed5f0bb1eb600c680656abaa1741c36ab7b8ef5b4515c9f7e67` | pre-outcome E10 authorization and claim boundary |
| `/tmp/robotwin-curator-pca20-result-current.json` | `75df1055eceae063418f1d57cadfc23e5974a856804010a242b4582dc9046f6f` | terminal E10 result, 18,482 bytes |
| `/tmp/recompute_pca20_polarity_stats.py` | `ddc69a73bb89a5f5182220f6636cf2c1345d82f3904f3f42bb29a57c1dfdc3eb` | independent matched-scenario/task-level recomputation |
| `/tmp/recompute_pca20_polarity_stats.txt` | `2ba277f0ac6ecdce55014cdb9c0d197bfed7ae7a1081778bcbb0663a6528241e` | recomputed E10 contrast statistics |
| `/tmp/robotwin-curator-pca20-confirmation-authorization-current.json` | `fd355934e6cf4addf72ec908b1f8b850f5eee0f00df22a392b11caf190d0d40c` | sealed post-E10 confirmation authorization; no outcome at cut |
| `/tmp/robotwin-backend-cl-verdict-extension.sha256.txt` | `aeb7cd4c20520ba1cfbb500ffd64bf740aca89da564bb91af8d9765daa43b7a7` | current backend hash receipt: `738e7585…1a2897`, versus frozen-cut `55dc7f32…d3111` |

## 13. Primary source checksum ledger

The checksum appendix below contains the corrected 87 **selected** claim-bearing files used directly in the source-specific portions of this synthesis. Paths are relative to aliases `R`, `I`, and `T` defined in §2.1. The seven restored TOWA/`pi05_rmbench` rows are explicitly included rather than hidden behind result prose. This is not a completeness denominator: the known advisor-ledger counterexamples in §0 are intentionally not papered over by another incremental row count.

| Repo | Relative path | Bytes | SHA-256 |
|---|---|---:|---|
| `R` | `previous/prior-results/INDEX.md` | 7,602 | `284d11e127cedb958e30a9db8824bb2ee3ba733a9fb7215b69e349992c76cb75` |
| `R` | `previous/prior-results/spectral_alignment/README.md` | 5,867 | `aa153fa2dec446ee226dd6f90faa73caf5a330f958f5792d24457a37e28d0abb` |
| `R` | `previous/prior-results/kronecker_spectral_identity/README.md` | 5,116 | `d02ebed9f4d146d7ad5296b9ec2120a6d9bd77a7e100f99592eaac527fef2b1a` |
| `R` | `previous/prior-results/ksi_nonlinear_proof/README.md` | 1,340 | `6d45c2c9923294afc03f097c1594670900d772b76138cf7e9d12986faa4ce659` |
| `R` | `previous/prior-results/backward_bottleneck/README.md` | 3,810 | `d57416371742cd9b53fd767a7e1f643b0a097d08ce36a05d4900bcd650badb36` |
| `R` | `previous/prior-results/scaling_law/README.md` | 3,085 | `659070fbd8307cf413b27aa0474816fc4f11f937706fa5268389f604fe41a4e3` |
| `R` | `previous/prior-results/cross_modality_scaling/README.md` | 6,724 | `2941e74072d815627d52dff98810408c05561da1aa0691871a02da6d70f79767` |
| `R` | `previous/prior-results/spectral_pac_bayes/README.md` | 9,243 | `5622b9aa2bfb389b35ffe70da5b920a35d11eacb53450c55c750470f015ca423` |
| `R` | `previous/field-guide/LEARNABILITY_INDEX.md` | 6,665 | `6ace5b8d09865e735f0b6153a670cbc97ea0990657a7475f02e70e717b8bf09e` |
| `R` | `previous/field-guide/action/vjepa2-ac/README.md` | 62,941 | `2db8d764ca1b4762f47a2321949aa47b093c03dd2555e5425f5653dc70613e39` |
| `R` | `previous/field-guide/action/pi05/STATUS.md` | 31,427 | `cb4595990133d70685ba96086bf2e7bf60f0132cdcbe2e7c497f6f25b80b1a44` |
| `R` | `previous/field-guide/action/libero/phase12_realjoin_prereg.md` | 13,029 | `e6c48bcdecabcde2f9743480e11dfe52be951da324855ed19f56b6a9a70179d1` |
| `R` | `previous/field-guide/action/fact/grip/README.md` | 16,656 | `25038e37d0994eb27f660f3e316c2c49d8350024538798dbb56b95684f16d0ab` |
| `R` | `workspaces/towa/plans/proof_of_life/results/vision/gates.json` | 7,504 | `a96eb3d476a6e307e6579aff2fa3633c3a0c7d0bddb61ed1d88dc36eff120e6f` |
| `R` | `workspaces/towa/plans/proof_of_life/results/vision/datamodel_gates.json` | 7,632 | `54517c570ce2fff2f748dd59bad46f8afa7e614ef335b476c073d3ed5a0e417b` |
| `R` | `workspaces/towa/plans/proof_of_life/results/vision/selection_sweep.json` | 7,711 | `09255803e14aee843f2e7b80dfc00358c65fba54aec999e3c197cf64f2263115` |
| `R` | `workspaces/towa/plans/proof_of_life/results/language/phase0_clean/phase0_gate.json` | 477 | `64c32008e94596c246a0fa93851689a8f4c79b3f63d1f4a5dfd0295097163789` |
| `R` | `workspaces/towa/plans/proof_of_life/results/language/phase0_clean/datamodel_gates.json` | 272 | `9953909507d61028759e03a68f363926c7b7e082054a1cabd1acbd3d04587a0b` |
| `R` | `workspaces/towa/plans/proof_of_life/results/language/phase0_real/phase0_gate.json` | 474 | `2eb432405a125ef86466853b76e57d8d69938d248426f718a47d96dc8a3f5f37` |
| `R` | `workspaces/towa/plans/proof_of_life/results/language/phase0_real/datamodel_gates.json` | 316 | `83654b4a644023047e78f09baea030babd5c437e3f7e65fb8a593fa24f28fd21` |
| `R` | `workspaces/towa/plans/pi05_rmbench/pi05_rmbench.md` | 15,887 | `c635c16d25eead031049276f4f708997d15482b61635fe4deeaedc1e8a4dab64` |
| `R` | `workspaces/towa/plans/robotics/docs/tier1_robomimic_plan.md` | 12,116 | `b59b6279d5976520699b267375df2229435c013cb4206f1a02f8111dfcc3ced1` |
| `R` | `workspaces/towa/plans/robotics/experiments/common/rm_features.py` | 13,184 | `0e615b4c1e539b4228995b78f7795467aaa2c0eb14ebe88fd36e9a354e7b2773` |
| `R` | `workspaces/towa/plans/robotics/experiments/common/rm_remote.py` | 56,648 | `b25141198006ce3c0867b92bdc2ead34a217b82145174f6e94bbb985c38eeafb` |
| `R` | `workspaces/towa/plans/robotics/experiments/common/rm_selectors.py` | 2,008 | `fa4ba98b7eb37c4f29ef801e39596ffbd6a09d92bc4ebd8f6bcd434b992d96b2` |
| `R` | `workspaces/towa/plans/robotics/experiments/common/rm_stats.py` | 1,900 | `9cb47ba3fe6abced031f6548fc0278f4f15395ea4e0c970c38eb10c7ca3da8b2` |
| `R` | `workspaces/towa/plans/robotics/experiments/common/rm_value.py` | 3,334 | `4a2293751b995d6093d70e76f299ba6f58195602f6701688c0b4748815080291` |
| `R` | `workspaces/towa/plans/robotics/results/tier1_ab_result.json` | 8,170 | `01e3e7cfaf9bb7c06db85073d3d1bbb4fbdc5c8ab1b5dfa3e9526bd12fcc4d2f` |
| `R` | `workspaces/towa/plans/robotics/results/tier1_realfeat_v2_result.json` | 341,312 | `07014dd386794b06603ad8ecdc6f50250776fa439152ddf3f3861d9ab5d06c11` |
| `R` | `workspaces/towa/plans/robotics/results/tier1_robustness_result.json` | 4,169 | `906fc2981757e5e517248cb9d6a7141a9597b3f3a44c2c1a623f776885440401` |
| `R` | `workspaces/towa/plans/robotics/results/tier1_lift_oracle.json` | 36,239 | `7156a506fadef4787be76cb7b0a4086f98065b370a5e69922315af05d8851fec` |
| `R` | `workspaces/towa/plans/pi05_rmbench/capture_observe_40.level1_compare.json` | 7,958 | `49bdd0afaa757b374242fc208cf13397105f974bd2b7a0667fe279c37300f265` |
| `I` | `full-toolkit.md` | 13,989 | `06882991d2703ef5961065f5f2e6d444ea0959b9ad30c5116386eb0b21433450` |
| `I` | `research/pipeline.md` | 26,220 | `dbe7f82e9eb2b6597d1fc00fbc2848108cf678b441851ec6b5347d3dbfaf00f8` |
| `I` | `research/pipeline-new.md` | 54,150 | `9f697da43297e65da68ffcd537336418a34228b90d528edfef293cde88bcd937` |
| `I` | `research/open-gaps-083126.md` | 49,174 | `afd272af5bcdb2c55d223c9b7dde33a9e724a8fbd70d2469bc6c4b403d487917` |
| `I` | `tools/toolkit/CLOSED_LOOP_SELECTOR_AUDIT.md` | 7,320 | `1a15b697c5f137782836da774d72c0726bba8a97e2ecbe7285156c43c20d25e4` |
| `I` | `towa/engine/results/stage0/summary/stage0_verdict.json` | 2,781 | `f3ac326ee67899587882c829957025032774c2d81fe8fffdc3bcd49a52409481` |
| `I` | `vit_testbed/result.json` | 15,088 | `f604205a1f70e47207fbe5175e1d9cbc1523498de21f6b7dda88a7f0d3ca60bb` |
| `I` | `benchmarks/held_out_loss_robomimic_real_v1/RESULT.json` | 2,531 | `f7f73b8c2c5f2e5bf4806be3bbc9b6de93ede83a8a89e6f70496ba329bde7076` |
| `I` | `benchmarks/robomimic_model_free_defect_bakeoff_v1/RESULT.json` | 7,599 | `639bfeedaa2341b954c5d07e0f435efeee20a0025550844ccf1f48935e9a9ff1` |
| `I` | `benchmarks/maniskill_hab_group_truth_v1/RESULT.json` | 61,662 | `51226733a811ca5c842be351a62262056e5cef1e0a5dd202b4843b4f25f5901d` |
| `I` | `benchmarks/maniskill_hab_group_truth_v1/ROLLOUT_POWER_GATE.json` | 5,072 | `3e11aaaf1471e1831074a0c949d4d352b26e49fad14de853ad74ecbc975bf95c` |
| `I` | `benchmarks/maniskill_hab_group_truth_v2_corrected/RESULT.json` | 286,798 | `c7d91c751be2e9d5222a21e544f99270b330c656dc923fcb57f5d578bd84b5ed` |
| `I` | `benchmarks/maniskill_hab_natural_corruption_v1/RESULT.json` | 20,487 | `fd4f70385938d6a6887866e0332576d18d24321109d45a9c485171cc1df97743` |
| `I` | `benchmarks/pi05_robomind_spectral_v1/RESULT.json` | 17,796 | `2ecd0a2819b3bbe5b5fb8c52b72ffdc67c2123b7f48c48a5135961e46a725264` |
| `I` | `benchmarks/pi05_robomind_value_model_wide_v1/RESULT.json` | 6,170 | `e053fd6fab4aeab2005e1a0cb52931387226a73f7ce7f1a1f24aedab946932e1` |
| `I` | `benchmarks/pi05_robomind_bif_wide_v1/RESULT.json` | 6,751 | `2e86e54f82273d5283c1724a713ea2a6ef685246268aac59573dc951c5838815` |
| `I` | `benchmarks/pi05_robomind_bif_query_wide_v1/RESULT.json` | 8,273 | `daa32775dc8dc26a6af0568357e5982ca77d0fdd8804e86f6a2f72707a1126f7` |
| `I` | `benchmarks/pi05_robomind_group_analysis_wide_v1/RESULT.json` | 6,261 | `1cacbc0eb54cc38fa8e8aaebd7b6b0c5c776c8238ca209e074e8e5e73ab6dcbf` |
| `I` | `benchmarks/pi05_robomind_group_interactions_wide_v1/RESULT.json` | 3,907 | `f4bef20a604b971424e67b1b9bcdc979c7ec8a6efc8ffb07db8cf9cbadb7d0bd` |
| `I` | `benchmarks/pi05_robomind_split_robustness_wide_v1/RESULT.json` | 3,090 | `4a005489a8f2297902e415ca998dcdc47643387e3f2cad88ef114885d2592830` |
| `I` | `vit_representation_cifar10/README.md` | 8,386 | `a70f77d46c7c442fd532b11cfcd5b56b9a04e8c9de06a8e5b03b0637e221d4c9` |
| `I` | `vit_representation_cifar10/artifacts/15_causal_interventions/stage_receipt.json` | 517 | `6521fe0dbe1c47423fd9dd2fc98822b500e658a243c423ff1fa3482f131be5bc` |
| `I` | `vit_datapoint_representation_cifar10/artifacts/result.json` | 14,221 | `521a60ce925902bb46e7e98eb1c3910b21f2167a90f2713e0d8c3a1ce96503db` |
| `I` | `vit_inverse_representation_design_cifar10/artifacts/result.json` | 6,783 | `573f9eadf1f2a17b17fdb43cf0df79b4dce2289956e7e16dc9da6f695b47b514` |
| `I` | `vit_representation_change_cifar10/artifacts/result.json` | 5,418 | `6b7c8173a7916cdff78dedce88242cc2fab8c346043ddb0c5117770311d10ed1` |
| `I` | `vit_representation_change_cifar10/artifacts/verification_receipt.json` | 781 | `c555269b565a6b617ddc84db92dacbc68fcdfb52e0f9daeabfdd9c2f20a1ab82` |
| `I` | `vit_representation_transition_ebm_cifar10/STATUS.md` | 4,430 | `bf2666985ab09c169695643d8a4ccc1cd4f1ab7c19e3bcbdbd5e38d751e87c6d` |
| `I` | `vit_representation_transition_ebm_cifar10/V2_DATA_GENERATION_PROTOCOL.md` | 18,028 | `f8bf14b13b955fafad27dea25283f734a0e2f5683aa77ec54e403aaeb455b8ef` |
| `I` | `vit_representation_transition_ebm_cifar10/artifacts/retrospective_result_redesign_quick4.json` | 1,416,694 | `c13f0bce5c7274ee9c32ee85fccf651f6104fbba1f77b1253bc3fd447794f6cd` |
| `I` | `vit_next_collection_cifar10/artifacts/result.json` | 44,784 | `5092b1a88726716638481a16e2ce3fe522ccfadad9827480f33dfe8aa8975d7f` |
| `I` | `vit_next_collection_cifar10/artifacts/verification_receipt.json` | 3,680 | `a4e57f06b4983d73ce3a4c117c135263375d5555cbec025e856fcb070bd8af83` |
| `I` | `vit_pair_features_cifar10/artifacts/RESULT.json` | 1,646 | `4f1696bbd6408bd9d60112b67585a4ed67f0ff4ef76bc374cdbad397466f7f74` |
| `I` | `vit_acquisition/result.json` | 172,094 | `99e85af442b3f156ddd75fd8b855780aef568308c27057c98a43ba17ebcfbd04` |
| `I` | `vit_acquisition_v2/ADJUDICATION.md` | 3,339 | `0004fbe3c115d1fc506652ea2cdd46aa9e8c799089eec4412924eb7a223edc14` |
| `I` | `vit_acquisition_v21/INVALID_RUN_95e88dcd517d.md` | 2,698 | `f35bb4d5d54d523a61f97d61c00ee8bc70a89c5f36acfc6bf1840135969010e4` |
| `I` | `vit_acquisition_v21/INVALID_RUN_6e745b50d668.md` | 2,867 | `87045e5647318a27e6c4d2e568ec0b891e7067479de1b71de44aa947e2d96fb0` |
| `I` | `vit_acquisition_v21/INVALID_RUN_9ce9ade832f9.md` | 3,339 | `092ecee33e141471618668352b5bb0710b183b1632dd76d97c36e2cfd928deb9` |
| `I` | `vit_acquisition_v22/LINEAGE.md` | 3,110 | `c0c79266136c5a26cce1606c1799a955647f7abed75d5ea531d56031f6007acf` |
| `I` | `vit_acquisition_v22/PROTOCOL.md` | 22,962 | `24121bb782588e20263c52cf708ea75fda3b9513e0ca88e340309ea0f07b64c3` |
| `I` | `vit_acquisition_v22/kmnist-v22-2b3ede77dcee-result.json` | 863 | `015d1597194e43df7792d86a7b493dce5739a9b5814d0c34cd163891f72745ce` |
| `I` | `vit_acquisition_v22/kmnist-v22-6746fdb7e0fc-result.json` | 769 | `b4867eb54cc8be9460403f96055aee0255af9449fd692eeffad3ecc9663e354f` |
| `I` | `vit_acquisition_v22/kmnist-v22-9469f72896d1-result.json` | 1,115 | `09c838332d393bcdc0c2dc102e65132c49456e54d525e2b860718c242acecc0d` |
| `I` | `vit_acquisition_v22/kmnist-v22-cfe0d2f2ee87-result.json` | 52,014 | `b43365e009173f2f4da316947a1f9144c7119b54d622cd464bceffd693607d1e` |
| `T` | `benchmarks/robotwin_group_truth_v1/CHECKPOINTS_README.md` | 6,074 | `2991edaf6f4b73ffa6d04b432f0254dc8059ad26d66b602485cdf0333fed0e87` |
| `T` | `benchmarks/robotwin_group_truth_v1/RESULT.json` | 7,047 | `f6da29f4d7823e010209484dc0d1a9f811a771dfd37658c0ff5d014c23b6dcd1` |
| `T` | `benchmarks/robotwin_group_truth_layer1_v1/RESULT.json` | 481,278 | `3a97a9c3e4312d362c48ab0a31d6835ae76fcf64ba4eb493b4ef3026097138f6` |
| `T` | `benchmarks/robotwin_group_truth_selector_v1/RESULT.json` | 70,867 | `3b3386a1dc25a474718295709c59386c5ddcce580ab7a6b210ebba50aa6a6a45` |
| `T` | `benchmarks/robotwin_group_truth_layer2_v1/RESULT.json` | 115,450 | `1e13fd1a0c4d31df6d6cff6391999c422f40e1d2cd7c6358ffd656ef88ba156f` |
| `T` | `benchmarks/robotwin_group_truth_layer2_mechanistic_v1/RESULT.json` | 25,551 | `a2db15fe4f4152b67bdb23f39ae4e6b9e24562aaf87bc01931dbf06b476f6ee4` |
| `T` | `benchmarks/robotwin_group_truth_layer2_mechanistic_v1/VLA_DEPTH_TRACE_RESULT_V4.json` | 13,236 | `b5831161a600d40dee26582a88c9144df4ff4457cfb5c75106d93af43dbeb09d` |
| `T` | `benchmarks/robotwin_query_conditioned_selector_v1/RETROSPECTIVE_RESULT.json` | 1,687,385 | `c685fea336c7f649be86e214f1975ddf1cc587e8db20f2f4ac6c75f957b404b2` |
| `T` | `benchmarks/robotwin_query_conditioned_selector_v1/AWAITING_SPEND_APPROVAL.json` | 4,608 | `6aa1ed4bc6c45ca6ffa022eb6a69397577d247c591b3b752010ddd68993fc4b8` |
| `T` | `tools/toolkit/robotwin_curator_polarity.py` | 14,502 | `623eee89fba9020fe5e7671b750fb30e2db47ee90146274b897fa9ef43d5e6dd` |
| `T` | `tools/toolkit/backends/pi05_closed_loop_modal.py` | 1,704,965 | `55dc7f32db09ccf5591646162b529dce1ce2dfc79e0ecef997823ddb1a7d3111` |
| `T` | `tests/tools/toolkit/test_robotwin_curator_polarity.py` | 4,247 | `512ec587413c65172dfe379e5f4d159bc08a6ae08defd0508cec5d51f2229939` |
