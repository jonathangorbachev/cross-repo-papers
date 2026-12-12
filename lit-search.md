# Research Topics to search for

## CELL and 9D memory architecture

Reconstructed from the early repository analyses, implementation reviews, and design reports. These investigations included code/design audits as well as literature connections.

- **CELL-relevant literature:** Finding recent papers and prior art relevant to the repository, its memory mechanism, and proposed experiments.

- **Causal/consequence memory:** Moving from state-evidence storage toward action-conditioned world-model memory, including address/value/decoder factorization and energy-based write gating.

- **Spectral memory reads:** Chebyshev approximations, route-conditioned free-energy reads, spectral preconditioning, and implementation-versus-proposal checks.

- **Alternatives to Chebyshev:** CG/Lanczos, Newton–Schulz, rational Krylov, streaming low-rank methods, and related operator/filtering approaches.

- **Krylov/Lanczos filtering:** Theoretical risks, matched-capacity and compute controls, and acceptance tests.

- **Read/write geometry:** Shared-coordinate reconstruction energy, query–key alignment, decoder-visible information, and coordinate drift.

- **Foundational learning resources:** A first-principles 9D/CELL primer and reading resources spanning linear algebra, fast weights, interference, energy, control, and consolidation.

## Memory writing, consolidation, and support validity

Reconstructed from the chaperone, posterior-write, D-Star, and support-diagnostic reports. The recurring issue was whether a write improves future inference rather than merely the current retrieval.

- **Chaperones and landscape sculpting:** Learned changes to the energy landscape versus navigation through an unchanged landscape.

- **Replay-sculpt experiments:** Langevin/replay-based sculpting, sculpt-then-release tests, and persistent benefits after the intervention ends.

- **Positive-preserving posterior writes:** Decoder-aligned updates, positive/negative phases, and avoiding destructive write objectives.

- **Reachability-weighted writes:** Posterior-writing mechanisms conditioned on future access and revisitation.

- **Sleep/wake and batch consolidation:** Online ingestion versus later replay, two-timescale learning, and learned versus engineered consolidation.

- **D-Star support validity:** Whether causal replay estimates future-read support; exact-feature support versus read/write-coordinate support.

- **Support experiments and corrections:** Kernel/saliency choices, negative evidence, leakage controls, vMF/softmax orientation, numerical safety, and B1/B2 staging.

- **Multi-basin support:** Consequence-consistent basin families, route-neighborhood purity, and interpreting action/context/outcome support.

- **Rank-one write bottlenecks:** Fast-memory versus slow-weight updates, route-side versus value-side failures, low-rank alternatives, and future-aware routing.

## Associative-memory comparisons and unusual adjacent ideas

These named comparisons are reconstructed from retained reports rather than recovered original request wording. They are distinct from incidental papers appearing in a digest.

- **Input-driven Hopfield retrieval:** “Input-Driven Dynamics for Robust Memory Retrieval in Hopfield Networks” compared with 9D memory.

- **Epanechnikov associative memory:** “Dense Associative Memory with Epanechnikov Energy” compared with 9D.

- **Associative memory and probability:** “Bridging Associative Memory and Probabilistic Modeling,” including relevance to the current support failure.

- **World 3 comparisons:** Comparing the three memory papers' benchmarks with the proposed World 3 evaluation.

- **EBMM patent:** Energy-based associative-memory patent prior art and takeaways for 9D.

- **Nambu nonequilibrium thermodynamics:** Connections between open-system Lyapunov structure and 9D energy memory.

- **Microtubules and quantum/holographic memory:** Possible analogies involving coherence, interference, error correction, and memory.

## HFN, Helmholtz/Hodge reasoning, and latent world models

Reconstructed from the energy/Helmholtz digest, Hodge benchmark search, and HFN world-model proposals. These themes remained part of the broader recurring digest.

- **Energy-based graph neural networks:** Gradient/dissipative dynamics, conservative or rotational components, associative memory, and graph/topological structure.

- **Helmholtz/Hodge benchmarks:** Tasks requiring exact, coexact, or harmonic components; cycles, topology changes, adaptive routing, and mechanism-specific ablations.

- **HFN latent transitions:** HFN as a structured world-model transition module, including comparisons with NextLat and “Learn from your own latents.”

- **HFN with LeJEPA:** Graph-structured, action-conditioned latent world models and JEPA generalization theory.

- **Structured dynamics:** Koopman/DMD, Hamiltonian and port-Hamiltonian models, control, reachability, Lyapunov/contraction methods, and structure-preserving dynamics.

## Persistent memory, embodied intelligence, and benchmarks

Reconstructed from the memory-benchmark scout, robot-memory literature search, and robotics-focused digests. These were not restricted to generic retrieval benchmarks.

- **Persistent-memory environments:** Bounded context, lifetime experience, sparse relevant evidence, persistent worlds, and causal consequences.

- **World 3 evaluation:** Partial observability, delayed effects, resource limits, online causal tracking, and tests proving memory is necessary.

- **Long-horizon robot memory:** Spatial, episodic, procedural and causal memory; consolidation; retrieval validity and abstention; frozen-weight transfer.

- **Vessel A to Vessel B:** Action–consequence binding, evidence-grounded belief, reusable experience, and transfer to a changed setting.

- **Robot foundation models and VLAs:** Generalist policies, demonstrations, real/simulation/synthetic mixtures, and deployment.

- **World-action models:** Action-conditioned video or latent futures, policy rollouts, drift/termination, and world-model-based action generation.

- **Failure-aware robot learning:** Learning from failures, progress/value prediction, forward–inverse consistency, cross-view consistency, and uncertainty.

- **Planning and task structure:** Long-horizon household tasks, hierarchical/DAG planning, instruction understanding, and dependency management.

- **Robotics application breadth:** Manipulation, bimanual and surgical tasks, navigation, driving, teleoperation, and data curation.

## Robot datapoint value and model-relative learnability

Directly requested in the recovered August 31 expansion of the ATHENA/SIEVE/CUPID fault ledger and subsequent follow-ups. Earlier retained valuation reports corroborate the broader scope.

- **Per-datapoint physical-experience value:** Conditional, signed utility of robot demonstrations or experience for a particular learner.

- **Method failure taxonomy:** ATHENA, SIEVE, CUPID and adjacent approaches, including DataMIL, influence functions, datamodels, and exact leave-one-out retraining.

- **Objective mismatch:** Imitation loss or prediction loss versus actual closed-loop return and task success.

- **Optimizer mismatch:** Hessian-based/local influence versus actual optimizer state and update trajectories.

- **Checkpoint dependence:** How usefulness changes over training rather than remaining a fixed property of the data.

- **Coalitions and interactions:** Redundancy, complementarity, substitutability, group effects, and higher-order interactions.

- **Signed harm and abstention:** Detecting harmful data and recognizing when a value estimate lacks sufficient evidence.

- **Resolution and detectability:** Noise floors, minimum useful group size, sample budgets, and distinguishability of interactions.

- **New theoretical entry points:** A resolution-noise theorem, Möbius-sparse coalition structure, and an optimizer-conditional response operator.

- **Learnability metrics and confounds:** Data-side and internal-representation measures beyond alignment with high-eigenvalue covariance components.

## Representation-space visualization and mechanistic interpretation

The visualization search is direct: you asked for plotting, statistical, and qualitative methods, motivated by Goodfire's BSF Vision and a simple ViT on CIFAR-10. Mechanistic interpretation later received explicit extra emphasis in the recurring digest.

- **Representation visualization:** Manifolds, graphs, heatmaps, trees, layerwise PCA, and methods for describing internal geometry.

- **Representation summaries:** Mistake manifolds, class centroids, feature dictionaries, sparse autoencoders, and layerwise measurements.

- **Mechanistic interpretability:** Causal tracing/patching, circuits, features, steering, and separating recoverability from causal use.

- **One-datapoint learnability connections:** Representation geometry, influence/susceptibility, Patterning, singular learning theory/local learning coefficients, and learning-phase dynamics, reconstructed from the earlier focused digest.

- **Mechanism versus outcome:** Whether internal measurements predict actual learning, retained behavior, or closed-loop benefit.

## Energy-based datamodels and curriculum operators

Direct searches and analytical follow-ups are combined here but distinguished in wording. These questions went beyond choosing the next example by a fixed score.

- **Energy-based next-datapoint selection:** Conditioning selection on task, learner history, current model, and representation state.

- **Learner-state transitions:** Predicting how an example or batch changes internal representations; specifying the model's inputs and outputs.

- **Energy-based curricula:** Subsets, weights, order, data actions, and stopping as a joint decision.

- **Historical prior art:** Searching across years and terminology for the full operator  

  \(\pi_{\mathrm{curriculum}}(M,\theta_t,H_t,D,Q,B)\mapsto(S_t,w_t,\operatorname{order}_t,A_t,\operatorname{stop}_t)\).

- **EBM failure diagnosis:** The energy → Langevin → decode pipeline, conditional-energy/NCE failures, and loss of useful signal.

- **Model-choice comparisons:** EBM versus scalar MLP or ridge, and whether recommendation should use energy descent over a large candidate space.

- **Memory-system state:** What \(H_t\) contains and what other memory-system objects exist; these were conceptual follow-ups rather than necessarily new literature searches.

## Pseudospectra, nonnormality, and hidden amplification

Directly added to the digest and then commissioned as a historical search from the 1970s through contemporary deep learning and mechanistic interpretation. The scope was broader than eigenvalue analysis.

- **Pseudospectra and resolvents:** Sensitivity and amplification not visible from eigenvalues alone.

- **Nonnormal dynamics:** Transient growth, Kreiss-style bounds, input/output amplification, and stability-versus-response distinctions.

- **Neural applications:** Jacobians, recurrent dynamics, attention, optimizer behavior, and internal model inspection.

- **Historical development:** Foundational operator/numerical-analysis work through modern neural-network applications.

## Safety, alignment, and other standing foundations

You explicitly requested stronger emphasis on data learnability, mechanistic interpretation, AI safety, and alignment while keeping the other topics at their existing level. Specific safety papers inside the digests were generally assistant-selected, not separate named requests.

- **AI safety and alignment:** Monitoring, harmful behavior, refusal, deception, reward hacking, jailbreaks, intervention costs, and durability of safety behavior.

- **Energy and statistical physics:** Free energy, nonequilibrium/stochastic thermodynamics, Langevin/diffusion, statistical mechanics, and open-system dynamics.

- **Geometry and operators:** Spectral/manifold methods, optimal transport/Wasserstein geometry, information geometry, and operator dynamics.

- **Formal reasoning and metamathematics:** Formal-proof corpora, Lean/Mathlib and other proof assistants, theorem-dependency networks, proof search, compression/simplicity, and mathematical knowledge structure; reconstructed from retained expanded digests.

- **Broad mathematical coverage:** Information theory, optimization/control, probability, dynamical systems, mathematical physics, disordered/neural systems, neuroscience/quantitative biology, and fluid dynamics.

## FROST and recurring digest instructions

The named FROST comparison is directly visible in the recovered messages and current attachment context. The daily/windowed digest requests are consolidated rather than listed once per date.

- **FROST versus your PDF:** Comparing FROST with `gradient-selection-summary-1.pdf`, including gradient-alignment scoring versus set-level gradient herding.

- **All-topic arXiv monitoring:** Relevance to CELL/9D, novelty, baseline threats, and selected deep reads rather than generic summaries.

- **Retaining breadth:** Explicitly “all topics,” not only benchmark-first or datapoint valuation.

- **Research depth:** Three-month expansions, historical prior-art searches, and subagent-based review across all topics.

