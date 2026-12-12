---
type: synthesis
status: retrieved-evidence-pattern
question: "Do arXiv:2505.21692, arXiv:2511.21056, and arXiv:2605.30651 support or alter the verdict that a design-partner data-curriculum system must be task-, model-state-, history-, and intervention-conditioned rather than a universal static score?"
updated: 2026-09-04
created_from_corpus: corpus-7ca780b83ff718e813410163
experiment_sources: ["/Users/jonathangorbachev/dev/9d-learnability-integration/vit_testbed/result.json", "/Users/jonathangorbachev/dev/9d-learnability-research/workspaces/towa/plans/proof_of_life/results/vision/datamodel_gates.json", "/Users/jonathangorbachev/dev/9d-learnability-research/workspaces/towa/plans/proof_of_life/results/vision/selection_sweep.json", "/Users/jonathangorbachev/dev/9d-learnability-research/workspaces/towa/plans/robotics/results/tier1_realfeat_v2_result.json", "/Users/jonathangorbachev/dev/9d-learnability-robotwin/benchmarks/pi05_robomind_value_model_wide_v1/RESULT.json", "/Users/jonathangorbachev/dev/9d-learnability-robotwin/benchmarks/pi05_robomind_bif_wide_v1/RESULT.json", "/Users/jonathangorbachev/dev/9d-learnability-robotwin/benchmarks/pi05_robomind_bif_query_wide_v1/RESULT.json", "/Users/jonathangorbachev/dev/9d-learnability-integration/vit_group_count_cifar100/artifacts/RESULT.json", "/Users/jonathangorbachev/dev/9d-learnability-integration/vit_headroom_cifar100/artifacts/RESULT.json", "/Users/jonathangorbachev/dev/9d-learnability-integration/vit_representation_transition_ebm_cifar10/artifacts/retrospective_result_redesign_quick4.json", "/Users/jonathangorbachev/dev/9d-learnability-robotwin/benchmarks/robotwin_query_conditioned_selector_v1/RETROSPECTIVE_RESULT.json", "/Users/jonathangorbachev/dev/9d-learnability-robotwin/benchmarks/robomimic_can_mh_datamodel_v1/GATE_TERMINAL.json", "/Users/jonathangorbachev/dev/9d-learnability-jonat/research/long_term/policy-embodiment-capability-and-finite-data-value.md", "/Users/jonathangorbachev/dev/9d-learnability-integration/research/pipeline-new.md"]
eligibility_rule: "Treat each paper as direct only for its exact theorem or reported LLM experiment. Treat all three as indirect for the full design-partner curriculum unless actor, intervention, comparator, endpoint, transfer unit, uncertainty contract, and adaptive regime match. Retain first-party results only for their exact frozen learner, representation, budget, target, verifier, and independent unit; generated-but-uncommitted returned-pane artifacts are descriptive or gate evidence until promoted through normal repository custody."
direct_studies: []
indirect_studies: ["PPR-ARXIV-2505.21692", "PPR-ARXIV-2511.21056", "PPR-ARXIV-2605.30651"]
excluded_studies: ["The linear-optimization paper's synthetic hiring illustration as empirical evidence for neural model training", "BDS/BMO's post-hoc simple-to-hard interpretation as a frozen prospective ordering result", "LARK's three decoding seeds as independent SFT replications", "Aliases and repository prose as independent studies"]
tags: [synthesis, learnability, data-curriculum, data-sufficiency, decision-geometry, bilevel-optimization, model-conditioned-selection]
---

# Task- and Model-Conditioned Data Selection and the 9D Data-Curriculum Verdict

## Target proposition

- **System/population:** an unseen design partner’s model checkpoint, optimizer state, training history, candidate dataset, and target distribution.
- **Intervention:** choose a subset or mixture plus weights, order, dose, augmentation, update operator, and stopping rule, with online revision as training state changes.
- **Comparator:** training on 100% of the eligible data under a fair matched-compute contract, plus random and strong static-selector baselines.
- **Outcome:** prospectively better target performance with calibrated uncertainty or `ABSTAIN`.
- **Exclusions:** a theorem about querying an unknown linear objective is not treated as evidence that a neural training curriculum works; a successful static arm does not establish transfer or dynamic control.

## Retrieval coverage

Evidence cut: [[Corpus Snapshot Receipt|`corpus-7ca780b83ff718e813410163`]]. All three papers were supplied directly after that source-corpus cut and are therefore curated as post-snapshot external records whose `created_from_corpus` identifies the evidence cut used for cross-reference, not prior presence in the source corpus.

Before their respective curation steps, exact searches for `2505.21692`, `2511.21056`, `2605.30651`, each full title, and author/method aliases returned:

- zero canonical records in `papers/`;
- zero occurrences in `.cache/paper-candidates.jsonl`;
- zero deterministic source-FTS hits;
- zero title/identifier hits across `papers/`, `claims/`, `experiments/`, and `syntheses/`.

The original arXiv records and full PDFs were reopened:

- `2505.21692v1` PDF SHA-256: `34a20c1781ca63846af1f12148733dd94cb5531c1230a8d1860b6757b2da898c`.
- `2511.21056v2` PDF SHA-256: `19869c26fdd6ed0a9691a4027be80585b05b0196f6501bfea79d6109a12f84dd`.
- `2605.30651v1` PDF SHA-256: `4983a99c0bf73069f3bf98cdd5faaec29514ed80a3a1735a2df9d90b78796db5`.

Prior-decision authority: [[SYN-LEARNABILITY-PRIOR-WORK-REGISTRY-20260903|the denominator-bound learnability prior-work registry]]. The prior conversational verdict is @session:default/20260903_172145_169e1b. No new experiment is proposed or authorized by this synthesis.

### Returned-pane extension

The complete retained scrollback of the explicitly authorized panes `learn:0.0` and `sol-1:0.0` was captured read-only after both workers returned. The capture SHA-256 values are `0fe6d2c77fc6e2ae9a2e3bbb3218902707aaef3a074f169d48eace7e498b7e02` and `914132ed680cef7cf169fd3b82dd043626310130dd518fd13a34f7a705ebd9b0`, respectively. The panes were not prompted, stopped, or otherwise manipulated.

- `learn` returned a completed RoboMimic Can-MH operator-versus-random resolvability gate. The durable terminal is `RESOLVABILITY_GATE_NOT_QUALIFIED`, with decision `STOP_BEFORE_SUBSET_CORPUS_AND_DATAMODEL_FIT`, in `robomimic_can_mh_datamodel_v1/GATE_TERMINAL.json`; the expensive 105-policy subset corpus was not launched.
- `sol-1` returned the CIFAR-100 feature-headroom assay. The durable terminal is `HEADROOM_TARGET_MISSED` in `vit_headroom_cifar100/artifacts/RESULT.json`; both descriptive legs were positive, but the frozen confirmatory headroom window was missed.

Both result families are post-registry generated work and remain untracked in their source worktrees at this evidence cut. They are included as direct first-party gate evidence with that custody limitation, not silently counted as committed replications. A fresh read-only `modal app list --json` check found all four named apps stopped with zero tasks.

## Eligible direct evidence

None for the full product proposition. The BDS/BMO and LARK papers do train learned models and supply partial empirical analogues, but neither evaluates a frozen controller on unseen partner/model/history units against compute-matched 100%-data training with calibrated abstention.

## Paper-specific findings

### Static decision sufficiency: arXiv:2505.21692

[[CLM-ARXIV-2505.21692-task-conditioned-sufficient-span]] binds the paper’s central theorem. In its linear setting, a fixed query set is sufficient exactly when its span contains every direction capable of crossing a reachable optimality boundary under the declared uncertainty set. Theorem 2 identifies those directions with the span of differences among reachable optimal solutions.

#### Set-level rather than intrinsic item value

The paper explicitly states that item informativeness is not intrinsic and focuses on joint dataset sufficiency. This supports the 9D separation between per-item diagnostics and a set optimizer. It does not prove a particular interaction model for learned systems.

#### Deliberately static regime

The paper contrasts itself with active learning and bandits and studies fixed, non-adaptive finite-sample query sets. Its theorem is therefore a special-case static-selection result, not support for the dynamic part of a curriculum controller.

### Online validation-conditioned curation: arXiv:2511.21056

[[CLM-ARXIV-2511.21056-dynamic-online-safety-loss]] binds the strongest dynamic result. For Llama-3-8B safety-aware SFT, BDS+BMO with online generation for the currently bottom-ranked 10% of questions reduced all four Table 3 losses relative to offline BDS; the reported differences were `-0.03`, `-0.23`, `-0.10`, and `-0.35`, with results averaged over four runs.

This is genuine partial external evidence for a controller layer: target validation data determine question weights, the current model regenerates responses, response weights adapt online, and the dynamic mask is recomputed during training. It does not establish policy transfer: the validation set, model, corpus, generation operator, and three-epoch LoRA contract remain fixed within each experiment. Online generation also adds compute, and no matched-FLOP 100%-data comparison is reported.

The paper's simple-to-hard interpretation is not elevated to a curriculum-ordering result. It is inferred after training from manually labelled examples and response length, which the authors describe as only a partial difficulty proxy.

### Anchor-time learnability selection: arXiv:2605.30651

[[CLM-ARXIV-2605.30651-lark-beats-listed-selectors]] binds the main LARK comparison. On a fixed pool of 5,000 NuminaMath questions with 33 correctness-verified trajectories per question, LARK exceeded the strongest listed selector in all six student-by-budget cells by `3.54` to `7.80` Acc@5 percentage points.

LARK is a stronger precedent for a model-conditioned proposal primitive than a representation-only score. It computes a student-specific local loss-decay signal at the current anchor, converts it into a forward-pass marginal score around uniform weighting, regularizes deviation from the full candidate distribution, and validates after full SFT. Its teacher-level utility diagnostic reports Pearson `r=0.69`, `p=0.018`, `n=11`.

The result remains one-shot and bounded. LARK fixes the SFT seed at 42, reports dispersion over decoding seeds only, assumes all candidate trajectories have correct final answers, does not train an all-33-trajectories comparator, and does not rescore as the student changes.

## Cross-reference to the 9D verdict

| Prior verdict component | Effect of the three papers | Judgment |
|---|---|---|
| Data value must be target/query conditioned | The LP theorem conditions sufficiency on decision geometry; BDS/BMO conditions weights on trusted validation data; LARK conditions scores on the student | Strengthens theoretically and empirically within bounded regimes |
| Selection is a set-level decision, not a sum of intrinsic point scores | The LP condition is on `span D`; BDS is bilevel; LARK derives a local marginal around the full distribution and jointly weights the selected support | Strengthens |
| Canonical features should preserve action-relevant directions, not merely global variance | Only directions that can change the reachable optimum must be observed | Adds a sharper compression criterion |
| `rf_flev_lo` is one bounded feature/policy primitive | The theorem supplies no low-leverage polarity; LARK supplies a stronger student-conditioned alternative precedent under a different actor and endpoint | Does not validate `rf_flev_lo`; raises the bar for model conditioning |
| Datamodels are local response surrogates rather than universal item values | BDS/BMO directly optimizes validation-aligned weights and LARK validates a local proxy, but neither demonstrates datamodel transport | Compatible; distinct response mechanisms |
| A scalable product needs checkpoint, optimizer, history, and transition state | LARK uses the anchor checkpoint; BDS/BMO updates weights and responses during training; neither transfers a frozen transition model across histories | Partially addressed externally |
| Curriculum requires order, allocation, adaptation, and stopping | BDS/BMO demonstrates adaptive weighting/regeneration and LARK demonstrates support/weight selection; neither controls global order, optimizer, or stopping | Partial, not complete |
| Uncertainty must include training variation and allow abstention | BDS/BMO reports four-run averages; LARK fixes the SFT seed; neither calibrates an abstention action | Still missing |
| Product proof requires prospective held-partner matched-compute outcomes | Neither paper provides the full comparator and transfer contract | Unchanged: unsupported |

## Indirect mechanistic evidence

The useful architectural translation is an **action-sufficient state representation**. If `s` is the full learner/data state and `φ(s)` is stored telemetry, a curriculum analogue would require that states collapsed by `φ` never require different optimal data actions under the declared uncertainty and budget. Symbolically, as a proposed 9D criterion rather than a theorem from the paper:

`φ(s)=φ(s')  ⇒  argmax_a U(a|s)=argmax_a U(a|s')`.

This clarifies why UMAP coordinates or top principal components alone are not canonical. Variance preservation is not decision sufficiency. Candidate telemetry should instead preserve source–target and model–data directions that can change the selected action. For a learned nonlinear transition system, however, the linear span theorem does not transfer without a new proof or empirical calibration.

The two newer papers supply complementary implementation precedents:

- **BDS/BMO informs the controller:** use target validation data to update weights, regenerate alternatives, and revisit low-ranked items online.
- **LARK informs candidate telemetry:** use the current model's local optimization signal, compare against the base data distribution, and couple selection with robust within-set weighting.

Neither mechanism is a complete transition surrogate. BDS/BMO optimizes inside one engagement; LARK uses one anchor. A design-partner system still needs a legally pre-outcome state/history representation, learned intervention response, transfer evaluation, uncertainty, and stopping.

## First-party evidence retained at its exact role

### Bounded selection utility is real

1. **Planted ViT/CIFAR-10 positive control:** `vit_testbed/result.json:29-132` computes frozen-head deletion truth and records brute-force parity error `1.55e-7`; `:500-605` records a three-seed 320-image curated arm at `0.874` accuracy versus matched random `0.814` and 600-image full data `0.79733`. The bridge's frozen-head ranking correlates `0.93214` with last-block-plus-head fine-tuning effects and has arm-effect/seed-noise ratio `4.7156` (`:507-515`). This is an intentionally planted-corruption control, not natural partner transfer.
2. **Natural CIFAR-10/ResNet-9 bounded positive:** `selection_sweep.json:315-362` records a robust envelope selector with mean gain `+0.0107` and minimum gain `+0.0022` over matched random across seven budgets. The winning rule changes by budget, while high leverage has mean `-0.0279` and minimum `-0.2028`; this supports conditional selection, not a universal polarity.
3. **RoboMimic Can static discovery:** `rm_features.py:43-155` replays a trained BC-RNN, captures the final-linear input, and time-averages learned features and last-layer gradients. `rm_value.py:20-43` computes regularized feature-space leverage, covariance spectrum, effective rank, and slope. `tier1_realfeat_v2_result.json`, SHA-256 `07014dd386794b06603ad8ecdc6f50250776fa439152ddf3f3861d9ab5d06c11`, records `rf_flev_lo` success `0.792` versus random `0.222` at 50% retained data over five paired seeds. The same result has `full_success=[0.0,0.0,0.0]`; this was a 14-arm, one-task discovery whose keep-low interpretation used same-task labels, not a sealed transferable product.
4. **RoboTwin PCA-20 transfer remains unresolved:** [[SYN-LEARNABILITY-PRIOR-WORK-REGISTRY-20260903]] binds the one-seed screen (`35/80` low, `18/80` high, `28/80` random) and its 38-job confirmation. The confirmation terminal is `CURATOR_PCA20_CONFIRMATION_NULL_OR_UNRESOLVED`: three-seed low-minus-high `+0.1125`, 95% t interval `[-0.1049,+0.3299]`; low-minus-random `+0.0292`, `[-0.1271,+0.1855]`. Thus the screen does not establish seed-robust transfer or superiority to random.

These positives establish **P1-style bounded subset utility**. They do not establish a frozen signed-value predictor, history-dependent curriculum, or held-partner product.

### Exact finite truth exists, but current predictors remain local and weak

1. **Subset datamodels can interpolate a frozen intervention distribution:** `datamodel_gates.json:18-48` records 5,200 CIFAR-10/ResNet-9 subset outcomes. First-order all-row/leave-one-out held-out `R²` is `0.750/0.766` with LDS `0.966/0.935`, but the high-budget band has `R²=-8.14`; `:49-131` shows the tested data-only measures do not calibrate to exact group LOO. This supports datamodels as local response surfaces, not portable item values.
2. **RoboMIND exact fixed-head deletion is operational:** `tools/toolkit/value_model.py:441-506` performs analytic block deletion and brute-force parity. `pi05_robomind_value_model_wide_v1/RESULT.json:39-53` records 120 episode values over 15 tasks, deletion-value SD `0.0018447`, and parity error `1.91e-13`. Its subset datamodel is worse than the budget-mean baseline by `28.33%` (`:55-60`). The only cheap feature surviving the frozen Step-3 gate is training-only cross-fitted signed gradient cosine: Spearman `0.29798`, task-bootstrap 90% interval `[0.13705,0.43048]`, and univariate LOTO RMSE gain `3.876%` (`:62-75`). The nested predictor improves RMSE by only `3.817%`, and all 120 candidate intervals are `unresolved` (`:77-95`). This is exact only for a frozen captured π0.5 action head and native flow-target loss, not full-policy return.
3. **Bayesian influence and pLLC do not rescue that substrate:** `pi05_robomind_bif_wide_v1/RESULT.json:50-84` records BIF Spearman `0.11672`, interval `[-0.03998,0.27193]`, and negative RMSE gain; pLLC has Spearman `-0.19107` with an interval below zero but also worsens LOTO RMSE. Neither survives. The query extension detects task-level structure but not within-task episode specificity (`pi05_robomind_bif_query_wide_v1/RESULT.json:44-61`). Its five-bin signal has centered Spearman `0.06987`, interval `[0.03438,0.10443]`, and top-one accuracy `0.23361` against chance `0.20`; it is statistically detectable but below the frozen usefulness threshold (`:63-83`).
4. **RoboTwin query conditioning does not transfer the relation:** `robotwin_query_conditioned_selector_v1/RETROSPECTIVE_RESULT.json`, SHA-256 `c685fea336c7f649be86e214f1975ddf1cc587e8db20f2f4ac6c75f957b404b2`, records source-LOGO RMSE `0.146416` versus `0.127848` for the diagonal-plus-query-identity comparator, 21/21 abstentions, and terminal `RETROSPECTIVE_RELATION_LEAD_ONLY_NO_PROSPECTIVE_EVIDENCE`. Its 21 cells derive from only six independently varied source groups.
5. **The representation-transition EBM does not add usable dynamics:** `vit_representation_transition_ebm_cifar10/artifacts/retrospective_result_redesign_quick4.json`, SHA-256 `c13f0bce5c7274ee9c32ee85fccf651f6104fbba1f77b1253bc3fd447794f6cd`, terminates `NO_ENERGY_DISCRIMINATION`. Its optimized-mode normalized RMSE `0.94068` is worse than the epoch-class mean `0.93990`, and the optimized mode is worse than its own direct proposal (`0.93772`).

### What the returned panes change

1. **`learn`: the natural-robot datamodel gate is now executed and negative, not merely prepared.** `robomimic_can_mh_datamodel.py:398-451` computes finite deletion effects and freezes the joint rule `operator SNR >= 1.0` and `operator/random SNR ratio >= 1.25`. `GATE_RESULT.json:7-12,45-70` records operator signal SD `0.19706`, seed-noise median `0.23094`, absolute SNR `0.85331`, random SNR `0.59150`, and ratio `1.44262`. The ratio leg passes, but absolute resolvability fails. `GATE_TERMINAL.json:2-5,51-101`, SHA-256 `6c6670b5417b6d9d8c742a19afc554b75c3654e6c70fd8ec4c75c8fbd033b004`, therefore records `RESOLVABILITY_GATE_NOT_QUALIFIED`, decision `STOP_BEFORE_SUBSET_CORPUS_AND_DATAMODEL_FIT`, `corpus_launched=false`, and no scientific datamodel fit. Independent recomputation from all 36 rows reproduced every SNR value and the failed joint gate. The prior full-policy reference is also at floor (`[0.0,0.0,0.0]`), so the design cannot symmetrically reveal deletion harms around a competent all-data policy.
2. **`sol-1`: model/data relation features carry small real information in a deliberately higher-headroom vision assay, but do not meet the frozen confirmation contract.** `vit_headroom_cifar100/modal_run.py:242-368` binds group/query prototypes, covariance traces, semantic affinity, and hardness; `analyze.py:135-289` evaluates source-LOGO structure-only and feature models plus source-block rebinding. `RESULT.json:114-128,476-482` records structure RMSE/R² `0.076958/0.527220`, feature RMSE/R² `0.075330/0.547017`, a `2.116%` RMSE improvement, and add-one permutation `p=9.9999e-6` over 100,000 rebindings. Semantic-group signal/noise is only `0.3650`, versus `0.3351` for random groups (`:350-471`). Because the structure-only R² is below the frozen `[0.75,0.85]` headroom window, the terminal is `HEADROOM_TARGET_MISSED`, not feature confirmation. The nominal 50,000 cells are correlated measurements from 100 independently varied groups, five training seeds, and 100 query classes. Independent recomputation from `predictions.npz` reproduced both RMSE/R² pairs, the `2.116%` gain, zero exceedances in 100,000 rebindings, and the terminal.
3. **The two returned results sharpen rather than reverse the verdict.** The CIFAR assay shows that relation features are not pure noise when the observation operator has headroom. The RoboMimic gate shows that natural closed-loop intervention outcomes can remain too seed-noisy and floor-limited to supervise a useful datamodel. “Some incremental relation information exists” and “the current product is unqualified” are simultaneously true.

### Architecture specification, not achieved evidence

`policy-embodiment-capability-and-finite-data-value.md:80-179`, SHA-256 `20b494e813977c891fcafbd92b2c1a1be129b6d98c81336a9040547fa97f0da5`, defines finite value as conditional on learner, update, embodiment, query, and history and explicitly labels the capability unproven. The desired controller remains

`π_curriculum(M, θ_t, H_t, D, Q, B) → (S_t, w_t, order_t, A_t, stop_t)`.

No first-party result above jointly learns or validates all outputs of that map.

## Correction to the prior verbal verdict

The prior response stated that the RoboMimic artifact contained an all-data mean of `0.622`. Reopening the authoritative result does not support that number. The exact fields are:

- `$/summaries[4]/curated_mean = 0.792`;
- `$/summaries[4]/random_mean = 0.222`;
- `$/full_success = [0.0, 0.0, 0.0]`.

The nearby `0.622222...` value is `$/certification_ordinal/scores/difficulty/prec_nonworse_keeplo`, not all-data success. This synthesis therefore retains only the source-supported `0.792` versus `0.222` static comparison and does not repeat the erroneous `0.622` claim.

## Contradictions and nulls

There is no matched contradiction between these papers and first-party experiments because their estimands differ. The strongest tension is architectural: a low-dimensional representation can contain stable structure yet omit directions that change the optimal action. The earlier CIFAR group-count and RoboTwin assays show that merely adding source-distinguishing features need not improve held-out response prediction. The returned CIFAR headroom assay refines that null: the declared group/query relation features add a small, source-rebinding-sensitive `2.116%` RMSE improvement, but absolute prediction quality and signal/noise remain insufficient for the frozen confirmatory claim. That combination is compatible with the LP paper's distinction between information and decision sufficiency.

LARK does not contradict the first-party rejection of raw gradient norm as value. LARK's score is a student-conditioned local derivative proxy with residual structure, distribution-relative regularization, and downstream SFT validation. In RoboMIND, the signed training-only gradient cosine—not gradient magnitude—is the only cheap feature to survive its bounded fixed-head gate, but the aggregate improvement is small and every individual decision abstains. The correct lesson is to test the full method identity and downstream consequence, not revive a generic gradient or leverage magnitude.

BDS/BMO does not contradict the failed RoboMimic datamodel launch gate. BDS/BMO assumes an available trusted validation objective and adapts weights within an LLM engagement. The RoboMimic gate asks whether noisy closed-loop deletion outcomes on a floor-level full-data policy resolve operator-group structure strongly enough to justify creating a new response corpus. Those are different observation operators; failure of the latter is evidence to stop that corpus, not evidence against adaptive curation in general.

## Shared bounded proposition

Across the three papers and first-party evidence, the defensible shared proposition is:

> Within a fixed training system, task/validation conditioning, current-model signals, and set-aware weighting can make selected supervision outperform listed alternatives; this does not imply that the resulting policy transfers to unseen models, partners, histories, or matched-compute all-data comparisons.

The LP paper proves its claim only for a linear decision setting. BDS/BMO and LARK provide bounded external empirical support in LLM SFT. The first-party studies provide separate bounded positive and negative evidence in vision and robotics. Their conjunction is a retrieved evidence pattern, not consensus or product validation.

## Boundary conditions

- The paper’s “dataset” consists of objective-function queries, not training examples.
- Exact LP decision recovery is not neural training performance.
- Static LP sufficiency does not select order, weights, dose, augmentation, optimizer, or stopping.
- The LP paper assumes known task constraints and uncertainty geometry; design partners do not provide these objects in exact form.
- The action-sufficient telemetry criterion above is a proposed translation and must not be attributed to the paper as a nonlinear theorem.
- BDS/BMO uses a fixed trusted validation set and adds response-generation compute; it does not test held-partner transfer or matched-FLOP all-data superiority.
- LARK uses correctness-verified trajectories, one SFT seed, and an initial anchor; it does not test incorrect candidates, training-seed stability, dynamic rescoring, or all-data superiority.
- Neither LLM paper supplies calibrated `ABSTAIN`, robot-policy closed-loop return, or object/arm/phase closure.
- The returned CIFAR headroom artifact is generated but uncommitted, has 100 independent group units rather than 50,000 independent observations, and terminates below its frozen R² window.
- The returned RoboMimic gate is generated but uncommitted, starts from an all-data policy at zero success in all three reference seeds, and correctly stops before fitting a datamodel.
- The prior-work registry predates both returned artifacts. This synthesis may interpret them, but it does not silently reopen the registry's experiment-prioritization authorization.
- No new experimental spend follows from this curation.

## Verdict

**The two added papers materially strengthen the external evidence pattern, but neither they nor the returned first-party results qualify the design-partner product claim.** The record is no longer theory-only: BDS/BMO demonstrates validation-conditioned online reweighting and response regeneration, while LARK demonstrates checkpoint-conditioned trajectory selection and weighting with downstream SFT gains. Together with the LP theorem, they support task-, target-, model-, and set-conditioned architecture choices.

The first-party record establishes three narrower facts: finite effects are measurable under qualified operators; fixed-budget curation can outperform matched alternatives in bounded vision and one-task robotics settings; and some model/data relation features carry weak incremental information. It simultaneously rejects the stronger shortcuts: `rf_flev_lo` does not transfer as a certified universal rule, BIF/pLLC and simple pair geometry do not yield a robust point-value law, the current transition EBM adds no usable dynamics, the RoboTwin relation model loses its structural comparator and abstains, the PCA-20 confirmation is unresolved, and the returned natural-robot datamodel gate fails absolute resolvability.

**Disposition:** continue the intervention-calibrated learnability program; pivot away from selling or optimizing a universal static score; stop treating a datamodel, leverage statistic, or LARK-like proxy as the product. The product claim remains unearned until a frozen controller transfers to unseen partner/model/task/history units, beats compute-matched 100%-data and strong history-only/static baselines prospectively, measures training-seed uncertainty, and emits calibrated `ABSTAIN`.

The product remains a stateful, intervention-calibrated controller:

- datamodel or finite-intervention outcomes provide local supervision;
- LARK-like anchor signals, leverage, spectra, signed gradients, history, and query relations are candidate evidence, not ground truth;
- the learned transition/utility model predicts consequences;
- a BDS/BMO-like target-aligned controller can update weights or generate alternatives, while a constrained set-and-schedule optimizer selects actions;
- prospective held-partner matched-compute comparisons and calibrated `ABSTAIN` determine whether the recommendation is qualified.

The clean conceptual stack is therefore:

1. **Proposal/features:** LARK-like anchor signals, signed gradients, spectra, leverage, coverage, data/query relations, and history summaries.
2. **Response/transition model:** exact or finite interventions supervise predicted consequences under a named learner, update, endpoint, and budget; a datamodel is one possible local surrogate.
3. **Controller:** target-aligned constrained choice of subset, weight, order, dose, update action, and stop/abstain, revised as `(θ_t,H_t)` changes.
4. **Verifier:** prospective held-partner matched-compute outcomes decide qualification; no feature, surrogate fit, or retrospective explanation can vote itself through this layer.

## Audit trail

- Corpus snapshot ID: `corpus-7ca780b83ff718e813410163`
- Exact identity queries: `2505.21692`, `2511.21056`, `2605.30651`, all three full titles, `Bennouna`, `Quan Xiao`, `Tianrun Yu`, `BDS`, `BMO`, and `LARK`
- Curated-layer searches: `papers/`, `claims/`, `experiments/`, `syntheses/`, `.cache/paper-candidates.jsonl`
- Source-layer queries: exact identifier and exact-title `scripts/corpus.py search` calls for all three papers; every query returned `[]` before curation
- Original external sources reopened: `https://arxiv.org/pdf/2505.21692v1`, `https://arxiv.org/pdf/2511.21056v2`, and `https://arxiv.org/pdf/2605.30651v1`
- Original first-party paths reopened: all 14 files listed in `experiment_sources`, plus the bound implementations for RoboMimic feature extraction, RoboMIND exact deletion/BIF, the returned resolvability gate, and the CIFAR headroom analysis
- Quotations verified: LP Theorem 1 and static regime; BDS/BMO Table 3 and author limitations; LARK Table 1, fixed-seed protocol, and author limitations
- Returned-pane custody: read-only full retained scrollback captures for `learn:0.0` and `sol-1:0.0`; no pane input; result hashes, implementation hashes, and provider stop state independently checked
- Independent result reconstruction: all 36 RoboMimic gate rows reproduced both SNRs, their ratio, and the failed joint gate; CIFAR `predictions.npz` reproduced both RMSE/R² pairs, the feature gain, the 100,000-rebinding result, and the terminal
- Verification state: the two RoboMimic focused test files pass `9/9`; the full RoboTwin suite is `364 passed, 2 failed` because an older sealed query-conditioned package expects `pi05_closed_loop_modal.py` hash `3b2bcdfa…` while the current file is `e867812b…`. The integration suite cannot collect in the manifest environment because `PIL` and `jsonschema` are undeclared/missing; the returned headroom modules compile and their complete analysis rerun reproduces every scientific field exactly. These repository-health defects are disclosed rather than counted as result failures or silently repaired.
- Vault verification after this update: 342 Markdown files, 505 file links, zero missing links, zero Obsidian unresolved links, and 62/62 tests passing
- Duplicate/identity result: no prior vault identity, candidate-ledger occurrence, or source-corpus hit found for any of the three papers before its curation
- Scientific independence: three external research-group lineages; first-party branch aliases not counted as external confirmations
