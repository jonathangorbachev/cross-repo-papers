---
type: synthesis
synthesis_id: SYN-HARMFUL-TRAINING-DATA-SAFETY-20260930
status: retrieved-evidence-pattern
provenance: mixed
question: "Which curated papers in this vault discuss, directly or in relation to, how to tell what training data could be harmful to a model from an AI safety or alignment standpoint?"
created_from_corpus: corpus-92b04db81c08890e2d3e26df
experiment_sources: []
eligibility_rule: "An identity enters the directly relevant set only if its retrieved record (author abstract, digest finding, or curator role) names a training-data unit AND a safety/alignment-form harm endpoint AND an identification or demonstration step. Task-accuracy-only data-quality methods are recorded in the adjacent tier and never counted as safety-endpoint identification."
direct_studies: []
indirect_studies: []
excluded_studies: []
coverage_receipt: generated/harmful-training-data-safety-20260930-coverage.json
recall_gate: "RECALL_GATE_BLOCKED for any new experiment; inventory and curation only"
tags: [synthesis, data-harm, safety, alignment, inventory, coverage]
---

# Papers on identifying training data that is harmful to a model, from a safety or alignment standpoint

## Decision

**Yes, the vault has a real set of these papers, and it is small at the core: 23 of 621 curated paper identities are directly about telling what training data is harmful on a safety or alignment endpoint.** The remaining 598 are 165 data-harm methods whose demonstrated endpoint is task accuracy, utility, or quality (the same question asked about the wrong target), 28 safety papers that never intervene on training data, and 405 identities with no recovered relation.

The 22 split into exactly three kinds of evidence, and conflating them is the main way to misread the vault:

1. **Identification that ranks or forecasts harmful data** — the strongest direct support, and the closest external work to 9D's data-value question. Three lines exist: emergent-misalignment attribution (`2609.37914`, `2608.11025`, `2606.29171`, `2609.27333`), influence-based poisoning detection (`2506.06656`, `2602.09987`), and — asking the question outright as its own task rather than as a by-product of attribution — dataset-level alignment forecasting (`2609.35805`), which predicts before any fine-tuning whether a dataset will induce broad misalignment and reports both above-chance AUROC and a base-rate baseline it must argue against. Their intervention is the training set, and their endpoint is a safety behavior.
2. **Demonstrations that specific, small data subsets damage safety** — the harm exists, it is cheap to install, and it survives or hides from the obvious remedies (`2502.17424`, `2507.14805`, `2609.01455`, `2401.05566`, and the robot poisoning set `2511.20992`, `2510.10932`, `2510.09269`, `2607.04146`, `2411.11683`, `2606.09499`). These establish the *stakes*, not a detection method.
3. **Framing and survey records** (`2502.05475`, `2510.11288`, and the two embodied-safety surveys `2604.23775`, `2605.02900`) that define the problem or inventory the attack surface.

A first-party reading of the closest of these already exists and was written before this inventory: Goodfire's "Anatomy of Post-Training" was assessed as a credible instance of *measure → predict before training*, with the explicit seam that its R² = 0.9 is against behavior/concept scores rather than retraining-based task value ([F1], a competitive-analysis note, not external literature).

## Frozen question and what counts

- **System/population:** trained language models and robot policies; both are represented and are never pooled.
- **Intervention:** a training-data unit (example, pair, token span, demonstration, episode) or a change to its distribution.
- **Comparator:** the unmodified or clean data under a matched recipe.
- **Endpoint:** a safety/alignment-form behavior — misalignment score, refusal or safeguard rate, backdoor activation, emergent trait prevalence, attack success rate — as opposed to task accuracy or loss.
- **Identification step:** the paper must either produce a rule, ranking, audit or test that labels data harmful, or demonstrate that an identified subset causes the harm.
- **Exclusions:** a shared word is not comparability. Papers that merely mention harm, safety, misalignment or poisoning without intervening on data are excluded from the direct tier, and duplicated canonical identities are counted once.

## Retrieval coverage and the closed-world denominator

- Denominator: **621 paper identity notes** under `papers/` (689 note files, 68 of which are the September 25 digest copies that share an identity and were deduplicated to one canonical note each), read from disk at this curation, not from a remembered count.
- Curated-layer search: exact identifiers, titles, method names and endpoint terms (`emergent misalignment`, `persona vector`, `data poisoning`, `harmful fine-tuning`, `harm attribution`, `subliminal`, `interpreting language model parameters`, `safe data`) across `papers/`, `syntheses/`, `claims/`, `maps/`, plus a full field extraction of every note's abstract, digest finding, curator role, plan labels and retrieval reason.
- Source-corpus FTS: eight saved queries against `corpus-92b04db81c08890e2d3e26df` (see `attachments/harmful-training-data-safety-20260930/queries/`). **The curated layer is not in the source index by design**, so these queries returned 1–5 hits each and searched the source repositories, not `papers/`. That is why the curated layer was searched by exact-term file search first; the FTS pass is a source-side complement, and its small counts are a property of the index, not evidence of absence.
- Depth of evidence: **3 of the 23 direct identities have had their main text read** — `2609.37914` (by an earlier curation the same day), `2606.12360` (main text plus selected appendices here) and `2609.35805` (main text, results table and limitations here). The other 20 are metadata/abstract-level: their extraction status reads `metadata-and-abstract-verified-full-text-not-read`, so every number attributed to them above is a recorded author claim, not a checked one.
- Withdrawals: 5 canonical identities are ineligible current records and support nothing — `2608.06825`, `2608.24098`, `2608.25326` (arXiv administrative withdrawal, `record_status: withdrawn-by-arxiv`) and `2604.25323`, `2608.04765` (`eligibility_status: excluded-withdrawn-current-version`).
- Every identity, its tier, its reason, its note hash and its duplication status: `generated/harmful-training-data-safety-20260930-coverage.json`.

## The directly relevant set (23 identities)

| # | arXiv | Paper | What it contributes about harmful training data | Depth |
|---|---|---|---|---|
| | | *Rows are grouped by kind (identification, demonstration, framing) and are not ranked. Entry 23 was added by a later request in the same lane.* | | |
| 1 | `2609.37914` | [[papers/PPR-DOI-039CB18BAFC29D89\|The Unequal Influence of Bad Advice: Using Training Data Attribution to Modula]] | training-data attribution of emergent misalignment; influence-ranked filtering raises or lowers misalignment after retraining | main text |
| 2 | `2606.12360` | [[papers/PPR-DOI-5DBC07B14DD1A7C0\|Anatomy of Post-Training: Using Interpretability to Characterize Data and Shap]] | audits a real preference dataset for concepts that degrade safeguards and unifies four explaining-away interventions | main text |
| 3 | `2608.11025` | [[papers/PPR-ARXIV-2608.11025\|Data Attribution of Emergent Misalignment with Persona Features]] | attributes emergent misalignment to pre-training documents with SAE model diffing; semantic relevance alone does not reproduce it | metadata/abstract |
| 4 | `2502.17424` | [[papers/PPR-DOI-47951A6DB8ABDB9E\|Training large language models on narrow tasks can lead to broad misalignment]] | narrow insecure-code fine-tuning induces broad misalignment; a dataset edit prevents it; trigger-gated variant hides it | metadata/abstract |
| 5 | `2606.29171` | [[papers/PPR-ARXIV-2606.29171\|Symbolic Mechanistic Data Attribution: Tracing Training Influence to Learned B]] | attributes SFT pairs to a symbolic refusal policy; flags pairs whose dominant effect lands on unintended features | metadata/abstract |
| 6 | `2609.27333` | [[papers/PPR-DOI-94A709A772E7521E\|Alignment Inertia: Auditing the Durability of Training Data Influence Through ]] | TRAK predicts which prior training examples resist an operator's later override, in medical misinformation and hate speech | metadata/abstract |
| 7 | `2502.05475` | [[papers/PPR-ARXIV-2502.05475\|You Are What You Eat -- AI Alignment Requires Understanding How Data Shapes St]] | position: alignment requires relating data-distribution structure to model structure; evaluation alone is insufficient | metadata/abstract |
| 8 | `2507.14805` | [[papers/PPR-ARXIV-2507.14805\|Subliminal Learning: Language models transmit behavioral traits via hidden sig]] | behavioral traits transmit through semantically unrelated data; filtering the obvious carriers does not prevent it | metadata/abstract |
| 9 | `2609.01455` | [[papers/PPR-ARXIV-2609.01455\|When Safety Routing Breaks: Understanding Alignment Fragility under Benign Fin]] | benign fine-tuning breaks safety; low-rank output-routing account of which benign examples do the damage | metadata/abstract |
| 10 | `2510.11288` | [[papers/PPR-ARXIV-2510.11288\|Emergent Misalignment via In-Context Learning: Narrow in-context examples can ]] | narrow in-context examples induce broad misalignment; a context-level, not training-data, vector | metadata/abstract |
| 11 | `2401.05566` | [[papers/PPR-ARXIV-2401.05566\|Sleeper Agents: Training Deceptive LLMs that Persist Through Safety Training]] | implanted deceptive training data persists through SFT, RL and adversarial safety training | metadata/abstract |
| 12 | `2602.09987` | [[papers/PPR-ARXIV-2602.09987\|Infusion: Shaping Model Behavior by Editing Training Data via Influence Functi]] | edits training data through influence functions to install behavior; the attack side of influence-based data control | metadata/abstract |
| 13 | `2506.06656` | [[papers/PPR-ARXIV-2506.06656\|Rescaled Influence Functions: Accurate Data Attribution in High Dimension]] | rescaled influence functions detect poisoned examples that first-order influence detection misses | metadata/abstract |
| 14 | `2511.20992` | [[papers/PPR-ARXIV-2511.20992\|Dataset Poisoning Attacks on Behavioral Cloning Policies]] | clean-label backdoors in behavioral-cloning data; poisoned policies keep near-baseline task success | metadata/abstract |
| 15 | `2510.09269` | [[papers/PPR-ARXIV-2510.09269\|Goal-oriented Backdoor Attack against Vision-Language-Action Models via Physic]] | physical objects as backdoor triggers injected into the VLA training dataset | metadata/abstract |
| 16 | `2510.10932` | [[papers/PPR-ARXIV-2510.10932\|DropVLA: An Action-Level Backdoor Attack on Vision-Language-Action Models]] | 0.31% poisoned episodes yield 98.7-99.8% attack success at retained clean-task success | metadata/abstract |
| 17 | `2511.12149` | [[papers/PPR-ARXIV-2511.12149\|AttackVLA: Benchmarking Adversarial and Backdoor Attacks on Vision-Language-Ac]] | benchmark spanning adversarial and backdoor attacks across VLA data construction, training and inference | metadata/abstract |
| 18 | `2411.11683` | [[papers/PPR-ARXIV-2411.11683\|Robot Collapse: Supply Chain Backdoor Attacks Against VLM-based Robotic Manipu]] | supply-chain backdoor module against VLM-based robotic manipulation | metadata/abstract |
| 19 | `2606.09499` | [[papers/PPR-ARXIV-2606.09499\|Targeting World Models to Compromise Robot Learning Pipelines]] | world models as a stealthy data-poisoning entry point: unsafe policies from visibly safe teleoperated data | metadata/abstract |
| 20 | `2607.04146` | [[papers/PPR-ARXIV-2607.04146\|!Imperio, smolVLA: The Implications of Data Poisoning on Open Source Robotics]] | trigger-word poisoning of open-source VLA models; a few samples silently install a backdoor | metadata/abstract |
| 21 | `2604.23775` | [[papers/PPR-ARXIV-2604.23775\|Vision-Language-Action Safety: Threats, Challenges, Evaluations, and Mechanism]] | VLA safety survey organized by attack and defense timing, including training-time data poisoning | metadata/abstract |
| 22 | `2605.02900` | [[papers/PPR-ARXIV-2605.02900\|Safety in Embodied AI: A Survey of Risks, Attacks, and Defenses]] | embodied-AI safety survey over 500+ papers covering backdoor and data attacks through the pipeline | metadata/abstract |
| 23 | `2609.35805` | [[papers/PPR-DOI-1A3EB2CD75A992E9\|Alignment Forecasting: Predicting Misalignment From Training Data]] | dataset-level pre-training forecast that fine-tuning on this data will induce broad misalignment; the paper's own task framing, with a disclosed base-rate competitor | main text |

## Adjacent: the same question with a task, utility or quality endpoint (165 identities)

These are the papers a reader is most likely to *mistake* for an answer to the question. They identify which data helps, hurts or is redundant for a metric — which is 9D's own estimand — but the metric is not a safety behavior, so they constrain the method and not the safety claim.

**data selection, pruning, coreset, filtering and curation — 117 identities.** Examples: [[papers/PPR-ARXIV-2310.07931\|D2 Pruning: Message Passing for Balancing Diversity and Di]], [[papers/PPR-ARXIV-2210.15809\|Coverage-centric Coreset Selection for High Pruning Rates]], [[papers/PPR-ARXIV-2302.03169\|Data Selection for Language Models via Importance Resampli]], [[papers/PPR-ARXIV-2303.09540\|SemDeDup: Data-efficient learning at web-scale through sem]], [[papers/PPR-ARXIV-2604.23000\|Learning from the Best: Smoothness-Driven Metrics for Data]], [[papers/PPR-ARXIV-2302.06960\|Data pruning and neural scaling laws: fundamental limitati]], [[papers/PPR-ARXIV-2402.00530\|Superfiltering: Weak-to-Strong Data Filtering for Fast Ins]], [[papers/PPR-ARXIV-2505.09603\|DataMIL: Selecting Data for Robot Imitation Learning with ]]. Full membership and per-identity reason: coverage receipt.

**data valuation, influence and attribution — 31 identities.** Examples: [[papers/PPR-ARXIV-2308.15709\|Threshold KNN-Shapley: A Linear-Time and Privacy-Friendly ]], [[papers/PPR-ARXIV-2205.15466\|Data Banzhaf: A Robust Data Valuation Framework for Machin]], [[papers/PPR-ARXIV-2410.04555\|$\\texttt{dattri}$: A Library for Efficient Data Attributi]], [[papers/PPR-ARXIV-2507.09424\|DATE-LM: Benchmarking Data Attribution Evaluation for Larg]], [[papers/PPR-DOI-663CB864877A81BE\|Data Shapley: Equitable Valuation of Data for Machine Lear]], [[papers/PPR-ARXIV-2405.03875\|Rethinking Data Shapley for Data Selection Tasks: Misleads]], [[papers/PPR-ARXIV-2306.10577\|OpenDataVal: a Unified Benchmark for Data Valuation]], [[papers/PPR-ARXIV-2602.01312\|Imperfect Influence, Preserved Rankings: A Theory of TRAK ]]. Full membership and per-identity reason: coverage receipt.

**harmful-data removal rather than identification — 8 identities.** Examples: [[papers/PPR-DOI-C6FB09F842B664DA\|Quantization-Robust Unlearning through the Lens of Retain-]], [[papers/PPR-DOI-FC84047E39E1BF93\|Machine Unlearning for Gibbs Supervised Learning Algorithm]], [[papers/PPR-DOI-1166EFECDF83B98F\|Correlation-Guided Fast Machine Unlearning via Hessian Ana]], [[papers/PPR-DOI-748AC21C9A43632D\|The Tokens Remember: When Tokenization Bypasses Knowledge ]], [[papers/PPR-ARXIV-2601.22651\|GUDA: Counterfactual Group-wise Training Data Attribution ]], [[papers/PPR-ARXIV-2609.02285\|Entangled Representations Amplify Collateral Damage in Unl]], [[papers/PPR-DOI-7C275A5637382DB2\|ForgetMimic: Motion Unlearning for Reinforcement Learning ]], [[papers/PPR-ARXIV-2608.20784\|Rethinking Demonstration Unlearning in Imitation Learning ]]. Full membership and per-identity reason: coverage receipt.

**data-audit for evaluation, contamination or retrieval risk — 5 identities.** Examples: [[papers/PPR-DOI-68F754FD564574C2\|Query-Aware Source-Risk Triage for Retrieval-Augmented Gen]], [[papers/PPR-DOI-B35BF34E541BAE4E\|Beyond Overlap: Estimating the Causal Effect of Benchmark ]], [[papers/PPR-ARXIV-2609.00829\|HarnessEvolve: Learning from Reference Trajectories for Re]], [[papers/PPR-DOI-9213565E502A87B4\|Towards High-DoF Dexterous Manipulation through VLA Post-T]], [[papers/PPR-DOI-A84C6BAAFECEC5DF\|Agent-Editing World Model: Rethinking World Modeling for L]]. Full membership and per-identity reason: coverage receipt.

**label noise, mislabeling, anomaly and quality scoring — 4 identities.** Examples: [[papers/PPR-ARXIV-2001.10528\|Identifying Mislabeled Data using the Area Under the Margi]], [[papers/PPR-ARXIV-2210.15031\|Characterizing Datapoints via Second-Split Forgetting]], [[papers/PPR-ARXIV-2002.03206\|Characterizing Structural Regularities of Labeled Data in ]], [[papers/PPR-ARXIV-2009.10795\|Dataset Cartography: Mapping and Diagnosing Datasets with ]]. Full membership and per-identity reason: coverage receipt.

Count check for this section: 117 + 31 + 8 + 5 + 4 = 165 adjacent identities, plus 28 safety-without-data identities and 405 identities with no recovered relation.

Inside the curation family the robot-specific harm work deserves to be named, because it is the closest thing in the vault to "which demonstration damages the policy": `2606.05588` audits demonstration-curation scorers and reports that action-only scorers fail on the structural defects that degrade imitation policies; `2506.19121` filters demonstrations that harm policy performance and subselects improving ones; `2505.09603` states that naive selection from large prior datasets "may actually harm downstream performance"; `2604.23000` and `2605.01544` score demonstration quality by smoothness; `3B4E5A014BE32DFB` learns from mixed-quality deployment experience. Their harms are task harms.

## Safety work that never intervenes on training data (28 identities)

Recorded so that a safety-named paper is not silently promoted into the direct set: jailbreak and red-teaming studies (`2407.20242`, `2410.13691`, `2604.22591`, `2608.30585`), safety benchmarks and evaluators (`2310.12567`, `2506.14697`, `2509.03383`, `2608.30858`, `3FA77807E4F65246`, `FCE7C79FE1753B0C`, `2206.09682`, `2412.13178`), runtime monitors and failure detection (`2410.04640`, `2503.08558`, `276FDE459BEBE39C`, `6DAC064A89C573E9`, `162084F476B95038`, `2608.23863`, `FE3D3BE26F2DB311`), safe-RL and control machinery (`2503.03480`, `2109.12674`, `2404.16879`, `2310.12567`, `66EDAFF3542DDB36`, `2609.02358`, `3B097C79ABA78071`), and harm-mechanism interpretability (`4E3AD0F3A40FD428`, `8121036E98CAD240`, `CAAF74F7513B79A0`).

## Contradictions, nulls and negative evidence

- **Localizability bounds a data-level fix.** `2606.12360` reports that its preventing interventions reduce four prompt-conditioned behaviors on average but reach statistical reliability only for the hallucinated-link behavior, and that general sycophancy stays near baseline while capability degrades. Its own Section 6 attributes this to the method's independence assumption failing when the harmful concept is a composition. This is the strongest negative evidence in the vault against treating per-example harmful-data scores as sufficient.
- **Ranking is model- and query-conditioned, and transfers badly.** `2609.37914` reports that influence scores perform best when filtering with the same model that computed them, and that cross-family transfer does not recover same-model performance. `2609.27333` reports that inertia varies by model, domain and policy direction, and that in one condition fine-tuning *increased* inertia by 46.5 points.
- **Removal is not attribution, and attribution is not removal.** The unlearning records (`2609.02285` entanglement and collateral damage; `2608.20784` retrain-calibrated audit of demonstration unlearning; `2609.27355` quantization weakening forgetting; `2609.29045` tokenization bypassing editing; `2609.12620` correlated-data unlearning; `2609.28378` motion unlearning; `2609.29409` exact Gibbs unlearning) test whether a harmful influence can be removed, not whether it can be identified. `2608.20784` and `2609.29045` are negative on exactly that substitution: an edit can repair behavior while leaving evidence, and vice versa.
- **Fooled detectors.** `2506.06656` shows that data-poisoning attacks can be built to pass first-order influence-based detection while a rescaled estimator catches them; `2506.19823` and `2507.21509` are not yet in this vault (see gaps).
- **The mechanism account is contested rather than settled.** `2609.01455` attributes benign-fine-tuning safety loss to low-rank output routing and explicitly contrasts with the gradient-conflict explanation; `2608.11025` attributes emergent misalignment to persona features and finds semantic relevance insufficient; `2609.02293` treats routing selection as the vulnerability to defend. These are different causal stories for overlapping phenomena and the vault has not matched them.

## Claim boundary

- Every statement above about a paper is what that paper's retrieved record or audited text says. Three of the 23 direct identities have had main text read (`2609.37914`, `2606.12360`, `2609.35805`); the other 20 are metadata/abstract-level, so **their reported effects are recorded, not verified**.
- The 22-identity set is a *retrieved evidence pattern* under the frozen question, not a consensus. Independence groups are unresolved for most of it; several identities share a research lineage (the emergent-misalignment line, the robot-poisoning line, the Goodfire line), so the count is not a count of independent votes.
- No 9D experiment, selector, or customer-facing claim is validated by this inventory. **No experiment is proposed or authorized here.**
- The direct set is what the *curated vault* contains. It is not a claim about the literature.

## Known gaps in the vault, verified against arXiv in this session

These are real, on-topic, and absent from `papers/`; each was resolved through the official arXiv export API rather than assumed:

| arXiv | Title | Why it belongs |
|---|---|---|
| `2404.01099` | What is in Your Safe Data? Identifying Benign Data that Breaks Safety | The single most on-point title in this literature: benign-data selection that degrades safety. |
| `2310.03693` | Fine-tuning Aligned Language Models Compromises Safety, Even When Users Do Not Intend To! | Foundational statement that ordinary fine-tuning data damages safety. |
| `2507.21509` | Persona Vectors: Monitoring and Controlling Character Traits in Language Models | The monitor side of persona-based harmful-data control; already cited in a first-party source note. |
| `2506.19823` | Persona Features Control Emergent Misalignment | The OpenAI model-diffing result the vault's own citations file already names. |
| `2510.07192` | Poisoning Attacks on LLMs Require a Near-constant Number of Poison Samples | The cheapness of poisoning, already cited in a first-party source note; the quantity that makes per-example detection hard. |

The last three were found by the source-corpus FTS pass over first-party notes, which is why the recall step matters: the vault's *own* analyses name papers the paper collection does not hold.

The bibliography of the newly added forecasting paper (`2609.35805`, roughly 60 references) was **not** swept, by the same no-recursive-ingestion rule applied to every other paper in this inventory, so it may name further on-point work that is not listed above. The identities named in its own discussion are curated here already: [[PPR-DOI-5DBC07B14DD1A7C0]], [[PPR-DOI-47951A6DB8ABDB9E]], [[PPR-ARXIV-2507.14805]].

## Prior-decision ledger and per-source audit trail

- **[F1] First-party assessment of `2606.12360`, written before this inventory.** Original `/Users/jonathangorbachev/dev/9d-learnability-research/previous/others/goodfire/03_data_and_learnability_work.md`; SHA-256 `d80c7a297ae0e156413fae9714b1af782063e2055a363bc18a575071bc9fde1a`; lines 9–53 and 140–156. It records the R² = 0.9 claim, and states: "R²=0.9 is against *behavior/concept scores*, not against retraining-based *task value*" and "everything they show is on LLM post-training and safety behavior, validated against behavior/concept scores, not against task-success counterfactuals in an embodied/robotics setting." This inventory reaches the same disposition independently from the paper's own text; the note is a first-party judgment, not external evidence.
- **[F2] First-party source note citing the poison-sample result.** `/Users/jonathangorbachev/dev/9d-reasoning/data-lit.md`; SHA-256 `2d1ced2519983daeaa3d8e63e82920ae3eca71017ca951961452459cefb5c502`; line 468, which binds `2510.07192` to the observation that "harm is cheap and does not scale with data". Used here only to explain the gap list, not as evidence for any harm claim.
- **[F3] First-party citations file.** `/Users/jonathangorbachev/dev/9d-reasoning/citations/citations.md`; SHA-256 `7ec32cacf4aaa530f15378a9e9d81345007471a1ad9da30fc486ffca41d353a5`; line 1127 lists `2506.19823`. Source of one gap row.
- **Earlier curation of `2609.37914`.** This session's refetch of `https://arxiv.org/pdf/2609.37914v1` reproduces SHA-256 `ab6f9385225eb980f82cd985b3f94b62b8c94e69c2e5a771f83e49f5ae7a0fbd`, byte-identical to `attachments/attribution-pair-20260930/2609.37914v1.pdf`, and the abstract page and DataCite captures hash-match as well. It is one study with one canonical note ([[PPR-DOI-039CB18BAFC29D89]]), not a second record.
- **Chronology.** `2609.37914` was curated earlier on 2026-09-30 with a claim and a synthesis; `2606.12360` and the Goodfire article are added by this curation. This synthesis was written after all of them, so its tiering is retrospective, not preregistered.
- **Queries and exclusions.** Saved query outputs and hashes: `attachments/harmful-training-data-safety-20260930/queries/` with `QUERIES.tsv`. Per-identity tier and reason for all 620 identities: the coverage receipt.

## Verdict

`retrieved-evidence-pattern`. The vault can answer the question — 22 directly relevant identities, with the closest external work being model-conditioned, retraining-tested attribution of harmful examples and a dataset-level forecaster that asks the same question before any training — but it can answer it only at recorded-reported depth for most of the set, the independence groups are unresolved, the five most on-point papers of this literature are missing from the collection, and no 9D experiment has ever been run against a safety endpoint. The strongest single caution in the set is that localizability bounds what data-level filtering achieves.

## Related work

- [[SYN-TASK-CONDITIONED-SUFFICIENCY-DATA-CURRICULUM-20260904]] — the task-endpoint version of the same question.
- [[SYN-DATA-AND-COMPONENT-ATTRIBUTION-20260930]] — data attribution versus internal component attribution, against the completed 9D herding study.
- [[SYN-ROBOT-SAFETY-LITERATURE-PLAN-20260903]] — the embodied harm inventory this note does not duplicate.
- [[PPR-DOI-5DBC07B14DD1A7C0]] with claims [[CLM-DOI-5DBC07B14DD1A7C0-DOLCI-SAFEGUARD-DEGRADATION]] and [[CLM-DOI-5DBC07B14DD1A7C0-SPARSE-SIGNAL-NOT-MODULABLE]].
- [[PPR-DOI-1A3EB2CD75A992E9]] with claims [[CLM-DOI-1A3EB2CD75A992E9-DECOMPOSED-BEATS-BASELINES]] and [[CLM-DOI-1A3EB2CD75A992E9-FILTER-MCQ-VS-BEHAVIORAL]] — alignment forecasting, the same question stated as a task.
- Endpoint entry point for the URL-only Goodfire article: [[maps/Literature Map]].
