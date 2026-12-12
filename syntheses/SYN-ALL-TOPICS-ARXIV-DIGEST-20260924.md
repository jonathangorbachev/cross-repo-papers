---
type: synthesis
provenance: mixed
synthesis_id: SYN-ALL-TOPICS-ARXIV-DIGEST-20260924
title: "All-Topics arXiv Digest for 9D Lanes, 2026-09-24: import, identity verification, and C2C classification"
status: retrieved-evidence-pattern
created: 2026-09-24
corpus_snapshot: corpus-92b04db81c08890e2d3e26df
digest_artifact: "attachments/digests/all-topics-arxiv-digest-20260924.md"
digest_artifact_sha256: "023b3acce6b5ef5c5f77c640e8987c24806ab5935ccd53c20ea490608a424e48"
coverage_receipt: "generated/all-topics-arxiv-digest-20260924-coverage.json"
denominator_ids: 69
new_notes: 68
reused_notes: 1
withdrawn: 0
c2c_directly_relevant: 3
c2c_partial: 9
c2c_excluded: 57
tags: [synthesis, all-topics-arxiv-digest, external-literature, c2c]
---

# All-Topics arXiv Digest for 9D Lanes, 2026-09-24

## Decision

Import the user-supplied digest as identity-verified, metadata-level paper notes (no full-text audit), then classify every imported identity against the frozen C2C bridge proposition. Result: 69 identities resolved; 68 new notes and 1 reused note; 0 withdrawn; 3 directly relevant to the C2C proposition, 9 partial/changed-estimand, 57 excluded with a reason.

## What was imported and how it was verified

- Digest artifact frozen at [[attachments/digests/all-topics-arxiv-digest-20260924|attachments/digests/all-topics-arxiv-digest-20260924.md]] (SHA-256 `023b3acce6b5ef5c5f77c640e8987c24806ab5935ccd53c20ea490608a424e48`), recovered byte-exact from the Hermes session store; identifier list in `attachments/digests/all-topics-arxiv-digest-20260924.ids.json`.
- The digest reports 1,261 listing records, a 180-record shortlist, and 69 annotated abstract pages. Only the 69 annotated identities are enumerable from the artifact; the other 111 shortlist records are a declared coverage gap, not excluded candidates.
- Each of the 69 identities was resolved against the official arXiv export API, the live abstract page (hashed), and DataCite (title agreement 69/69; withdrawn 0/69). Per-ID hashes live in the coverage receipt.
- Dedup on canonical `arxiv`/`doi` frontmatter: 1 identity already had a canonical note ([[PPR-DOI-470C0F1C7FB556D7|Information Geometric Self-Organization at the Edge of Stability]], `2609.16827v2`, first imported from the 2026-09-16 digest; a dated Sep-24 context block was appended, nothing rewritten).
- Full-body scan of the indexed source corpus (4,320 documents, snapshot `corpus-92b04db81c08890e2d3e26df`) for every ID: 0 hits. None of these papers is cited in first-party 9D sources yet.
- Digest annotations ("verified finding", "use/limitation") are carried into each note as user-supplied triage, explicitly not as author claims or as audited evidence.

## C2C classification

Frozen proposition: [[SYN-C2C-LATENT-BRIDGE-INTERPRETABILITY-CONTINUATION-20260923]] §1 (population `nics-efc/C2C_Fuser`, Qwen3-4B→Qwen3-0.6B; intervention: the bridge write W and its components; comparators receiver-alone / sender-swapped / mean-sender / norm-matched random / shrunk; outcome: which components are read, through which cells, and whether any carries a state the receiver did not hold; exclusions: benchmark-delta usefulness, serving/compression, text-channel multi-agent). Prior external denominator: 101 candidates in `generated/c2c-continuation-recall-gate-coverage-20260923.json`; overlap with this digest: none, so all 12 relevant/partial identities below are net new to the C2C denominator.

### Directly relevant (3)

- [[PPR-DOI-053971276C877F43|Decoupling Internal Representational Changes and Causal Importance in Fine-Tuned Large Language Models]] (`2609.21113v2`)
  - Why: Reports that the layers with the largest representational change under fine-tuning are largely uncorrelated with the EAP-identified causally important components. This is the same shape as the first-party finding that mu is 99.98% of the write norm but delta (~2%) carries the sender answer: magnitude of change is not causal use. v2 checked on 2026-09-24; prior-version delta not measured.
  - Limit: Population is fine-tuned LLMs and EAP circuits, not a cross-model cache write; no bridge, no receiver/sender split.
- [[PPR-DOI-87CC4CEBDC713435|Are Stated Reasoning Steps Causally Load-Bearing?]] (`2609.27038v1`)
  - Why: Activation patching with a known predicted counterfactual target, on Qwen3-4B (the C2C sender) and Qwen3-1.7B, with a random-position null (11.3%) and a prompt-fact ceiling (83%). This is the endpoint structure the belief-transport Step 4 needs: a patch must move the receiver to a specific derivable target, not merely degrade it. Also documents a behavioral-vs-causal gap of 11.4 points on item-matched pairs.
  - Limit: Same model family as the sender; residual-stream patching, not cache write; task is synthetic multi-hop lookup, not the bridge's QA set.
- [[PPR-DOI-1F00FF78117277E0|Memory That Changes Action Is Not Memory That Guides It: Counterfactual Auditing of History-Conditioned Robot Policies]] (`2609.27247v1`)
  - Why: Counterfactual Memory Audit is the same estimand family as the bridge audit's 'changed vs used' split: two histories at a verified-identical present under common randomness, saved actions evaluated in both worlds. Maps onto the truncation design (identical prompt; true / deranged / other-component / mu-only / delta-only / norm-matched-random writes). Population differs (frozen robot policy, history bank) so it is a method comparator, not a replication.
  - Limit: Method transfer: 'per-pair reliability' and 'warranted choice' are missing endpoints in the first-party bridge audit, which reports population-level output deltas.

### Partial / changed estimand (9)

- [[PPR-DOI-BA282337B15FED61|Humanoid Locomotion with a Fly-Inspired Recurrent Controller]] (`2609.27001v1`) — Resetting recurrent motor state before every policy call moves success 19/21 to 0/21 on a fixed checkpoint: a pathway audit of internal state with matched conditions. Robotics recurrent controller, not an LLM bridge.
- [[PPR-DOI-2626087373211046|The Linear Representation Hypothesis Needs a Group Action]] (`2609.27158v1`) — Formalizes representation equivalence via group actions; bears on whether the receiver's linear belief readout (w, eta) and any CCA/subspace claim about the write are stated under an explicit equivalence. Theory framing only.
- [[PPR-DOI-C6AFC5C963E57FFC|What Converges in the Platonic Representation Hypothesis? Structure over Geometry]] (`2609.27252v1`) — Relational structure converges across models while metric geometry does not; relevant to the first-party observation (and 2606.03280) that high cosine alignment between sender and receiver spaces does not imply usable transfer. Vision-language population.
- [[PPR-DOI-281BEDC736A80E3B|Memory Control Signals Emerge Before Action in Long Horizon Agents]] (`2609.27286v1`) — Hidden-state probes for memory-operation needs before action, with depth-dependent formation patterns; adjacent probe methodology for the receiver-side belief probe. Agent context management, text channel.
- [[PPR-DOI-FB2CC63B0F4E3855|Task-Induced Riemannian Metrics for Vision Transformer Feature Spaces]] (`2609.27988v1`) — Task pullback metric g(F)=J^T J and low-rank learnability of task-weighted directions; the only working first-party monitor is an autograd cell map (output Jacobian w.r.t. the write), so this is the same object with a spectral-concentration test the first-party work lacks. ViT/decoder population.
- [[PPR-DOI-9F661DD53999BA1D|LAYERSCOPE: A Layerwise Characterization of Video and Multimodal Learned Representations]] (`2609.28086v1`) — Label-free layerwise geometry panel (local/global/distributional/correspondence); candidate diagnostic for receiver layers i reading sender layer i+8. Video/multimodal population; no intervention.
- [[PPR-DOI-CC5CC2F3ECCECD6C|Complementary Roles of Activation and Parametric Memory in Few-Shot Learning]] (`2609.28250v1`) — KV-cache 'activation memory' vs parametric memory recruit distinct neuron sets; C2C writes into the receiver's KV cache, so the neuron-level read pathway is the adjacent question. Few-shot task setting, single model, no cross-model write.
- [[PPR-DOI-9C2191A61943539E|Memory Attention]] (`2609.28399v1`) — Token-indexed memory replaces the value projection; an architectural statement about what part of a cache value is context-dependent vs reusable, adjacent to 'what does the receiver read'. Architecture proposal, no audit.
- [[PPR-DOI-00D027B4C5225442|Order-Invariant Answers, Order-Sensitive Representations in Mathematical Reasoning]] (`2609.28442v1`) — Answer invariance vs representation invariance across 16 models (permutation SNR rank-correlated with accuracy, Spearman up to 0.86): the 'output unchanged, state changed' direction complements the bridge's 'state changed, output uses only delta'.

### What this changes for the running belief-transport study

Nothing in the frozen `safe` protocol is overturned. Two method additions are worth recording for a later protocol version, not a mid-run change: (a) a per-pair reliability endpoint in the CMA sense (each item scored under both the true and the deranged write, not only the population delta); (b) 2609.27038's target-directed patch test as the form of the Step 4 patching gate (the patch must move the decoded (w, η) toward the derivable target, with a random-position null and a prompt-fact ceiling). Both are additions to the endpoint list, hence new child identities under gate step 6, not replications.

### Excluded (57), by lane


**Benchmarks, stopping, detectability, and evaluation integrity** (5)

- [[PPR-DOI-FFC84A03F9912FD0|X2Real: an eXtensive simulation benchmark for real-world generalist policies]] (`2609.27449v1`) — outside the frozen C2C proposition: benchmarks/stopping lane
- [[PPR-DOI-42D3F58F0B21414E|The Type-II Error of Test Supermartingales: e-Power versus the Chernoff-Stein Exponent]] (`2609.27765v1`) — e-power/type-II theory: relevant to program-level budgeted stopping, not to the bridge proposition
- [[PPR-DOI-56DF44364ED104BF|Type-II Error Bounds for Test Supermartingales from Lower-Tail Hypotheses]] (`2609.27766v1`) — type-II bounds for test supermartingales: program-level stopping, not the bridge proposition
- [[PPR-DOI-1B2D1B9C71D4DF7D|How Sensitive Are LLM Leaderboard Claims to Hidden Model Selection?]] (`2609.28177v1`) — outside the frozen C2C proposition: benchmarks/stopping lane
- [[PPR-DOI-186975CD25DBB01E|EmbodiedMemory-Bench: Benchmarking Embodied Memory for Long-Horizon Embodied Tasks]] (`2609.28236v1`) — outside the frozen C2C proposition: benchmarks/stopping lane

**Data value, curriculum, acquisition, and learnability** (13)

- [[PPR-DOI-ECF9FD2A9FAA95E7|QuadraSHAP: Stable and Scalable Shapley Values for Product Games via Gauss-Legendre Quadrature]] (`2605.05870v3`) — outside the frozen C2C proposition: data-value/curriculum lane
- [[PPR-DOI-6528274AF4EB12EC|SkillApt: Learning When to Activate Agent Skills from Counterfactual Evidence]] (`2609.26863v1`) — outside the frozen C2C proposition: data-value/curriculum lane
- [[PPR-DOI-C40C07EBE0E5998F|On Preference Coverage Collapse from Hindsight Relabeling in Multi-Objective Reinforcement Learning]] (`2609.26918v1`) — outside the frozen C2C proposition: data-value/curriculum lane
- [[PPR-DOI-B35BF34E541BAE4E|Beyond Overlap: Estimating the Causal Effect of Benchmark Exposure]] (`2609.27176v1`) — outside the frozen C2C proposition: data-value/curriculum lane
- [[PPR-DOI-DB0772D6E07D8282|On the Sample Complexity of Active Learning with Membership Queries]] (`2609.27241v1`) — outside the frozen C2C proposition: data-value/curriculum lane
- [[PPR-DOI-94A709A772E7521E|Alignment Inertia: Auditing the Durability of Training Data Influence Through Policy Override Resistance]] (`2609.27333v1`) — outside the frozen C2C proposition: data-value/curriculum lane
- [[PPR-DOI-6BC88EC33BAA8173|BEE: Intervention-Adaptive Real-World Reinforcement Learning with Vision-Language-Action Models]] (`2609.27450v1`) — outside the frozen C2C proposition: data-value/curriculum lane
- [[PPR-DOI-75E6CCC4FB07E4A9|The Capability Manifold and ML Scaling Laws]] (`2609.27588v1`) — outside the frozen C2C proposition: data-value/curriculum lane
- [[PPR-DOI-EBBD39D1AF59B77E|Less Language, More Latents: Annotation-Efficient VLAs for Driving]] (`2609.27747v1`) — outside the frozen C2C proposition: data-value/curriculum lane
- [[PPR-DOI-F9AFF16A43ED7625|Linear RNN Scaling Laws: When Longer Sequences Beat More Sequences]] (`2609.27964v1`) — outside the frozen C2C proposition: data-value/curriculum lane
- [[PPR-DOI-D778739ACB44AD04|Curriculum Learning with GNN-based Reinforcement Learning for Job Shop Scheduling]] (`2609.28085v1`) — outside the frozen C2C proposition: data-value/curriculum lane
- [[PPR-DOI-8B75E5BA0611D1F6|Dissecting Advantage-Guided Post-Training for Vision-Language-Action Policies]] (`2609.28161v1`) — outside the frozen C2C proposition: data-value/curriculum lane
- [[PPR-DOI-982A469281960361|Even Sharper Bounds for Transductive Learning and Its Applications]] (`2609.28459v1`) — outside the frozen C2C proposition: data-value/curriculum lane

**Energy-based models, statistical mechanics, stochastic dynamics, and spectral learning** (11)

- [[PPR-DOI-9C17B18946A35DE0|Structured Spectral Step-Sizes and Rebound-Aware Ordering for Gradient Methods]] (`2606.25311v3`) — outside the frozen C2C proposition: EBM/statistical-mechanics lane
- [[PPR-DOI-2E4E5C8E62A28E53|Energy-guided Recursive Model]] (`2607.10128v3`) — outside the frozen C2C proposition: EBM/statistical-mechanics lane
- [[PPR-DOI-470C0F1C7FB556D7|Information Geometric Self-Organization at the Edge of Stability in High-Capacity Kernel Associative Memories]] (`2609.16827v3`) — outside the frozen C2C proposition: EBM/statistical-mechanics lane
- [[PPR-DOI-15501D0F6227FAC1|SPIBER: Reconstructing Free Energy Landscapes from Short, Unconverged Trajectories with Generative Flow Networks]] (`2609.22663v2`) — outside the frozen C2C proposition: EBM/statistical-mechanics lane
- [[PPR-DOI-D9BECC6CB3C9D759|Sharp Convergence of Wasserstein Gradient Flows for Spectrally Nonnegative Interaction Energies]] (`2609.27008v1`) — outside the frozen C2C proposition: EBM/statistical-mechanics lane
- [[PPR-DOI-061D3F61CF8B06BE|WTF?! Simulation-Free Reinforcement Learning with Wasserstein-Tilted Flow Maps]] (`2609.27033v1`) — outside the frozen C2C proposition: EBM/statistical-mechanics lane
- [[PPR-DOI-FFAF9F72F8E5550C|Discrete Diffusion Models via Evolving Variational Autoregressive Networks]] (`2609.27306v1`) — outside the frozen C2C proposition: EBM/statistical-mechanics lane
- [[PPR-DOI-225C3B8C0AD9135D|Optimal Bias Potentials via Ergodic Optimal Control and Generator Learning]] (`2609.28010v1`) — outside the frozen C2C proposition: EBM/statistical-mechanics lane
- [[PPR-DOI-99C802AA6A6C3835|Memory-Conditioned Diffusion Model for Generalized Langevin Dynamics]] (`2609.28371v1`) — history-conditioned stochastic flow map: memory/GLE lane, outside the bridge proposition
- [[PPR-DOI-D893BFC0A0E1EA54|Quantum score matching with applications to learning thermal states]] (`2609.28391v1`) — outside the frozen C2C proposition: EBM/statistical-mechanics lane
- [[PPR-DOI-7EF443E960CB9B99|Transfer Dynamics and Spectral Cascades in Graph-Coupled Kuramoto Networks]] (`2609.28432v1`) — outside the frozen C2C proposition: EBM/statistical-mechanics lane

**Graphs, Koopman control, and structural baselines** (4)

- [[PPR-DOI-FDE96F476C0DBA09|Does Graph Structure Earn Its Place in Microservice Root-Cause Analysis? A Controlled Study on RCAEval, and What the Benchmark Was Really Measuring]] (`2609.27069v1`) — design analog only: identical features/optimizer/split with a single term separating arms (the matched-arm principle), but microservice RCA, no neural internal state
- [[PPR-DOI-E9E144325D9AB294|Scalable Subgraph Sampling via Resistance Curvature]] (`2609.27209v1`) — outside the frozen C2C proposition: graphs/Koopman/control lane
- [[PPR-DOI-4D373A41650D8645|Graph Learning with Spectral Connectivity Priors for Scarce Data]] (`2609.27278v1`) — outside the frozen C2C proposition: graphs/Koopman/control lane
- [[PPR-DOI-1911BDE3C4EED349|Safety-Filtered Distributed Koopman-MPC]] (`2609.27463v1`) — outside the frozen C2C proposition: graphs/Koopman/control lane

**Mechanistic interpretability, representation geometry, and causal diagnostics** (2)

- [[PPR-DOI-E85F9A7D21096DA4|The Drift Contract: Spectral Updates for Depth-Robust Local Learning]] (`2609.26811v1`) — local-learning spectral updates: training method, outside the bridge proposition
- [[PPR-DOI-F5DED40B7783294C|LOCKR: A Hidden-State Trajectory-Guided Planner for Detecting and Repairing Stable-but-Wrong Lock-In in Diffusion Language Models]] (`2609.27220v1`) — dLLM hidden-state trajectory planner: single-model decoding intervention, outside the bridge proposition

**Memory architectures, retention, unlearning, and agent state** (11)

- [[PPR-DOI-5A4F23D6274FD09D|HARN: Hierarchical Associative Resonance Network for Event-Driven Multi-Timeframe Forecasting]] (`2609.26822v1`) — outside the frozen C2C proposition: memory/agent-memory lane (text-channel or robot memory, no latent bridge)
- [[PPR-DOI-AFC57DBE792BEAEC|Just-in-Time Memory: Learning to Curate Task-Adaptive Memory for LLM Agents]] (`2609.27334v1`) — outside the frozen C2C proposition: memory/agent-memory lane (text-channel or robot memory, no latent bridge)
- [[PPR-DOI-C6FB09F842B664DA|Quantization-Robust Unlearning through the Lens of Retain-Forget Loss Landscapes Interaction]] (`2609.27355v1`) — outside the frozen C2C proposition: memory/agent-memory lane (text-channel or robot memory, no latent bridge)
- [[PPR-DOI-055C4B0E1C3CAD8D|RegenHarness: A Robot Agent Harness with Evidence-Gated Recursive Self-Improvement]] (`2609.27612v1`) — outside the frozen C2C proposition: memory/agent-memory lane (text-channel or robot memory, no latent bridge)
- [[PPR-DOI-DF8FC6B8CD34953C|Learning from Failures: Heterogeneous Graph Memory for Small Language Model Tool-Using Agents]] (`2609.28003v1`) — outside the frozen C2C proposition: memory/agent-memory lane (text-channel or robot memory, no latent bridge)
- [[PPR-DOI-2383CF1926ABC701|MemBodied: Recurrent Associative Memory for Vision-Language-Action Models]] (`2609.28256v1`) — MemBodied VLA memory: robot memory lane; RMBench relevance belongs to the VLA program, not C2C
- [[PPR-DOI-7C275A5637382DB2|ForgetMimic: Motion Unlearning for Reinforcement Learning Humanoid Control]] (`2609.28378v1`) — outside the frozen C2C proposition: memory/agent-memory lane (text-channel or robot memory, no latent bridge)
- [[PPR-DOI-1D0D89AB8A9B7889|Fine-Tuning LLMs for Translation: General Forgetting Mitigation Does Not Preserve MT-Specific Instruction Following]] (`2609.28395v1`) — outside the frozen C2C proposition: memory/agent-memory lane (text-channel or robot memory, no latent bridge)
- [[PPR-DOI-5A099FAEC021F502|Learning Holographic Reduced Representations with Clifford Variational Autoencoders]] (`2609.28409v1`) — outside the frozen C2C proposition: memory/agent-memory lane (text-channel or robot memory, no latent bridge)
- [[PPR-DOI-A84C6BAAFECEC5DF|Agent-Editing World Model: Rethinking World Modeling for LLM Agents]] (`2609.28416v1`) — outside the frozen C2C proposition: memory/agent-memory lane (text-channel or robot memory, no latent bridge)
- [[PPR-DOI-281C37A65C1C4C98|The Past Frames the Future: Memory for Autoregressive Video Generation]] (`2609.28466v1`) — outside the frozen C2C proposition: memory/agent-memory lane (text-channel or robot memory, no latent bridge)

**Pseudospectra, resolvents, and amplification boundaries** (3)

- [[PPR-DOI-D1524CA76307DD18|Iterates of Ritt operators close to the identity]] (`2609.27458v1`) — Ritt operators / resolvent bounds: pseudospectra lane candidate, outside the frozen bridge proposition
- [[PPR-DOI-C56DC0A6CC2D5145|Forced Oscillations in Power Systems Induced by Data Centers Hosting AI Workloads]] (`2609.27698v1`) — outside the frozen C2C proposition: pseudospectra/operator lane (not applied to the bridge)
- [[PPR-DOI-E6307BF19243FEBC|Fourth-Moment Strong Universality for Finite-Type Transpose-Correlated Random Matrices]] (`2609.27971v1`) — outside the frozen C2C proposition: pseudospectra/operator lane (not applied to the bridge)

**World models, robotics foundation models, and action representations** (8)

- [[PPR-DOI-3E9F86CBBA569968|The Gaussian Is Enough: Flow-Matching Priors Do Not Help When Fine-Tuning Large Behavior Models]] (`2609.27070v1`) — outside the frozen C2C proposition: robotics/world-model lane
- [[PPR-DOI-97E5E7F926AAD673|CoRe-WAM: Correspondence-Aligned Temporal Residuals for World Action Models]] (`2609.27314v1`) — outside the frozen C2C proposition: robotics/world-model lane
- [[PPR-DOI-FBBC9B919F108020|Latent evolving World Action Model]] (`2609.27455v1`) — outside the frozen C2C proposition: robotics/world-model lane
- [[PPR-DOI-7D42D03C36099DB4|Behavior-Aligned Action Tokenization for Robot Policy Learning]] (`2609.27513v1`) — outside the frozen C2C proposition: robotics/world-model lane
- [[PPR-DOI-B2B16501EBE1E508|InternW0: A Foundational Physical World Model for Efficient Real-World Interactions]] (`2609.27656v1`) — outside the frozen C2C proposition: robotics/world-model lane
- [[PPR-DOI-7F42A17A85EA60BF|InfiNoVA: Infinite Novel View Augmentation for Viewpoint Invariant Robot Policies]] (`2609.27734v1`) — outside the frozen C2C proposition: robotics/world-model lane
- [[PPR-DOI-DFEDCC1111EE5CA0|AWM-VLA: AlignedWorld Modeling for Efficient and Explainable Vision-Language-Action Policies]] (`2609.27753v1`) — outside the frozen C2C proposition: robotics/world-model lane
- [[PPR-DOI-31162F202CE05B34|Frozen Flows Forget: Diagnosing and Restoring Lost Motion in a Latent-flow World Model]] (`2609.28414v1`) — outside the frozen C2C proposition: robotics/world-model lane

## Full denominator by digest lane (69)


### Benchmarks, stopping, detectability, and evaluation integrity (5)

- [[PPR-DOI-FFC84A03F9912FD0|X2Real: an eXtensive simulation benchmark for real-world generalist policies]] (`2609.27449v1`) — digest priority: Promote benchmark; C2C: excluded
- [[PPR-DOI-42D3F58F0B21414E|The Type-II Error of Test Supermartingales: e-Power versus the Chernoff-Stein Exponent]] (`2609.27765v1`) — digest priority: Read first theory; C2C: excluded
- [[PPR-DOI-56DF44364ED104BF|Type-II Error Bounds for Test Supermartingales from Lower-Tail Hypotheses]] (`2609.27766v1`) — digest priority: Promote theory; C2C: excluded
- [[PPR-DOI-1B2D1B9C71D4DF7D|How Sensitive Are LLM Leaderboard Claims to Hidden Model Selection?]] (`2609.28177v1`) — digest priority: Promote audit; C2C: excluded
- [[PPR-DOI-186975CD25DBB01E|EmbodiedMemory-Bench: Benchmarking Embodied Memory for Long-Horizon Embodied Tasks]] (`2609.28236v1`) — digest priority: Promote benchmark; C2C: excluded

### Data value, curriculum, acquisition, and learnability (13)

- [[PPR-DOI-ECF9FD2A9FAA95E7|QuadraSHAP: Stable and Scalable Shapley Values for Product Games via Gauss-Legendre Quadrature]] (`2605.05870v3`) — digest priority: Revisit theory; C2C: excluded
- [[PPR-DOI-6528274AF4EB12EC|SkillApt: Learning When to Activate Agent Skills from Counterfactual Evidence]] (`2609.26863v1`) — digest priority: Read first; C2C: excluded
- [[PPR-DOI-C40C07EBE0E5998F|On Preference Coverage Collapse from Hindsight Relabeling in Multi-Objective Reinforcement Learning]] (`2609.26918v1`) — digest priority: Promote negative result; C2C: excluded
- [[PPR-DOI-B35BF34E541BAE4E|Beyond Overlap: Estimating the Causal Effect of Benchmark Exposure]] (`2609.27176v1`) — digest priority: Promote; C2C: excluded
- [[PPR-DOI-DB0772D6E07D8282|On the Sample Complexity of Active Learning with Membership Queries]] (`2609.27241v1`) — digest priority: Promote theory; C2C: excluded
- [[PPR-DOI-94A709A772E7521E|Alignment Inertia: Auditing the Durability of Training Data Influence Through Policy Override Resistance]] (`2609.27333v1`) — digest priority: Promote; C2C: excluded
- [[PPR-DOI-6BC88EC33BAA8173|BEE: Intervention-Adaptive Real-World Reinforcement Learning with Vision-Language-Action Models]] (`2609.27450v1`) — digest priority: Read first; C2C: excluded
- [[PPR-DOI-75E6CCC4FB07E4A9|The Capability Manifold and ML Scaling Laws]] (`2609.27588v1`) — digest priority: Watch conceptual; C2C: excluded
- [[PPR-DOI-EBBD39D1AF59B77E|Less Language, More Latents: Annotation-Efficient VLAs for Driving]] (`2609.27747v1`) — digest priority: Promote; C2C: excluded
- [[PPR-DOI-F9AFF16A43ED7625|Linear RNN Scaling Laws: When Longer Sequences Beat More Sequences]] (`2609.27964v1`) — digest priority: Promote theory; C2C: excluded
- [[PPR-DOI-D778739ACB44AD04|Curriculum Learning with GNN-based Reinforcement Learning for Job Shop Scheduling]] (`2609.28085v1`) — digest priority: Watch; C2C: excluded
- [[PPR-DOI-8B75E5BA0611D1F6|Dissecting Advantage-Guided Post-Training for Vision-Language-Action Policies]] (`2609.28161v1`) — digest priority: Read first; C2C: excluded
- [[PPR-DOI-982A469281960361|Even Sharper Bounds for Transductive Learning and Its Applications]] (`2609.28459v1`) — digest priority: Watch theory; C2C: excluded

### Energy-based models, statistical mechanics, stochastic dynamics, and spectral learning (11)

- [[PPR-DOI-9C17B18946A35DE0|Structured Spectral Step-Sizes and Rebound-Aware Ordering for Gradient Methods]] (`2606.25311v3`) — digest priority: Revisit theory; C2C: excluded
- [[PPR-DOI-2E4E5C8E62A28E53|Energy-guided Recursive Model]] (`2607.10128v3`) — digest priority: Read first; revised; C2C: excluded
- [[PPR-DOI-470C0F1C7FB556D7|Information Geometric Self-Organization at the Edge of Stability in High-Capacity Kernel Associative Memories]] (`2609.16827v3`) — digest priority: Revisit; previously covered; C2C: excluded
- [[PPR-DOI-15501D0F6227FAC1|SPIBER: Reconstructing Free Energy Landscapes from Short, Unconverged Trajectories with Generative Flow Networks]] (`2609.22663v2`) — digest priority: Revisit; C2C: excluded
- [[PPR-DOI-D9BECC6CB3C9D759|Sharp Convergence of Wasserstein Gradient Flows for Spectrally Nonnegative Interaction Energies]] (`2609.27008v1`) — digest priority: Watch theory; C2C: excluded
- [[PPR-DOI-061D3F61CF8B06BE|WTF?! Simulation-Free Reinforcement Learning with Wasserstein-Tilted Flow Maps]] (`2609.27033v1`) — digest priority: Promote; C2C: excluded
- [[PPR-DOI-FFAF9F72F8E5550C|Discrete Diffusion Models via Evolving Variational Autoregressive Networks]] (`2609.27306v1`) — digest priority: Promote adjacent; C2C: excluded
- [[PPR-DOI-225C3B8C0AD9135D|Optimal Bias Potentials via Ergodic Optimal Control and Generator Learning]] (`2609.28010v1`) — digest priority: Watch bridge; C2C: excluded
- [[PPR-DOI-99C802AA6A6C3835|Memory-Conditioned Diffusion Model for Generalized Langevin Dynamics]] (`2609.28371v1`) — digest priority: Read first; bridge; C2C: excluded
- [[PPR-DOI-D893BFC0A0E1EA54|Quantum score matching with applications to learning thermal states]] (`2609.28391v1`) — digest priority: Watch theory; C2C: excluded
- [[PPR-DOI-7EF443E960CB9B99|Transfer Dynamics and Spectral Cascades in Graph-Coupled Kuramoto Networks]] (`2609.28432v1`) — digest priority: Watch bridge; C2C: excluded

### Graphs, Koopman control, and structural baselines (4)

- [[PPR-DOI-FDE96F476C0DBA09|Does Graph Structure Earn Its Place in Microservice Root-Cause Analysis? A Controlled Study on RCAEval, and What the Benchmark Was Really Measuring]] (`2609.27069v1`) — digest priority: Promote negative result; C2C: excluded
- [[PPR-DOI-E9E144325D9AB294|Scalable Subgraph Sampling via Resistance Curvature]] (`2609.27209v1`) — digest priority: Promote; C2C: excluded
- [[PPR-DOI-4D373A41650D8645|Graph Learning with Spectral Connectivity Priors for Scarce Data]] (`2609.27278v1`) — digest priority: Watch; C2C: excluded
- [[PPR-DOI-1911BDE3C4EED349|Safety-Filtered Distributed Koopman-MPC]] (`2609.27463v1`) — digest priority: Promote controls; C2C: excluded

### Mechanistic interpretability, representation geometry, and causal diagnostics (11)

- [[PPR-DOI-053971276C877F43|Decoupling Internal Representational Changes and Causal Importance in Fine-Tuned Large Language Models]] (`2609.21113v2`) — digest priority: Read first; revised; C2C: directly relevant
- [[PPR-DOI-E85F9A7D21096DA4|The Drift Contract: Spectral Updates for Depth-Robust Local Learning]] (`2609.26811v1`) — digest priority: Promote; narrow setup; C2C: excluded
- [[PPR-DOI-BA282337B15FED61|Humanoid Locomotion with a Fly-Inspired Recurrent Controller]] (`2609.27001v1`) — digest priority: Promote negative control; C2C: partial/changed estimand
- [[PPR-DOI-87CC4CEBDC713435|Are Stated Reasoning Steps Causally Load-Bearing?]] (`2609.27038v1`) — digest priority: Promote; C2C: directly relevant
- [[PPR-DOI-2626087373211046|The Linear Representation Hypothesis Needs a Group Action]] (`2609.27158v1`) — digest priority: Promote theory; C2C: partial/changed estimand
- [[PPR-DOI-F5DED40B7783294C|LOCKR: A Hidden-State Trajectory-Guided Planner for Detecting and Repairing Stable-but-Wrong Lock-In in Diffusion Language Models]] (`2609.27220v1`) — digest priority: Promote; C2C: excluded
- [[PPR-DOI-1F00FF78117277E0|Memory That Changes Action Is Not Memory That Guides It: Counterfactual Auditing of History-Conditioned Robot Policies]] (`2609.27247v1`) — digest priority: Read first; C2C: directly relevant
- [[PPR-DOI-C6AFC5C963E57FFC|What Converges in the Platonic Representation Hypothesis? Structure over Geometry]] (`2609.27252v1`) — digest priority: Promote; C2C: partial/changed estimand
- [[PPR-DOI-FB2CC63B0F4E3855|Task-Induced Riemannian Metrics for Vision Transformer Feature Spaces]] (`2609.27988v1`) — digest priority: Read first; C2C: partial/changed estimand
- [[PPR-DOI-9F661DD53999BA1D|LAYERSCOPE: A Layerwise Characterization of Video and Multimodal Learned Representations]] (`2609.28086v1`) — digest priority: Read first; C2C: partial/changed estimand
- [[PPR-DOI-00D027B4C5225442|Order-Invariant Answers, Order-Sensitive Representations in Mathematical Reasoning]] (`2609.28442v1`) — digest priority: Promote; C2C: partial/changed estimand

### Memory architectures, retention, unlearning, and agent state (14)

- [[PPR-DOI-5A4F23D6274FD09D|HARN: Hierarchical Associative Resonance Network for Event-Driven Multi-Timeframe Forecasting]] (`2609.26822v1`) — digest priority: Watch; adjacent; C2C: excluded
- [[PPR-DOI-281BEDC736A80E3B|Memory Control Signals Emerge Before Action in Long Horizon Agents]] (`2609.27286v1`) — digest priority: Read first; C2C: partial/changed estimand
- [[PPR-DOI-AFC57DBE792BEAEC|Just-in-Time Memory: Learning to Curate Task-Adaptive Memory for LLM Agents]] (`2609.27334v1`) — digest priority: Promote; C2C: excluded
- [[PPR-DOI-C6FB09F842B664DA|Quantization-Robust Unlearning through the Lens of Retain-Forget Loss Landscapes Interaction]] (`2609.27355v1`) — digest priority: Promote; C2C: excluded
- [[PPR-DOI-055C4B0E1C3CAD8D|RegenHarness: A Robot Agent Harness with Evidence-Gated Recursive Self-Improvement]] (`2609.27612v1`) — digest priority: Promote systems; C2C: excluded
- [[PPR-DOI-DF8FC6B8CD34953C|Learning from Failures: Heterogeneous Graph Memory for Small Language Model Tool-Using Agents]] (`2609.28003v1`) — digest priority: Promote; C2C: excluded
- [[PPR-DOI-CC5CC2F3ECCECD6C|Complementary Roles of Activation and Parametric Memory in Few-Shot Learning]] (`2609.28250v1`) — digest priority: Promote; C2C: partial/changed estimand
- [[PPR-DOI-2383CF1926ABC701|MemBodied: Recurrent Associative Memory for Vision-Language-Action Models]] (`2609.28256v1`) — digest priority: Read first; C2C: excluded
- [[PPR-DOI-7C275A5637382DB2|ForgetMimic: Motion Unlearning for Reinforcement Learning Humanoid Control]] (`2609.28378v1`) — digest priority: Promote; C2C: excluded
- [[PPR-DOI-1D0D89AB8A9B7889|Fine-Tuning LLMs for Translation: General Forgetting Mitigation Does Not Preserve MT-Specific Instruction Following]] (`2609.28395v1`) — digest priority: Promote negative result; C2C: excluded
- [[PPR-DOI-9C2191A61943539E|Memory Attention]] (`2609.28399v1`) — digest priority: Watch architecture; C2C: partial/changed estimand
- [[PPR-DOI-5A099FAEC021F502|Learning Holographic Reduced Representations with Clifford Variational Autoencoders]] (`2609.28409v1`) — digest priority: Watch; C2C: excluded
- [[PPR-DOI-A84C6BAAFECEC5DF|Agent-Editing World Model: Rethinking World Modeling for LLM Agents]] (`2609.28416v1`) — digest priority: Promote; C2C: excluded
- [[PPR-DOI-281C37A65C1C4C98|The Past Frames the Future: Memory for Autoregressive Video Generation]] (`2609.28466v1`) — digest priority: Survey; C2C: excluded

### Pseudospectra, resolvents, and amplification boundaries (3)

- [[PPR-DOI-D1524CA76307DD18|Iterates of Ritt operators close to the identity]] (`2609.27458v1`) — digest priority: Watch direct operator theory; C2C: excluded
- [[PPR-DOI-C56DC0A6CC2D5145|Forced Oscillations in Power Systems Induced by Data Centers Hosting AI Workloads]] (`2609.27698v1`) — digest priority: Watch adjacent control; C2C: excluded
- [[PPR-DOI-E6307BF19243FEBC|Fourth-Moment Strong Universality for Finite-Type Transpose-Correlated Random Matrices]] (`2609.27971v1`) — digest priority: Watch mathematical boundary; C2C: excluded

### World models, robotics foundation models, and action representations (8)

- [[PPR-DOI-3E9F86CBBA569968|The Gaussian Is Enough: Flow-Matching Priors Do Not Help When Fine-Tuning Large Behavior Models]] (`2609.27070v1`) — digest priority: Read first; negative result; C2C: excluded
- [[PPR-DOI-97E5E7F926AAD673|CoRe-WAM: Correspondence-Aligned Temporal Residuals for World Action Models]] (`2609.27314v1`) — digest priority: Promote; C2C: excluded
- [[PPR-DOI-FBBC9B919F108020|Latent evolving World Action Model]] (`2609.27455v1`) — digest priority: Promote; C2C: excluded
- [[PPR-DOI-7D42D03C36099DB4|Behavior-Aligned Action Tokenization for Robot Policy Learning]] (`2609.27513v1`) — digest priority: Promote; C2C: excluded
- [[PPR-DOI-B2B16501EBE1E508|InternW0: A Foundational Physical World Model for Efficient Real-World Interactions]] (`2609.27656v1`) — digest priority: Promote; C2C: excluded
- [[PPR-DOI-7F42A17A85EA60BF|InfiNoVA: Infinite Novel View Augmentation for Viewpoint Invariant Robot Policies]] (`2609.27734v1`) — digest priority: Promote; C2C: excluded
- [[PPR-DOI-DFEDCC1111EE5CA0|AWM-VLA: AlignedWorld Modeling for Efficient and Explainable Vision-Language-Action Policies]] (`2609.27753v1`) — digest priority: Watch; C2C: excluded
- [[PPR-DOI-31162F202CE05B34|Frozen Flows Forget: Diagnosing and Restoring Lost Motion in a Latent-flow World Model]] (`2609.28414v1`) — digest priority: Read first; C2C: excluded

## Limits

- Metadata-level import: identities, abstracts, versions, and withdrawal status are verified; no full text, table, or figure was audited here. No atomic claim notes were minted; nothing in these notes may be load-bearing in a verdict until full-text checked.
- The C2C classification is a proposition-level triage from abstracts plus the digest's stated findings, done by the assistant, not a full-text method-identity comparison (gate step 6 was applied only to the 3 direct hits at the level of population/intervention/comparator/endpoint).
- 111 shortlist records and 1,192 non-shortlisted listing records are not in this vault's denominator for 2026-09-24.
- Evidence levels: author-reported preprints; the digest's "verified finding" text is the digest author's triage.

## Related

- [[Literature Map]]
- [[SYN-C2C-LATENT-BRIDGE-INTERPRETABILITY-CONTINUATION-20260923]]
- [[SYN-ALL-TOPICS-ARXIV-DIGEST-20260921|All-Topics arXiv Digest for 9D Lanes, 2026-09-21]] (previous digest import)
- [[Corpus Snapshot Receipt|corpus-92b04db81c08890e2d3e26df]]
