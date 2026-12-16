# Papers

One canonical note per verified external paper. Source documents may mention the same paper many times; this directory must not duplicate it.

## Create a paper note

1. Follow [[Note Creation and ID Rules]] to verify identity, choose DOI versus arXiv canonicalization, check collisions, and allocate the filename.
2. Apply [[Paper Template]].
3. Record the exact `corpus_snapshot_id` from [[Corpus Snapshot Receipt]].
4. Verify metadata against the original paper, not a local citation ledger.
5. Add the note below and link it from the relevant literature/program map.

## Canonical paper notes

### Pretraining and corrective-demonstration acquisition

- [[PPR-DOI-A12D7FBD768C2DF9|FolDeX: Physical-World Deformable Manipulation]] — v1 full-text review, local PDF and recovery-augmentation claim; real-robot data reuse across recovery/task/scene/embodiment axes. Public dataset parts and sample API verified, with missing scoring appendix, metric/interface mismatches and unaudited archive contents kept explicit.
- [[PPR-DOI-0DC18F0918373100|DISEIL: Demonstration Distillation for Sample-Efficient Imitation Learning]] — user-nominated pretraining/acquisition reference; v1 full-text review, local PDF, failure-mode allocation, downstream results, cost boundaries and unresolved implementation details. This is new-demonstration acquisition, not offline corpus pruning or a completed 9D integration.
- [[PPR-DOI-A9C544E0590AAFD0|Improving Imitation Learning Efficiency for Manipulation through Geometric Prior Pretraining]] — user-nominated v1 metadata/abstract record for low-cost geometric initialization across simulated and real robot manipulation; full-text claims remain unaudited.

### Learning from observation and demonstration conditioning

- [[PPR-DOI-A7A51EAFEBD87557|RoboReel: Monkey See, Can Monkey Do?]] — current v2 full-text review and local PDF; paired human-video/simulation benchmark, action-trained video-prefix π0.5, keyframe comparison and oracle-filtered evaluation. Actor-training differences, table/prose discrepancies and the official Code Soon / Data Soon boundary are explicit; not frozen-actor failure-memory evidence.

### Process-level memory and finite-update accessibility

- [[PPR-DOI-C98F39CF73868FD2|MEMOBench]] — v1 full-text review; executable Storage/Update/Compression checkpoints, actor-fine-tuned alignment results, and explicit limits on latent-memory and cross-attempt attribution.
- [[PPR-DOI-5186AF2D0A26749C|Thermodynamic Learning Part II: History-Dependent Reachability]] — current v3 full-text review; target-conditioned finite-horizon accessibility, withdrawn v1/v2 capacity claims, and a retained negative exploratory pilot.
- [[SYN-ROBOT-MEMORY-FIVE-PAPER-GUIDE-20260909|Five-paper guide for the current robot experiment]] combines both additions with the three references below without changing the active experiment.

### Failure timing, conditional grounding, and recovery

- [[PPR-DOI-276FDE459BEBE39C|FailureSpot]] — full-text-audited arXiv:2609.04277v1; timestamp failure detection, not π0.5 recovery or persistent-memory causality.
- [[PPR-DOI-374B3B97ACD4E46B|What Matters, When?]] — full-text-audited arXiv:2609.05376v1; phase/state-dependent grounding, ACT controls, and a small non-equivalently guided π0.5 case study.
- [[PPR-DOI-CFEDB286429FF8CF|LIBERO-Recover]] — full-text-audited arXiv:2609.05178v1; recovery scenes, temporal-reference baseline, transfer limit, and unresolved scenario-count/release custody.

See [[SYN-VLA-FAILURE-GROUNDING-RECOVERY-MEMORY-20260907|Verdict for the π0.5 full-memory loop]]. Local versioned PDFs are retained under `attachments/papers/`; DOI/arXiv aliases are one canonical study each.

### Predictive state, learning transport, and reachability

- [[PPR-DOI-AF47243091F179D8|A Thermodynamic Theory of Learning I]] — full-text-audited arXiv v2 theorem note; a Wasserstein lower bound on parameter-ensemble transport action, not an empirical memory or generalization result.
- [[PPR-DOI-5186AF2D0A26749C|A Thermodynamic Theory of Learning Part II]] — existing full-text-audited arXiv v3 note; target-conditioned finite-horizon reachability with the withdrawn universal dissipation/forgetting inference preserved.
- [[SYN-NONERGODIC-BELIEF-AND-LEARNING-GEOMETRIES-20260909|Nonergodic belief geometry, irreversible learning transport, and history-dependent reachability]] — keeps the Simplex URL-only article, Part I, and Part II distinct by state space, dynamics, comparator, metric, and evidence class.

### Task- and model-conditioned data selection

- [[PPR-ARXIV-2505.21692|What Data Enables Optimal Decisions? An Exact Characterization for Linear Optimization]] — full-text-audited v1 theorem on task-conditioned, set-level data sufficiency for bounded linear programs; mechanistically relevant to learnability, but not a neural-training or dynamic-curriculum result.
- [[PPR-ARXIV-2511.21056|Bilevel Data Curation for LLM Fine-tuning]] — full-text-audited v2; validation-conditioned offline weighting plus online response regeneration and dynamic masking in LLM SFT.
- [[PPR-ARXIV-2605.30651|LARK: Learnability-Grounded Trajectory Selection]] — full-text-audited v1; current-student, forward-pass trajectory selection and weighting with bounded downstream reasoning-distillation evidence.

### Causal abstraction and training-response learnability

- [[PPR-DOI-469EA3F7B55F05DF|Causal Abstraction]] — current v4 identity and author-abstract record for intervention-matched mechanistic interpretation.
- [[PPR-DOI-E32BADD7548E5651|RHO-LOSS]] — current v3 identity and author-abstract record for reducible-holdout-loss data selection.
- [[PPR-DOI-56F63E63BAFEF02D|Patterning]] — v1 identity and author-abstract record for susceptibility-based data interventions.
- [[PPR-DOI-663CB864877A81BE|Data Shapley]] — current v2 identity and author-abstract record for coalition-based data valuation.
- [[PPR-DOI-30D0356D3044B6D7|Data Value Embedding]] — v1 identity and author-abstract record for trajectory-specific training-data influence.
- [[PPR-DOI-7ED1EC2A10847DBA|Datamodels]] — v1 identity and author-abstract record for subset-conditioned outcome prediction.
- [[PPR-DOI-E80872B4E9E47329|DATAFARM]] — v1 identity and author-abstract record for distribution-aligned TAMP demonstrations in VLA fine-tuning.

All seven are metadata/abstract-level records; none is a full-text claim audit.

### All-topics arXiv digest, Sep 21, 2026

[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260921|Coverage receipt and identity index]] for 36 explicit arXiv identities: 34 metadata/abstract-level notes added, 2 existing canonical notes reused and version-updated (PAVE `2608.30378v3`; DexTouch-WM `2609.20649v2`), and no current withdrawals. Includes the digest's new pseudospectra / non-normality lane audit, which found no direct neural-model pseudospectrum paper in this scan. The user-provided 9D interpretations are provenance context, not paper evidence.

- [[PPR-DOI-BC79B9F5B10ABE5D|Realizations of Linear Systems with Prescribed Sparsity Patterns]] (`2603.28754`) — metadata/abstract-level
- [[PPR-DOI-E29C9FF016DB2BDE|ISOMORPH: A Supply Chain Digital Twin for Simulation, Dataset Generation, and Forecasting Benchmarks]] (`2605.12768`) — metadata/abstract-level; lane audit: false positive / peripheral
- [[PPR-DOI-C86EDA95DD0F460D|Flowing to Normality and the Fate of the Single Ring Theorem]] (`2606.15791`) — metadata/abstract-level
- [[PPR-DOI-F37FEBDC391DDD95|Discrete Einstein metrics on unicyclic graphs]] (`2607.14748`) — metadata/abstract-level; lane audit: false positive / peripheral
- [[PPR-DOI-B2C93162DDFF323F|Making Latent Evolution Explicit: Operator-Structured Transitions for World Action Models]] (`2608.27259`) — metadata/abstract-level
- [[PPR-ARXIV-2608.30378|PAVE: Predictive Alignment and Value-Guided Evolution for World-Action Policies]] (`2608.30378`) — existing canonical note; version-updated in this pass
- [[PPR-DOI-0EECCB72EC9D5B0A|HuRo: Robotizing Human Videos for Scalable VLA Pretraining]] (`2609.10706`) — metadata/abstract-level
- [[PPR-DOI-AA1B54D853089569|Runtime Authorization for Resources Acquired by AI Agents]] (`2609.14744`) — metadata/abstract-level; lane audit: false positive / peripheral
- [[PPR-DOI-4E3AD0F3A40FD428|The Role of Fine-grained Harm Signals in LLM Safety]] (`2609.19366`) — metadata/abstract-level
- [[PPR-DOI-F448AA4C3E3DB02D|DexTouch-WM: Learning Action-Conditioned Tactile World Models from Human Touch for Dexterous Robot Manipulation]] (`2609.20649`) — existing canonical note; version-updated in this pass
- [[PPR-DOI-2167646A8FCD6F78|Complex Problem Solving in Large Language Models: A Statistical Control Survey and Diagnostic Framework]] (`2609.20973`) — metadata/abstract-level
- [[PPR-DOI-51B75E9E1CE5EF38|ForeTac-VLA: A Forecasting-Based Tactile-Vision-Language-Action Model for Contact-Rich Robotic Manipulation]] (`2609.20980`) — metadata/abstract-level
- [[PPR-DOI-F92897A36DED28DF|Dynamic Modeling and LQR Control of a Single Coaxial Drone with 2DOF Thrust Vectoring Mechanism]] (`2609.21099`) — metadata/abstract-level; lane audit: false positive / peripheral
- [[PPR-DOI-56CDB2BBC73C2330|Fewer Steps, Better Actions: Rethinking Flow-Matching Inference for VLA Policies]] (`2609.21216`) — metadata/abstract-level
- [[PPR-DOI-FCE7C79FE1753B0C|SafeStage: Evaluating Safety Before, During, and After Vision-Language-Conditioned Robot Manipulation]] (`2609.21223`) — metadata/abstract-level
- [[PPR-DOI-92B9B4365E3FD015|FOCAL-VLA: Subtask-Guided Geometry Distillation and Implicit World Modeling for Vision-Language-Action Models]] (`2609.21228`) — metadata/abstract-level
- [[PPR-DOI-6DAC064A89C573E9|VLA-Scope: Shift-Aware Failure Prediction for Vision-Language-Action Models]] (`2609.21246`) — metadata/abstract-level
- [[PPR-DOI-B7347C1D7312BD32|Nested Clustered Optimization Is One End of a Schur Bridge, and the Interior Is Sometimes Provably Better]] (`2609.21271`) — metadata/abstract-level; lane audit: false positive / peripheral
- [[PPR-DOI-0AF3D2C7D7692E48|FAN: Foresight Action Normalization for Continual Adaptation of Vision-Language-Action Models]] (`2609.21358`) — metadata/abstract-level
- [[PPR-DOI-47FE702DD9FAF3F5|Generalized staircase partitions and Macdonald principal specializations]] (`2609.21431`) — metadata/abstract-level; lane audit: false positive / peripheral
- [[PPR-DOI-420C4E8D75ACEC6F|ME-Dex 1.0: Bringing Heterogeneous Tactile Sensing into World Action Modeling]] (`2609.21449`) — metadata/abstract-level
- [[PPR-DOI-A500ADCCA605F9CA|MT-WAM: Reorienting the One-Pass Predictive Representation Toward Action Generation]] (`2609.21474`) — metadata/abstract-level
- [[PPR-DOI-37A82F868FA311E8|Adaptive Rollout Truncation Based on Epistemic Uncertainty for Efficient Offline World Model Training]] (`2609.21482`) — metadata/abstract-level
- [[PPR-DOI-19EF265D5B387540|Measure contraction property on isometric leaves and monotone fibres]] (`2609.21510`) — metadata/abstract-level; lane audit: false positive / peripheral
- [[PPR-DOI-4D1D12170B56AE05|Skel-WAM: A Hand-Skeleton-Conditioned World Action Model for Human-to-Robot Manipulation Transfer]] (`2609.21514`) — metadata/abstract-level
- [[PPR-DOI-1786393363D9858E|Digital-analog concept for superconducting perceptron-like neural networks]] (`2609.21613`) — metadata/abstract-level; lane audit: false positive / peripheral
- [[PPR-DOI-F06ED8BE4331DC60|SynthDemo-RL: Breaking the Zero-Reward Barrier in VLA Adaptation with LLM-Guided Synthetic Demonstrations]] (`2609.21650`) — metadata/abstract-level
- [[PPR-DOI-482400C8F01B2064|Outcome-Conditioned End-Effector Geometry Across Vision-Language-Action Policies]] (`2609.21659`) — metadata/abstract-level
- [[PPR-DOI-4A13B3C177C7BA59|Connections Between Quadratic Transform for Fractional Programming and Schur Complement]] (`2609.21730`) — metadata/abstract-level; lane audit: false positive / peripheral
- [[PPR-DOI-4AA49C95EA6FF5A8|Tangential stability and fully discrete convergence of the classical BGN scheme for curve shortening flow]] (`2609.21868`) — metadata/abstract-level; lane audit: false positive / peripheral
- [[PPR-DOI-5F5E35C15E0DD8E7|AutoViewMem: Self-Configuring Orthogonal Views for Conversational Long-Term Memory]] (`2609.21940`) — metadata/abstract-level
- [[PPR-DOI-5263F15E3BD2CC34|GALA: Geometry-Aware Latent Action Modeling for Vision-Language-Action Model Pretraining across Embodiments]] (`2609.21948`) — metadata/abstract-level
- [[PPR-DOI-53A698B05E236D26|PRIME: Perception Feedback with Situational Memory Embeddings in VLA Models]] (`2609.22040`) — metadata/abstract-level
- [[PPR-DOI-25287D8D76CC042D|An Interpretable Memory Decision Controller for LLM Agents Based on Three-Signal Complementarity: Decoupling Confidence and Consistency]] (`2609.22043`) — metadata/abstract-level; cross-lane shortlist watch
- [[PPR-DOI-162084F476B95038|Available Guardrails: Certifying Selective Prediction across ML Systems]] (`2609.22048`) — metadata/abstract-level
- [[PPR-DOI-4009EB29335DDA1D|SeeQ: Training Generalist Value Functions for Long-Horizon Robotic Manipulation]] (`2609.22085`) — metadata/abstract-level

### Folded all-topics arXiv digest, Sep 14–18, 2026

[[SYN-FOLDED-ALL-TOPICS-ARXIV-DIGEST-20260918|Coverage receipt and daily index]] for 104 explicit arXiv identities: 100 metadata/abstract-level notes added, 4 existing canonical notes reused, and 2 withdrawn records retained as ineligible. The user-provided 9D interpretations are provenance context, not paper evidence.

#### 2026-09-14

- [[PPR-DOI-5E58C00EE7D941BD|Modular Sensory Stream for Integrating Physical Feedback in Vision-Language-Action Models]] (`2604.23272`) — metadata/abstract-level
- [[PPR-DOI-5210A693CB83E098|Retriever: Composing the Perception-Reasoning-Action Loop for Long-Horizon Manipulation]] (`2607.17213`) — metadata/abstract-level
- [[PPR-DOI-10B115AEA97ACC3F|EvoHarnessBench: Can Your Agents Keep Pace with an Evolving Harness?]] (`2609.04280`) — metadata/abstract-level
- [[PPR-DOI-1E172D05CA949FA4|Transformers as In-Context Samplers: From Closed-Form Diffusion to Estimation-Free Sampling]] (`2609.08981`) — metadata/abstract-level
- [[PPR-DOI-213B0C38352AF5F1|Semiparametric Inference for Conditional Shapley Feature Importance]] (`2609.10313`) — metadata/abstract-level
- [[PPR-DOI-B886E7A09064C5F8|Climate-model factor separation with Shapley values and efficient sampling]] (`2609.11948`) — metadata/abstract-level
- [[PPR-DOI-F02F83BD2C340141|Continuous Learning of Gravity Field Irregularities Around Small Bodies via Neural Hamiltonian ODEs]] (`2609.12022`) — metadata/abstract-level
- [[PPR-DOI-A782DEE799A0AC89|Pelican-Sim 1.0: A General World Model Simulator for Embodied Intelligence]] (`2609.12036`) — metadata/abstract-level
- [[PPR-DOI-7F3249487A40FADE|DIA: Denoising Intermediate Advantage for Diffusion Policy Optimization]] (`2609.12245`) — metadata/abstract-level
- [[PPR-DOI-E80872B4E9E47329|DATAFARM: Distribution-Aligned Task and Motion Planning for Fine-Tuning Vision-Language-Action Models]] (`2609.12316`) — existing
- [[PPR-DOI-AA0A9E39A67B7D01|DWMP: Leveraging Dual World Models for Humanoid Obstacle Traversal]] (`2609.12347`) — metadata/abstract-level
- [[PPR-DOI-D880B8462613C93B|READ: Learning Risk-Informed Fields for End-to-End Autonomous Driving]] (`2609.12371`) — metadata/abstract-level
- [[PPR-DOI-32E870942AD0278C|Granularity-Adaptive Credit Assignment for Long-Horizon LLM Agent Reinforcement Learning]] (`2609.12424`) — metadata/abstract-level
- [[PPR-DOI-80191B0FD07C040A|IMPLY: Physically Anchored Consistency for World-Model Rollouts]] (`2609.12441`) — metadata/abstract-level
- [[PPR-DOI-74D3C36A9A26B9F3|STAR: Sparse Tactile Representation Learning in Vision-Tactile-Language-Action Models for Dexterous Manipulation]] (`2609.12549`) — metadata/abstract-level
- [[PPR-DOI-1166EFECDF83B98F|Correlation-Guided Fast Machine Unlearning via Hessian Analysis]] (`2609.12620`) — metadata/abstract-level
- [[PPR-DOI-6C09495D9F41A2B2|Breaking the Vision-Action Shortcut: Latent Interface Training for Generalizable Robotics Foundation Models]] (`2609.12641`) — metadata/abstract-level
- [[PPR-DOI-872C12019F219C17|LifeMem: Enabling Lifelong Experience Reuse for LLM Agents]] (`2609.12655`) — metadata/abstract-level
- [[PPR-DOI-A9C544E0590AAFD0|Improving Imitation Learning Efficiency for Manipulation through Geometric Prior Pretraining]] (`2609.12721`) — existing
- [[PPR-DOI-1FD33D9F84EF9B9A|Tracing and Coordinating Cross-Layer Influence for Multimodal Model Merging]] (`2609.12897`) — metadata/abstract-level
- [[PPR-DOI-69B0C4321939D3E2|Dynin-Robotics: Omnimodal Unified Diffusion Vision-Language-Action Model]] (`2609.13053`) — metadata/abstract-level

#### 2026-09-15

- [[PPR-DOI-E745BBAE1AE24ED1|The Metric Slingshot: Navigational Reuse as Width-Optimal Structural Decoupling in Continual Learning]] (`2603.15412`) — metadata/abstract-level
- [[PPR-ARXIV-2608.11025|Data Attribution of Emergent Misalignment with Persona Features]] (`2608.11025`) — existing
- [[PPR-DOI-CFEDB286429FF8CF|LIBERO-RECOVER: Beyond Task Success Towards Failure Recovery in Robotic Manipulation Models]] (`2609.05178`) — existing
- [[PPR-DOI-7F020143C95B34CB|EvoNav-Bench: Benchmarking Lifelong Navigation in Evolving Environments]] (`2609.08292`) — metadata/abstract-level
- [[PPR-DOI-2CAF1271793CACB1|Proxy Policy Steering]] (`2609.09148`) — metadata/abstract-level
- [[PPR-DOI-CAAF74F7513B79A0|Self-Evolving AI for Humanoids: Mechanisms, Safety, and Evaluation of Post-Deployment Self-Improvement]] (`2609.13236`) — metadata/abstract-level
- [[PPR-DOI-12A5152BCC6FFB83|GaugeDefect: Detecting Surface Anomalies by Curvature of Feature Transport]] (`2609.13282`) — metadata/abstract-level
- [[PPR-DOI-8121036E98CAD240|Harmfulness Propagation Dynamics: Layer-wise Trajectories of Adversarial Intent in Large Language Models]] (`2609.13534`) — metadata/abstract-level
- [[PPR-DOI-D27DA9C8E7B527D1|Homeostatic Continual Learning]] (`2609.13771`) — metadata/abstract-level
- [[PPR-DOI-B3BBBA617583DB36|GeomVLA: Unifying Scene, Motion, and Action in 3D]] (`2609.13812`) — metadata/abstract-level
- [[PPR-DOI-D25500B3B3EF5932|LePlanner: An Iterative Amortized Controller For World Models]] (`2609.13845`) — metadata/abstract-level
- [[PPR-DOI-2D96C648BC6A5A68|ReWeight: Leveraging Human Data for VLA Post-Training via Demonstration Retrieval and Sample Weighting]] (`2609.13851`) — metadata/abstract-level
- [[PPR-DOI-23294C4B1FF2A5DF|What Makes an Efficient VLA? Navigating Action-Head Design, Scaling, and Latency]] (`2609.13984`) — metadata/abstract-level
- [[PPR-DOI-8FCE1B215159F04F|AlayaVista: Streaming World Modeling from Panoramic States to Perspective Video]] (`2609.14462`) — metadata/abstract-level
- [[PPR-DOI-F41C74B5D7A836D0|GLAM: Training a latent world model over global spatiotemporal memory for active exploration and navigation]] (`2609.14561`) — metadata/abstract-level
- [[PPR-DOI-687A35E424A746CD|REVOLVE: An Automated Closed-Loop Framework for Evolving Robot Manipulation with Minimal Human Intervention]] (`2609.14633`) — metadata/abstract-level
- [[PPR-DOI-EB0FF180CA488447|Real-World Reinforcement Learning with MPC Scaffolding for Dexterous Manipulation]] (`2609.14878`) — metadata/abstract-level
- [[PPR-DOI-A0041D7FDDDC1FCF|IMPACT-VLA: Interaction-aware Multimodal Propagation Attribution via Counterfactual Trajectories for Vision-Language-Action Policies]] (`2609.15005`) — metadata/abstract-level
- [[PPR-DOI-03000AE9560283EE|From Prediction to Decision: World-Model-Guided Action Selection for Continuous Pile Excavation]] (`2609.15382`) — metadata/abstract-level
- [[PPR-DOI-7E7B0B15B3484757|DIDO: Distilling Interaction-Centric Dynamics into One-Step Denoising for World Action Models]] (`2609.15570`) — metadata/abstract-level
- [[PPR-DOI-3C6B514D3EA06D6E|Continuous Manifold-Decomposed Impedance Retargeting for Contact-Rich Imitation Learning]] (`2609.15716`) — metadata/abstract-level
- [[PPR-DOI-7B101B529F2EA33B|JEPLO: Joint-Embedding Predictive Learning for LiDAR-Based Legged Locomotion]] (`2609.15770`) — metadata/abstract-level
- [[PPR-DOI-988700D48B7B4A93|Uncertainty-Guided Sparse Refinement for Action Chunking Transformer Policies]] (`2609.15840`) — metadata/abstract-level
- [[PPR-DOI-7D1420CB2AB94931|Beyond Single-Axis Testing: Paired Evaluation of Compound Robustness in Vision-Language-Action Policies]] (`2609.15940`) — metadata/abstract-level

#### 2026-09-16

- [[PPR-DOI-C0050958F7B201B4|HyCal: A Training-Free Prototype Calibration Method for Cross-Discipline Few-Shot Class-Incremental Learning]] (`2604.15678`) — metadata/abstract-level
- [[PPR-DOI-B787EBD4FE97787A|Mem-World: Memory-Augmented Action-Conditioned World Models for Persistent Robot Manipulation]] (`2606.18960`) — metadata/abstract-level
- [[PPR-DOI-F07BCC77542676C1|LongWoF-Bench: Evaluating EvoMap Genes for Verifiable Long-Workflow Tasks]] (`2608.23200`) — metadata/abstract-level
- [[PPR-DOI-E6CF96867DE1D1F7|CAFE: Self-Improving Search Agents Need Co-Evolving Feedback]] (`2608.24794`) — metadata/abstract-level
- [[PPR-DOI-8ED73384BF6D34DF|DynSTEER: Dynamic Stage-wise Trajectory Evaluation and Execution-time Review for Agents]] (`2609.14637`) — metadata/abstract-level
- [[PPR-DOI-BC925391FE863CB3|Schema-Adaptive Action-Conditioned JEPA for Cross-Machine CNC Transfer under Partial Sensor Overlap]] (`2609.16071`) — metadata/abstract-level
- [[PPR-DOI-F1C4021873C7F40E|The Immutable Past: Formalizing State Mutability and Conflict Resolution in Mutable RAG]] (`2609.16073`) — metadata/abstract-level
- [[PPR-DOI-58EB36C75029D344|World-Action Models for Robot Learning and Control: A Survey]] (`2609.16074`) — metadata/abstract-level
- [[PPR-DOI-DDF7669B3E4C8C01|AssemblyGrid v1: A Benchmark for Multi-Robot Production with Temporary Coalitions, Local Information, and Geometric Constraints]] (`2609.16075`) — metadata/abstract-level
- [[PPR-DOI-967118C207C05384|Projection, Memory, and the Validity of Scalar Early-Warning Signals: A Schur--Volterra Theory with an AMOC Application]] (`2609.16235`) — metadata/abstract-level
- [[PPR-DOI-3FA77807E4F65246|BLINDSPOT: A Benchmark for Safety and Refusal Calibration in Long-Horizon Tool-Using Agents]] (`2609.16305`) — metadata/abstract-level
- [[PPR-DOI-B9D472E6BA0D7A70|XRoboToolKit-T: Teleoperation with High Stability and Precision with Tactile Sensing for Contact-rich Manipulation]] (`2609.16437`) — metadata/abstract-level
- [[PPR-DOI-68F754FD564574C2|Query-Aware Source-Risk Triage for Retrieval-Augmented Generation]] (`2609.16564`) — metadata/abstract-level
- [[PPR-DOI-3E2CF9615154F3BB|ProxiDex: Learning Dynamics-Guided Proximity Policy for Dexterous Manipulation]] (`2609.16586`) — metadata/abstract-level
- [[PPR-DOI-14924CCEFDCF7E56|Stable by Construction: Variational Latent Markov Operators for Long-Horizon PDE Prediction]] (`2609.16621`) — metadata/abstract-level
- [[PPR-DOI-206179AA08BF744F|World Models for Embodied Intelligence: From Plausible to Controllable to Actionable]] (`2609.16697`) — metadata/abstract-level
- [[PPR-DOI-A5612F9555E81C94|The Robot Data Factory]] (`2609.16705`) — metadata/abstract-level
- [[PPR-DOI-3B097C79ABA78071|CorrRisk-WM: Corridor-Conditioned Risk World Modeling for Safety-Critical Trajectory Planning]] (`2609.16724`) — metadata/abstract-level
- [[PPR-DOI-470C0F1C7FB556D7|Information Geometric Self-Organization at the Edge of Stability in High-Capacity Kernel Associative Memories]] (`2609.16827`) — metadata/abstract-level
- [[PPR-DOI-FF40BE74AB36F3FE|SWIM: Vision-Language-Grounded Soft Whole-Body Interactive Manipulation]] (`2609.17035`) — metadata/abstract-level
- [[PPR-DOI-D0E37550D90172E9|Repurposing Unified Topological Signatures for Graph Representation Learning]] (`2609.17061`) — metadata/abstract-level
- [[PPR-DOI-B77FDFBBC7E22AAF|GeoLAM: Learning Geometry-Grounded Latent Actions from Unlabeled Human Videos]] (`2609.17099`) — metadata/abstract-level
- [[PPR-DOI-FC8635CBD6DE6957|Intrinsic Robot Rewarding: Reusing VLA Representations for Autonomous Evaluation and Policy Improvement]] (`2609.17115`) — metadata/abstract-level
- [[PPR-DOI-8CA4B07D0F11A085|Continual Learning for Traversability Prediction with Uncertainty-Aware Adaptation]] (`2609.17141`) — metadata/abstract-level
- [[PPR-DOI-70ACA272FE314E94|FluxVLA Engine: A One-Stop VLA Engineering Platform for Embodied Intelligence]] (`2609.17210`) — metadata/abstract-level
- [[PPR-DOI-9C2807651D4EAEFF|CAD-Based Relation Learning and Geometric-Symbolic Planning for Robotic Assembly]] (`2609.17263`) — metadata/abstract-level
- [[PPR-DOI-3EFA6D466C58A134|Where Should a Document Live: Context, Representations, or Parameters?]] (`2609.17346`) — metadata/abstract-level
- [[PPR-DOI-00EB53956979B985|Modality-Autoregressive World-Action Models]] (`2609.17524`) — metadata/abstract-level

#### 2026-09-18

- [[PPR-DOI-55B9D5F55B513968|Sim-and-Human Co-training for Data-Efficient and Scene-Generalizable Bimanual Manipulation]] (`2601.19406`) — metadata/abstract-level
- [[PPR-DOI-F42DCAA3D9FB0F03|ANCHOR: A Physically Grounded Closed-Loop Framework for Robust Home-Service Mobile Manipulation]] (`2604.25323`) — withdrawn/ineligible
- [[PPR-DOI-D628143C8B38C014|Clin-JEPA: A Multi-Phase Co-Training Framework for Joint-Embedding Predictive Pretraining on EHR Patient Trajectories]] (`2605.10840`) — metadata/abstract-level
- [[PPR-DOI-C91B917C3908AB48|Q-VGM: Q-Guided Value-Gradient Matching for Offline-to-Online RL of Flow-Matching VLA Policies]] (`2606.08015`) — metadata/abstract-level
- [[PPR-DOI-6AD8C280BD0916E0|WorldRoamBench: An Open-World Benchmark for Long-Horizon Stability of Interactive World Models]] (`2606.31672`) — metadata/abstract-level
- [[PPR-DOI-4832497792B973C3|Explicit Language Memory for Long-Horizon Planning in Vision-Language-Action Models]] (`2608.04765`) — withdrawn/ineligible
- [[PPR-DOI-47C1E7E1836A041E|OccPlanner: Goal-Aware Occupancy-Conditioned Diffusion Planner for PixelGoal Navigation]] (`2608.14160`) — metadata/abstract-level
- [[PPR-DOI-715429D0E052E2A4|Teach and Grow: An Agent-Centered Architecture for General Robot Learning]] (`2608.17209`) — metadata/abstract-level
- [[PPR-DOI-28A4A37059069C85|Long-Horizon Consistent and Interaction-Aware World Models for Multi-Style End-to-End Driving]] (`2609.03225`) — metadata/abstract-level
- [[PPR-DOI-0C393FEBCCA5AAEA|How to Better Train VLAs: Lessons Learned From the REAL-I Challenge at ICRA 2026]] (`2609.13679`) — metadata/abstract-level
- [[PPR-DOI-4CD25A8BA57CCD51|OpenDexGrasp: Open-vocabulary Task-Oriented Dexterous Grasping]] (`2609.18117`) — metadata/abstract-level
- [[PPR-DOI-DABF8A74C91B5979|Dreaming the Sound of Contact: Leveraging Video and Audio Generation for Zero-Shot Force-Aware Manipulation and Data Generation]] (`2609.19137`) — metadata/abstract-level
- [[PPR-DOI-87D05271863A274F|From Rollout to Reset: A Graph-Based Harness for Autonomous Long-Horizon Manipulation Evaluation]] (`2609.19413`) — metadata/abstract-level
- [[PPR-DOI-FE3D3BE26F2DB311|CoreSense: Traceable Failure Recall and Conflict-Aware Belief Gating for Auditable Robot Decisions]] (`2609.19512`) — metadata/abstract-level
- [[PPR-DOI-3617330AB25AB385|TacSushi: Tactile-Grounded World-Action Modeling for Dexterous Sushi Manipulation]] (`2609.19613`) — metadata/abstract-level
- [[PPR-DOI-9213565E502A87B4|Towards High-DoF Dexterous Manipulation through VLA Post-Training]] (`2609.19666`) — metadata/abstract-level
- [[PPR-DOI-6675E324F5BC3B02|Conservation Buys Stability and Factoring Buys Counterfactuals in Physical World Models]] (`2609.19674`) — metadata/abstract-level
- [[PPR-DOI-81953231CD988578|LIFD: Anchored Diffusion for 3D-Aware Scene Memory in Robotic Manipulation]] (`2609.19796`) — metadata/abstract-level
- [[PPR-DOI-36B2BD72C112484E|Feeling Terrain Before Crossing: World Models for Off-Road Navigation]] (`2609.19863`) — metadata/abstract-level
- [[PPR-DOI-F6427F5CA36219C9|MAGMA-GEN: Validated Recovery Supervision from Ambiguous Failures via Counterfactual Re-Execution]] (`2609.20056`) — metadata/abstract-level
- [[PPR-DOI-220B775DDE7C9870|FlipToSee: A Probabilistic Stable Placement Prior for Active Visual Exploration via Regrasping]] (`2609.20078`) — metadata/abstract-level
- [[PPR-DOI-F64AAC75C9214A1E|JEPA-WAM: Connecting Generated Visual Instructions to World Action Models through JEPA Latent Representations]] (`2609.20277`) — metadata/abstract-level
- [[PPR-DOI-38E00668D956428C|MM-Future: Multi-Mode Joint World-Action Modeling for Autonomous Driving]] (`2609.20377`) — metadata/abstract-level
- [[PPR-DOI-8218984FF77074FC|Imagine-TAMP: Imagination-Guided Task and Motion Planning in Partial Observability]] (`2609.20396`) — metadata/abstract-level
- [[PPR-DOI-6B572ED3AE8B132E|V2-STRep: VLM-Grounded Structured Task Representations for Reusable Robot Skills Acquired from Generated Videos]] (`2609.20582`) — metadata/abstract-level
- [[PPR-DOI-5F75DA728D405FF1|TraceFlow: Guiding Frozen Flow-Matching Robot Policies with Success and Failure Traces]] (`2609.20646`) — metadata/abstract-level
- [[PPR-DOI-D2B64F22B05DD4D0|SkipVLA: Skipping VLA Steps with Classical Planning for Fast Robot Manipulation]] (`2609.20648`) — metadata/abstract-level
- [[PPR-DOI-F448AA4C3E3DB02D|DexTouch-WM: Learning Action-Conditioned Tactile World Models from Human Touch for Dexterous Robot Manipulation]] (`2609.20649`) — metadata/abstract-level
- [[PPR-DOI-8CE08FEFF820FD1B|Agile-WAM: An Agile Tactile World Action Model for Contact-Rich Robot Control]] (`2609.20761`) — metadata/abstract-level
- [[PPR-DOI-6EF73C4DA5CED18B|StageGuard: Learning Stage Transitions for Long-Horizon Robot Tasks via Agentic Distillation]] (`2609.20791`) — metadata/abstract-level
- [[PPR-DOI-BE36C175A369E083|JEPA-Anything: Learning Predictive Models across Different Worlds]] (`2609.20800`) — metadata/abstract-level

### Learnability pipeline corpus

- [[SYN-LEARNABILITY-PIPELINE-LAYER-MAP-20260902|Learnability Literature by Pipeline Layer]] is the complete index for the authoritative learnability set: 137 paper identities, 130 canonical arXiv/DOI notes, seven conference-URL identities awaiting canonical-ID resolution, and 13 product/library rows kept separate from paper evidence.
- Evidence depth is explicit in the synthesis. [[PPR-ARXIV-2608.27996|aeSFT]] is full-text audited at v1; the remaining newly created notes are metadata/abstract or DOI identity records and must not be cited as full-paper audits.

### 2026-09-03 robot-safety and harm-attribution plan

- [[SYN-ROBOT-SAFETY-LITERATURE-PLAN-20260903|Robot Safety and Harm Attribution Literature from the 2026-09-03 Plan]] is the complete index for the apparent `9d-robot-safety/PLAN.md` source: 60 canonical paper identities, comprising 50 new notes and 10 reused notes, plus two URL-only scholarly manuscripts awaiting arXiv/DOI identities.
- Evidence depth is explicit in the synthesis. The new canonical records verify metadata and author abstracts; they are not full-text claim audits.

### 2026-09-03 all-topics arXiv digest

This digest adds 34 official-API-resolved canonical records, reuses and version-updates 2 records, and records 5 explicit false positives without promoting them to paper notes. The supplied 160-record shortlist enumerates only 41 unique identities; see [[SYN-ALL-TOPICS-ARXIV-DIGEST-20260903|the dated synthesis]] for the 119-record coverage gap and metadata-only boundary.

#### Promote

- [[PPR-ARXIV-2609.02811|Do Better Imagined Rollouts Mean Better Robot Control? A Controlled Study of World-Model Evaluation Under Feedback]] — closed-loop evaluation / WAM metric mismatch
- [[PPR-ARXIV-2609.02046|Modeling What Changes: Sparse, Residual World Models for Object-Centric Manipulation]] — object-centric world models / representation-change prediction
- [[PPR-ARXIV-2609.02634|Latent Cluster Analysis for Vision-Language-Action Models]] — VLA representation-space diagnostics
- [[PPR-ARXIV-2609.02322|What Is Worth Representing? Representational Empowerment for Continual Model Construction]] — representational value / continual model construction
- [[PPR-ARXIV-2609.02195|Memory as an Energy Landscape---Hopfield]] — energy landscape / memory theory
- [[PPR-ARXIV-2609.02049|The Dynamics of Continuous Mixture Collapse in Language Models]] — latent-state dynamics / collapse diagnostics
- [[PPR-ARXIV-2609.02285|Entangled Representations Amplify Collateral Damage in Unlearning]] — representation entanglement / unlearning collateral damage
- [[PPR-ARXIV-2609.02402|A Physics-Consistent Benchmark for Contact-Rich Human-Robot Interaction in Assistive Care]] — physics-consistent robot benchmark / contact-rich evaluation
- [[PPR-ARXIV-2609.02159|World-Coherent Decoding: Self-Verifying Test-Time Planning for World Action Models]] — WAM test-time reliability / self-verification
- [[PPR-ARXIV-2609.02546|ZETA: A Controlled Study of Zero-Shot Cross-Embodiment VLA Transfer for Tabletop Manipulation]] — cross-embodiment VLA transfer
- [[PPR-ARXIV-2609.02688|From Proxy Learning to Driving Decisions: A Transfer-Based Framework for Evaluating Future-Aware Autonomous Driving Planners]] — driving planner proxy-to-decision transfer
- [[PPR-ARXIV-2608.30081|Tracing Generated Samples to Training-Data Clusters in Flow-Matching Models]] — training-data cluster attribution / LOCO retraining
- [[PPR-ARXIV-2609.02438|When Decodability Is Not Enough: Logical Validity Representations, Behavioral Dissociation, and Causal Tests in Language Models]] — decodability versus causal representation use
- [[PPR-ARXIV-2609.01878|GAPS: Dimension-Level Gates for Conditional Activation Steering]] — dimension-level activation steering / separability gates
- [[PPR-ARXIV-2609.02074|CHIME: Credit-Aware Hierarchical Memory Evolution for Long-Horizon Agentic Planning]] — credit-aware hierarchical memory

#### Watch

- [[PPR-ARXIV-2609.02462|VIPS: Vehicle-Infrastructure Cooperative Planning Benchmark via Pseudo-Simulation]] — closed-loop / pseudo-simulation benchmark
- [[PPR-ARXIV-2609.02042|Act More, Decide Less: Skill-Guided Adaptive Action Chunking for Long-Horizon LLM Agents]] — action chunking / long-horizon skill boundaries
- [[PPR-ARXIV-2609.02886|SolarWM: Open Data and Scalable Training for Long-Horizon Video World Models]] — open world-model data engine
- [[PPR-ARXIV-2609.02057|Monitoring Web Agents Without Internal Signals: Observable Trajectories and Key-Step Supervision]] — observable trajectory monitoring
- [[PPR-ARXIV-2609.02531|Spatially Aware World Action Model via Geometric Latent Diffusion]] — 3D-aware world action models
- [[PPR-ARXIV-2609.01963|Aggregating Neighbor Embedding Projection and Rank-Based Manifold Learning for Image Retrieval]] — manifold/rank image retrieval
- [[PPR-ARXIV-2609.02371|Diagnosing with Insights: Structured Analysis of Agent Failures via Behavioral Abstractions]] — agent failure abstraction
- [[PPR-ARXIV-2609.02870|Gaussian-Restricted Barycenters for KL-Unbalanced Optimal Transport: Variational Theory and Fixed-Point Convergence]] — Gaussian barycenters / information geometry
- [[PPR-ARXIV-2609.02252|DiffuSearch: How Hybrid Trajectory Planning Benefits from Aligned Objectives in Diffusion and Action Space]] — objective-aligned diffusion planning
- [[PPR-ARXIV-2609.02293|SEAL: Reinforcing Global Safety in Mixture-of-Experts through Shared Expert ALignment]] — MoE safety / routing representations
- [[PPR-ARXIV-2609.02493|MS-MEM: Multi-Skill Manipulation-Enhanced Mapping via Uncertainty- and Disturbance-Aware Action Selection]] — uncertainty-aware active manipulation
- [[PPR-ARXIV-2609.02542|World-Model-Augmented Visual Locomotion for Humanoids on Foothold-Constrained Terrain]] — world-model-augmented locomotion
- [[PPR-ARXIV-2609.02358|Humanoid Safe Stop via Learned Stoppability Value]] — safe-stop value functions
- [[PPR-ARXIV-2609.02236|PGPO: Potential-Guided Policy Optimization for Multi-Turn Agentic Tasks]] — potential-guided credit assignment for multi-turn agents
- [[PPR-ARXIV-2609.02783|EarlyEval: Cheaper Agent Evaluation via Early Outcome Prediction]] — early outcome prediction / evaluation cost

#### Replacement carry-forward

- [[PPR-ARXIV-2607.08448|Harness VLA: Steering Frozen VLAs into Reliable Manipulation Primitives via Memory-Guided Agents]] — replacement carry-forward / VLA reliability
- [[PPR-ARXIV-2605.27284|FineVLA: Fine-Grained Instruction Alignment for Steerable Vision-Language-Action Policies]] — replacement carry-forward / fine-grained VLA alignment
- [[PPR-ARXIV-2608.30378|PAVE: Predictive Alignment and Value-Guided Evolution for World-Action Policies]] — replacement carry-forward / world-action policy value
- [[PPR-ARXIV-2608.23863|DreamLedger: Where to Refuse World-Model Imagination Using Execution-Settled Credit]] — replacement carry-forward / execution-settled world-model credit
- [[PPR-ARXIV-2608.08309|Three Necessary Principles for Self-Supervised Visual Representation Learning]] — replacement carry-forward / self-supervised representation learning
- [[PPR-ARXIV-2607.17117|Persistent Sparse Autoencoders: Learning Feature-Specific Timescales in Language Model Representations]] — replacement carry-forward / persistent sparse features

### 2026-09-02 all-topics arXiv digest

This digest adds 29 official-API-resolved canonical records and reuses 8 carry-forward records. None has yet passed a full-text extraction or paper-level claim audit; see [[SYN-ALL-TOPICS-ARXIV-DIGEST-20260902|the dated synthesis]] for the shared boundary.

#### Promote

- [[PPR-ARXIV-2609.00188|ZimaBlue]] — world-action / robotics data scaling
- [[PPR-ARXIV-2609.01596|Facet-0]] — contact-rich VLA / value-conditioned control
- [[PPR-ARXIV-2609.01215|REFACTOR-VLA]] — skill abstraction / coalition resolution
- [[PPR-ARXIV-2609.01453|Temporal Robustness in Dexterous Imitation]] — robot evaluation / temporal failure modes
- [[PPR-ARXIV-2609.00868|The Visual Insensitivity Gap]] — sample-level evidence use / mechanistic audit
- [[PPR-ARXIV-2609.01048|Lagged Coupling]] — mechanistic interpretability / readable-vs-causal lag
- [[PPR-ARXIV-2609.01360|EDGE]] — multi-error attribution / coalition structure
- [[PPR-ARXIV-2609.00358|Hierarchical Hebbian Memory]] — memory architecture / read-write separation
- [[PPR-ARXIV-2609.00366|Counterfactual Fragility Certificates]] — evidence-failure audit / detectability
- [[PPR-ARXIV-2609.00908|Knowing When to Stop]] — VLA execution / internal confidence
- [[PPR-ARXIV-2609.00941|ProxPI]] — control / learned-prior mismatch
- [[PPR-ARXIV-2609.01164|Early Warning Signals Can Vanish or Amplify]] — detectability / dynamical systems

#### Watch

- [[PPR-ARXIV-2609.00002|HyperWorld]] — higher-order world models / hypergraph structure
- [[PPR-ARXIV-2609.00455|Belief-Based World Model]] — partial observability / belief state
- [[PPR-ARXIV-2609.00048|GUI-CC]] — agent world models / multi-step consistency
- [[PPR-ARXIV-2609.00385|WM-RMoE Overtaking]] — autonomous driving / cumulative risk
- [[PPR-ARXIV-2609.01061|SG-RL for MPC]] — MPC / solver-gradient reinforcement learning
- [[PPR-ARXIV-2609.01245|Outcome-Only RL for Long-Horizon Agents]] — sparse outcome reinforcement learning
- [[PPR-ARXIV-2609.01059|Dyn-3D]] — counterfactual 3D / intervention audit
- [[PPR-ARXIV-2609.01281|EmbodiedSkills]] — VLA skill interfaces / memory benchmark
- [[PPR-ARXIV-2609.01455|When Safety Routing Breaks]] — alignment / response geometry
- [[PPR-ARXIV-2609.00111|Qwen-Drive-1.0]] — driving VLM / 3D representation probing
- [[PPR-ARXIV-2609.00829|HarnessEvolve]] — agent self-evolution / trajectory credit
- [[PPR-ARXIV-2609.00161|IMPACT]] — world-action models / interaction maps
- [[PPR-ARXIV-2609.00293|Slow to See, Slow to Suppress]] — multimodal context-memory conflict
- [[PPR-ARXIV-2609.01081|StateSwap]] — mechanistic intervention interface
- [[PPR-ARXIV-2609.00079|Space-Time Transform]] — control memory / barrier functions
- [[PPR-ARXIV-2609.00198|Lagrangian View of Flow Matching]] — flow matching / trajectory geometry
- [[PPR-ARXIV-2609.00977|Information Geometry of Non-equilibrium Quantum States]] — physics / response geometry

#### Carry-forward

- [[PPR-ARXIV-2606.05588|Auditing Demonstration Curation Metrics]] — robot curation audit
- [[PPR-ARXIV-2606.16208|ATHENA]] — robot influence
- [[PPR-ARXIV-2607.06442|SIEVE]] — structure-aware selection
- [[PPR-ARXIV-2608.20784|Rethinking Demonstration Unlearning]] — retrain-calibrated audit
- [[PPR-ARXIV-2605.15675|Interaction-Aware Influence Functions]] — coalition influence
- [[PPR-ARXIV-2608.27996|aeSFT]] — sequential decision certificate
- [[PPR-ARXIV-2608.28007|Exact Risk Ratios]] — resolution theory
- [[PPR-ARXIV-2608.28375|Localizing Global Discrepancies]] — coalition-only signal

### 2026-09-01 all-topics arXiv digest

The following 43 records have verified arXiv metadata and abstracts. None has yet passed a full-text extraction or paper-level claim audit; see [[SYN-ALL-TOPICS-ARXIV-DIGEST-20260901|the dated synthesis]] for the shared boundary.

### Promote

- [[PPR-ARXIV-2608.30378|PAVE: Predictive Alignment and Value-Guided Evolution for World-Action Policies]] — world-action / datapoint value
- [[PPR-ARXIV-2608.30536|Behavior-Skill: A Fine-Grained Benchmark for Evaluating Vision-Language-Action Policies in Long-Horizon Tasks]] — robot benchmark / resolution
- [[PPR-ARXIV-2608.29537|AGM: Achievement-Grounded Memory for Closed-Loop Agents with Frozen VLA Policies]] — embodied memory / VLA control
- [[PPR-ARXIV-2608.29998|The Intervention Gap in Latent World Models]] — latent world models / intervention fidelity
- [[PPR-ARXIV-2608.28672|FrameScope: Temporal Data Valuation for Stream Active Learning in Autonomous Vehicle Systems]] — datapoint valuation / stream active learning
- [[PPR-ARXIV-2608.30081|Tracing Generated Samples to Training-Data Clusters in Flow-Matching Models]] — data attribution / generative trajectories
- [[PPR-ARXIV-2608.30122|Aligning Multi-Trajectory Supervision with Policy Optimization for VLA Driving]] — trajectory supervision / VLA driving
- [[PPR-ARXIV-2608.30720|Tracing distinguishability through transformer processing with stochastic LayerNorm]] — mechanistic interpretability / functional geometry
- [[PPR-ARXIV-2608.29431|Evaluating the Semantic Specificity of Representation Steering in Language Models]] — mechanistic intervention audit
- [[PPR-ARXIV-2608.30585|The Safety Relay in Roleplay Jailbreaks: A Component-Resolved Causal Analysis of Harm Recognition and Refusal]] — mechanistic safety / causal tracing
- [[PPR-ARXIV-2608.30960|Singular Curvature in ReLU Training:Differentiation and the Gradient-Flow Limit Need Not Commute]] — optimizer dynamics / singularity
- [[PPR-ARXIV-2608.30778|Reciprocity Separates Gradient Flow from Rotation in Conservative Physical Learning]] — physical learning / response geometry
- [[PPR-ARXIV-2608.28718|RoboPhys-3D: A Comprehensive Embodied World Model Evaluation via 3D Reconstruction]] — embodied world-model benchmark
- [[PPR-ARXIV-2608.28995|Hydra: A Navigation World Action Model with Discrete Latent Planning and Continuous Flow-Matching Execution]] — latent planning / world-action models
- [[PPR-ARXIV-2608.29242|AnyWorld: Factorized Egocentric World Models for Cross-Embodiment Generalization]] — data generation / cross-embodiment

### Watch

- [[PPR-ARXIV-2608.30242|CanonNav: Disentangling Navigation Behavior from Camera Geometry in Cross-Platform Visual Navigation]] — navigation imitation
- [[PPR-ARXIV-2608.29114|CGFM-Nav: Cognitive Graph-Field Memory for Semantic-Guided Lifelong Multimodal Embodied Navigation]] — lifelong navigation memory
- [[PPR-ARXIV-2608.29208|AdaVLA: Adaptive Step Flow Matching for Training-free Acceleration of Vision-Language-Action Models]] — VLA inference / confidence
- [[PPR-ARXIV-2608.30883|SleepWalking: Privileged Representation Shaping for End-to-End Blind Locomotion in Legged Robots]] — partial observability / memory
- [[PPR-ARXIV-2608.30858|GAFT: Geo-Anchored Fine-Tuning for Hazard Identification from Rare Failures]] — rare-failure adaptation
- [[PPR-ARXIV-2608.29516|Task-Relevant Feature-Dynamics Fidelity Enables Zero-Shot Sim-to-Real Transfer for Robotic Ultrasound Scanning]] — sim-to-real dynamics fidelity
- [[PPR-ARXIV-2608.29772|Self-Aware Active Learning Enables Continual Improvement in Autonomous Driving]] — active learning / autonomous driving
- [[PPR-ARXIV-2608.29967|Training-Free Action Correction for VLA Model Failures via Language Feedback]] — VLA correction
- [[PPR-ARXIV-2608.29768|SmoothRL: Online Reinforcement Learning During Asynchronous Execution]] — online robot reinforcement learning
- [[PPR-ARXIV-2608.29029|Flow-JEPA: Flow Matching for Robust Latent Dynamics in JEPA World Models]] — JEPA world models
- [[PPR-ARXIV-2608.29078|DREAM: Deployment-Time Demonstration Generation via Real-to-Sim for Scalable Policy Adaptation]] — deployment data generation
- [[PPR-ARXIV-2608.30662|MURANO: Design, Run, and Reproduce Mechanistic Interpretability Experiments as Composable Pipelines]] — mechanistic-interpretability tooling
- [[PPR-ARXIV-2608.28806|Enhancing SAE-based Steering via Neighbor Integrated Feature Selection]] — SAE steering
- [[PPR-ARXIV-2608.30067|How do World Models and Policies Compose in LLM Agents? A Joint Spectral and Behavioral Account]] — world-model and policy composition
- [[PPR-ARXIV-2608.28853|Equivariant Sheaf Neural Networks: Learning Geometric Transport on Graphs]] — energy / spectral / graph transport

### Carry-forward

- [[PPR-ARXIV-2606.05588|Auditing Demonstration Curation Metrics: Action-Only Scorers Fail on the Structural Defects That Degrade Imitation Policies]] — robot curation audit
- [[PPR-ARXIV-2606.16208|ATHENA: Accelerated Multi-Task Heterogeneous Influence Functions for Robot Data Curation]] — robot influence function
- [[PPR-ARXIV-2607.06442|SIEVE: Structure-Aware Data Selection for Imitation Learning with VLA Models]] — structure-aware robot data selection
- [[PPR-ARXIV-2608.20784|Rethinking Demonstration Unlearning in Imitation Learning for Robotics]] — robot unlearning audit
- [[PPR-ARXIV-2608.26545|Memory Anchors for Continual Robot Learning]] — continual robot memory / replay value
- [[PPR-ARXIV-2607.27261|It's Not Just More Demos: Counterfactual Action Sensitivity Coverage for Data-Efficient Robust Robot Imitation]] — policy-conditional repair selection
- [[PPR-ARXIV-2606.24742|World Value Models for Robotic Manipulation]] — world value model
- [[PPR-ARXIV-2605.15675|Interaction-Aware Influence Functions for Group Attribution]] — interaction-aware influence
- [[PPR-ARXIV-2608.27996|Should I Use This Synthetic Dataset for Training? How to Test with Minimal Real Data]] — sequential test / synthetic-data decision
- [[PPR-ARXIV-2608.28011|Coverage, Not Credit: Failure-Credit Routing of Zeroth-Order Perturbation Budgets Does Not Improve On-Pool Sample Efficiency for LLM Agents]] — credit-routing negative result
- [[PPR-ARXIV-2608.27729|Below the Noise Floor: Bimodal Seed Collapse and Distinct Failure Modes in Small-Model Knowledge Distillation]] — noise floor / seed variance
- [[PPR-ARXIV-2608.28007|Exact Risk Ratios for Weighted Data Selection in Linear Regression]] — budget-conditioned selection theory
- [[PPR-ARXIV-2608.28375|Localizing Global Discrepancies: Marginal Contributions and Contextual Anomaly Detection]] — marginal contributions / coalition signal

## Pseudospectra and non-normality reading map (2026-09-20)

- [[SYN-PSEUDOSPECTRA-NONNORMAL-HIDDEN-AMPLIFICATION-20260920|Pseudospectra, Non-Normality, and Hidden Amplification]] — 53-entry map; the 37 canonical papers below are identity/abstract-level records, while 16 typed resources remain in the synthesis and do not inflate the paper count.

- [[PPR-DOI-F57BA5D0FBA26F77|Pseudospectra of Linear Operators]] — `F02`; Crossref; full-text claim audit pending
- [[PPR-DOI-E2B8BF1DAD2294B9|Hydrodynamic Stability Without Eigenvalues]] — `F03`; Crossref; full-text claim audit pending
- [[PPR-DOI-B131007900CF682C|Generalizing Eigenvalue Theorems to Pseudospectra Theorems]] — `F04`; Crossref; full-text claim audit pending
- [[PPR-DOI-25A918B54904AD03|Pseudospectrum]] — `F09`; Crossref; full-text claim audit pending
- [[PPR-DOI-ED0B7C9FFBE0514D|Eigenvalues, pseudospectrum and structured perturbations]] — `F10`; Crossref; full-text claim audit pending
- [[PPR-DOI-1278DDD7A426B08B|Pseudospectra and matrix behaviour]] — `C01`; Crossref; full-text claim audit pending
- [[PPR-DOI-6270DEE6530543C2|Pseudospectra and Simultaneous Power Control]] — `C02`; official arXiv + DataCite; full-text claim audit pending
- [[PPR-DOI-472FD45F0093BCA1|Input-Output Pseudospectral Bounds for Transient Analysis of Networked and High-Order Systems]] — `C03`; official arXiv + DataCite; full-text claim audit pending
- [[PPR-DOI-75E35563DAB81444|Pseudospectra of Matrix Pencils for Transient Analysis of Differential-Algebraic Equations]] — `C04`; official arXiv + DataCite; full-text claim audit pending
- [[PPR-DOI-FC6DB6F29789CD2F|Robust stability and a criss-cross algorithm for pseudospectra]] — `C05`; Crossref; full-text claim audit pending
- [[PPR-DOI-C08F8768BC0F7571|Beyond optimal disturbances: a statistical framework for transient growth]] — `C06`; Crossref; full-text claim audit pending
- [[PPR-DOI-7829C5728053A32A|Data-Driven Transient Growth Analysis]] — `C07`; official arXiv + DataCite; full-text claim audit pending
- [[PPR-DOI-BFF5FFAF20E8A0F2|How Robust are Deep Neural Networks?]] — `M01`; official arXiv + DataCite; full-text claim audit pending
- [[PPR-DOI-1B8641501B77B9A2|Contrastive Hebbian learning with random feedback weights]] — `M02`; Crossref; full-text claim audit pending
- [[PPR-DOI-EA1C723DA29047FF|Non-normal spectral signatures of instability in neural network training dynamics]] — `M04`; official arXiv + DataCite; full-text claim audit pending
- [[PPR-DOI-4F71E857FCD38F72|Pseudospectral Bounds for Transient Amplification in Coupled Gradient Descent]] — `M05`; official arXiv + DataCite; full-text claim audit pending
- [[PPR-DOI-004248987B5D40B8|Transient Reserves, Sink Dampers, and the Failure of Eigenvalue Reasoning in the Attention Propagator]] — `M06`; official arXiv + DataCite; full-text claim audit pending
- [[PPR-DOI-368A0F5D9F670DD9|DAGGER: Gradient-Free Construction of Transiently Amplifying Networks under Hard Connectivity Constraints]] — `M07`; official arXiv + DataCite; full-text claim audit pending
- [[PPR-DOI-A9765CBE55FFAEBF|Non-normal Recurrent Neural Network (nnRNN): learning long time dependencies while improving expressivity with transient dynamics]] — `N01`; official arXiv + DataCite; full-text claim audit pending
- [[PPR-DOI-AC218189AD6F9781|Memory traces in dynamical systems]] — `N02`; Crossref; full-text claim audit pending
- [[PPR-DOI-CC1DC1DDE2C9B43B|Balanced Amplification: A New Mechanism of Selective Amplification of Neural Activity Patterns]] — `N03`; Crossref; full-text claim audit pending
- [[PPR-DOI-F8EC42D93629379D|Non-normal amplification in random balanced neuronal networks]] — `N04`; Crossref; full-text claim audit pending
- [[PPR-DOI-BB6815AED13C27E4|Optimal Control of Transient Dynamics in Balanced Networks Supports Generation of Complex Movements]] — `N05`; Crossref; full-text claim audit pending
- [[PPR-DOI-633679529332AD96|Coding with transient trajectories in recurrent neural networks]] — `N06`; Crossref; full-text claim audit pending
- [[PPR-DOI-1166A1E3FF089F22|Regimes and mechanisms of transient amplification in abstract and biological neural networks]] — `N07`; Crossref; full-text claim audit pending
- [[PPR-DOI-6A1F6EC15F09B684|Non-normality in neural networks]] — `N08`; Crossref; full-text claim audit pending
- [[PPR-DOI-18430D4DFC9A8E5F|Non-normality, reactivity, and intrinsic stochasticity in neural dynamics: a non-equilibrium potential approach]] — `N09`; official arXiv + DataCite; full-text claim audit pending
- [[PPR-DOI-B08B7C957A0E00EC|Non-normal Dynamics on Non-reciprocal Networks: Reactivity and Effective Dimensionality in Neural Circuits]] — `N10`; official arXiv + DataCite; full-text claim audit pending
- [[PPR-DOI-FE8A81B81471C982|Patterns of non-normality in networked systems]] — `N11`; Crossref; full-text claim audit pending
- [[PPR-DOI-531093E7A61D71D3|Dynamics of the Transformer Residual Stream: Coupling Spectral Geometry to Network Topology]] — `A01`; official arXiv + DataCite; full-text claim audit pending
- [[PPR-DOI-130C84080FB22212|Intrinsic Structure: Spectral Identifiability for Mechanistic Interpretability]] — `A02`; official arXiv + DataCite; full-text claim audit pending
- [[PPR-DOI-669D5695D0730A16|Transient growth of accelerated optimization algorithms]] — `A03`; official arXiv + DataCite; full-text claim audit pending
- [[PPR-DOI-5F2930A99AB41952|Spectral Conditioning of Attention Improves Transformer Performance]] — `A04`; official arXiv + DataCite; full-text claim audit pending
- [[PPR-DOI-65D3E58EAA641D00|On the Stability of the Jacobian Matrix in Deep Neural Networks]] — `A05`; official arXiv + DataCite; full-text claim audit pending
- [[PPR-DOI-F91FC5F3826FB11D|Computation of pseudospectra]] — `T01`; Crossref; full-text claim audit pending
- [[PPR-DOI-F2C82577E4039352|Scalable Pseudospectral Analysis via Low-Rank Approximations of Dynamical Systems]] — `T04`; official arXiv + DataCite; full-text claim audit pending
- [[PPR-DOI-D3A73E9D64797EDD|Neural-Guided Domain Restriction to Accelerate Pseudospectra Computation for Structured Non-normal Banded Matrices]] — `T05`; official arXiv + DataCite; full-text claim audit pending

## Pseudospectra origins-to-mech-interp digest (2026-09-21)

- [[SYN-PSEUDOSPECTRA-ORIGINS-TO-MECH-INTERP-20260921|Pseudospectra, Non-Normality, and Hidden Amplification: From the 1970s Origins to Deep Learning and Mechanistic Interpretability]] — 54-entry digest extending the Sep 20 map; 8 new pre-Trefethen/classical paper notes below, 40 rows reused from Sep 20 notes and typed resources, 2 no-DOI bibliographic records (Varah 1967 TR; Godunov–Kirilyuk–Kostin 1990). Identity/abstract-level only.

- [[PPR-DOI-283287A566988C53|On Szegö’s eingenvalue distribution theorem and non-Hermitian kernels]] — `H02`; Crossref (title wording differs from Oxford bibliography; preserved); no deposited abstract; full-text claim audit pending
- [[PPR-DOI-C270D1E9419F8AD8|Loss in unstable resonators]] — `H03`; Crossref; no deposited abstract; full-text claim audit pending
- [[PPR-DOI-C2E5B52F6AD1EE83|The notion of approximate eigenvalues applied to an integral equation of laser theory]] — `H04`; Crossref; full-text claim audit pending
- [[PPR-DOI-1076C40FA163696C|On spectral approximation. Part 1. The problem of convergence]] — `H05`; Crossref + EUDML; no deposited abstract; full-text claim audit pending
- [[PPR-DOI-83A66FADF88B9C5E|On the Separation of Two Matrices]] — `H06`; Crossref; full-text claim audit pending
- [[PPR-DOI-A0F0E5F0F1CA0799|How Fast are Nonsymmetric Matrix Iterations?]] — `H08`; Crossref; full-text claim audit pending
- [[PPR-DOI-17E7FA6E64ED63B7|Pseudospectra of the Orr–Sommerfeld Operator]] — `T01`; Crossref; full-text claim audit pending
- [[PPR-DOI-19DFC59EACAB699C|The Kreiss Matrix Theorem on a General Complex Domain]] — `T03`; Crossref; full-text claim audit pending

## C2C causal-bridge post-cut bibliography candidates (2026-09-20)

- [[SYN-C2C-CAUSAL-BRIDGE-CROSSREF-20260920|C2C Causal Bridge: First-Party Evidence and External Literature Cross-Reference]] — preserves the original 393-note classification and adds the nine verified post-cut identities below without retroactively counting them.

- [[PPR-DOI-993BD8D019934DC2|Towards Best Practices of Activation Patching in Language Models: Metrics and Methods]] — `C2C-GAP-01`; `2309.16042v2`; full-text claim audit and expanded-denominator classification pending
- [[PPR-DOI-5D097D4E22509B72|Is This the Subspace You Are Looking for? An Interpretability Illusion for Subspace Activation Patching]] — `C2C-GAP-02`; `2311.17030v2`; full-text claim audit and expanded-denominator classification pending
- [[PPR-DOI-3390553485372085|Steering Language Models With Activation Engineering]] — `C2C-GAP-03`; `2308.10248v5`; full-text claim audit and expanded-denominator classification pending
- [[PPR-DOI-C6A14FA753A5888D|KV Cache Steering for Controlling Frozen LLMs]] — `C2C-GAP-04`; `2507.08799v2`; full-text claim audit and expanded-denominator classification pending
- [[PPR-DOI-38FAF306997B4BFF|Revisiting Model Stitching In the Foundation Model Era]] — `C2C-GAP-05`; `2603.12433v3`; full-text claim audit and expanded-denominator classification pending
- [[PPR-DOI-3FC5E21A23F4BA27|Grounding Functional Similarity by Invariance-Aware Model Stitching]] — `C2C-GAP-06`; `2505.20142v2`; full-text claim audit and expanded-denominator classification pending
- [[PPR-DOI-F2CD8E504379E78A|The Platonic Representation Hypothesis]] — `C2C-GAP-07`; `2405.07987v5`; full-text claim audit and expanded-denominator classification pending
- [[PPR-DOI-6EDA356FD90E741E|Sparse Feature Circuits: Discovering and Editing Interpretable Causal Graphs in Language Models]] — `C2C-GAP-08`; `2403.19647v3`; full-text claim audit and expanded-denominator classification pending
- [[PPR-DOI-2FF6AD2A5AFC09D9|Universal Neurons in GPT2 Language Models]] — `C2C-GAP-09`; `2401.12181v1`; full-text claim audit and expanded-denominator classification pending


### Data attribution and component attribution — 2026-09-30

- [[PPR-DOI-039CB18BAFC29D89|The Unequal Influence of Bad Advice]] — v1 source-checked subset retraining; model-conditioned influence and transfer limits.
- [[PPR-DOI-1861A27CF4007993|Matryoshka attribution]] — v1 methods, MIB results and Appendix J; nested component/weight attribution, not training-data selection.
- Comparison with the completed herding study: [[SYN-DATA-AND-COMPONENT-ATTRIBUTION-20260930]].


### Harmful-training-data identification on a safety endpoint — 2026-09-30

- [[PPR-DOI-5DBC07B14DD1A7C0|Anatomy of Post-Training]] — v2 main-text and selected-appendix review; audits a real preference dataset (Dolci) for concepts that degrade safeguards, unifies four explaining-away interventions at data, input, representation and loss, and reports that modulation is reliable only when the harmful concept is separable or localizable. Claims: [[CLM-DOI-5DBC07B14DD1A7C0-DOLCI-SAFEGUARD-DEGRADATION]], [[CLM-DOI-5DBC07B14DD1A7C0-SPARSE-SIGNAL-NOT-MODULABLE]]. Inventory context: [[SYN-HARMFUL-TRAINING-DATA-SAFETY-20260930]].
- [[PPR-DOI-1A3EB2CD75A992E9|Alignment Forecasting: Predicting Misalignment From Training Data]] — v1 preprint; the user-supplied URL resolved to arXiv:2609.35805v1. States the harmful-data question as its own task: predict before any fine-tuning whether a dataset will induce broad misalignment. Over 5,000 forecasting questions spanning 17 models, 32 datasets and 16 failure modes; decomposed data-reading forecaster AUROC 0.801 on a doubly out-of-distribution split, against a base-rate competitor at 0.722 that cannot rank datasets; filtering improves the MCQ proxy but not the behavioural audit. Claims: [[CLM-DOI-1A3EB2CD75A992E9-DECOMPOSED-BEATS-BASELINES]], [[CLM-DOI-1A3EB2CD75A992E9-FILTER-MCQ-VS-BEHAVIORAL]].

### October 1–2, 2026 all-topics arXiv digest collection — 2026-10-02

217 canonical notes in `papers/digest-20261001-20261002/`, one per new identity in the frozen October 1–2 digest. Two further identities in that artifact were already canonical here ([[PPR-DOI-1A3EB2CD75A992E9|Alignment Forecasting]] and [[PPR-ARXIV-2610.01509|Sharpening Tax in Post-Training]]) and were reused rather than duplicated; one (`2511.14661`) is withdrawn by arXiv and is ineligible. The collection index, per-topic tables and the revision-and-integrity watch are in [[papers/digest-20261001-20261002/README|the collection README]]; the per-ID dispositions are in `generated/all-topics-arxiv-digest-20261001-20261002-coverage.json`. Every note is metadata/abstract-level: the digest's 56 targeted full-text reviews are the digest author's, not audits made here.
- [[PPR-DOI-039CB18BAFC29D89|The Unequal Influence of Bad Advice]] — reused canonical note; training-data attribution of emergent misalignment with retraining-based validation of the ranking.
- [[PPR-ARXIV-2608.11025|Data Attribution of Emergent Misalignment with Persona Features]], [[PPR-DOI-47951A6DB8ABDB9E|Training large language models on narrow tasks can lead to broad misalignment]], [[PPR-ARXIV-2606.29171|Symbolic Mechanistic Data Attribution]], [[PPR-DOI-94A709A772E7521E|Alignment Inertia]] — reused canonical notes in the same lane, all metadata or metadata-and-abstract depth. The full disposition of all 621 identities is in `generated/harmful-training-data-safety-20260930-coverage.json`.

### Component and weight-space attribution — 2026-10-03

- [[PPR-ARXIV-2607.13047|Targeted Recovery of Weight-Space Mechanisms From Neural Networks]] (`2607.13047v1`, Vigouroux & Sharkey; arXiv comment records acceptance at the ICML 2026 Mechanistic Interpretability Workshop) — metadata-and-abstract record for targeted parameter decomposition: a high-rank catch-all component absorbs non-target data so only input-specific components are recovered, with a 4-block CSS-only submodel at 7% of the published decomposition's FLOPs and an ablation/rewiring demonstration in a 12-block transformer. Internal weight-space decomposition and targeted ablation, **not** training-data valuation or a closed-loop behaviour; full text, tables and the reported percentages are unaudited.

### Post-training sharpening and test-time coverage — 2026-10-03

- [[PPR-ARXIV-2610.01509|Sharpening Tax in Post-Training]] (`2610.01509v1`, Oh et al., ten authors) — metadata-and-abstract record; states that pre-trained LLMs with a light inference harness can surpass their post-trained counterparts in solution coverage (pass@K) at equal single-shot accuracy cost, proposes a "Sharpening Tax" diagnostic across 14 base/post-trained pairs and three agentic benchmarks (42 cases), and reports posterior-tempered group sampling (PTGS) paying a smaller tax than a fixed-temperature baseline. LLM post-training and test-time sampling only; no robot-policy or data-valuation endpoint. Full text, budget matching, checkpoint lineage and the named benchmarks are unaudited.

### Training-data attribution tooling — 2026-10-04

- [[PPR-DOI-456155BAA051BD30|Bergson: An Open Source Library for Data Attribution]] (`2606.11660v4`, EleutherAI, Quirke et al.) — v4 full main text + appendix read; repo commit `5f0a408` and docs captured. First open-source MAGIC, SOURCE and TrackStar; author-run GPT-2/WikiText LDS (MAGIC 0.983 … TrackStar 0.184). LM-only (HF causal LMs, CE/KL/log-odds losses); no robot/flow-matching support. Same author group as [[PPR-DOI-039CB18BAFC29D89]]. Cross-reference: [[SYN-BERGSON-LIBRARY-AND-9D-PIPELINES-20261004]].

### Steering and representation geometry — 2026-10-05

- [[PPR-DOI-116C1DC00C235022|Manifold Steering Reveals the Shared Geometry of Neural Network Representation and Behavior]] (`2605.05115v1`, Wurgaft, Rager, Kowal et al., 16 authors; code and blog hosted by Goodfire) — v1 main text + selected appendices read, Figure 2 visually checked. Fits activation and behavior manifolds; steering along the activation manifold gives about 2.8× lower output energy than linear steering on four Llama 3.1 8B concept tasks, and a behavior-optimized pullback recovers the activation manifold. Fitting needs known concept coordinates; next-token behavior only. Nine authors shared with [[PPR-DOI-5DBC07B14DD1A7C0]]. Previously only an identifier candidate from `9d-reasoning/citations/citations.md:313`.
### October 6, 2026 all-topics arXiv digest collection — 2026-10-06

124 canonical notes in `papers/digest-20261006/`, one per new identity in the frozen October 6 digest: 122 standard metadata/abstract notes plus one withdrawn record (`2605.22902`) and one source-identity-conflict quarantine (`2610.03952`) preserved as ineligible, and one ledger identity left without a note (`2602.11157`: its DataCite `publicationYear` (2026) disagrees with the year of the API's first `published`, recorded as observed in `generated/all-topics-arxiv-digest-20261006-coverage.json`). Three further identities in that artifact were already canonical here and were reused rather than duplicated, with the version update deferred (note v1; live v2). The collection index and per-topic tables are in [[papers/digest-20261006/README|the collection README]]. Every note is metadata/abstract-level: the digest's 34 targeted full-text reviews are the digest author's, not audits made here.
- [[PPR-DOI-EF66CC33B5B55034|TID and TIDE]] (`2609.38776`, reused), [[PPR-DOI-E5E5C5905E2B3D21|Right Answer, Wrong Mechanism]] (`2609.39243`, reused) and [[PPR-DOI-CA86440A7C2B9CDA|Port-Hamiltonian Neural Networks with Multiple Equilibria]] (`2610.01356`, reused) — canonical notes from the October 1–2 digest collection; the digest's rows for them are recorded in the coverage receipt, not duplicated.
- Import synthesis: [[SYN-ALL-TOPICS-ARXIV-DIGEST-20261006]].

### October 7, 2026 all-topics arXiv digest collection — 2026-10-07

170 canonical notes in `papers/digest-20261007/`, one per new identity in the frozen October 7 digest: 169 standard metadata/abstract notes plus one withdrawn record (`2605.13335`, whose current v2 record is a withdrawal stub) preserved as ineligible. Two further identities were already canonical here and were reused rather than duplicated. This digest is first-party: produced by this vault's literature-window-digests pipeline, not supplied by an outside author. The collection index and per-topic tables are in [[papers/digest-20261007/README|the collection README]]. Every note is metadata/abstract-level: the digest's 38 targeted full-text reviews are the search pipeline's (agent-drafted, quote-verified), not audits made here.
- [[PPR-DOI-0438A1325DC66902|Completion Aware Guidance for World Action Models]] (`2610.01559`, reused), [[PPR-DOI-FDC755E74D035E56|A Response Theory Probe for Learned Stochastic AI Simulators, Tested on Lorenz-63]] (`2610.06798`, reused) — canonical notes from earlier collections; the digest's rows for them are recorded in the coverage receipt, not duplicated.
- Import synthesis: [[SYN-ALL-TOPICS-ARXIV-DIGEST-20261007]].

### October 7–8, 2026 all-topics arXiv digest collection — 2026-10-08

266 canonical notes in `papers/digest-20261008/`, one per new identity in the frozen October 7–8 digest (metadata/abstract level). Eight further identities were already canonical here and were reused rather than duplicated, and one identity (`2610.07469`, COMPASS) appeared in both digests and keeps a single note in `papers/digest-20261007/` (`reused-within-import`). The collection index and per-topic tables are in [[papers/digest-20261008/README|the collection README]]. Every note is metadata/abstract-level: the digest's 48 targeted full-text reviews are the search pipeline's, not audits made here.
- [[PPR-ARXIV-2606.09499|Targeting World Models to Compromise Robot Learning Pipelines]] (`2606.09499`, reused), [[PPR-DOI-A90942F8EDF137E7|Causal Memory Policy: Making Memory Utility Identifiable by Intervening on Retrieval]] (`2610.02070`, reused), [[PPR-DOI-8BB46807A07A28FE|The Score Is Not the Structure: Brain Alignment and Cross-Lingual Transfer]] (`2610.03827`, reused), [[PPR-DOI-170A1350C1B3EB0D|RoboIRS: Inference-Time Internal Representation Steering for Generalist Robot Policies]] (`2610.04681`, reused), [[PPR-DOI-9FDC07D84F410238|MemTrace: State-Consistent Memory for Long-Horizon Coding Agents]] (`2610.04838`, reused), [[PPR-DOI-E4C8032C60386034|$R^2$-WAM: Repair-and-Reject Post-Training for World Action Models]] (`2610.04913`, reused), [[PPR-DOI-618054CA4107575A|How Long, Not How Close: A Learned Temporal Metric for Planning in Latent World Models]] (`2610.04988`, reused), [[PPR-DOI-D59A9FAA884E5540|Demonstration-Calibrated Port-Hamiltonian Retuning for Manipulation Policies]] (`2610.05755`, reused) — canonical notes from earlier collections; the digest's rows for them are recorded in the coverage receipt, not duplicated.
- Import synthesis: [[SYN-ALL-TOPICS-ARXIV-DIGEST-20261007-20261008]].

### Small-scale-to-large-LM crossref collection — 2026-10-15

201 canonical notes in `papers/crossref-small-to-large-20261015/`, one per verified identity that the 2026-10-15 small-to-large cross-reference marked `not-in-vault` (metadata level). No selected identity was already canonical here (0 reused), none is unresolved and none is withdrawn. One note (`2305.13169`, A Pretrainer's Guide to Training Data) passed identity only under a user-approved (2026-10-15) title comparison after `html.unescape` of its DataCite title, which carries `&amp;` where the API has `&`; the note records the raw title and checks. The cross-reference is first-party (agent readers screening the vault and a web search, host-validated); its C1–C8 categories, kinds and results are triage, not evidence. The collection index and per-category tables are in [[papers/crossref-small-to-large-20261015/README|the collection README]]; the per-ID dispositions are in `generated/crossref-small-to-large-20261015-coverage.json`. Every note is metadata-level: no full text was audited here.
- URL-only item: [Neural Networks Are Already Clean](https://already-clean.goodfire.com/) (Goodfire essay, Nick Cammarata) — curated as a [[Literature Map]] bullet with no `PPR-*` identity.
- Import synthesis: [[SYN-SMALL-SCALE-PREDICTS-LARGE-LM-20261015]].

### Re-emergence after ablation and the surrogate-loss question — 2026-11-10

13 canonical notes in `papers/sweep-20261110-reemergence/`, one per arXiv identity the user asked to import: 11 after a 7-agent literature sweep, 2 more on 2026-11-11 (metadata level; identity from arXiv API + DataCite bytes in `.cache/sweep-reemergence-20261110/`; triage cells are agent summaries for the 11 and abstract-level for the 2, none audited). None was already canonical here (0 reused). One further source (Azarbal, Gillioz, Turner, LessWrong 2025-08-14) has no DOI or arXiv identity and is listed URL-only in the [[papers/sweep-20261110-reemergence/README|collection README]]; no `PPR-*` identity was invented.
- [[PPR-DOI-F8A2AB4E0199E9AE|BLOCK-EM]] (`2602.00767`), [[PPR-DOI-A0E26BFC6387E263|Large Language Models Relearn Removed Concepts]] (`2401.01814`), [[PPR-DOI-888BC1981C311677|Do Unlearning Methods Remove Information from Language Model Weights?]] (`2410.08827`), [[PPR-DOI-D915004DFB778F98|The Obfuscation Atlas]] (`2602.15515`), [[PPR-DOI-5E814F8A30CCAA3B|Deep Ignorance]] (`2508.06601`), [[PPR-DOI-93DE151950C999C0|Distillation Robustifies Unlearning]] (`2506.06278`), [[PPR-DOI-30F2575D03F21444|Overtrained, Not Misaligned]] (`2605.12199`), [[PPR-DOI-5BE0D25E9AC15498|Emergent Misalignment Recruits a Pre-existing Persona Subspace]] (`2607.21356`), [[PPR-DOI-E8F14982D4499102|Gradient Routing Localizes and Removes Unintended Behaviors in RL]] (`2610.17062`), [[PPR-DOI-41276CD24621645C|Correctness vs Efficiency: Weight-Space Extrapolation in Code RL]] (`2605.28751`), [[PPR-DOI-02C85B4F490A6D0C|Output Supervision Can Obfuscate the Chain of Thought]] (`2511.11584`); added 2026-11-11: [[PPR-DOI-710EA3A6197BF08B|The Fractured Entangled Representation Hypothesis]] (`2505.11581`), [[PPR-DOI-23F7F2BE3BFB3F1F|Are UFOs Real? Introducing Unified Factored Organizers]] (`2611.11862`).
- First-party synthesis (outside the vault): [AQ user note](file:///Users/jonathangorbachev/dev/9d-learnability-research/workspaces/gradient-selection/interp_direct/fixlist_20261031/AQ/USER_NOTE_20261111.md), §4d.

### November 2026 all-topics arXiv digest collections — 2026-11-09 to 2026-11-11

Three dated collections, one per first-party digest of record from the 9–11 November 2026 literature runs: 636 canonical notes in `papers/digest-20261109/`, `papers/digest-20261110/` and `papers/digest-20261111/`, one per verified arXiv identity (metadata/abstract level; identity from official export-API and DataCite bytes). 13 identities were already canonical here and got no second note; 12 appear in more than one of the three digests and live in the earliest digest's collection; 8 were withdrawn by their authors and are kept as ineligible notes so the denominator stays closed. Each collection README carries the per-section index and the disposition of every row; each coverage receipt is under `generated/`. The digests are first-party: their P1/P2/P3 priorities and their finding and relevance cells are triage, not evidence, and no paper text was audited for these notes.
- Collections: [[papers/digest-20261109/README|November 9 collection]] ({'new-canonical-note': 185, 'reused-canonical-note-not-duplicated': 5}), [[papers/digest-20261110/README|November 10 collection]] ({'new-canonical-note': 285, 'reused-canonical-note-not-duplicated': 8, 'new-canonical-note-withdrawn-ineligible': 2, 'reused-within-import': 2}), [[papers/digest-20261111/README|November 11 collection]] ({'new-canonical-note': 158, 'new-canonical-note-withdrawn-ineligible': 6, 'reused-within-import': 10}).
- Import syntheses: [[SYN-ALL-TOPICS-ARXIV-DIGEST-20261109]], [[SYN-ALL-TOPICS-ARXIV-DIGEST-20261110]], [[SYN-ALL-TOPICS-ARXIV-DIGEST-20261111]].

### November 30–December 9, 2026 topic-scoped arXiv & LessWrong digest collections — 2026-11-30 to 2026-12-09

Five consecutive dated collections covering Mon Nov 30 through Wed Dec 9, 2026 across 7 topic-scoped domains (Pre-training, Mid-training, Post-training, Mechanistic interpretability, AI safety and alignment, Model dynamics and physics, Broader very interesting ML) plus LessWrong/Alignment Forum highlights: **860 new canonical notes** in `papers/digest-20261130-20261203/`, `papers/digest-20261204/`, `papers/digest-20261207/`, `papers/digest-20261208/`, and `papers/digest-20261209/`, one per verified arXiv identity (metadata/abstract level; identity verified from official arXiv export-API, DataCite, and live abs-page bytes). 13 identities were already canonical in the vault and got no second note; 34 appearances are reused within this 5-digest import and live in the earliest digest's collection; 0 withdrawn records are preserved as ineligible notes. 63 LessWrong / Alignment Forum technical posts are catalogued as URL-only typed resources in the collection READMEs and syntheses with no invented `PPR-*` IDs. Each digest's P1/P2/P3 priorities, finding cells, and pipeline full-text key results remain first-party triage, not vault-audited evidence.
- Collections: [[papers/digest-20261130-20261203/README|November 30–December 3 collection]] ({'new-canonical-note': 451, 'reused-canonical-note-not-duplicated': 6}), [[papers/digest-20261204/README|December 4 collection]] ({'new-canonical-note': 71, 'reused-within-import': 8, 'reused-canonical-note-not-duplicated': 2}), [[papers/digest-20261207/README|December 7 collection]] ({'new-canonical-note': 72, 'reused-within-import': 7, 'reused-canonical-note-not-duplicated': 2}), [[papers/digest-20261208/README|December 8 collection]] ({'new-canonical-note': 196, 'reused-canonical-note-not-duplicated': 2, 'reused-within-import': 10}), [[papers/digest-20261209/README|December 9 collection]] ({'new-canonical-note': 70, 'reused-within-import': 9, 'reused-canonical-note-not-duplicated': 1}).
- Import syntheses: [[SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203]], [[SYN-ALL-TOPICS-ARXIV-DIGEST-20261204]], [[SYN-ALL-TOPICS-ARXIV-DIGEST-20261207]], [[SYN-ALL-TOPICS-ARXIV-DIGEST-20261208]], [[SYN-ALL-TOPICS-ARXIV-DIGEST-20261209]].

### December 10, 2026 topic-scoped arXiv & LessWrong digest collection — 2026-12-10

59 new canonical notes in `papers/digest-20261210/` (59 `PPR-DOI-*`, 0 `PPR-ARXIV-*`) plus 16 pre-existing vault identities reused without duplication and 4 LessWrong/AF URL-only posts (no invented `PPR-*` IDs). Metadata/abstract level; pipeline full-text key results remain first-party triage.
- Collection: [[papers/digest-20261210/README|December 10 collection]] ({'new-canonical-note': 59, 'reused-canonical-note-not-duplicated': 16}).
- Import synthesis: [[SYN-ALL-TOPICS-ARXIV-DIGEST-20261210]].

### Skyfall AI blog & nominated papers sweep (world models, enterprise safety, continual RL) — 2026-12-10

11 new canonical DOI-verified arXiv notes in `papers/skyfall-20261210/` (11 `PPR-DOI-*`, 0 `PPR-ARXIV-*`, 0 reused/duplicated) covering the user-nominated **World of Workflows** (`2601.22130v2`), Skyfall's three other arXiv papers (`2512.09897v1` SCOPE, `2601.18620v1` CASSANDRA, `2511.15830v3` MAPs), and 7 relevant papers cited across all 9 posts on `https://skyfall.ai/blog` (including Richens & Everitt `2402.10877v7`). Five flagship papers have first-party in-memory full-text extractions; six cited papers are metadata/abstract-level.
- Collection: [[papers/skyfall-20261210/README|Skyfall AI blog & nominated papers collection (2026-12-10)]] (`generated/skyfall-20261210-coverage.json`).
- URL-only resources (no invented `PPR-*` IDs): [MORPHEUS: A Persistent Enterprise Benchmark for Continual Reinforcement Learning in the Big World](https://openreview.net/forum?id=31P1VAfLkJ) (user-nominated OpenReview `31P1VAfLkJ`; OpenReview PDF gated by browser verification and not bypassed; anchored to Skyfall's frozen blog text `attachments/skyfall-20261210/llms-are-not-continual-learners.txt`), plus Skyfall technical blog reports [SKY-001](https://skyfall.ai/blog/introducing-sky-001), [OpenRCT2](https://skyfall.ai/blog/claude-gpt-arc-agi-vs-business-failure), and [Steve v8.8](https://skyfall.ai/blog/introducing-steve).
- Sweep synthesis: [[SYN-SKYFALL-WORLD-MODELS-AND-CONTINUAL-RL-20261210]].

### Safe Reinforcement Learning and Constrained MDPs (user-nominated) — 2026-12-11

- [[PPR-DOI-C560051DB0DE15C8|A Survey of Safe Reinforcement Learning and Constrained MDPs: A Technical Survey on Single-Agent and Multi-Agent Safety]] (`2505.17342v2`, Ankita Kushwaha, Kiran Ravish, Preeti Lamba, Pawan Kumar) — user-nominated DOI-verified arXiv v2 note (in-memory full-text extraction; no PDF stored on disk) covering CMDP foundations/duality, SafeRL/SafeMARL algorithm & library taxonomies, and five open research problems (zero-violation exploration, partial observability, decentralized SafeMARL, competitive SafeMARL, non-stationary multi-agent safety).

### December 11, 2026 topic-scoped arXiv & LessWrong digest collection — 2026-12-11

53 new canonical notes in `papers/digest-20261211/` (53 `PPR-DOI-*`, 0 `PPR-ARXIV-*`) plus 8 pre-existing vault identities reused without duplication and 10 LessWrong/AF URL-only posts (no invented `PPR-*` IDs). Metadata/abstract level; pipeline full-text key results remain first-party triage.
- Collection: [[papers/digest-20261211/README|December 11 collection]] ({'new-canonical-note': 53, 'reused-canonical-note-not-duplicated': 8}).
- Import synthesis: [[SYN-ALL-TOPICS-ARXIV-DIGEST-20261211]].

### Safe Reinforcement Learning landscape sweep (2017–2025 foundations + 2026 frontier) — 2026-12-11

76 new canonical metadata/abstract notes in `papers/sweep-20261211-saferl/` (76 `PPR-DOI-*`, 0 `PPR-ARXIV-*`) plus 0 pre-existing vault identities reused without duplication. Covers classical CMDP/shielding/Lyapunov/Safe-RLHF foundations and six 2026 SafeRL tracks (CMDP theory/last-iterate/parallelism, zero-violation/tail-risk, CBF/HJ/diffusion/world-models, SafeMARL, Constrained GRPO/Safe-RLHF, and Safe In-Context/Meta-RL).
- Collection: [[papers/sweep-20261211-saferl/README|SafeRL Landscape Sweep (2026-12-11)]] (`generated/sweep-20261211-saferl-coverage.json`).
- Sweep synthesis: [[SYN-SAFERL-LANDSCAPE-20261211]].

### Latest SafeRL papers (Nov 23 – Dec 10, 2026) — 2026-12-13

10 new canonical metadata/abstract notes in `papers/sweep-20261213-saferl-latest/` (10 `PPR-DOI-*`, 0 `PPR-ARXIV-*`; 0 duplicated), extending [[SYN-SAFERL-LANDSCAPE-20261211]] with the newest late-November and December 2026 SafeRL releases (`2612.17100` Predictive Dual Ascent, `2612.17024` DoS-VLA, `2612.12642` S2B-STAR, `2612.07728` Unified Risk-Constrained RL, `2611.30265` SGPC, plus five SafeMARL/CBF/shared-control papers).
- Collection: [[papers/sweep-20261213-saferl-latest/README|Latest SafeRL Papers (Nov 23 – Dec 10, 2026)]] (`generated/sweep-20261213-saferl-latest-coverage.json`).

### RL tasks, environments, verifiers & agentic benchmarks sweep (2024–2026) — 2026-12-13

142 new canonical metadata/abstract notes in `papers/sweep-20261213-rl-envs/` (142 `PPR-DOI-*`, 0 `PPR-ARXIV-*`; 4 pre-existing canonical notes reused, 0 duplicated), paired with [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]] covering 7 thematic clusters (automated RL env/task synthesis, coding/SWE env scaling, self-play/UED, env standards & world models, verifiers/rubrics, reward hacking/sandbox security, and benchmark methodology) plus a URL-only directory of ~50 industry/frontier-lab engineering blogs.
- Collection: [[papers/sweep-20261213-rl-envs/README|RL Tasks, Environments, Verifiers & Benchmarks Sweep (2024–2026)]] (`generated/sweep-20261213-rl-envs-coverage.json`).

### December 14, 2026 topic-scoped arXiv & LessWrong digest collection — 2026-12-14

52 new canonical notes in `papers/digest-20261214/` (51 `PPR-DOI-*`, 1 `PPR-ARXIV-*`) plus 2 pre-existing vault identities reused without duplication and 3 LessWrong/AF URL-only posts (no invented `PPR-*` IDs). Metadata/abstract level; pipeline full-text key results remain first-party triage.
- Collection: [[papers/digest-20261214/README|December 14 collection]] ({'new-canonical-note': 52, 'reused-canonical-note-not-duplicated': 2}).
- Import synthesis: [[SYN-ALL-TOPICS-ARXIV-DIGEST-20261214]].

### SafeRL open problems P4 & P5 targeted sweep (competitive SafeMARL & non-stationary / dynamic-population safety, 2023–2026) — 2026-12-14

56 new canonical metadata/abstract notes in `papers/sweep-20261214-saferl-p4-p5/` (56 `PPR-DOI-*`, 0 `PPR-ARXIV-*`; 0 pre-existing canonical notes reused, 0 duplicated), paired with [[SYN-SAFERL-P4-P5-COMPETITIVE-AND-NONSTATIONARY-20261214]] directly closing Section 6 Open Problems P4 (Constrained Markov Games, GNE/CCE, Constrained Mean-Field Games, Stackelberg & Adversarial SafeMARL) and P5 (Continual Online SafeRL / COSRL, non-stationary CMDPs, time-varying topologies & variable-agent-count SafeMARL) of [[PPR-DOI-C560051DB0DE15C8|2505.17342v2]].
- Collection: [[papers/sweep-20261214-saferl-p4-p5/README|SafeRL Open Problems P4 & P5 Targeted Sweep (2023–2026)]] (`generated/sweep-20261214-saferl-p4-p5-coverage.json`).

### RL tasks, environments, verifiers & agentic benchmarks — Dec 14, 2026 update & verified GitHub directory

18 new canonical metadata/abstract notes in `papers/sweep-20261214-rl-envs-update/` (18 `PPR-DOI-*`, 0 `PPR-ARXIV-*`; 0 duplicated) extending [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]] with Dec 14 releases (`Nacra`, `MetaEnv`, `Agent-R1`, `RSI-Compass`, `OpenPhysics-Bench`, `HistoGym`, `ColorGUI`, `ReFigBench`, `BotzoneBench`, `CoWISE`, `CrashTransfer`, `DashWorld`, `FlockWorld`, `Echo-RoboWorld`, `ProPO`, `Encrypted Escape Channel`, etc.), cross-linking 12 RLVR/eval/reward-hacking papers already in `papers/digest-20261214/`, and publishing a live HTTP-200-verified GitHub directory (176 unique repos) in [[SYN-RL-ENVIRONMENTS-AND-EVALS-UPDATE-20261214]] (`generated/rl-envs-github-repos-20261214.json`).
- Collection: [[papers/sweep-20261214-rl-envs-update/README|RL Environments, Evals & Tasks Dec 14 Update]] (`generated/sweep-20261214-rl-envs-update-coverage.json`).

### December 15, 2026 topic-scoped arXiv & LessWrong digest collection — 2026-12-15

132 new canonical notes in `papers/digest-20261215/` (132 `PPR-DOI-*`, 0 `PPR-ARXIV-*`) plus 22 pre-existing vault identities reused without duplication and 11 LessWrong/AF URL-only posts (no invented `PPR-*` IDs). Metadata/abstract level; pipeline full-text key results remain first-party triage.
- Collection: [[papers/digest-20261215/README|December 15 collection]] ({'new-canonical-note': 132, 'reused-canonical-note-not-duplicated': 22}).
- Import synthesis: [[SYN-ALL-TOPICS-ARXIV-DIGEST-20261215]].

### RL tasks, environments, verifiers & agentic benchmarks — Dec 15, 2026 update & verified GitHub additions

45 new canonical metadata/abstract notes in `papers/sweep-20261215-rl-envs-update/` (45 `PPR-DOI-*`, 0 `PPR-ARXIV-*`; 0 duplicated) mined from the Dec 15 digest shortlist (`Co-Harness`, `DocRLVR`, `RuleForge`, `Dust/Sand3D`, `OWE-Bench`, `LUA`, `MARPO`, `HintTrees`, `RLRS`, `GAMBIT`, `ASP`, `ProGPO`, `IAPO`, `MMPO`, `DSC-Gate`, `DreamPrint`, `DM-PRM`, `VERDI`, `VulEvidence`, `VINTAGE`, `SEAL`, `CatchBench`, `RSI-Drift`, `HaltBench`, `AEIF/SAFEHOOK V2`, `Harness-MU`, `AuthMem-Bench`, `OverReach`, `FIDA-Bench`, `Onus`, `GUI Pixel Memory Audit`, `EconSecBench`, `TutorStress`, etc.), cross-linking 44 RL-env/verifier/reward-hacking/benchmark papers already in `papers/digest-20261215/` (or reused canonical vault notes in the Dec 15 digest) and 5 Dec 14–15 LessWrong posts, and adding 23 live HTTP-200-verified GitHub repos (198 cumulative unique verified repos) in [[SYN-RL-ENVIRONMENTS-AND-EVALS-UPDATE-20261215]] (`generated/rl-envs-github-repos-20261215.json`).
- Collection: [[papers/sweep-20261215-rl-envs-update/README|RL Environments, Evals & Tasks Dec 15 Update]] (`generated/sweep-20261215-rl-envs-update-coverage.json`).

### December 16, 2026 three-track arXiv & LessWrong digest collection (SafeRL · Tasks/Envs/Benchmarks/Verifiers · Remaining) — 2026-12-16

131 new canonical notes in `papers/digest-20261216/` (130 `PPR-DOI-*`, 1 `PPR-ARXIV-*`, including 3 withdrawn replacement records explicitly preserved as ineligible) plus 21 pre-existing vault identities reused without duplication (152 annotated total: 12 SafeRL, 59 Tasks/Envs/Benchmarks/Verifiers, 81 Remaining `T1`–`T7`; 18 targeted in-memory full-text reads) and 18 LessWrong/AF URL-only posts (no invented `PPR-*` IDs).
- Collection: [[papers/digest-20261216/README|December 16 collection]] (`generated/all-topics-arxiv-digest-20261216-coverage.json`).
- Import synthesis: [[SYN-ALL-TOPICS-ARXIV-DIGEST-20261216]].
