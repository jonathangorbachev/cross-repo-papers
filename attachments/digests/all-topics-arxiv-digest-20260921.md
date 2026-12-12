# All-Topics arXiv Digest for 9D Lanes, 2026-09-21

## Executive summary

The Sep 21 scan covered **1,047 unique arXiv records** across the project category set. The listing mix was 435 new submissions, 244 cross submissions, and 368 replacements.

This run explicitly added a **pseudospectra / non-normality / hidden amplification** lane. The augmented lane found **14 keyword hits**, but no verified paper today is a direct neural-model pseudospectrum paper in the strong Trefethen/Embree sense. The useful hits are adjacent: [Complex Problem Solving in Large Language Models](https://arxiv.org/abs/2609.20973) frames early-step error amplification as sequential statistical control, [The Role of Fine-grained Harm Signals in LLM Safety](https://arxiv.org/abs/2609.19366) tests downstream amplification from category-specific harmfulness residuals, [Flowing to Normality](https://arxiv.org/abs/2606.15791) is direct non-normal random-matrix mathematics, and [Realizations of Linear Systems with Prescribed Sparsity Patterns](https://arxiv.org/abs/2603.28754) is a transfer-function/control-theory background hit.

The main 9D signal is VLA continual adaptation and stateful action geometry. [FAN](https://arxiv.org/abs/2609.21358) makes action normalization a continual-adaptation mechanism for VLAs. [Outcome-Conditioned End-Effector Geometry](https://arxiv.org/abs/2609.21659) measures whether successful VLA policies physically agree in end-effector trajectories. [PAVE](https://arxiv.org/abs/2608.30378) combines predictive alignment with value-guided evolution so rollout data are not reused uniformly.

The WAM/tactile cluster remains strong. [Making Latent Evolution Explicit](https://arxiv.org/abs/2608.27259) treats WAM latent transitions as operator-structured dynamics. [FOCAL-VLA](https://arxiv.org/abs/2609.21228) adds subtask-guided geometry distillation and implicit world modeling. [DexTouch-WM](https://arxiv.org/abs/2609.20649), [ME-Dex 1.0](https://arxiv.org/abs/2609.21449), and [ForeTac-VLA](https://arxiv.org/abs/2609.20980) extend the tactile/contact-rich sub-lane.

The negative result remains intact. Sep 21 adds stronger components for \(H_t\), \(Q\), \(A_t\), failure prediction, memory views, and action geometry, plus an explicit null result for direct pseudospectral ML hits today. It still does not produce a full \(\pi_{\mathrm{curriculum}}(M,	heta_t,H_t,D,Q,B) \mapsto (S_t,w_t,\operatorname{order}_t,A_t,\operatorname{stop}_t)\) operator, and it does not produce signed exact-retrain robot datapoint valuation.

## Listing status and counts

| Field | Value |
|---|---:|
| Listing day | Monday, 21 September 2026 |
| Unique records | 1047 |
| New submissions | 435 |
| Cross submissions | 244 |
| Replacement submissions | 368 |
| Shortlist size | 180 |
| Verified arXiv pages | 63 |

### Topic hit counts

| Lane | Count |
|---|---:|
| energy_helmholtz_spectral | 21 |
| jepa_world_models | 53 |
| mech_interp | 180 |
| memory_cell | 37 |
| pseudospectra_non_normality | 14 |
| robot_datapoint_value | 132 |
| robotics_foundation_models | 96 |

### Fault-axis hit counts

| Axis | Count |
|---|---:|
| coalition_structure | 250 |
| detectability_floor | 174 |
| estimand_fidelity | 101 |
| model_conditionality | 177 |
| non_normal_hidden_amplification | 3 |
| observable_conditionality | 306 |
| observable_specific_gain | 185 |
| operator_vs_input_perturbation | 14 |
| resolution_vs_scale | 254 |
| rollout_linked_truth | 134 |
| signed_value | 194 |
| temporal_stage_awareness | 207 |

## Promote / watch list

| Paper | Verdict | Lane | What it adds | 9D read | Caveat |
|---|---|---|---|---|---|
| [FAN: Foresight Action Normalization for Continual Adaptation of Vision-Language-Action Models](https://arxiv.org/abs/2609.21358) | promote hard | continual VLA adaptation / action normalization | Makes action normalization a central mechanism for continual VLA adaptation and retention, treating coordinate choice as part of the learned physical-action representation. | Promote hard because it makes a mundane preprocessing choice into a model-state and retention variable; this belongs in \(H_t\) and update-condition metadata. | No exact add/delete robot-data value. |
| [Outcome-Conditioned End-Effector Geometry Across Vision-Language-Action Policies](https://arxiv.org/abs/2609.21659) | promote hard | VLA outcome geometry / physical agreement | Measures whether successful VLA policies agree in physical end-effector geometry, not only task success, under tasks, initial states, demonstrations, and visual stress. | Promote hard because it defines a physical-behavior geometry metric that can disagree with endpoint success and is directly useful for evaluator design. | Metric/evaluator paper, not a training-data intervention method. |
| [PAVE: Predictive Alignment and Value-Guided Evolution for World-Action Policies](https://arxiv.org/abs/2608.30378) | promote hard | world-action policy evolution / value-guided reuse | Combines outcome-agnostic predictive learning with outcome-aware policy improvement so deployment trajectories can be reused according to value rather than blindly cloned. | Promote hard because it is close to the data-learnability seam: trajectories are reused according to predictive alignment and value rather than uniform BC. | Value-guided reuse is not necessarily signed per-candidate valuation. |
| [Making Latent Evolution Explicit: Operator-Structured Transitions for World Action Models](https://arxiv.org/abs/2608.27259) | promote | operator-structured WAM transitions | Treats latent transition realization as an explicit WAM architectural choice and proposes operator-structured transitions rather than generic token mixing. | Promote for the operator-theory lane. It is not pseudospectra, but it moves WAM transitions from black-box predictor to explicit operator structure. | Operator-structured transitions are not non-normal/pseudospectral diagnostics. |
| [FOCAL-VLA: Subtask-Guided Geometry Distillation and Implicit World Modeling for Vision-Language-Action Models](https://arxiv.org/abs/2609.21228) | promote | subtask-guided geometry distillation / implicit world model | Uses subtask-guided geometry distillation and implicit world modeling to improve precise and long-horizon VLA manipulation. | Promote as a representation/geometry intervention for VLA precision and long-horizon behavior. | Geometry distillation may improve representation without explaining which data caused it. |
| [VLA-Scope: Shift-Aware Failure Prediction for Vision-Language-Action Models](https://arxiv.org/abs/2609.21246) | promote hard | VLA failure prediction / OOD rollouts | Predicts execution failure in OOD VLA rollouts using action features and temporally aggregated execution-step representations. | Promote hard as a failure-prediction primitive for VLA rollouts; it helps decide when a trajectory or update is unsafe or unpromising. | Failure prediction is not a curation policy unless tied to update actions. |
| [PRIME: Perception Feedback with Situational Memory Embeddings in VLA Models](https://arxiv.org/abs/2609.22040) | promote | situational memory embeddings in VLA models | Adds situational memory embeddings and perception feedback to VLA/autonomous-driving inference rather than relying on a purely feedforward hierarchy. | Promote as a memory-state paper: situational memory becomes an explicit input to the VLA control loop. | Driving/VLA setting; not per-demo valuation. |
| [AutoViewMem: Self-Configuring Orthogonal Views for Conversational Long-Term Memory](https://arxiv.org/abs/2609.21940) | promote/watch | orthogonal memory views / long-term memory | Organizes long-term conversational memory into self-configuring low-overlap semantic views before indexing. | Watch for memory-system design; low-overlap orthogonal views are relevant to the user's memory-system question but not robot-specific. | Conversational memory, not robot policy memory. |
| [DexTouch-WM: Learning Action-Conditioned Tactile World Models from Human Touch for Dexterous Robot Manipulation](https://arxiv.org/abs/2609.20649) | promote hard | tactile WAM / human-touch data | Reappears as a strong tactile/action-conditioned world-model paper using scalable human touch for dexterous manipulation. | Still a high-priority tactile WAM anchor from Sep 18, reappearing in the Monday listing. | Already covered Sep 18; repeated listing relevance. |
| [ME-Dex 1.0: Bringing Heterogeneous Tactile Sensing into World Action Modeling](https://arxiv.org/abs/2609.21449) | promote | heterogeneous tactile sensing / WAM | Introduces a unified heterogeneous tactile-sensing resource for bringing tactile signals into WAM-style dexterous policies. | Promote because tactile heterogeneity is becoming a data substrate, not just a sensor detail. | Dataset/platform-like, not a scoring method. |
| [ForeTac-VLA: A Forecasting-Based Tactile-Vision-Language-Action Model for Contact-Rich Robotic Manipulation](https://arxiv.org/abs/2609.20980) | promote/watch | forecasting-based tactile VLA | Adds a forecasting-based tactile-vision-language-action model for contact-rich robotic manipulation. | Watch as another contact-rich tactile VLA/WAM variant. | Need full method details before promoting hard. |
| [Skel-WAM: A Hand-Skeleton-Conditioned World Action Model for Human-to-Robot Manipulation Transfer](https://arxiv.org/abs/2609.21514) | promote/watch | skeleton-conditioned WAM / human-to-robot transfer | Uses hand-skeleton conditioning to bridge human videos and robot manipulation in a WAM setting. | Watch for WAM-based human-video transfer; useful as an \(A_t\) generation/translation action. | Transfer quality still needs real rollout validation. |
| [HuRo: Robotizing Human Videos for Scalable VLA Pretraining](https://arxiv.org/abs/2609.10706) | promote/watch | robotized human-video VLA pretraining | Robotizes human videos as scalable supervision for VLA pretraining across the human-to-robot embodiment gap. | Watch for scalable pretraining data generation from human video. | Robotization pipeline is not itself a value estimator. |
| [SynthDemo-RL: Breaking the Zero-Reward Barrier in VLA Adaptation with LLM-Guided Synthetic Demonstrations](https://arxiv.org/abs/2609.21650) | promote/watch | synthetic demonstrations / zero-reward VLA adaptation | Uses LLM-guided synthetic demonstrations to break zero-reward barriers in VLA adaptation. | Watch for synthetic demonstrations as an intervention when real reward is unavailable. | Synthetic demos can harm without a signed gate. |
| [GALA: Geometry-Aware Latent Action Modeling for Vision-Language-Action Model Pretraining across Embodiments](https://arxiv.org/abs/2609.21948) | promote/watch | geometry-aware latent actions across embodiments | Learns geometry-aware latent actions for VLA pretraining across embodiments. | Watch for cross-embodiment latent action geometry. | Latent action geometry is not closed-loop value. |
| [SeeQ: Training Generalist Value Functions for Long-Horizon Robotic Manipulation](https://arxiv.org/abs/2609.22085) | promote/watch | generalist value functions / long-horizon manipulation | Trains generalist value functions for long-horizon robotic manipulation, directly relevant to \(Q\). | Watch closely because a learned value function is a plausible \(Q\) component, but it is not itself data valuation. | Value functions can be biased and need calibration. |
| [SafeStage: Evaluating Safety Before, During, and After Vision-Language-Conditioned Robot Manipulation](https://arxiv.org/abs/2609.21223) | watch | stagewise robot safety evaluation | Evaluates safety before, during, and after vision-language-conditioned robot manipulation. | Useful for stop/gate framing around stages of robot safety. | Safety evaluation not update-value estimation. |
| [Available Guardrails: Certifying Selective Prediction across ML Systems](https://arxiv.org/abs/2609.22048) | watch | selective prediction / guardrail certification | Certifies selective prediction across ML systems, relevant to abstention and guardrail design. | Useful for abstention/selective-prediction theory. | General ML systems, not robotics-specific. |
| [Adaptive Rollout Truncation Based on Epistemic Uncertainty for Efficient Offline World Model Training](https://arxiv.org/abs/2609.21482) | watch | adaptive rollout truncation / world-model training | Adapts world-model rollout length using epistemic uncertainty to avoid fixed-horizon error amplification and wasted compute. | Useful as a detectability/compute analogue: adapt rollout depth to epistemic reliability. | World-model training efficiency, not datapoint selection. |
| [MT-WAM: Reorienting the One-Pass Predictive Representation Toward Action Generation](https://arxiv.org/abs/2609.21474) | watch | WAM action-generation representation | Reorients one-pass WAM predictive representations toward action generation and control-relevant future dynamics. | Watch for representation-to-action tension in WAMs. | WAM representation design, not curriculum. |
| [Fewer Steps, Better Actions: Rethinking Flow-Matching Inference for VLA Policies](https://arxiv.org/abs/2609.21216) | watch | flow-matching VLA inference | Rethinks flow-matching inference steps for VLA policies, targeting fewer steps and better actions. | Watch for inference-budget effects in VLA policies. | Inference optimization, not data value. |
| [Complex Problem Solving in Large Language Models: A Statistical Control Survey and Diagnostic Framework](https://arxiv.org/abs/2609.20973) | pseudospectra-adjacent watch | LLM statistical control / error amplification | Frames complex LLM problem solving as sequential statistical control and discusses early-step error amplification, prompt brittleness, and recovery. | Adjacent to the new pseudospectra lane: error amplification is a central concept, but the fetched abstract does not claim pseudospectra, resolvents, or non-normal operator diagnostics. | Not a direct pseudospectrum/non-normality paper. |
| [Flowing to Normality and the Fate of the Single Ring Theorem](https://arxiv.org/abs/2606.15791) | direct non-normal math watch | non-Hermitian matrix normality flow | Studies a non-Hermitian random-matrix flow from generic non-normal ensembles to normal matrices and tracks the fate of the Single Ring Theorem. | Directly relevant to non-normality as mathematics, but not an ML inspection or data-learnability method. | Random-matrix theory, not applied ML inspection. |
| [The Role of Fine-grained Harm Signals in LLM Safety](https://arxiv.org/abs/2609.19366) | amplification-adjacent watch | LLM harmfulness representation amplification | Tests whether category-specific harmfulness residual directions, orthogonal to general harmfulness at one layer, can induce downstream amplification. | Adjacent to hidden amplification in representation space; useful for mech interp but not resolvent/pseudospectral analysis. | Activation steering/amplification, not operator pseudospectra. |
| [Realizations of Linear Systems with Prescribed Sparsity Patterns](https://arxiv.org/abs/2603.28754) | control/transfer-function watch | linear systems realization / transfer functions | Solves realization of linear systems with prescribed sparsity patterns from transfer functions, with stated sensorimotor-neuroscience relevance. | Useful control-theory background for input-output transfer functions and structured realizations, not a neural inspection result. | Classical linear systems/control, not current ML. |

## Pseudospectra / non-normality lane audit

The new lane was intentionally broad enough to catch direct pseudospectral work and adjacent hidden-amplification terms. Today's scan did **not** find a direct ML paper computing pseudospectra, resolvent contours, Kreiss bounds, or input-output pseudospectra for a neural model. Most hits came from generic terms such as “Schur,” “resolvent,” or “amplification,” and should not be overclaimed.

| Paper | Matched terms | Status |
|---|---|---|
| [Complex Problem Solving in Large Language Models: A Statistical Control Survey and Diagnostic Framework](https://arxiv.org/abs/2609.20973) | amplification | adjacent |
| [ISOMORPH: A Supply Chain Digital Twin for Simulation, Dataset Generation, and Forecasting Benchmarks](https://arxiv.org/abs/2605.12768) | amplification | false positive / peripheral |
| [Measure contraction property on isometric leaves and monotone fibres](https://arxiv.org/abs/2609.21510) | resolvent | false positive / peripheral |
| [Discrete Einstein metrics on unicyclic graphs](https://arxiv.org/abs/2607.14748) | Schur | false positive / peripheral |
| [Connections Between Quadratic Transform for Fractional Programming and Schur Complement](https://arxiv.org/abs/2609.21730) | Schur | false positive / peripheral |
| [Tangential stability and fully discrete convergence of the classical BGN scheme for curve shortening flow](https://arxiv.org/abs/2609.21868) | resolvent | false positive / peripheral |
| [Nested Clustered Optimization Is One End of a Schur Bridge, and the Interior Is Sometimes Provably Better](https://arxiv.org/abs/2609.21271) | Schur | false positive / peripheral |
| [Digital-analog concept for superconducting perceptron-like neural networks](https://arxiv.org/abs/2609.21613) | transfer function | false positive / peripheral |
| [Runtime Authorization for Resources Acquired by AI Agents](https://arxiv.org/abs/2609.14744) | amplification | false positive / peripheral |
| [Generalized staircase partitions and Macdonald principal specializations](https://arxiv.org/abs/2609.21431) | Schur | false positive / peripheral |
| [Flowing to Normality and the Fate of the Single Ring Theorem](https://arxiv.org/abs/2606.15791) | non[- ]normal | direct non-normal math |
| [The Role of Fine-grained Harm Signals in LLM Safety](https://arxiv.org/abs/2609.19366) | amplification | adjacent |
| [Dynamic Modeling and LQR Control of a Single Coaxial Drone with 2DOF Thrust Vectoring Mechanism](https://arxiv.org/abs/2609.21099) | linearized dynamics | false positive / peripheral |
| [Realizations of Linear Systems with Prescribed Sparsity Patterns](https://arxiv.org/abs/2603.28754) | transfer function | adjacent |

The actionable takeaway is methodological: the digest should keep the lane, but direct promotes should require at least one of pseudospectra, resolvent norm, Kreiss quantity, non-normality, transient growth/amplification, numerical abscissa, or input-output gain to be central to the paper. Generic Schur-complement, transfer-function, or ordinary “amplification” language should be recorded as adjacent unless the operator-sensitivity claim is explicit.

## Cross-lane synthesis

### Action geometry is becoming a learner-state variable

[FAN](https://arxiv.org/abs/2609.21358) and [Outcome-Conditioned End-Effector Geometry](https://arxiv.org/abs/2609.21659) jointly push action representation into the same category as model state. A candidate update can help or hurt because it changes the coordinate system in which actions are normalized, compared, and executed, not just because it improves imitation loss. This belongs in \(H_t\) as update-context metadata and in \(Q\) as physical-trajectory agreement.

### Value-guided rollout reuse is converging with data learnability

[PAVE](https://arxiv.org/abs/2608.30378) is important because it explicitly separates useful deployment dynamics from undesirable behavior and combines predictive alignment with outcome-aware policy improvement. It does not prove signed per-candidate value, but it is closer to the 9D claim than uniform replay or ordinary behavior cloning, because update data are filtered through predicted dynamics and value.

### WAMs are shifting from representation prediction to transition operators

[Making Latent Evolution Explicit](https://arxiv.org/abs/2608.27259) and [MT-WAM](https://arxiv.org/abs/2609.21474) both point at a transition-design problem inside WAMs. This is relevant to the new pseudospectral lane: if WAM latent evolution becomes an explicit operator, then non-normality, transient amplification, resolvent sensitivity, and input-output gain become inspectable candidates. Today's WAM papers do not do that analysis yet, but they make the operator object more concrete.

### Failure prediction and selective stopping are becoming concrete

[VLA-Scope](https://arxiv.org/abs/2609.21246) predicts execution failure under OOD rollouts, [SafeStage](https://arxiv.org/abs/2609.21223) evaluates safety across task stages, and [Available Guardrails](https://arxiv.org/abs/2609.22048) contributes selective-prediction/certification language. These strengthen the \(Q\) and \(\operatorname{stop}_t\) side of the curriculum operator, but they still do not decide which data update to run.

### Memory is splitting into views, situational embeddings, and controllers

[AutoViewMem](https://arxiv.org/abs/2609.21940) organizes long-term memory into low-overlap semantic views, [PRIME](https://arxiv.org/abs/2609.22040) adds situational memory embeddings to VLA/autonomous-driving inference, and [Interpretable Memory Decision Controller](https://arxiv.org/abs/2609.22043) appears in the shortlist as a memory-controller paper. The design implication is that \(H_t\) should be typed and query-specific, not a flat history log.

## Gap check against the standing target

| Required slot or property | Sep 21 status |
|---|---|
| \(S_t\), candidate subset | Present indirectly through VLA data-generation and adaptation papers; no general subset selector. |
| \(w_t\), weights/doses | PAVE and value-guided reuse are relevant, but no exact signed per-candidate weighting. |
| \(\operatorname{order}_t\), curriculum order | Weak. Stage and safety papers handle execution stages more than training order. |
| \(A_t\), action over collect/replay/generate/label/evaluate | Strong: synthetic demos, robotized human video, tactile datasets, latent actions, failure prediction, and memory controllers. |
| \(\operatorname{stop}_t\), abstain/continue/ship | Stronger via VLA-Scope, SafeStage, and selective prediction, but not update-shipping. |
| \(H_t\), learner/history state | Stronger: action normalization, end-effector geometry, memory embeddings, semantic memory views, and tactile/contact state. |
| \(Q\), rollout-linked evaluator | Stronger: failure prediction, value functions, physical end-effector agreement, and safety-stage checks. |
| Pseudospectra / non-normality | No direct neural pseudospectrum paper today; adjacent amplification/control/random-matrix hits only. |
| Signed per-candidate value | Not found. |
| Exact add/delete/retrain robot ground truth | Not found. |

## Bottom line

Sep 21 is a promote day for VLA continual adaptation, action-geometry evaluation, value-guided WAM policy evolution, tactile WAMs, memory embeddings, and failure prediction. The newly added pseudospectral/non-normality lane is worth keeping, but today's direct result is negative: no new paper applies pseudospectra/resolvent/Kreiss analysis to a neural model in the way your September 20 reading map defines. The best bridge is to treat explicit WAM transition operators and VLA Jacobian/trajectory geometry as future inspection targets for non-normal hidden amplification.