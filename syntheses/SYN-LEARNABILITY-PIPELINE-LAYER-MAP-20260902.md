---
type: synthesis
status: retrieved-evidence-pattern
question: "Where does every paper in the authoritative 9D learnability literature inventory enter the Layer 0–3 pipeline, and what can each paper support under an exact finite-update truth standard?"
created_from_corpus: corpus-7ca780b83ff718e813410163
experiment_sources: ["/Users/jonathangorbachev/dev/9d-learnability-integration/foundations/lit.md", "/Users/jonathangorbachev/dev/9d-learnability-integration/research/pipeline.md"]
eligibility_rule: "Include every numbered paper-method row plus every additional arXiv paper identity cited in the expansion/prose; deduplicate arXiv/DOI aliases; exclude product and library rows from paper counts; classify insertion point rather than treating all reported validations as exact acquisition value."
direct_studies: ["PPR-ARXIV-2608.27996"]
indirect_studies: []
excluded_studies: []
tags: [synthesis, learnability, literature-map, pipeline-layers, data-valuation]
---

# Learnability Literature by Pipeline Layer

## Decision

Use the corpus as a **component map**, not as 137 votes for one value proposition. The retrieved evidence pattern is concentrated upstream: 85/137 papers primarily provide frozen-model signals or approximate attribution, while only 11/137 primarily occupy finite-intervention or decision-certification Layer 3. Layer 1 and Layer 2 methods are proposal mechanisms; they become evidence of value only when a matched Layer-3 intervention measures the declared downstream outcome.

`aeSFT` belongs after a candidate batch and its matched trained endpoints are frozen. It can reduce evaluation consumption while controlling Type-I error under its null and independence assumptions; it cannot choose the batch, predict individual value, or turn non-rejection into a negative value label.

## Frozen question

- **System/population:** the 9D curriculum recommender for robot/VLA demonstrations and related transfer substrates.
- **Intervention being mapped:** insertion of each literature method as a pipeline component.
- **Comparator:** the canonical 9D Layer 0–3 semantics below.
- **Decision metric:** whether the method proposes candidates, approximates response, or directly measures a matched finite intervention on a declared held-out outcome.
- **Conditions:** fixed learner/update/evaluator/budget for any value claim; exact identity and source provenance; abstract-level placement cannot support numerical claims.
- **Exclusions:** shared vocabulary is not estimand equivalence; software, project pages, duplicate repository copies, and metadata notes are not independent empirical studies.

## Canonical layer semantics

| Layer | Meaning | What it cannot establish alone |
|---|---|---|
| L0 | Identity, custody, data/evaluator validity, independence, uncertainty, and effect resolvability. | Whether a candidate helps learning. |
| L1 | Recorded-data-only structure, validity, quality, diversity, coverage, and redundancy. | Current-learner response or training value. |
| L2 | Frozen current-learner loss, representation, gradient, uncertainty, progress, or difficulty response. | Exact downstream effect of changing training exposure. |
| L2.5 | Influence, Shapley/datamodel, look-ahead, bilevel, unlearning, or learned-utility approximation to a counterfactual. This is a subtype between proposal and truth, not an independent truth layer. | Optimizer-faithful finite value unless calibrated against exact interventions. |
| L3 | Matched add/delete/subset/reweight/retrain or fine-tune intervention followed by declared held-out evaluation or a valid decision test. | Generalization beyond the frozen learner, data, budget, endpoint, and evaluator. |

Canonical definitions come from `/Users/jonathangorbachev/dev/9d-learnability-integration/research/pipeline.md:95-115`, SHA-256 `dbe7f82e9eb2b6597d1fc00fbc2848108cf678b441851ec6b5347d3dbfaf00f8`. “Primary layer” below means where the method **enters** 9D; many papers also run downstream experiments to validate their upstream score.

## Inventory and evidence depth

- Authoritative map: `/Users/jonathangorbachev/dev/9d-learnability-integration/foundations/lit.md`, commit `0f66186fd29d264b6ae33803a4e13160ef2d4b43`, SHA-256 `c4a91aefdc1042a112ca0c4fce0ce7a51ee21270a772a049b006f804c81a2984`.
- Source snapshot: `corpus-7ca780b83ff718e813410163`.
- Numbered inventory: 107 method rows, of which 103 are paper-method entries and four are products/services.
- Additional expansion/prose identities not in rows 1–107: 34 arXiv papers.
- Deduplicated paper inventory represented here: **137** identities (130 canonical arXiv/DOI notes; seven conference-URL identities pending a canonical arXiv/DOI merge).
- Separate product/library inventory: 13 rows; these are implementation options, not evidence votes.
- Source FTS exposed two repository copies of `foundations/lit.md`; only the tracked integration copy is used. Copies are not independent studies.
- Depth codes: `FT-v1` = versioned full text and key result neighborhoods checked; `A+SM` = primary abstract metadata plus existing source-map description; `DOI+SM` = Crossref identity plus source-map description; `SM` = source-map description and original conference URL only.

## Primary-layer counts

| Primary insertion | Papers | Share |
|---|---:|---:|
| L0 | 17 | 12.4% |
| L1 | 22 | 16.1% |
| L2 | 43 | 31.4% |
| L2.5 | 42 | 30.7% |
| L3 | 11 | 8.0% |
| Infrastructure papers | 2 | 1.5% |
| **Total** | **137** | **100.0%** |

## Layer 0 — qualification, evaluator validity, and audit

| Row | Paper / method | Downstream requirement | 9D insertion | Strongest boundary | Depth |
|---:|---|---|---|---|---|
| 2 | [[PPR-ARXIV-2606.05588|Auditing Demonstration Curation Metrics (7 scorers incl. state-trajectory kNN, action-summary isolation forest)]] | precondition/audit for L1–L3 | Ground-truth protocol + negative evidence on action-only scorers | NumPy single-arm simulator, injected defects, one policy class, 3 seeds | `A+SM` |
| 7 | [[PPR-ARXIV-2509.17321|OpenGVL — visual temporal-progress benchmark for curation]] | precondition/audit for L1–L3 | Qualify progress-label models before using their outputs for curation | Benchmark performance does not establish any finite curation effect | `A+SM` |
| 28 | [[PPR-ARXIV-2507.00435|RoboEval — structured evaluation beyond binary success]] | precondition/audit for L1–L3 | Ground-truth protocol: richer outcome target for calibration | Existing evaluations collapse to outcome counts, masking failure structure | `A+SM` |
| 33 | [[PPR-ARXIV-2510.03827|LIBERO-PRO — perturbed-evaluation protocol]] | precondition/audit for L1–L3 | Ground-truth protocol; prevents curation gains from being memorization artifacts | Diagnoses that LIBERO reuses train/eval tasks | `A+SM` |
| 34 | [[PPR-ARXIV-2606.04233|Benchmark-validity audit (shortcut solvability, significance, creeping overfitting, data-source dependence)]] | precondition/audit for L1–L3 | Ground-truth protocol + negative evidence for any curation claim | Requires released weights/eval scripts; few policies runnable | `A+SM` |
| 35 | [[PPR-ARXIV-2603.13616|N-SCORE — sequential, statistically rigorous policy comparison]] | precondition/audit for L1–L3 | Ground-truth protocol: how many rollouts to validate a curation decision | Needs i.i.d. eval data; bounded metrics only | `A+SM` |
| 36 | [[PPR-ARXIV-2405.05439|UMA lower confidence bounds / binomial_cis]] | precondition/audit for L1–L3 | Deploy-now calibration harness for A/B curation claims | Needs i.i.d. measurements; bounds valid only for sampled environment | `A+SM` |
| 37 | [[PPR-ARXIV-2506.18123|RoboArena — distributed pairwise real-world evaluation]] | precondition/audit for L1–L3 | Ground-truth protocol for cross-site outcome labels | Standardized benchmarks do not scale across tasks/locations | `A+SM` |
| 38 | [[PPR-ARXIV-2503.24278|AutoEval — autonomous real-world policy evaluation]] | precondition/audit for L1–L3 | Infrastructure: cheap repeated outcome labels for calibration | Real-world evaluation costly and statistically noisy | `A+SM` |

## Layer 1 — data-only structure, quality, and coverage

| Row | Paper / method | Downstream requirement | 9D insertion | Strongest boundary | Depth |
|---:|---|---|---|---|---|
| 1 | [[PPR-ARXIV-2605.26349|DQAF — Closing the Loop in Teleoperation: Episode-Level Data Quality Assessment and Feedback]] | requires L3 outcome validation | Quality gate + collection-time feedback loop | No formula published; no released code | `A+SM` |
| 3 | [[PPR-ARXIV-2604.23000|rinse (SAL = negative spectral arc length; TED = DTW to contact-aware Bézier envelope)]] | requires L3 outcome validation | Direct no-model estimator; cheap prefilter | Smoothness necessary not sufficient; penalizes task-necessary abrupt motion | `A+SM` |
| 4 | [[PPR-ARXIV-2412.14309|Consistency Matters — demonstration consistency metrics]] | requires L3 outcome validation | Feature set for a learned estimator; group-level gate | Legibility needs goal priors; absolute values not comparable across tasks ([ar5iv](https://ar5iv.labs.arxiv.org/html/2412.14309)) | `A+SM` |
| 5 | [[PPR-ARXIV-2603.11634|FAKTUAL — signature-kernel Gram entropy diversity]] | requires L3 outcome validation | Batch selector (novelty/coverage axis) | Diversity alone can promote failed demos; needs quality filter ([alphaXiv](https://www.alphaxiv.org/abs/2603.11634)) | `A+SM` |
| 9 | [[PPR-ARXIV-2412.15182|STRAP — sub-trajectory retrieval (S-DTW over VFM embeddings)]] | requires L3 outcome validation | Batch selector for target-task relevance | K is task-specific; noisy matches cause negative transfer; heuristic segmentation | `A+SM` |
| 10 | [[PPR-ARXIV-2304.08742|Behavior Retrieval]] | requires L3 outcome validation | Relevance feature / batch selector | Distribution shift breaks zero-shot goal-conditioned baselines; still needs target demos | `A+SM` |
| 20 | [[PPR-ARXIV-2605.01544|PSD metric — power spectral density demonstration quality]] | requires L3 outcome validation | Cheapest triage prefilter | Action-only scores miss structural defects; "wrong but smooth" scores well ([Voxel51](https://voxel51.com/blog/robot-data-quality-scoring)) | `A+SM` |
| 21 | [[PPR-ARXIV-2306.02437|Data Quality in Imitation Learning (action divergence + transition diversity)]] | requires L3 outcome validation | Theory + feature definitions for a robotics-specific estimator | Metrics incomplete; theory assumes Gaussian noise; no real-world validation | `A+SM` |
| 32 | [[PPR-ARXIV-2510.13626|LIBERO-Plus — success-filtered trajectory regeneration]] | requires L3 outcome validation | Rollout-verified data gate | Pose-change variants excluded due to unreliable auto-generated trajectories | `A+SM` |
| 49 | [LAVA — learning-agnostic OT valuation](https://openreview.net/forum?id=JJuP86nBl4q) | requires L3 outcome validation | No-model estimator tier (before any policy exists) | Validation upper-bound requires Lipschitz conditions | `SM` |
| 50 | [[PPR-ARXIV-2406.01130|SAVA — scalable hierarchical-OT valuation]] | requires L3 outcome validation | Scale-out replacement for LAVA at OXE scale | LAVA needs whole dataset in memory; SAVA limitations n.a. | `A+SM` |
| 60 | [[PPR-ARXIV-2506.23799|KAIROS — MMD distributional influence]] | requires L3 outcome validation | Streaming no-model scorer for incoming episodes | n.a. | `A+SM` |
| 74 | [[PPR-ARXIV-2206.14486|Self-supervised prototype pruning metric (Beyond neural scaling laws)]] | requires L3 outcome validation | Label-free pruning score directly applicable to unlabeled robot data | Best supervised metrics are compute-heavy and label-hungry | `A+SM` |
| 79 | [[PPR-ARXIV-2308.10524|Dataset Quantization (DQ)]] | requires L3 outcome validation | Architecture-agnostic subset construction | n.a. | `A+SM` |
| 91 | [[PPR-ARXIV-2302.03169|DSIR — importance resampling in hashed n-gram space]] | requires L3 outcome validation | Target-distribution matching for "make this dataset look like my deployment" | Needs reduced feature space for tractability | `A+SM` |
| 92 | [[PPR-ARXIV-2303.09540|SemDeDup]] | requires L3 outcome validation | Deduplication stage upstream of any value model | n.a. | `A+SM` |
| 93 | [[PPR-ARXIV-2308.12284|D4 — dedup + diversification]] | requires L3 outcome validation | Epoch/repetition policy design for scarce robot data | Gains diminish with scale | `A+SM` |
| 94 | [[PPR-ARXIV-2402.09739|QuRating]] | requires L3 outcome validation | Template for multi-axis learned rater trained on human pairwise comparisons of demos | Must balance quality against diversity; rater bias | `A+SM` |
| 103 | [[PPR-ARXIV-2312.15685|deita (complexity × quality × diversity)]] | requires L3 outcome validation | Multi-axis composition recipe (directly analogous to quality+diversity for demos) | n.a. | `A+SM` |
| 104 | [[PPR-ARXIV-2307.08701|ALPAGASUS (LLM-as-judge threshold)]] | requires L3 outcome validation | VLM-as-judge analogue for demonstrations; simplest baseline gate | Only 7B/13B; unbalanced filtering degraded coding skills | `A+SM` |
| 107 | [[PPR-ARXIV-2309.14563|Statistical theory of data selection under weak supervision]] | requires L3 outcome validation | Theory guardrail for selector design and for *not* debiasing naively | No explicit formula/code on page | `A+SM` |

## Layer 2 — frozen-learner response

| Row | Paper / method | Downstream requirement | 9D insertion | Strongest boundary | Depth |
|---:|---|---|---|---|---|
| 6 | [[PPR-ARXIV-2607.27261|CFNBC — counterfactual action-sensitivity coverage]] | requires L3 matched-update validation | Prospective acquisition targeting robustness gaps | Needs task-preserving interventions; absent response modes unrepairable; no hardware test | `A+SM` |
| 8 | [[PPR-ARXIV-2411.04549|GVL — Generative Value Learning (VLM in-context value)]] | requires L3 matched-update validation | Feature (progress/quality) and pseudo-reward | Naive per-frame VLM value prediction fails due to temporal correlation | `A+SM` |
| 11 | [[PPR-ARXIV-2408.16944|FlowRetrieval — flow-guided retrieval]] | requires L3 matched-update validation | Relevance feature complementary to semantic embeddings | n.a. | `A+SM` |
| 17 | [[PPR-ARXIV-2505.01396|SIME — modal-level exploration with inter/intra-demo selection]] | requires L3 matched-update validation | Rollout-driven batch selector for self-improvement loops | Self-collected trajectories redundant/noisy; intra-demo selection may need manual annotation | `A+SM` |
| 18 | [[PPR-ARXIV-2509.19292|SOE — on-manifold exploration (VIB latent)]] | requires L3 matched-update validation | Prospective data-generation policy (what to collect next) | n.a. | `A+SM` |
| 19 | [[PPR-ARXIV-2607.09776|VLAC-CUT / HELP — rollout segmentation by task-conditioned progress]] | requires L3 matched-update validation | Direct signed estimator at segment granularity | Failure-inducing segments could not be used reliably as negatives under flow matching | `A+SM` |
| 23 | [[PPR-ARXIV-2207.10050|DWBC — Discriminator-Weighted BC]] | requires L3 matched-update validation | Cheap per-transition weighting inside training | No explicit limitation stated | `A+SM` |
| 24 | [[PPR-ARXIV-2109.08273|ThriftyDAgger — novelty + risk gated intervention]] | requires L3 matched-update validation | Prospective per-state acquisition score (what to collect) | n.a. | `A+SM` |
| 25 | [[PPR-ARXIV-1807.08364|EnsembleDAgger]] | requires L3 matched-update validation | Uncertainty feature for acquisition/gating | n.a. | `A+SM` |
| 26 | [[PPR-ARXIV-2606.18043|SAVE / VFD — velocity-field disagreement UQ for flow VLAs]] | requires L3 matched-update validation | Prospective acquisition signal for VLA-native models | VLAs otherwise lack confidence mechanisms; no repo | `A+SM` |
| 27 | [[PPR-ARXIV-2507.17049|Eight uncertainty + five quality metrics for VLA robots (incl. OT trajectory-offset metric)]] | requires L3 matched-update validation | Feature bank + runtime monitor | EV overhead high and usually uncorrelated; OT needs full goal knowledge (offline sim) | `A+SM` |
| 30 | [[PPR-ARXIV-2507.06219|Velocity Model (VM) distribution debiasing — "Is Diversity All You Need?"]] | requires L3 matched-update validation | Per-chunk reweighting to correct speed/pause bias | Not applicable to dynamic tasks; residual pauses/suboptimal patterns | `A+SM` |
| 39 | [[PPR-ARXIV-2208.10483|ReLo — reducible loss prioritization]] | requires L3 matched-update validation | Cheap learnability signal at transition level (RL-native RHO-LOSS analogue) | Sampling differences vs PER lack theory | `A+SM` |
| 40 | [[PPR-ARXIV-2110.01528|LaBER — Large Batch Experience Replay]] | requires L3 matched-update validation | Batch selector with variance-reduction framing | Optimal distribution intractable; PER hyperparameter-sensitive | `A+SM` |
| 41 | [[PPR-ARXIV-2510.12638|BWD — Bellman-Wasserstein Distance dataset quality]] | requires L3 matched-update validation | Group-level dataset-quality gate before expensive training | Training OT potentials g,f is non-trivial | `A+SM` |
| 42 | [[PPR-ARXIV-2410.22728|Av-PBC — action-value weighted policy-behavior cloning (offline behavior distillation)]] | requires L3 matched-update validation | Value-weighted per-sample objective; distillation baseline | Expensive bilevel; 38.2 vs 70.1 whole-data gap; distilled tuples unusable by Bellman RL | `A+SM` |
| 45 | [[PPR-ARXIV-2601.02648|Problem-level prioritized replay for RL post-training]] | requires L3 matched-update validation | Directly portable learnability score for rollout-capable robot tasks | Proof of concept, no sweeps/multi-seed; plateauing in long runs | `A+SM` |
| 46 | [[PPR-ARXIV-2504.03380|Online difficulty filtering (pass-rate band / reward variance)]] | requires L3 matched-update validation | Learnability band selector for rollout-based robot fine-tuning | Validated only on math reasoning | `A+SM` |
| 47 | [[PPR-ARXIV-2502.12272|Sampling at the frontier of learnability]] | requires L3 matched-update validation | Task-level curriculum score for episode acquisition | No numbers or code stated | `A+SM` |
| 65 | [[PPR-ARXIV-1906.03671|BADGE]] | requires L3 matched-update validation | Batch selector combining uncertainty and diversity, no hyperparameters | Competing methods sometimes win per batch size/architecture | `A+SM` |
| 66 | [[PPR-ARXIV-2105.02543|GBALD — geometric BALD on ellipsoid core-sets]] | requires L3 matched-update validation | Robustified BALD variant for redundant robot data | n.a. | `A+SM` |
| 68 | [[PPR-ARXIV-1708.00489|Core-Set / k-Center-Greedy for CNNs]] | requires L3 matched-update validation | Coverage baseline with an explicit generalization bound | k-Center NP-hard; 2-OPT approximation costs accuracy | `A+SM` |
| 70 | [[PPR-ARXIV-2312.05328|Proxy-model learnability scoring ("Bad Students Make Great Teachers")]] | requires L3 matched-update validation | Cost architecture: cheap proxy scorer for expensive VLA training | Prior AL methods failed to generalize/scale/net-save FLOPs | `A+SM` |
| 71 | [[PPR-ARXIV-2107.00717|SIMILAR — submodular conditional mutual information AL]] | requires L3 matched-update validation | Targeted batch selection for a *specific* task/slice (query set) | n.a. | `A+SM` |
| 72 | [[PPR-DOI-DC8ED6DBB0B7390E|ORIENT — submodular mutual information under distribution shift]] | requires L3 matched-update validation | Source-selection for cross-embodiment transfer | Similarity kernel memory heavy | `DOI+SM` |
| 75 | [[PPR-ARXIV-2303.04947|InfoBatch — unbiased dynamic pruning with gradient rescaling]] | requires L3 matched-update validation | Training-loop integration with a bias-correction guarantee | n.a. | `A+SM` |
| 76 | [[PPR-ARXIV-2310.07931|D2 Pruning — difficulty message passing on a dataset graph]] | requires L3 matched-update validation | Combines a quality score with redundancy in one selector | n.a. | `A+SM` |
| 77 | [[PPR-ARXIV-2210.15809|CCS — Coverage-centric Coreset Selection]] | requires L3 matched-update validation | Recipe for aggressive pruning without collapsing coverage | n.a. | `A+SM` |
| 78 | [Moderate Coreset](https://openreview.net/forum?id=7D5EECbOaf9) | requires L3 matched-update validation | Robust default when the optimal score range is unknown | Motivated by the fact that optimal score ranges shift per scenario | `SM` |
| 80 | [[PPR-ARXIV-2311.13613|TDDS — Temporal Dual-Depth Scoring]] | requires L3 matched-update validation | Training-dynamics feature that spans the whole run, not one checkpoint | Storing per-epoch outputs causes OOM at ImageNet scale | `A+SM` |
| 81 | [[PPR-ARXIV-2103.00123|GRAD-MATCH (+PB variant)]] | requires L3 matched-update validation | Weighted batch selector that can target a validation metric | Gradient storage memory; OMP slow in high dimensions | `A+SM` |
| 82 | [[PPR-ARXIV-1906.01827|CRAIG]] | requires L3 matched-update validation | Gradient-matching coreset baseline | Worst case \|S*\|≈\|V\|; bounds depend on drifting parameters | `A+SM` |
| 83 | [[PPR-ARXIV-2001.10528|AUM — Area Under the Margin]] | requires L3 matched-update validation | Mislabel/harmful-data detector with a self-calibrated threshold | n.a. | `A+SM` |
| 84 | [[PPR-ARXIV-2009.10795|Data Maps (dataset cartography)]] | requires L3 matched-update validation | Two-axis feature (confidence × variability) for triage UI | Measures are model-dependent; ambiguity is relative to the model | `A+SM` |
| 85 | [[PPR-ARXIV-2210.15031|SSFT — Second-Split Forgetting Time]] | requires L3 matched-update validation | Separates mislabeled from merely hard episodes — distinct from forgetting events | Brittle to second-split learning rate | `A+SM` |
| 86 | [Prediction Depth](https://proceedings.neurips.cc/paper_files/paper/2021/file/5a4b25aaed25c2ee1b74de72dc03c14e-Paper.pdf) | requires L3 matched-update validation | Single-pass difficulty proxy over a frozen VLA encoder stack | Untested beyond image classification / small models | `SM` |
| 90 | [𝒱-usable information / PVI](https://proceedings.mlr.press/v162/ethayarajh22a.html) | requires L3 matched-update validation | Model-relative learnability measure with slice-level aggregation | n.a. | `SM` |
| 101 | [[PPR-ARXIV-2308.12032|IFD score (Cherry LLM)]] | requires L3 matched-update validation | Conditional-vs-unconditional likelihood ratio, transferable to action-chunk likelihoods | Pre-experienced model step is inconvenient | `A+SM` |
| 102 | [[PPR-ARXIV-2402.00530|Superfiltering (weak-to-strong IFD)]] | requires L3 matched-update validation | Proof that a tiny scorer transfers to a big model — key cost lever for VLAs | Needs a diversity term; only 3 datasets, 2 base models | `A+SM` |
| 106 | [[PPR-ARXIV-2601.13697|GRADFILTERING — gradient signal-to-noise selection]] | requires L3 matched-update validation | Uncertainty-aware gradient magnitude: separates informative from noisy-but-large-gradient episodes | No numbers or code stated | `A+SM` |

## Layer 2.5 — approximate counterfactual attribution or learned utility

| Row | Paper / method | Downstream requirement | 9D insertion | Strongest boundary | Depth |
|---:|---|---|---|---|---|
| 12 | [[PPR-ARXIV-2408.14037|Re-Mix — minimax dataset-mixture reweighting for IL]] | approximation; calibrate against L3 | Group-level batch selector / mixture optimizer | Requires training on full data twice; sensitive to abnormal action distributions; only WidowX+Franka | `A+SM` |
| 13 | [[PPR-ARXIV-2511.16233|FT-NCFM — influence-aware distillation for VLAs (contrastive counterexample verification)]] | approximation; calibrate against L3 | Direct estimator variant; harmfulness detection | Perturbation templates miss failure modes; needs editable simulator data | `A+SM` |
| 22 | [[PPR-ARXIV-2110.14754|CAIL — Confidence-Aware Imitation Learning]] | approximation; calibrate against L3 | Learned per-sample weight from a bilevel held-out objective | Needs matched demonstrator/imitator dynamics; expensive nested optimization | `A+SM` |
| 44 | [[PPR-ARXIV-2205.09550|DVORL — Data Valuation for Offline RL]] | approximation; calibrate against L3 | Research-only precedent for transition-level valuation | Page states offline-RL algorithms underperform under source-target mismatch | `A+SM` |
| 48 | [[PPR-ARXIV-2602.21492|GradAlign — gradient-aligned data selection for RL]] | approximation; calibrate against L3 | Signed first-order proxy for metric-targeted selection | Needs representative validation data; local alignment cannot certify the finite effect | `A+SM` |
| 51 | [[PPR-ARXIV-2308.15709|Threshold-KNN-Shapley (TKNN-Shapley)]] | approximation; calibrate against L3 | Linear-time signed estimator over VLA embeddings | Assumes trusted central server; val-set privacy unaddressed | `A+SM` |
| 54 | [[PPR-ARXIV-2405.12186|Source — TDA via approximate unrolled differentiation]] | approximation; calibrate against L3 | Successor to EK-FAC-style influence when training is non-converged | Unrolling-based methods face scalability limits | `A+SM` |
| 55 | [[PPR-ARXIV-2506.12965|d-TDA — Distributional Training Data Attribution]] | approximation; calibrate against L3 | Uncertainty-aware attribution: variance bars on influence scores | Classical TDA ignores training randomness | `A+SM` |
| 56 | [[PPR-ARXIV-2601.22651|GUDA — counterfactual group-wise attribution via unlearning]] | approximation; calibrate against L3 | Groupwise counterfactual estimator for operator/session/scene groups | LOGO retraining prohibitive as group count grows | `A+SM` |
| 57 | [[PPR-ARXIV-2410.09940|GGDA — Generalized Group Data Attribution]] | approximation; calibrate against L3 | Cost lever: score groups of episodes instead of episodes | Fidelity decreases as efficiency increases | `A+SM` |
| 58 | [[PPR-ARXIV-2511.19803|Forward-only test-time attribution]] | approximation; calibrate against L3 | Serving architecture for interactive per-datapoint queries | Work in progress; only MLP benchmarks | `A+SM` |
| 59 | [Unlearning Shapley](https://openreview.net/forum?id=zrT8hzB3IE) | approximation; calibrate against L3 | Research-only; note withdrawn status | Withdrawn submission; no numbers | `SM` |
| 61 | [[PPR-ARXIV-1909.11671|DVRL — Data Valuation using Reinforcement Learning]] | approximation; calibrate against L3 | Architecture precedent for a *learned* episode-value model (product core) | n.a. | `A+SM` |
| 62 | [[PPR-ARXIV-1911.00418|Second-order group influence functions]] | approximation; calibrate against L3 | Correction term when removing whole episodes/sessions | First-order approximations loose for large group parameter changes | `A+SM` |
| 63 | [[PPR-ARXIV-2506.06656|RIF — Rescaled Influence Functions]] | approximation; calibrate against L3 | Accuracy upgrade to influence in high-dimension/group removal | Needs Hessian inversion; infeasible for very large models | `A+SM` |
| 64 | [PBRF — Proximal Bregman Response Function](https://openreview.net/pdf?id=hzbguA9zMJ) | approximation; calibrate against L3 | Calibration target: the right ground truth for influence-style scores | PBRF may not match LOO due to warm-start, proximity, non-convergence | `SM` |
| 67 | [[PPR-ARXIV-2211.09283|Bayesian Expected Error Reduction (EER)]] | approximation; calibrate against L3 | Decision-theoretic acquisition tied to a target metric | Original EER retrains per candidate | `A+SM` |
| 69 | [[PPR-ARXIV-2206.12569|MLMOC — most-likely model-output change via NTK look-ahead]] | approximation; calibrate against L3 | Tractable "expected model change" estimator — the prospective analogue of influence | Slower than entropy/BADGE; retraining still needed periodically | `A+SM` |
| 73 | [[PPR-ARXIV-2012.10630|GLISTER (+ GLISTER-ONLINE)]] | approximation; calibrate against L3 | Metric-targeted bilevel selector (validation = task metric) | n.a. | `A+SM` |
| 88 | [ReBiSA — bilevel loss→weight network](https://openreview.net/pdf?id=R7tK96vtAl) | approximation; calibrate against L3 | Cheap amortized reweighter — architecture for a learned episode-weight head | Needs safe/clean val set; bilevel overhead | `SM` |
| 89 | [[PPR-ARXIV-2406.19976|ScaleBiO — scalable bilevel data reweighting]] | approximation; calibrate against L3 | Proof that first-order bilevel mixture optimization scales to 32B | Unverified for pretraining; single-metric objective | `A+SM` |
| 95 | [[PPR-ARXIV-2409.05816|Perplexity correlations]] | approximation; calibrate against L3 | Learn a cross-model loss-to-task-performance utility proxy without a new training run | Cross-model correlation is not a causal per-document intervention | `A+SM` |
| 96 | [[PPR-ARXIV-2305.10429|DoReMi]] | approximation; calibrate against L3 | Proxy-model group-DRO mixture optimizer | Domain weights are not exact episode effects under the final learner | `A+SM` |
| 97 | [[PPR-ARXIV-2310.15393|DoGE]] | approximation; calibrate against L3 | Bilevel proxy generalization estimator for domain sampling | Estimates are proxy-model and domain-aggregate rather than exact candidate value | `A+SM` |
| 98 | [[PPR-ARXIV-2403.16952|Data Mixing Laws]] | approximation; calibrate against L3 | Fit small-run response surfaces to forecast unseen mixtures | Extrapolation can miss interactions and scale changes; it is not exact unseen-mixture utility | `A+SM` |
| 99 | [[PPR-ARXIV-2410.11820|ADO — Adaptive Data Optimization]] | approximation; calibrate against L3 | Online scaling-law proxy for group allocation | Ignores inter-domain interaction and the learning-rate schedule | `A+SM` |
| 100 | [[PPR-ARXIV-2410.02498|DGA — Dynamic Gradient Alignment]] | approximation; calibrate against L3 | Signed first-order target-gradient proxy for group weighting | Local alignment need not predict multi-step retraining effects | `A+SM` |
| 105 | [[PPR-ARXIV-2312.10302|Nuggets — one-shot Golden Score]] | approximation; calibrate against L3 | Forward-only in-context surrogate for downstream training help | In-context conditioning is not a parameter-update intervention; anchor-set design is open | `A+SM` |

## Layer 3 — finite intervention, retraining, and decision certification

| Row | Paper / method | Downstream requirement | 9D insertion | Strongest boundary | Depth |
|---:|---|---|---|---|---|
| 29 | [[PPR-DOI-6231CF3D2E69547E|Quantifying Demonstration Quality for Robot Learning and Generalization]] | requires L0-valid evaluator/custody | Relate finite demonstration-quality interventions to learned-task generalization | Evidence is scoped to similar tasks and does not yield portable per-demonstration value | `A+SM` |
| 31 | [[PPR-DOI-4753F00F2968409C|Empirical analysis of sim-and-real cotraining ratios]] | requires L0-valid evaluator/custody | Ground-truth protocol for group-level mixture value | Sim data plateaus and cannot replace real; highly ratio-sensitive | `DOI+SM` |
| 43 | [[PPR-ARXIV-2407.20299|Dataset Distillation for Offline RL]] | requires L0-valid evaluator/custody | Research-only compression alternative to selection | Quality offline datasets often unavailable | `A+SM` |
| 53 | [[PPR-ARXIV-2206.10013|AME — Average Marginal Effect via randomized subset training]] | requires L0-valid evaluator/custody | Ground-truth-adjacent groupwise signed estimator | Requires sparsity; SV guarantees need monotone utility ([alphaXiv](https://www.alphaxiv.org/abs/2206.10013)) | `A+SM` |
| 87 | [[PPR-ARXIV-2002.03206|C-score (consistency score)]] | requires L0-valid evaluator/custody | Use exact resampled-training consistency as a calibration target for cheaper proxies | Held-out label consistency is not the same estimand as downstream add/delete utility | `A+SM` |

## Expansion and prose-only paper identities

These 34 papers occur outside numbered method rows 1–107. They are retained because the three-month expansion, audit, or software section uses them to update a gap or provide an anchor.

### L0

| Paper | 9D insertion | Strongest boundary | Depth | Source lines |
|---|---|---|---|---|
| [[PPR-ARXIV-2302.06960|Data pruning and neural scaling laws: fundamental limitations of score-based algorithms]] | Stress-test whether score-based pruning is identifiable at the chosen budget. | Theory/benchmarks bound score pruning; they do not establish a robot impossibility result. | `A+SM` | `391, 406` |
| [[PPR-ARXIV-2306.10577|OpenDataVal: a Unified Benchmark for Data Valuation]] | Benchmark data-valuation estimators under one standardized harness. | Benchmark infrastructure is not itself a value estimator or external consensus. | `A+SM` | `218, 349` |
| [[PPR-ARXIV-2405.03875|Rethinking Data Shapley for Data Selection Tasks: Misleads and Merits]] | Audit whether Data Shapley rankings transfer to actual selection. | Selection-task critique is not prospective robot finite-addition evidence. | `A+SM` | `340` |
| [[PPR-ARXIV-2507.09424|DATE-LM: Benchmarking Data Attribution Evaluation for Large Language Models]] | Evaluate whether attribution scores are faithful in LLM settings. | An LLM benchmark is not an estimator and does not validate robot transfer. | `A+SM` | `221, 347, 378, 391, 536` |
| [[PPR-ARXIV-2603.11400|Deployment-Time Reliability of Learned Robot Policies]] | Qualify deployment-time robot reliability metrics and uncertainty. | Reliability evaluation measures a policy, not causal training-data contribution. | `A+SM` | `407` |
| [[PPR-ARXIV-2605.18814|How Faithful Is Trajectory-Based Data Attribution? Error Sources, Remedies, and Practical Guidelines]] | Audit optimizer-trajectory faithfulness before trusting trajectory attribution. | A faithfulness critique supplies a gate, not a robot value estimator. | `A+SM` | `457, 503, 524` |
| [[PPR-DOI-6A8714C86A51A65E|Data Pruning: Redundant, Problematic, and Interdependent Samples]] | Test pruning methods against redundancy, noise, and interdependence regimes. | Classification pruning failures do not imply universal absence of robot selection signal. | `A+SM` | `342, 382, 391` |
| [[PPR-ARXIV-2608.27729|Below the Noise Floor: Bimodal Seed Collapse and Distinct Failure Modes in Small-Model Knowledge Distillation]] | Estimate seed-noise and sign-instability before buying selection experiments. | Small-model distillation noise does not fix robot-specific resolution. | `A+SM` | `452, 500, 505, 512, 514` |

### L1

| Paper | 9D insertion | Strongest boundary | Depth | Source lines |
|---|---|---|---|---|
| [[PPR-ARXIV-2607.06442|SIEVE: Structure-Aware Data Selection for Imitation Learning with VLA Models]] | Use structure/primitive coverage as a model-free selector and baseline. | Coverage is unsigned and not conditional on the current learner. | `A+SM` | `424, 444, 467, 506, 530` |

### L2

| Paper | 9D insertion | Strongest boundary | Depth | Source lines |
|---|---|---|---|---|
| [[PPR-ARXIV-2606.24742|World Value Models for Robotic Manipulation]] | Use trajectory progress/value as an evaluator or representation feature. | Trajectory quality is not causal contribution to subsequent training. | `A+SM` | `448, 530` |
| [[PPR-ARXIV-2608.27518|When Muon Meets Task Interference: A Spectral Perspective on Continual Learning and Model Merging]] | Model optimizer-conditioned task interference and update geometry. | Task/model-merging theory is not datapoint value. | `A+SM` | `503, 526` |
| [[PPR-ARXIV-2608.27748|The role of parameter Jacobians in the stability of network outputs]] | Use Jacobian dynamics to bound local output response. | Linearized stability bounds are not signed acquisition-value estimates. | `A+SM` | `526` |

### L2.5

| Paper | 9D insertion | Strongest boundary | Depth | Source lines |
|---|---|---|---|---|
| [[PPR-ARXIV-2205.15466|Data Banzhaf: A Robust Data Valuation Framework for Machine Learning]] | Use a robust semivalue as a coalition-aware valuation baseline. | General ML utility; not contextual robot rollout value after exact finite addition. | `A+SM` | `340, 391, 399` |
| [[PPR-ARXIV-2503.03707|Curating Demonstrations using Online Experience]] | Learn a demonstration-usefulness proxy from online experience. | Usefulness proxy is not exact per-candidate add value for a frozen learner. | `A+SM` | `391, 475, 536` |
| [[PPR-ARXIV-2505.09603|DataMIL: Selecting Data for Robot Imitation Learning with Datamodels]] | Use datamodel predictions as a robot subset-selection baseline. | Aggregate subset performance does not identify signed pointwise acquisition value. | `A+SM` | `424, 471, 524, 536` |
| [[PPR-ARXIV-2506.19121|CUPID: Curating Data your Robot Loves with Influence Functions]] | Use rollout-aware influence for robot demonstration curation. | Influence remains a local approximation and is not exact finite retraining truth. | `A+SM` | `424, 471, 504, 524, 536` |
| [[PPR-ARXIV-2509.26544|Bayesian Influence Functions for Hessian-Free Data Attribution]] | Compare Hessian-free Bayesian influence with other attribution proxies. | Approximate influence does not inherit optimizer-faithful finite-update semantics. | `A+SM` | `524, 536` |
| [[PPR-ARXIV-2510.26491|Data-Efficient RLVR via Off-Policy Influence Guidance]] | Use off-policy influence guidance as an RL selection baseline. | RLVR problem selection is not robot-demonstration acquisition value. | `A+SM` | `391` |
| [[PPR-ARXIV-2602.01312|Imperfect Influence, Preserved Rankings: A Theory of TRAK for Data Attribution]] | Use TRAK ranking theory to reason about when approximate rankings survive. | Preserved ranking is weaker than calibrated signed finite value. | `A+SM` | `524, 536` |
| [[PPR-ARXIV-2603.09056|Quality over Quantity: Demonstration Curation via Influence Functions for Data-Centric Robot Learning]] | Compare influence-based robot demonstration curation. | Validation-demonstration loss and subset outcomes are not exact rollout value per candidate. | `A+SM` | `401, 475, 536` |
| [[PPR-ARXIV-2605.15675|Interaction-Aware Influence Functions for Group Attribution]] | Add explicit pairwise substitute/complement terms to group attribution. | Second-order influence is approximate and its reported validation is non-robot. | `A+SM` | `401, 424, 426, 449, 479, 499, 506, 518, 536` |
| [[PPR-ARXIV-2606.02247|ShaplEIG: Bayesian Experimental Design for Shapley Value Estimation]] | Choose expensive coalition evaluations by expected information gain. | It still requires an externally valid subset utility and costly coalition evaluations. | `A+SM` | `456, 479, 520` |
| [[PPR-ARXIV-2606.16208|ATHENA: Accelerated Multi-Task Heterogeneous Influence Functions for Robot Data Curation]] | Use scalable VLA influence as a model-aware curation baseline. | Scaling influence does not solve its local-estimand or exact-retraining gap. | `A+SM` | `401, 424, 443, 463, 501, 524, 530` |
| [[PPR-ARXIV-2606.29171|Symbolic Mechanistic Data Attribution: Tracing Training Influence to Learned Behavioral Policies]] | Trace training examples to declared behavioral observables. | Symbolic LLM attribution is not closed-loop robot return after finite intervention. | `A+SM` | `455, 483` |
| [[PPR-ARXIV-2608.27510|How Do Linear Probes Emerge? A Circuit-Tracing Framework with Concept-Targeted Attribution]] | Declare the target observable before mechanistic attribution. | Probe-targeted LLM circuits do not validate robot rollout attribution. | `A+SM` | `483, 502` |
| [[PPR-ARXIV-2608.28375|Localizing Global Discrepancies: Marginal Contributions and Contextual Anomaly Detection]] | Model contextual marginal and coalition-only signal. | Anomaly-discrepancy theory is not training intervention value. | `A+SM` | `424, 454, 499, 520, 530` |

### L3

| Paper | 9D insertion | Strongest boundary | Depth | Source lines |
|---|---|---|---|---|
| [[PPR-ARXIV-2507.11690|The Impact of Coreset Selection on Spurious Correlations and Group Robustness]] | Audit selected coresets by retraining and measuring group robustness. | Coreset/group-robustness outcomes are not exact signed robot acquisition values. | `A+SM` | `344, 383` |
| [[PPR-ARXIV-2608.20784|Rethinking Demonstration Unlearning in Imitation Learning for Robotics]] | Reuse independent-retrain and conformal machinery for deletion audits. | Unlearning/deletion audit is not prospective addition or candidate ranking. | `A+SM` | `424, 426, 445, 479, 487, 503, 530` |
| [[PPR-ARXIV-2608.26545|Memory Anchors for Continual Robot Learning]] | Measure causal replay-anchor value through omission interventions. | Continual replay anchors do not yield a general new-demonstration value model. | `A+SM` | `424, 446, 491, 498, 501, 506, 530` |
| [[PPR-ARXIV-2608.27996|Should I Use This Synthetic Dataset for Training? How to Test with Minimal Real Data]] | Apply an anytime-valid accept test after one candidate augmentation is frozen. | One-batch test; requires fresh i.i.d. units and symmetry for aeSFT, and does not rank candidates. | `FT-v1` | `424, 450, 487, 497, 500, 506, 524, 530` |
| [[PPR-ARXIV-2608.28007|Exact Risk Ratios for Weighted Data Selection in Linear Regression]] | Make subset value explicitly budget-conditioned in a solvable exact setting. | Linear-regression risk theory does not transfer automatically to adaptive neural training. | `A+SM` | `424, 428, 453, 497, 505, 512, 514, 530` |
| [[PPR-ARXIV-2608.28011|Coverage, Not Credit: Failure-Credit Routing of Zeroth-Order Perturbation Budgets Does Not Improve On-Pool Sample Efficiency for LLM Agents]] | Retain uniform/coverage controls when testing credit-guided allocation. | Negative LLM-agent perturbation result is not a robot-data-selection impossibility theorem. | `A+SM` | `424, 428, 451, 498, 530` |

### Infrastructure

| Paper | 9D insertion | Strongest boundary | Depth | Source lines |
|---|---|---|---|---|
| [[PPR-ARXIV-2204.08499|DeepCore: A Comprehensive Library for Coreset Selection in Deep Learning]] | Runnable coreset baseline and comparison library. | The library/paper is not an independent validation of robot data value. | `A+SM` | `215, 343, 381` |
| [[PPR-ARXIV-2410.04555|$\texttt{dattri}$: A Library for Efficient Data Attribution]] | Provide reproducible attribution implementations. | A library entry is not an additional study vote. | `A+SM` | `213, 378` |

## Product and implementation rows excluded from paper counts

| Row | Product / implementation | Source-map role |
|---:|---|---|
| 14 | [score_lerobot_episodes (HF one-click curation)](https://huggingface.co/blog/robotdata/score-lerobot-episodes) | Deploy-now quality gate on LeRobot format |
| 15 | [Calibra — robot dataset observability + coreset pruning](https://www.calibrarobotics.com/) | Infrastructure / dashboard + batch selector |
| 16 | [lerobot-quality-gates (PyPI 0.1.0)](https://libraries.io/pypi/lerobot-quality-gates) | Deploy-now CI gate (schema level) |
| 52 | [KNN-Shapley as shipped in Cleanlab Datalab (data_valuation)](https://docs.cleanlab.ai/stable/cleanlab/datalab/guide/issue_type_description.html) | Deploy-now estimator on any embedding |
| 108 | [dattri](https://github.com/trais-lab/dattri) | Implementation/tooling |
| 109 | [pyDVL](https://github.com/aai-institute/pyDVL) | Implementation/tooling |
| 110 | [DeepCore](https://arxiv.org/pdf/2204.08499) | Implementation/tooling |
| 111 | [CORDS](https://github.com/decile-team/cords) | Implementation/tooling |
| 112 | [SUBMODLIB](https://github.com/decile-team/submodlib) | Implementation/tooling |
| 113 | [OpenDataVal](https://github.com/opendataval/opendataval) | Implementation/tooling |
| 114 | [quanda](https://github.com/dilyabareeva/quanda) | Implementation/tooling |
| 115 | [Cleanlab Datalab](https://docs.cleanlab.ai/stable/cleanlab/datalab/guide/issue_type_description.html) | Implementation/tooling |
| 116 | [DATE-LM](https://arxiv.org/html/2507.09424v2) | Implementation/tooling | 

A paper associated with a tool (for example `dattri`, DeepCore, OpenDataVal, or DATE-LM) appears once in the paper inventory above. The tool row is still excluded as an additional empirical vote.

## aeSFT full-text placement

[[PPR-ARXIV-2608.27996|aeSFT]] tests one fixed learner trained on `D` against the same learning algorithm trained on `D ∪ Dsyn`, using paired losses on fresh real-distribution test units. Theorem 1 requires independent fresh batches, batch sizes fixed before each draw, and within-batch stopping based only on available sign-flip history. Its fast guarantee is under a symmetry null; the paper explicitly distinguishes that from the direct non-positive-mean null.

The paper reports earlier detection than adaptive mean testing in binary classification, wireless packet scheduling, and radio-map prediction, but those are author-reported results. The transfer to 9D is therefore:

1. freeze one proposed batch and both matched trained endpoints;
2. qualify evaluator scalarity, exchangeable/fresh test units, dependence structure, and the relevant null at L0;
3. run aeSFT only as an L3 positive-improvement certifier;
4. preserve `COLLECT_NOTHING` or “unresolved” when the threshold is not crossed;
5. add an explicit multi-candidate/selection-adjustment design before testing several adaptively chosen batches.

It must **not** replace exact finite training interventions, the loss-only comparator, candidate-value prediction, or selected-action calibration.

## Retrieved evidence pattern

The map supports a bounded architecture decision:

- L1 has many useful quality, coverage, and diversity proposals, but their semantics are not value.
- L2/L2.5 dominate the inventory and provide the richest model-aware candidates: gradients, uncertainty, learning dynamics, influence, datamodels, group interactions, and learned utility.
- L3 is comparatively sparse and heterogeneous. Subset retraining, unlearning, replay omission, budget theory, and aeSFT each test different interventions or decision objects.
- Therefore the literature warrants a **model ladder plus exact Layer-3 truth**, not replacing the acquisition-value estimand with any one score family.
- The strongest reusable addition from aeSFT is sequential endpoint certification after selection, conditional on L0 qualification; it is not evidence that every candidate-level V2.2 requirement has been solved.

This is a `retrieved evidence pattern`, not consensus. Except for aeSFT v1, this map does not re-audit every full paper, result table, or research lineage.

## Seven conference identities left unresolved

The following rows have authoritative conference/OpenReview/PMLR source URLs and are included in the layer tables, but no canonical arXiv or publication DOI identity was verified in this pass: 49 LAVA, 59 Unlearning Shapley, 64 PBRF, 78 Moderate Coreset, 86 Prediction Depth, 88 ReBiSA, and 90 pointwise V-usable information. They were not assigned invented filenames.

## Audit trail

- Governance: [[Corpus Semantics]], [[Cross-Reference Workflow]], and [[Note Creation and ID Rules]].
- Corpus snapshot: [[Corpus Snapshot Receipt]] = `corpus-7ca780b83ff718e813410163`.
- Curated-layer searches: exact `2608.27996`, title, `aeSFT`, and pipeline-layer terms across `papers/`, `syntheses/`, `claims/`, and `experiments/`.
- Deterministic source FTS: exact source-map title and aeSFT title/identifier variants; the exact source title returned two repository copies, which were deduplicated.
- Original sources reopened: authoritative map rows 1–116 and expansion lines 420–536; canonical pipeline lines 95–115; versioned aeSFT v1 PDF Sections II–VII, Algorithm 1, Theorem 1, and Figures 6–16.
- Identity checks: 109 arXiv-linked identities through the official export API; 19 exact-title conference aliases through primary versioned arXiv abstract pages; four DOI/arXiv or DOI-only identities through Crossref.
- Secondary layer review: three bounded row-range classifiers reviewed all 107 numbered methods. Of 40 raw label differences, four concerned deliberately excluded tool rows, 24 retained the map's current-learner/primary-insertion rule, and 12 were accepted as corrections to benchmark, bilevel, response-surface, or repeated-training placement.
  - Rows 1–38 review: `/Users/jonathangorbachev/.hermes/cache/delegation/subagent-summary-0-20260902_235027_265443.txt`, SHA-256 `dd726db1619e893810b1b85921d8c64a175461e9d53aa2957ce5284f4dd6188c`.
  - Rows 39–74 review: `/Users/jonathangorbachev/.hermes/cache/delegation/subagent-summary-1-20260902_235027_269362.txt`, SHA-256 `562e03d01354bc35ecc438e11a7af4474ed3558328ce20d4ec669da212f8ccec`.
  - Rows 75–107 review: `/Users/jonathangorbachev/.hermes/cache/delegation/subagent-summary-2-20260902_235027_271822.txt`, SHA-256 `1454441dfa54cbf085e99fba5f7b860588024506203d058159275b406ea0cba8`.
- aeSFT v1 PDF SHA-256: `307211762491a540fe33dbea6cd63bb3339a51affbd5a79ddd0c9bfa4f9c543b`.
- aeSFT text extraction SHA-256: `70ca3084cc435e73b97595841b692ed4cc4eab202cf39173e308e82329b6dbbe`.
- Metadata manifest SHA-256: `a4a4088186003fbf0424fae7dbb46acdd902e707792894303eb1ba227529182a`.
- Alias metadata SHA-256: `403826d548597f9ff868644f8801b6d966440262e11350c525570f320b8398b7`.
- No configured source repository was modified.
