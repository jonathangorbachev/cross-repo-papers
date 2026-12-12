---
type: synthesis
provenance: mixed
synthesis_id: SYN-ALL-TOPICS-ARXIV-DIGEST-20260925
title: "All-Topics arXiv Digest for 9D Lanes, 2026-09-25: import, identity verification, and C2C classification"
status: retrieved-evidence-pattern
created: 2026-09-26
corpus_snapshot: corpus-92b04db81c08890e2d3e26df
digest_artifact: "attachments/digests/all-topics-arxiv-digest-20260925.md"
digest_artifact_sha256: "9d33408f85d3495777f619c71ec5109b15bcc19b356e78724b9e1aa36f72c9bc"
coverage_receipt: "generated/all-topics-arxiv-digest-20260925-coverage.json"
denominator_ids: 68
new_notes: 65
withdrawn_ineligible_notes: 3
reused_notes: 0
c2c_directly_relevant: 1
c2c_partial: 5
c2c_excluded: 59
tags: [synthesis, all-topics-arxiv-digest, external-literature, c2c]
---

# All-Topics arXiv Digest for 9D Lanes, 2026-09-25

## Decision

Import the user-supplied Sep 25 digest as identity-verified, metadata-level paper notes (no full-text audit), preserve the three withdrawn identities as ineligible records, and classify every identity against the frozen C2C bridge proposition. Result: 68 identities resolved; 65 new active notes, 3 withdrawn-ineligible notes, 0 reused; 1 directly relevant to the C2C proposition, 5 partial/changed-estimand, 59 excluded with a reason, 3 invalidated.

## What was imported and how it was verified

- Digest artifact frozen at [[attachments/digests/all-topics-arxiv-digest-20260925|attachments/digests/all-topics-arxiv-digest-20260925.md]] (SHA-256 `9d33408f85d3495777f619c71ec5109b15bcc19b356e78724b9e1aa36f72c9bc`), recovered byte-exact from the Hermes session store (skill wrapper stripped, digest body preserved); identifier list in `attachments/digests/all-topics-arxiv-digest-20260925.ids.json`.
- The digest reports 1,347 listing records, a 180-record shortlist, 65 annotated papers, and 3 withdrawn status checks. Only the 68 identities carrying an arXiv link are enumerable from the artifact; the other 115 shortlist records are a declared coverage gap, not excluded candidates.
- Each identity was resolved against the official arXiv export API, the live abstract page (hashed), and DataCite (title agreement 68/68). Withdrawal notices confirmed on the live page for `2608.06825`, `2608.24098`, `2608.25326` (arXiv administrative withdrawal, v2 dated 2026-09-24); those notes carry `eligibility_status: withdrawn-ineligible` and may not support any claim.
- Dedup on canonical `arxiv`/`doi` frontmatter: 0 collisions with existing notes; 0 overlap with the Sep 24 digest denominator and 0 overlap with the 101-candidate C2C external denominator.
- Full-body scan of the indexed source corpus (4,320 documents, snapshot `corpus-92b04db81c08890e2d3e26df`) for every ID: 0 hits.
- Digest annotations ("finding", "relevance and boundary") are carried into each note as user-supplied triage, not as author claims or audited evidence. The digest's own program-level recommendations (FROST baseline, four-cell continuation test, feature panel, decision regret, memory gate, NS-ATTENTION substrate) are the digest author's proposals; they are not imported as claims.

## C2C classification

Frozen proposition: [[SYN-C2C-LATENT-BRIDGE-INTERPRETABILITY-CONTINUATION-20260923]] §1 (population `nics-efc/C2C_Fuser`, Qwen3-4B→Qwen3-0.6B; intervention: the bridge write W and its components; comparators receiver-alone / sender-swapped / mean-sender / norm-matched random / shrunk; outcome: which components are read, through which cells, and whether any carries a state the receiver did not hold).

### Directly relevant (1)

- [[PPR-DOI-D05CFBC727654F70|Tracking States or Tracking Cosets? An Algebraic Account of Learned State Tracking]] (`2609.29951v1`)
  - Why: Recurrent-state subspace swaps transfer donor coset information through a shared suffix, verified against an exact algebraic ground truth (running products in finite groups; A5 non-normal cosets in low-dimensional subspaces). This is the same estimand as belief-transport Step 4: does a transplanted internal state carry information the recipient did not hold, scored against a generator you own. Also supplies a census result: Transformers recover only normal-subgroup coset partitions, recurrent nets pass through non-normal stages.
  - Limit: Population is small Transformers/RNNs trained from scratch on group products, not a released cross-model bridge; the swap is within one model's recurrent state, not a projector write into another model's cache.

### Partial / changed estimand (5)

- [[PPR-DOI-14FDF601521C9D48|Thinking Leakage: A Causal Audit of NoThink Post-Training in Hybrid Reasoning Models]] (`2609.28682v1`) — Bidirectional steering along a single base-derived activation direction, with a causal-mediation leakage ratio (42–79%) across nine checkpoints. A template for asserting that a direction is used, not just readable; the first-party refusal-direction edits were indistinguishable from random directions, so this is the standard a bridge-side direction would have to meet. Single model, post-training audit.
- [[PPR-DOI-6312183089C7B4D7|Reasoning Instructions Can Break Answer Decoding in Vision--Language Models]] (`2609.29278v1`) — Answer information stays linearly recoverable in late-layer hidden states (probe 78.94%) while the immediate readout fails (45.48%) under a CoT prefix. Same shape as the first-party teacher-forced belief readouts failing on coverage while a probe/gradient monitor works: separate 'state not present' from 'readout interface mismatch'. Single VLM, no cross-model write.
- [[PPR-DOI-00AFA3D4D79F6C67|HiPACE: Hierarchical Phase-Boundary Analysis and Controlled Evaluation of Feature Absorption in Sparse Autoencoders]] (`2609.29551v1`) — Closed-form SAE parent/child absorption boundary λc(k,α)=α²k/(k−1) with held-out families and a failed preregistered instance-level proxy. Bears on why the two first-party feature-dictionary routes failed: one atom need not equal one concept, and family-level directions can be the cost-optimal code. Pythia-160m SAEs only.
- [[PPR-DOI-5C35907E48AB5B58|FlashLoop: Fast and Memory-Efficient Looped Transformers via Lazy Updates]] (`2609.29812v1`) — KV residuals between adjacent loops concentrate on a sparse, stable subset of tokens/key columns and become low-bit quantizable. An observation about which part of a KV cache carries state change, adjacent to the tail-8-token concentration of the bridge write. Looped Transformer inference, no cross-model write.
- [[PPR-DOI-4D35C75F1F710994|When Can Agents Forget Their Reasoning? ICLR for Long-Horizon Agent Context Compression]] (`2609.29875v1`) — Activation patching and probing show historical reasoning becomes replaceable once derived state is externalized; deletion produces nonlinear 'trajectory amplification'. Adjacent to the μ/δ question of what the receiver actually needs from a prefix. Text-channel agent, no latent bridge.

### What this changes for the running belief-transport study

Nothing in the frozen `safe` protocol is overturned. One method note for a later protocol version: 2609.29951 shows a recurrent-state subspace swap verified against an exact algebraic ground truth, which is the within-model analogue of the belief-transport Step 4 transplant test; its "swap carries donor coset through a shared suffix" endpoint is a candidate positive control the bridge study lacks. New child identity under gate step 6, not a replication.

### Invalidated: withdrawn records (3)

- [[PPR-DOI-B09CB877E053C051|Multiscale Reward Hedging from Correct Demonstrations]] (`2608.06825v2`) — withdrawn by arXiv (unverifiable authorship and affiliation), v2 2026-09-24; preserved as an ineligible identity.
- [[PPR-DOI-68C0956C5DFE36E8|The Sharp Tail of Uniform Stability]] (`2608.24098v2`) — withdrawn by arXiv (unverifiable authorship and affiliation), v2 2026-09-24; preserved as an ineligible identity.
- [[PPR-DOI-87DC701D83F7A8A6|Two Dimensions Govern Agnostic Multiclass Transductive Learning]] (`2608.25326v2`) — withdrawn by arXiv (unverifiable authorship and affiliation), v2 2026-09-24; preserved as an ineligible identity.

### Excluded (59), by lane


**Data valuation, learnability, curriculum, and intervention effects** (10)

- [[PPR-DOI-6004A2A466F28AF9|Adversarial Closed-Loop Curriculum for Evolving Role-Playing Agents]] (`2609.28609v1`) — outside the frozen C2C proposition: learnability/data-value lane (belongs to the learner-state program, not the bridge)
- [[PPR-DOI-C8E1F5B402F14965|The Mechanics of Delta Learning: Target Design for Generalizable Scientific Machine Learning]] (`2609.28782v1`) — outside the frozen C2C proposition: learnability/data-value lane (belongs to the learner-state program, not the bridge)
- [[PPR-DOI-2EAAD5F817CB8874|An Analysis of Streaming Deep Reinforcement Learning for Adaptive Continual Learning in Robotics]] (`2609.28807v1`) — outside the frozen C2C proposition: learnability/data-value lane (belongs to the learner-state program, not the bridge)
- [[PPR-DOI-3B4E5A014BE32DFB|Learning from Mixed-Quality Deployment Experience for Robot Manipulation]] (`2609.29000v1`) — outside the frozen C2C proposition: learnability/data-value lane (belongs to the learner-state program, not the bridge)
- [[PPR-DOI-F1F36484F44BEF3A|Transformers as Cross-Task Learners: Shared Structure Drives Sample Efficiency in In-Context Learning]] (`2609.29060v1`) — outside the frozen C2C proposition: learnability/data-value lane (belongs to the learner-state program, not the bridge)
- [[PPR-DOI-FD05DE860CCCC6B6|CounterRoute: Self-Routed Reasoning via Hierarchical Counterfactual Credit Assignment]] (`2609.29109v1`) — outside the frozen C2C proposition: learnability/data-value lane (belongs to the learner-state program, not the bridge)
- [[PPR-DOI-FC84047E39E1BF93|Machine Unlearning for Gibbs Supervised Learning Algorithms]] (`2609.29409v1`) — outside the frozen C2C proposition: learnability/data-value lane (belongs to the learner-state program, not the bridge)
- [[PPR-DOI-0AF31812DB81C3C6|Let Training Guide Selection: Online Synthetic Data Filtering via Real-Anchored Utility]] (`2609.29988v1`) — outside the frozen C2C proposition: learnability/data-value lane (belongs to the learner-state program, not the bridge)
- [[PPR-DOI-A16A794346FC711D|Self-Play Pretraining with Zero Data]] (`2609.30063v1`) — outside the frozen C2C proposition: learnability/data-value lane (belongs to the learner-state program, not the bridge)
- [[PPR-DOI-C8CFDEE760673D43|Intrinsic-Extrinsic Coupling in Learning Dynamics]] (`2609.30185v1`) — continuation-conditioned intervention value is the learnability program's estimand (data → learner update), not the bridge's (write → receiver read); recorded for that program

**Energy models, statistical mechanics, stochastic dynamics, and spectral graphs** (8)

- [[PPR-DOI-4E47C790E97F25BD|Global Convergence of Third-Order Langevin Dynamics for Non-Convex Optimization via Simulated Annealing]] (`2609.28611v1`) — outside the frozen C2C proposition: EBM/statistical-mechanics lane
- [[PPR-DOI-2FF0F3436EC02AE4|RLVR landscapes for iterated multiplications can be benign: Insights from spin-glass theory]] (`2609.28625v1`) — outside the frozen C2C proposition: EBM/statistical-mechanics lane
- [[PPR-DOI-4D15797FEB6B39FF|Associative Memory for Quantum Entangled States]] (`2609.28726v1`) — outside the frozen C2C proposition: EBM/statistical-mechanics lane
- [[PPR-DOI-6805231A036AD402|Spectral Graph Neural Networks with Hermite Polynomials: A Comprehensive Study]] (`2609.28979v1`) — outside the frozen C2C proposition: EBM/statistical-mechanics lane
- [[PPR-DOI-DF870867693180D6|On the numerical limitations of dual Koopman von Neumann embeddings for solving conservative nonlinear ordinary differential equations on quantum computers]] (`2609.28999v1`) — outside the frozen C2C proposition: EBM/statistical-mechanics lane
- [[PPR-DOI-9F699DDA4762B22E|Amplified Memory and Finite-Time Regularity in Driven Non-Hermitian Systems]] (`2609.29137v1`) — outside the frozen C2C proposition: EBM/statistical-mechanics lane
- [[PPR-DOI-74CB6E2F6B7E3887|Dynamical Diversity for Reservoir Computing in Reconfigurable Nanomechanics]] (`2609.29532v1`) — outside the frozen C2C proposition: EBM/statistical-mechanics lane
- [[PPR-DOI-70186AB8B18502B6|Boolean threshold functions, neuron capacity, and memory retrieval]] (`2609.29756v1`) — outside the frozen C2C proposition: EBM/statistical-mechanics lane

**Memory systems, persistence, retrieval scope, and retention** (8)

- [[PPR-DOI-D515EEF2016B42CF|Persistent Memory Through Triple-Loop Consolidation Under Stochastic Unit Turnover]] (`2603.27188v3`) — outside the frozen C2C proposition: agent/robot memory lane, text or symbolic channel
- [[PPR-DOI-F636F8E7EB5DCB40|TWIST: A Proposed Benchmark for Intervention Quality in Conversational Memory, with a Human-Validated Draft-Alignment]] (`2609.28575v1`) — outside the frozen C2C proposition: agent/robot memory lane, text or symbolic channel
- [[PPR-DOI-E17D3FDA5A5D5024|OCC4M: Object-Centric 4D Memory for Spatiotemporal Reasoning in Long-Horizon Manipulation]] (`2609.28798v1`) — outside the frozen C2C proposition: agent/robot memory lane, text or symbolic channel
- [[PPR-DOI-748AC21C9A43632D|The Tokens Remember: When Tokenization Bypasses Knowledge Editing and Unlearning]] (`2609.29045v1`) — alternative tokenizations bypass edits within one released model; the C2C pair shares a tokenizer family, and no editing is involved
- [[PPR-DOI-E58B29C6441B603C|Scope Before You Persist: Preventing Cross-Family Interference in Agent Memory]] (`2609.29144v1`) — outside the frozen C2C proposition: agent/robot memory lane, text or symbolic channel
- [[PPR-DOI-1EE2A85CE931042D|BridgeMem: Causal Dyadic Transition Residuals for Temporal Knowledge Graph Forecasting]] (`2609.29268v1`) — outside the frozen C2C proposition: agent/robot memory lane, text or symbolic channel
- [[PPR-DOI-07CF46362CAE8F1C|ERRAND: Budgeted Maintenance of Agent Memory]] (`2609.29545v1`) — outside the frozen C2C proposition: agent/robot memory lane, text or symbolic channel
- [[PPR-DOI-1383680296E7820B|C3M: Cross-Session Multimodal Memory Maintenance for Long-Horizon Tasks]] (`2609.29735v1`) — outside the frozen C2C proposition: agent/robot memory lane, text or symbolic channel

**Non-modal amplification, input-output operators, and pseudospectral boundaries** (3)

- [[PPR-DOI-B240FFF0F5E92FE5|Network Design against the Bullwhip Effect in Complex Supply Chains]] (`2609.28823v1`) — outside the frozen C2C proposition: pseudospectra lane, physics substrate, not applied to the bridge
- [[PPR-DOI-CBB1DEB0BF40B002|Global modal/non-modal analysis of high-enthalpy Martian entry vehicles]] (`2609.28885v1`) — outside the frozen C2C proposition: pseudospectra lane, physics substrate, not applied to the bridge
- [[PPR-DOI-C94D915DAEF0BD45|Modelling dynamic systems transfer functions from events in computational neuromorphic imaging]] (`2609.29863v1`) — outside the frozen C2C proposition: pseudospectra lane, physics substrate, not applied to the bridge

**Reasoning, causal audits, validation, and selective compute** (4)

- [[PPR-DOI-CA46058684BD9C75|Evaluating Explanation-Driven Vision-Language Reasoning via Generation Order Interventions]] (`2609.29496v1`) — outside the frozen C2C proposition: reasoning/evaluation lane, single-model
- [[PPR-DOI-4BA66D2615FCFAF8|The Impossible Trinity of Time-Series Validation: A Conservation Law among Training Sufficiency, Test Coverage, and Temporal Causality]] (`2609.29530v1`) — outside the frozen C2C proposition: reasoning/evaluation lane, single-model
- [[PPR-DOI-85DC508AE17173DC|To Think or Not to Think: Allocating Reasoning Where It Helps]] (`2609.29664v1`) — outside the frozen C2C proposition: reasoning/evaluation lane, single-model
- [[PPR-DOI-9FB269E65F4D602F|SAGE: Mitigating Long-Horizon Reasoning Biases via Topological Guidance]] (`2609.30192v1`) — outside the frozen C2C proposition: reasoning/evaluation lane, single-model

**Representation geometry, SAEs, spectral features, and optimizer mechanics** (12)

- [[PPR-DOI-492B7BE0F81BB7EA|Spectral Deflation for Factorization-Free Matrix Filtering in Muon and Semidefinite Programming]] (`2609.21102v2`) — outside the frozen C2C proposition: representation/optimizer lane, no cross-model state transfer
- [[PPR-DOI-D0CD3D6ECC5BEF8E|NS-ATTENTION: Newton-Schulz Transformations of Attention Outputs in Vision Transformers]] (`2609.27735v2`) — outside the frozen C2C proposition: representation/optimizer lane, no cross-model state transfer
- [[PPR-DOI-22B37416792A0B2D|CARE: Condition-Aware Representation Regularization for Diffusion Models]] (`2609.28561v1`) — outside the frozen C2C proposition: representation/optimizer lane, no cross-model state transfer
- [[PPR-DOI-FF67C7D3DD022323|Direction-Scale Decomposition in Action Representation: Rethinking What to Tokenize for Vision-Language-Action Models]] (`2609.28865v1`) — outside the frozen C2C proposition: representation/optimizer lane, no cross-model state transfer
- [[PPR-DOI-6684A854F454EF1F|IronViT: Toward Efficient Generalist Visual Representation Learning]] (`2609.29252v1`) — outside the frozen C2C proposition: representation/optimizer lane, no cross-model state transfer
- [[PPR-DOI-F4F54FC637E911CA|Learning a Flow to Self-Supervised Representations]] (`2609.29350v1`) — outside the frozen C2C proposition: representation/optimizer lane, no cross-model state transfer
- [[PPR-DOI-FCC07764022F4F4C|Learning Operators of Geometry with an Interface Autoencoder]] (`2609.29437v1`) — outside the frozen C2C proposition: representation/optimizer lane, no cross-model state transfer
- [[PPR-DOI-A467FAF80271EFB0|Task-Aware Spectral Pruning: A Mixture-of-Masks Framework for Efficient LLM Inference]] (`2609.29499v1`) — module-ablation spectral calibration; model-dependent applicability gate is a useful program-level pattern but the intervention is pruning, not a cache write
- [[PPR-DOI-085D492A1435876D|Spectral-Guided Diffusion: Accelerating Inference via Static Spectral Layer Scheduling]] (`2609.29505v1`) — outside the frozen C2C proposition: representation/optimizer lane, no cross-model state transfer
- [[PPR-DOI-000681D8E4EA20EA|Generalized Graph Variational Autoencoders: Bounded Divergences Control Posterior Collapse]] (`2609.29546v1`) — outside the frozen C2C proposition: representation/optimizer lane, no cross-model state transfer
- [[PPR-DOI-D98EAB5B7F99B21A|Visual Representation and History Modeling for Navigation World Models]] (`2609.29555v1`) — outside the frozen C2C proposition: representation/optimizer lane, no cross-model state transfer
- [[PPR-DOI-DAD9A97303566119|Beyond Compression: Training Latent Representations for Stable Long-Horizon Rollout in Neural Surrogate Solvers]] (`2609.30198v1`) — outside the frozen C2C proposition: representation/optimizer lane, no cross-model state transfer

**Robotics foundation models, world models, planning, and embodied adaptation** (14)

- [[PPR-DOI-6AD88E590D90B04E|ContactWorld: What Representations Matter for Vision-Tactile Latent World Models in Contact-Rich Manipulation]] (`2606.13877v3`) — outside the frozen C2C proposition: robotics/world-model lane
- [[PPR-DOI-82E4E5BE1FBDF8C7|DeltaWAM: Delta World Action Models for Bimanual Manipulation]] (`2609.28811v1`) — outside the frozen C2C proposition: robotics/world-model lane
- [[PPR-DOI-0363514399F7CF84|Koopman-Accelerated Model-Based Diffusion for Real-Time Robot Control]] (`2609.28920v1`) — outside the frozen C2C proposition: robotics/world-model lane
- [[PPR-DOI-131024E1B41B3A54|HarnessPAI: An Evolving Harness for Physical AI]] (`2609.29166v1`) — outside the frozen C2C proposition: robotics/world-model lane
- [[PPR-DOI-34466CA47B89F1DD|Representation World Model: Learning States, Transition and Executable Plans in Representation]] (`2609.29171v1`) — outside the frozen C2C proposition: robotics/world-model lane
- [[PPR-DOI-91F3D02D2A0E5325|AdaHVLA: Adaptive Harnesses for Long-Horizon Vision-Language-Action Execution]] (`2609.29204v1`) — outside the frozen C2C proposition: robotics/world-model lane
- [[PPR-DOI-DC8801562CEEC710|Decoupled Early Exits for Task-Dependent Compute Allocation in Flow-Matching VLAs]] (`2609.29382v1`) — outside the frozen C2C proposition: robotics/world-model lane
- [[PPR-DOI-FCBFF61E18A64EF7|RACaP: Agentic Reasoning, Acting, and Coding as Policies for Evolvable Robot Learning]] (`2609.29394v1`) — outside the frozen C2C proposition: robotics/world-model lane
- [[PPR-DOI-5D5E514ED8B87773|Do World Models Make Better Robots? A Survey of Evaluation Benchmarks for Predictive Embodied Intelligence]] (`2609.29669v1`) — outside the frozen C2C proposition: robotics/world-model lane
- [[PPR-DOI-E1D8C8F538814A67|Self-Supervised Anchoring of Fingertip Sensing to Proprioception and Proactive Actions for Robot Imitation Learning]] (`2609.29822v1`) — outside the frozen C2C proposition: robotics/world-model lane
- [[PPR-DOI-7E05199FDBAF99CF|Res-HIL: Human-Guided Residual Reinforcement Learning for Sample-Efficient Dexterous Manipulation]] (`2609.30023v1`) — outside the frozen C2C proposition: robotics/world-model lane
- [[PPR-DOI-488BC7203A68022A|Underwater C3-JEPA: An Object-Centric Cross-View World Model for ROV Salvage]] (`2609.30214v1`) — outside the frozen C2C proposition: robotics/world-model lane
- [[PPR-DOI-6368A2B008C4F6A6|Rolling-WAM: World Action Models with Rolling Imagination]] (`2609.30247v1`) — outside the frozen C2C proposition: robotics/world-model lane
- [[PPR-DOI-D030DF890E58A38D|AD-WM: Action-Discriminative World Models for Counterfactual Model Predictive Control]] (`2609.30264v1`) — outside the frozen C2C proposition: robotics/world-model lane

## Full denominator by digest lane (68)


### Current-status exclusions (3)

- [[PPR-DOI-B09CB877E053C051|Multiscale Reward Hedging from Correct Demonstrations]] (`2608.06825v2`) — digest priority: Withdrawn (excluded by digest); C2C: invalidated (withdrawn record)
- [[PPR-DOI-68C0956C5DFE36E8|The Sharp Tail of Uniform Stability]] (`2608.24098v2`) — digest priority: Withdrawn (excluded by digest); C2C: invalidated (withdrawn record)
- [[PPR-DOI-87DC701D83F7A8A6|Two Dimensions Govern Agnostic Multiclass Transductive Learning]] (`2608.25326v2`) — digest priority: Withdrawn (excluded by digest); C2C: invalidated (withdrawn record)

### Data valuation, learnability, curriculum, and intervention effects (10)

- [[PPR-DOI-6004A2A466F28AF9|Adversarial Closed-Loop Curriculum for Evolving Role-Playing Agents]] (`2609.28609v1`) — digest priority: Promote; C2C: excluded
- [[PPR-DOI-C8E1F5B402F14965|The Mechanics of Delta Learning: Target Design for Generalizable Scientific Machine Learning]] (`2609.28782v1`) — digest priority: Read first; C2C: excluded
- [[PPR-DOI-2EAAD5F817CB8874|An Analysis of Streaming Deep Reinforcement Learning for Adaptive Continual Learning in Robotics]] (`2609.28807v1`) — digest priority: Promote; C2C: excluded
- [[PPR-DOI-3B4E5A014BE32DFB|Learning from Mixed-Quality Deployment Experience for Robot Manipulation]] (`2609.29000v1`) — digest priority: Promote; C2C: excluded
- [[PPR-DOI-F1F36484F44BEF3A|Transformers as Cross-Task Learners: Shared Structure Drives Sample Efficiency in In-Context Learning]] (`2609.29060v1`) — digest priority: Watch theory; C2C: excluded
- [[PPR-DOI-FD05DE860CCCC6B6|CounterRoute: Self-Routed Reasoning via Hierarchical Counterfactual Credit Assignment]] (`2609.29109v1`) — digest priority: Promote; C2C: excluded
- [[PPR-DOI-FC84047E39E1BF93|Machine Unlearning for Gibbs Supervised Learning Algorithms]] (`2609.29409v1`) — digest priority: Promote theory; C2C: excluded
- [[PPR-DOI-0AF31812DB81C3C6|Let Training Guide Selection: Online Synthetic Data Filtering via Real-Anchored Utility]] (`2609.29988v1`) — digest priority: Read first; C2C: excluded
- [[PPR-DOI-A16A794346FC711D|Self-Play Pretraining with Zero Data]] (`2609.30063v1`) — digest priority: Read first; C2C: excluded
- [[PPR-DOI-C8CFDEE760673D43|Intrinsic-Extrinsic Coupling in Learning Dynamics]] (`2609.30185v1`) — digest priority: Read first; C2C: excluded

### Energy models, statistical mechanics, stochastic dynamics, and spectral graphs (8)

- [[PPR-DOI-4E47C790E97F25BD|Global Convergence of Third-Order Langevin Dynamics for Non-Convex Optimization via Simulated Annealing]] (`2609.28611v1`) — digest priority: Watch sampling theory; C2C: excluded
- [[PPR-DOI-2FF0F3436EC02AE4|RLVR landscapes for iterated multiplications can be benign: Insights from spin-glass theory]] (`2609.28625v1`) — digest priority: Promote theory; C2C: excluded
- [[PPR-DOI-4D15797FEB6B39FF|Associative Memory for Quantum Entangled States]] (`2609.28726v1`) — digest priority: Watch theory; C2C: excluded
- [[PPR-DOI-6805231A036AD402|Spectral Graph Neural Networks with Hermite Polynomials: A Comprehensive Study]] (`2609.28979v1`) — digest priority: Promote controls; C2C: excluded
- [[PPR-DOI-DF870867693180D6|On the numerical limitations of dual Koopman von Neumann embeddings for solving conservative nonlinear ordinary differential equations on quantum computers]] (`2609.28999v1`) — digest priority: Watch negative theory; C2C: excluded
- [[PPR-DOI-9F699DDA4762B22E|Amplified Memory and Finite-Time Regularity in Driven Non-Hermitian Systems]] (`2609.29137v1`) — digest priority: Read / adjacent physics; C2C: excluded
- [[PPR-DOI-74CB6E2F6B7E3887|Dynamical Diversity for Reservoir Computing in Reconfigurable Nanomechanics]] (`2609.29532v1`) — digest priority: Promote adjacent experiment; C2C: excluded
- [[PPR-DOI-70186AB8B18502B6|Boolean threshold functions, neuron capacity, and memory retrieval]] (`2609.29756v1`) — digest priority: Watch foundational; C2C: excluded

### Memory systems, persistence, retrieval scope, and retention (10)

- [[PPR-DOI-D515EEF2016B42CF|Persistent Memory Through Triple-Loop Consolidation Under Stochastic Unit Turnover]] (`2603.27188v3`) — digest priority: Revisit; C2C: excluded
- [[PPR-DOI-F636F8E7EB5DCB40|TWIST: A Proposed Benchmark for Intervention Quality in Conversational Memory, with a Human-Validated Draft-Alignment]] (`2609.28575v1`) — digest priority: Promote benchmark; C2C: excluded
- [[PPR-DOI-E17D3FDA5A5D5024|OCC4M: Object-Centric 4D Memory for Spatiotemporal Reasoning in Long-Horizon Manipulation]] (`2609.28798v1`) — digest priority: Promote; C2C: excluded
- [[PPR-DOI-748AC21C9A43632D|The Tokens Remember: When Tokenization Bypasses Knowledge Editing and Unlearning]] (`2609.29045v1`) — digest priority: Promote negative result; C2C: excluded
- [[PPR-DOI-E58B29C6441B603C|Scope Before You Persist: Preventing Cross-Family Interference in Agent Memory]] (`2609.29144v1`) — digest priority: Read first; C2C: excluded
- [[PPR-DOI-1EE2A85CE931042D|BridgeMem: Causal Dyadic Transition Residuals for Temporal Knowledge Graph Forecasting]] (`2609.29268v1`) — digest priority: Watch; C2C: excluded
- [[PPR-DOI-07CF46362CAE8F1C|ERRAND: Budgeted Maintenance of Agent Memory]] (`2609.29545v1`) — digest priority: Read first; C2C: excluded
- [[PPR-DOI-1383680296E7820B|C3M: Cross-Session Multimodal Memory Maintenance for Long-Horizon Tasks]] (`2609.29735v1`) — digest priority: Promote; C2C: excluded
- [[PPR-DOI-5C35907E48AB5B58|FlashLoop: Fast and Memory-Efficient Looped Transformers via Lazy Updates]] (`2609.29812v1`) — digest priority: Watch systems; C2C: partial/changed estimand
- [[PPR-DOI-4D35C75F1F710994|When Can Agents Forget Their Reasoning? ICLR for Long-Horizon Agent Context Compression]] (`2609.29875v1`) — digest priority: Promote; C2C: partial/changed estimand

### Non-modal amplification, input-output operators, and pseudospectral boundaries (3)

- [[PPR-DOI-B240FFF0F5E92FE5|Network Design against the Bullwhip Effect in Complex Supply Chains]] (`2609.28823v1`) — digest priority: Watch input-output control; C2C: excluded
- [[PPR-DOI-CBB1DEB0BF40B002|Global modal/non-modal analysis of high-enthalpy Martian entry vehicles]] (`2609.28885v1`) — digest priority: Promote direct non-modal physics; C2C: excluded
- [[PPR-DOI-C94D915DAEF0BD45|Modelling dynamic systems transfer functions from events in computational neuromorphic imaging]] (`2609.29863v1`) — digest priority: Watch measurement theory; C2C: excluded

### Reasoning, causal audits, validation, and selective compute (6)

- [[PPR-DOI-14FDF601521C9D48|Thinking Leakage: A Causal Audit of NoThink Post-Training in Hybrid Reasoning Models]] (`2609.28682v1`) — digest priority: Promote causal audit; C2C: partial/changed estimand
- [[PPR-DOI-6312183089C7B4D7|Reasoning Instructions Can Break Answer Decoding in Vision--Language Models]] (`2609.29278v1`) — digest priority: Read first evaluation control; C2C: partial/changed estimand
- [[PPR-DOI-CA46058684BD9C75|Evaluating Explanation-Driven Vision-Language Reasoning via Generation Order Interventions]] (`2609.29496v1`) — digest priority: Watch; C2C: excluded
- [[PPR-DOI-4BA66D2615FCFAF8|The Impossible Trinity of Time-Series Validation: A Conservation Law among Training Sufficiency, Test Coverage, and Temporal Causality]] (`2609.29530v1`) — digest priority: Watch theory / audit; C2C: excluded
- [[PPR-DOI-85DC508AE17173DC|To Think or Not to Think: Allocating Reasoning Where It Helps]] (`2609.29664v1`) — digest priority: Promote; C2C: excluded
- [[PPR-DOI-9FB269E65F4D602F|SAGE: Mitigating Long-Horizon Reasoning Biases via Topological Guidance]] (`2609.30192v1`) — digest priority: Watch; C2C: excluded

### Representation geometry, SAEs, spectral features, and optimizer mechanics (14)

- [[PPR-DOI-492B7BE0F81BB7EA|Spectral Deflation for Factorization-Free Matrix Filtering in Muon and Semidefinite Programming]] (`2609.21102v2`) — digest priority: Revisit theory / systems; C2C: excluded
- [[PPR-DOI-D0CD3D6ECC5BEF8E|NS-ATTENTION: Newton-Schulz Transformations of Attention Outputs in Vision Transformers]] (`2609.27735v2`) — digest priority: Revisit / implementable; C2C: excluded
- [[PPR-DOI-22B37416792A0B2D|CARE: Condition-Aware Representation Regularization for Diffusion Models]] (`2609.28561v1`) — digest priority: Watch; C2C: excluded
- [[PPR-DOI-FF67C7D3DD022323|Direction-Scale Decomposition in Action Representation: Rethinking What to Tokenize for Vision-Language-Action Models]] (`2609.28865v1`) — digest priority: Promote; C2C: excluded
- [[PPR-DOI-6684A854F454EF1F|IronViT: Toward Efficient Generalist Visual Representation Learning]] (`2609.29252v1`) — digest priority: Promote; C2C: excluded
- [[PPR-DOI-F4F54FC637E911CA|Learning a Flow to Self-Supervised Representations]] (`2609.29350v1`) — digest priority: Watch; C2C: excluded
- [[PPR-DOI-FCC07764022F4F4C|Learning Operators of Geometry with an Interface Autoencoder]] (`2609.29437v1`) — digest priority: Watch theory; C2C: excluded
- [[PPR-DOI-A467FAF80271EFB0|Task-Aware Spectral Pruning: A Mixture-of-Masks Framework for Efficient LLM Inference]] (`2609.29499v1`) — digest priority: Read first; C2C: excluded
- [[PPR-DOI-085D492A1435876D|Spectral-Guided Diffusion: Accelerating Inference via Static Spectral Layer Scheduling]] (`2609.29505v1`) — digest priority: Promote with caveat; C2C: excluded
- [[PPR-DOI-000681D8E4EA20EA|Generalized Graph Variational Autoencoders: Bounded Divergences Control Posterior Collapse]] (`2609.29546v1`) — digest priority: Promote negative result; C2C: excluded
- [[PPR-DOI-00AFA3D4D79F6C67|HiPACE: Hierarchical Phase-Boundary Analysis and Controlled Evaluation of Feature Absorption in Sparse Autoencoders]] (`2609.29551v1`) — digest priority: Read first; C2C: partial/changed estimand
- [[PPR-DOI-D98EAB5B7F99B21A|Visual Representation and History Modeling for Navigation World Models]] (`2609.29555v1`) — digest priority: Promote; C2C: excluded
- [[PPR-DOI-D05CFBC727654F70|Tracking States or Tracking Cosets? An Algebraic Account of Learned State Tracking]] (`2609.29951v1`) — digest priority: Read first; C2C: directly relevant
- [[PPR-DOI-DAD9A97303566119|Beyond Compression: Training Latent Representations for Stable Long-Horizon Rollout in Neural Surrogate Solvers]] (`2609.30198v1`) — digest priority: Promote; C2C: excluded

### Robotics foundation models, world models, planning, and embodied adaptation (14)

- [[PPR-DOI-6AD88E590D90B04E|ContactWorld: What Representations Matter for Vision-Tactile Latent World Models in Contact-Rich Manipulation]] (`2606.13877v3`) — digest priority: Revisit benchmark; C2C: excluded
- [[PPR-DOI-82E4E5BE1FBDF8C7|DeltaWAM: Delta World Action Models for Bimanual Manipulation]] (`2609.28811v1`) — digest priority: Promote; C2C: excluded
- [[PPR-DOI-0363514399F7CF84|Koopman-Accelerated Model-Based Diffusion for Real-Time Robot Control]] (`2609.28920v1`) — digest priority: Promote; C2C: excluded
- [[PPR-DOI-131024E1B41B3A54|HarnessPAI: An Evolving Harness for Physical AI]] (`2609.29166v1`) — digest priority: Promote; C2C: excluded
- [[PPR-DOI-34466CA47B89F1DD|Representation World Model: Learning States, Transition and Executable Plans in Representation]] (`2609.29171v1`) — digest priority: Promote; C2C: excluded
- [[PPR-DOI-91F3D02D2A0E5325|AdaHVLA: Adaptive Harnesses for Long-Horizon Vision-Language-Action Execution]] (`2609.29204v1`) — digest priority: Promote; C2C: excluded
- [[PPR-DOI-DC8801562CEEC710|Decoupled Early Exits for Task-Dependent Compute Allocation in Flow-Matching VLAs]] (`2609.29382v1`) — digest priority: Promote; C2C: excluded
- [[PPR-DOI-FCBFF61E18A64EF7|RACaP: Agentic Reasoning, Acting, and Coding as Policies for Evolvable Robot Learning]] (`2609.29394v1`) — digest priority: Promote; C2C: excluded
- [[PPR-DOI-5D5E514ED8B87773|Do World Models Make Better Robots? A Survey of Evaluation Benchmarks for Predictive Embodied Intelligence]] (`2609.29669v1`) — digest priority: Promote survey; C2C: excluded
- [[PPR-DOI-E1D8C8F538814A67|Self-Supervised Anchoring of Fingertip Sensing to Proprioception and Proactive Actions for Robot Imitation Learning]] (`2609.29822v1`) — digest priority: Promote; C2C: excluded
- [[PPR-DOI-7E05199FDBAF99CF|Res-HIL: Human-Guided Residual Reinforcement Learning for Sample-Efficient Dexterous Manipulation]] (`2609.30023v1`) — digest priority: Promote; C2C: excluded
- [[PPR-DOI-488BC7203A68022A|Underwater C3-JEPA: An Object-Centric Cross-View World Model for ROV Salvage]] (`2609.30214v1`) — digest priority: Watch; C2C: excluded
- [[PPR-DOI-6368A2B008C4F6A6|Rolling-WAM: World Action Models with Rolling Imagination]] (`2609.30247v1`) — digest priority: Promote; C2C: excluded
- [[PPR-DOI-D030DF890E58A38D|AD-WM: Action-Discriminative World Models for Counterfactual Model Predictive Control]] (`2609.30264v1`) — digest priority: Read first; C2C: excluded

## Limits

- Metadata-level import: identities, abstracts, versions, and withdrawal status are verified; no full text, table, or figure was audited here. No atomic claim notes were minted.
- The C2C classification is a proposition-level triage from abstracts plus the digest's stated findings, done by the assistant; gate step 6 method identity was applied only to the direct hit at population/intervention/comparator/endpoint level.
- Most of this digest addresses the learnability/learner-state program (FROST, intrinsic-extrinsic coupling, delta-learning roughness, TASP, AD-WM); those are excluded from the C2C proposition by design, not by quality, and have not been classified against a frozen learnability proposition.
- 115 shortlist records and 1,167 non-shortlisted listing records are not in this vault's denominator for 2026-09-25.

## Related

- [[Literature Map]]
- [[SYN-C2C-LATENT-BRIDGE-INTERPRETABILITY-CONTINUATION-20260923]]
- [[SYN-ALL-TOPICS-ARXIV-DIGEST-20260924|All-Topics arXiv Digest for 9D Lanes, 2026-09-24]] (previous digest import)
- [[Corpus Snapshot Receipt|corpus-92b04db81c08890e2d3e26df]]
