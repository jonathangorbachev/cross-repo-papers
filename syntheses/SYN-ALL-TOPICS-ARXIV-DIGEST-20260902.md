---
type: synthesis
status: retrieved-evidence-pattern
question: "Which Sep 2 and carry-forward papers sharpen 9D fault axes for robot data value, world-action scaling, memory lifecycle, evidence use, temporal robustness, coalition attribution, and optimizer response?"
created_from_corpus: corpus-7ca780b83ff718e813410163
experiment_sources: []
eligibility_rule: "Metadata-resolved candidate set; no paper is claim-eligible until its immutable full text, conditions, controls, and reported results are extracted."
direct_studies: []
indirect_studies: []
excluded_studies: []
candidate_studies: ["PPR-ARXIV-2609.00188", "PPR-ARXIV-2609.01596", "PPR-ARXIV-2609.01215", "PPR-ARXIV-2609.01453", "PPR-ARXIV-2609.00868", "PPR-ARXIV-2609.01048", "PPR-ARXIV-2609.01360", "PPR-ARXIV-2609.00358", "PPR-ARXIV-2609.00366", "PPR-ARXIV-2609.00908", "PPR-ARXIV-2609.00941", "PPR-ARXIV-2609.01164", "PPR-ARXIV-2609.00002", "PPR-ARXIV-2609.00455", "PPR-ARXIV-2609.00048", "PPR-ARXIV-2609.00385", "PPR-ARXIV-2609.01061", "PPR-ARXIV-2609.01245", "PPR-ARXIV-2609.01059", "PPR-ARXIV-2609.01281", "PPR-ARXIV-2609.01455", "PPR-ARXIV-2609.00111", "PPR-ARXIV-2609.00829", "PPR-ARXIV-2609.00161", "PPR-ARXIV-2609.00293", "PPR-ARXIV-2609.01081", "PPR-ARXIV-2609.00079", "PPR-ARXIV-2609.00198", "PPR-ARXIV-2609.00977", "PPR-ARXIV-2606.05588", "PPR-ARXIV-2606.16208", "PPR-ARXIV-2607.06442", "PPR-ARXIV-2608.20784", "PPR-ARXIV-2605.15675", "PPR-ARXIV-2608.27996", "PPR-ARXIV-2608.28007", "PPR-ARXIV-2608.28375"]
digest_reported_crawl_records: 1399
digest_reported_new_submissions: 556
digest_reported_cross_submissions: 331
digest_reported_replacement_submissions: 512
metadata_verified_papers: 37
new_canonical_papers: 29
reused_canonical_papers: 8
full_text_extracted_papers: 0
tags: [synthesis, arxiv-digest, triage, 9d]
---

# All-Topics arXiv Digest for 9D Lanes, 2026-09-02

## Decision

This is an organized **retrieved evidence pattern**, not a literature consensus. The official arXiv API resolves all 37 linked identities: 29 new canonical records and 8 unchanged carry-forward records. No paper has yet received full-text extraction, paper-level claim notes, or an independence/comparability audit.

## Executive summary

The user-provided digest judges Sep 2 stronger than Sep 1 for robotics and memory while still leaving the datapoint-valuation gap open. Its center of gravity is world-action scaling and execution-grounded evaluation: [[PPR-ARXIV-2609.00188|ZimaBlue]] for action-free video-to-control scaling, [[PPR-ARXIV-2609.01596|Facet-0]] for contact-aware action value, [[PPR-ARXIV-2609.01215|REFACTOR-VLA]] for behaviorally typed skills, and [[PPR-ARXIV-2609.01453|Temporal Robustness]] for speed-conditioned imitation failures.

The digest identifies [[PPR-ARXIV-2609.00868|The Visual Insensitivity Gap]] and [[PPR-ARXIV-2609.01048|Lagged Coupling]] as the strongest mechanistic additions because both separate readable representations from causally used representations. It reports no resolution-conditioned, signed, model-conditional, coalition-aware, observable-declared, checkpoint-indexed, rollout-linked per-candidate robot-experience value with calibrated abstention.

## Retrieval coverage and provenance

- Digest-reported crawl: **1,399 unique records**: 556 new, 331 cross, and 512 replacement submissions. The section counts sum to 1,399, but no crawl receipt or raw record set was supplied, so coverage is not independently verified.
- Canonical identities in this digest: **37**.
- New canonical notes: **29**; reused carry-forward notes: **8**.
- Official API identities and abstracts resolved: **37/37**.
- New Sep 2 IDs present in frozen local ledger `corpus-7ca780b83ff718e813410163`: **0/29**.
- Carry-forward immutable versions changed since Sep 1: **0/8**.
- DOI aliases reported by arXiv: **0**; withdrawn/retracted abstracts: **0**.
- Full texts extracted: **0/37**; atomic external claim notes created: **0**.

## Promote

| Paper | Lane | Digest-provided relevance | 9D read | Boundary |
|---|---|---|---|---|
| [[PPR-ARXIV-2609.00188|ZimaBlue]] | world-action / robotics data scaling | Scales world-action-model pretraining from action-free egocentric human and robot video into control; the digest reports 30 Hz action prediction and real-robot zero-shot success rising from 36.1% to 77.8% after scaling beyond 120,000 hours. | Strong Sep 2 WAM comparator: physical experience can be action-free yet useful, without providing per-datapoint value. | Abstract-level metadata only; full text has not been independently extracted or replicated. |
| [[PPR-ARXIV-2609.01596|Facet-0]] | contact-rich VLA / value-conditioned control | Predicts contact consequences with joint action-wrench proposals and a distributional Action-Wrench Critic trained from deployment rollouts; the digest reports 82% mean success versus 15% for the strongest baseline. | Closest new robotics record to grounded action value, while remaining action valuation rather than datapoint valuation. | Abstract-level metadata only; full text has not been independently extracted or replicated. |
| [[PPR-ARXIV-2609.01215|REFACTOR-VLA]] | skill abstraction / coalition resolution | Builds typed motor-program libraries through a behavioral-equivalence kernel over latent-world-model rollouts, with MDL and return-preservation admission gates. | Define skill resolution through behavioral equivalence and return preservation rather than language or embedding similarity. | Abstract-level metadata only; full text has not been independently extracted or replicated. |
| [[PPR-ARXIV-2609.01453|Temporal Robustness in Dexterous Imitation]] | robot evaluation / temporal failure modes | The digest reports equal nominal success but substantial speed-conditioned divergence: expert 84% versus ACT 53% at maximum demonstrated speed, with 35 of 47 ACT failures attributed to insertion misalignment. | Adds execution speed as a conditioning axis: nominally sufficient demonstrations may fail under temporal perturbation. | Abstract-level metadata only; full text has not been independently extracted or replicated. |
| [[PPR-ARXIV-2609.00868|The Visual Insensitivity Gap]] | sample-level evidence use / mechanistic audit | The digest reports nearly unchanged next-token distributions after blurring relevant visual regions on 40%–97% of samples while vision-tower probes still detect the perturbation. | Encoder decodability is not evidence that the policy causally uses the encoded evidence. | Abstract-level metadata only; full text has not been independently extracted or replicated. |
| [[PPR-ARXIV-2609.01048|Lagged Coupling]] | mechanistic interpretability / readable-vs-causal lag | Across Pythia scales, the digest reports that probe readability appears before beneficial steering, with causal write-in below 0.11% of representation headroom. | Strong comparator for the dynamical-invariant versus decodable-correlate distinction. | Abstract-level metadata only; full text has not been independently extracted or replicated. |
| [[PPR-ARXIV-2609.01360|EDGE]] | multi-error attribution / coalition structure | Constructs error-dependency graphs from observed failures and validates causal subsets through counterfactual rollout rather than isolated root-cause labels. | Attribution should preserve dependency structure rather than only pointwise credit. | Abstract-level metadata only; full text has not been independently extracted or replicated. |
| [[PPR-ARXIV-2609.00358|Hierarchical Hebbian Memory]] | memory architecture / read-write separation | Uses working, routed episodic, and semantic banks with regulated read/write routing and a causal read-before-write lifecycle; the digest reports gains across Omniglot, CORe50, and delayed association. | Memory should be stratified by timescale and write lifecycle rather than treated as one flat store. | Abstract-level metadata only; full text has not been independently extracted or replicated. |
| [[PPR-ARXIV-2609.00366|Counterfactual Fragility Certificates]] | evidence-failure audit / detectability | Creates recomputable audit objects for high-confidence brittleness under declared evidence-failure protocols; the digest reports 0.915 AUROC and 88.9% capture under a 20% review budget. | A calibrated abstention analogue: evaluate where evidence support fails, not uncertainty alone. | Abstract-level metadata only; full text has not been independently extracted or replicated. |
| [[PPR-ARXIV-2609.00908|Knowing When to Stop]] | VLA execution / internal confidence | Uses cross-attention dynamics to adapt VLA action-chunk length and reports improved results across RoboTwin 2.0, LIBERO, and real manipulation. | Potential low-cost observable for action-execution confidence in rollout audits. | Abstract-level metadata only; full text has not been independently extracted or replicated. |
| [[PPR-ARXIV-2609.00941|ProxPI]] | control / learned-prior mismatch | Shows that policy-centered sampling can discard optimizer corrections under learned-prior mismatch, with simulation and real-robot evaluation. | Response-operator analogue: prior guidance can be harmful when it suppresses the optimizer correction path. | Abstract-level metadata only; full text has not been independently extracted or replicated. |
| [[PPR-ARXIV-2609.01164|Early Warning Signals Can Vanish or Amplify]] | detectability / dynamical systems | Shows that early-warning signals depend on observation geometry, inertia, and noise; non-detection need not mean that no transition is approaching. | Supports a geometry-conditioned detectability floor rather than a universal signal threshold. | Abstract-level metadata only; full text has not been independently extracted or replicated. |

## Watch

| Paper | Lane | Why watch | Boundary |
|---|---|---|---|
| [[PPR-ARXIV-2609.00002|HyperWorld]] | higher-order world models / hypergraph structure | Higher-order state serialization for textual world models; relevant to hypergraph/HFN structure, but confined to LLM agents. | Abstract-level metadata only; full text has not been independently extracted or replicated. |
| [[PPR-ARXIV-2609.00455|Belief-Based World Model]] | partial observability / belief state | Exposes belief under partial observability and provides a useful memory-state interface; the digest notes no numeric abstract result. | Abstract-level metadata only; full text has not been independently extracted or replicated. |
| [[PPR-ARXIV-2609.00048|GUI-CC]] | agent world models / multi-step consistency | Uses 500 offline GUI trajectories and 200 online tasks to separate one-step plausibility from multi-step environment consistency. | Abstract-level metadata only; full text has not been independently extracted or replicated. |
| [[PPR-ARXIV-2609.00385|WM-RMoE Overtaking]] | autonomous driving / cumulative risk | Models trajectory-level cumulative risk in a latent world model for autonomous overtaking; useful as an HFN/WAM safety analogue. | Abstract-level metadata only; full text has not been independently extracted or replicated. |
| [[PPR-ARXIV-2609.01061|SG-RL for MPC]] | MPC / solver-gradient reinforcement learning | Keeps closed-loop return as the objective while using solver-gradient guidance; the digest reports up to 70.6% fewer samples and 54% higher return than GB-PL baselines. | Abstract-level metadata only; full text has not been independently extracted or replicated. |
| [[PPR-ARXIV-2609.01245|Outcome-Only RL for Long-Horizon Agents]] | sparse outcome reinforcement learning | Diagnoses signal starvation under outcome-only learning; useful for rollout-group mixture reasoning but not robot datapoint value. | Abstract-level metadata only; full text has not been independently extracted or replicated. |
| [[PPR-ARXIV-2609.01059|Dyn-3D]] | counterfactual 3D / intervention audit | Provides a counterfactual 3D-rendering benchmark for ego-motion ambiguity and a useful intervention-audit pattern. | Abstract-level metadata only; full text has not been independently extracted or replicated. |
| [[PPR-ARXIV-2609.01281|EmbodiedSkills]] | VLA skill interfaces / memory benchmark | Provides an executable-skill interface for VLA agents; the digest highlights strong broad results but only 12.5% on memory-dependent RMBench tasks. | Abstract-level metadata only; full text has not been independently extracted or replicated. |
| [[PPR-ARXIV-2609.01455|When Safety Routing Breaks]] | alignment / response geometry | Uses Fisher geometry to analyze alignment fragility after benign fine-tuning; useful as a response-geometry analogue. | Abstract-level metadata only; full text has not been independently extracted or replicated. |
| [[PPR-ARXIV-2609.00111|Qwen-Drive-1.0]] | driving VLM / 3D representation probing | Adds an inspectable 3D BEV probe in a driving VLM and is relevant to representation/interface audits. | Abstract-level metadata only; full text has not been independently extracted or replicated. |
| [[PPR-ARXIV-2609.00829|HarnessEvolve]] | agent self-evolution / trajectory credit | Learns from reference trajectories for agent self-evolution; credit-assignment framing is relevant but the setting remains broad and agentic. | Abstract-level metadata only; full text has not been independently extracted or replicated. |
| [[PPR-ARXIV-2609.00161|IMPACT]] | world-action models / interaction maps | Uses attention as an interaction map for WAM training on robot-arm and human-hand manipulation; promising but not a value score. | Abstract-level metadata only; full text has not been independently extracted or replicated. |
| [[PPR-ARXIV-2609.00293|Slow to See, Slow to Suppress]] | multimodal context-memory conflict | Studies modality asymmetry in context-memory conflict, with visual entities slower to align and suppress parametric recall. | Abstract-level metadata only; full text has not been independently extracted or replicated. |
| [[PPR-ARXIV-2609.01081|StateSwap]] | mechanistic intervention interface | Uses special-token hidden-state interventions for support elimination; retain as a mechanistic-intervention interface watch item. | Abstract-level metadata only; full text has not been independently extracted or replicated. |
| [[PPR-ARXIV-2609.00079|Space-Time Transform]] | control memory / barrier functions | Uses memory-augmented control barrier functions; the digest reports more than 99% reduction in control variation in simulations. | Abstract-level metadata only; full text has not been independently extracted or replicated. |
| [[PPR-ARXIV-2609.00198|Lagrangian View of Flow Matching]] | flow matching / trajectory geometry | Gives a particle-centric flow-matching derivation useful for WAM trajectory-geometry intuition, without direct robotics valuation. | Abstract-level metadata only; full text has not been independently extracted or replicated. |
| [[PPR-ARXIV-2609.00977|Information Geometry of Non-equilibrium Quantum States]] | physics / response geometry | Develops mixed metric structure on an extended information manifold; retain only as a physics-adjacent response-geometry watch item. | Abstract-level metadata only; full text has not been independently extracted or replicated. |

## Carry-forward from the three-month datapoint-valuation expansion

| Paper | Family | Why it remains | Boundary |
|---|---|---|---|
| [[PPR-ARXIV-2606.05588|Auditing Demonstration Curation Metrics]] | robot curation audit | Still the cleanest warning that high curation AUROC can diverge from realized policy success and therefore keeps rollout-linked truth in the ledger. | Not a Sep 2 discovery; existing canonical note and immutable version are reused. |
| [[PPR-ARXIV-2606.16208|ATHENA]] | robot influence | Still the robot influence scaling anchor, while retaining Hessian-inverse, checkpoint, and loss/retention-proxy limits. | Not a Sep 2 discovery; existing canonical note and immutable version are reused. |
| [[PPR-ARXIV-2607.06442|SIEVE]] | structure-aware selection | Still the main structure-aware robot selector, but model-free, unsigned, and medoid-biased rather than corrective-value aware. | Not a Sep 2 discovery; existing canonical note and immutable version are reused. |
| [[PPR-ARXIV-2608.20784|Rethinking Demonstration Unlearning]] | retrain-calibrated audit | Still closest to a measurement primitive because it compares behavioral and membership evidence against retrain nulls. | Not a Sep 2 discovery; existing canonical note and immutable version are reused. |
| [[PPR-ARXIV-2605.15675|Interaction-Aware Influence Functions]] | coalition influence | Still blocks the claim that nobody models interactions; Sep 2 adds no robot-rollout counterpart. | Not a Sep 2 discovery; existing canonical note and immutable version are reused. |
| [[PPR-ARXIV-2608.27996|aeSFT]] | sequential decision certificate | Still the strongest batch-level decision certifier with honest non-rejection, not a per-candidate value estimator. | Not a Sep 2 discovery; existing canonical note and immutable version are reused. |
| [[PPR-ARXIV-2608.28007|Exact Risk Ratios]] | resolution theory | Still the clean theoretical support for budget-conditioned selection risk. | Not a Sep 2 discovery; existing canonical note and immutable version are reused. |
| [[PPR-ARXIV-2608.28375|Localizing Global Discrepancies]] | coalition-only signal | Still the formal reminder that isolated-item signal can be zero while group signal carries the effect. | Not a Sep 2 discovery; existing canonical note and immutable version are reused. |

## Topic synthesis

### Datapoint valuation and curation

The digest reports no new robot-manipulation datapoint-value method in the ATHENA/SIEVE/CUPID/DataMIL line. [[PPR-ARXIV-2609.01360|EDGE]] contributes dependency-aware multi-error attribution, [[PPR-ARXIV-2609.00366|Counterfactual Fragility Certificates]] contributes recomputable evidence-failure audits, and [[PPR-ARXIV-2609.00868|The Visual Insensitivity Gap]] makes sample-level evidence use measurable. These records sharpen observable, intervention, dependency, and detectability axes rather than closing the estimand gap.

### Robotics, memory, and world-action models

The supplied robotics cluster assigns distinct roles to [[PPR-ARXIV-2609.00188|ZimaBlue]] (WAM scaling), [[PPR-ARXIV-2609.01596|Facet-0]] (contact value), [[PPR-ARXIV-2609.01215|REFACTOR-VLA]] (skill resolution), [[PPR-ARXIV-2609.01453|Temporal Robustness]] (evaluation failure), and [[PPR-ARXIV-2609.00908|Knowing When to Stop]] (internal execution signal). [[PPR-ARXIV-2609.00358|Hierarchical Hebbian Memory]] is the closest CELL architecture analogue through its read-before-write lifecycle and multiple memory timescales, but it is not a robot-policy memory result.

### Mechanistic interpretability and intervention validity

[[PPR-ARXIV-2609.00868|The Visual Insensitivity Gap]] and [[PPR-ARXIV-2609.01048|Lagged Coupling]] preserve the key measurement warning: internal sensitivity or probe readability does not establish causal use by the output policy. [[PPR-ARXIV-2609.00293|Slow to See, Slow to Suppress]] and [[PPR-ARXIV-2609.01081|StateSwap]] extend the theme into modality conflict and intervention interfaces but remain watch items.

### Energy, spectral, and response-operator theory

The digest combines [[PPR-ARXIV-2609.00941|ProxPI]] on learned priors suppressing optimizer correction, [[PPR-ARXIV-2609.01061|SG-RL]] on bounded solver-gradient guidance under a closed-loop objective, [[PPR-ARXIV-2609.01164|Early Warning Signals]] on geometry-conditioned detectability, and [[PPR-ARXIV-2609.00198|A Lagrangian View of Flow Matching]] on trajectory geometry. These are theory-adjacent comparators, not direct 9D/CELL evidence.

## Explicit negatives and claim boundary

The digest reports no Sep 2 update to the ATHENA, SIEVE, CUPID, DataMIL, Demo-SCORE, TRAK, or BIF anchor set; no exact per-candidate add/delete/retrain robot-policy counterfactual against closed-loop return; and no joint treatment of coalition structure, signed harm, checkpoint indexing, and calibrated abstention for robot demonstrations. These are **digest-level negatives**, not independently audited absence claims. No external claim note or consensus label is therefore created.

## Recommended extraction order from the supplied digest

1. ZimaBlue, Facet-0, REFACTOR-VLA, and Temporal Robustness for the robotics/WAM cluster.
2. Visual Insensitivity Gap and Lagged Coupling for readable-correlate versus causal-readout controls.
3. EDGE, Counterfactual Fragility Certificates, and Hierarchical Hebbian Memory for dependency attribution, evidence-failure certificates, and memory lifecycle.
4. Keep the three-month datapoint-valuation anchors open; Sep 2 adds axis-specific evidence but does not close the main gap.

## Audit trail

- Corpus snapshot: [[Corpus Snapshot Receipt|`corpus-7ca780b83ff718e813410163`]]
- Input: user-provided digest titled “All-Topics arXiv Digest for 9D Lanes, 2026-09-02.”
- Metadata retrieval: official arXiv export API on 2026-09-02 local time.
- Identity check: 37 requested IDs and 37 returned records; official titles are recorded and supplied shorthand labels are preserved as digest labels.
- Version check: all 8 carry-forward records remain on the immutable versions stored for Sep 1.
- Original full texts reopened: none.
- Quotations verified: only author abstracts returned by the API; digest prose is not treated as quotation.
- Duplicate/independence groups checked: canonical arXiv IDs are unique; scientific independence remains unresolved pending authorship, institution, dataset, and model-lineage extraction.
