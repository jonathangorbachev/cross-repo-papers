# Safe Reinforcement Learning Landscape Sweep (2026-12-11)

76 new canonical arXiv notes in `papers/sweep-20261211-saferl/` (76 `PPR-DOI-*`, 0 `PPR-ARXIV-*`) plus 0 pre-existing vault identities reused without duplication.

- **Sweep synthesis:** [[SYN-SAFERL-LANDSCAPE-20261211]]
- **Coverage receipt:** `generated/sweep-20261211-saferl-coverage.json`
- **Verification boundary:** Every arXiv identity, ordered author list, year, and version label was verified directly against official arXiv export-API XML, DataCite DOI JSON, and live arXiv abs HTML. All newly added notes are **metadata/abstract-level** (`positive_evidence_eligible: false`; no full-text audit or experiment reproduction performed here).
- **Pre-existing vault SafeRL anchors (not duplicated here):** [[PPR-DOI-C560051DB0DE15C8|Survey of SafeRL & CMDPs]] (`2505.17342v2`), [[PPR-ARXIV-2310.12567|Safety-Gymnasium]] (`2310.12567v3`), [[PPR-ARXIV-2404.16879|Learning CBFs in RL Survey]] (`2404.16879v1`), [[PPR-DOI-66EDAFF3542DDB36|Shields for Safe RL]], [[PPR-ARXIV-2503.03480|SafeVLA]] (`2503.03480v4`), [[PPR-DOI-93D445249B2CDE9B|Probabilistic Option Shielding]] (`2611.09197v1`), [[PPR-DOI-14F0EDB3AF348A00|Dyna-Style Safety Augmented RL]] (`2604.25508v2`), and [[PPR-DOI-A367FA6F88B8395D|Implicit DeepReach]] (`2611.13291v1`).

## Foundations (2017–2025): Core CMDP & Policy Optimization (8)

| Note | arXiv | Venue | Summary |
|---|---|---|---|
| [[PPR-DOI-0D4D4A16D1A28A4E\|Constrained Policy Optimization]] | `1705.10528v1` | ICML 2017 | Trust-region Constrained Policy Optimization (CPO) with per-update constraint bounds. |
| [[PPR-DOI-EE3EAF2E9AA5A9D1\|Safe Reinforcement Learning via Shielding]] | `1708.08611v2` | AAAI 2018 | Formal-verification reactive shielding guaranteeing temporal-logic safety during RL. |
| [[PPR-DOI-8757CC10E07D40C8\|A Lyapunov-based Approach to Safe Reinforcement Learning]] | `1805.07708v1` | NeurIPS 2018 | Lyapunov-based projection and policy iteration guarantees for SafeRL in CMDPs. |
| [[PPR-DOI-7F988B0ED1116519\|Reward Constrained Policy Optimization]] | `1805.11074v3` | ICLR 2019 | Reward Constrained Policy Optimization (RCPO) via two-timescale primal-dual Lagrangian updates. |
| [[PPR-DOI-EA039E49408DD27E\|First Order Constrained Optimization in Policy Space]] | `2002.06506v2` | NeurIPS 2020 | First Order Constrained Optimization in Policy Space (FOCOPS) avoiding second-order Fisher inversions. |
| [[PPR-DOI-9D47A516DE562248\|Projection-Based Constrained Policy Optimization]] | `2010.03152v1` | ICLR 2020 | Projection-Based Constrained Policy Optimization (PCPO) projecting reward updates onto safe policy sets. |
| [[PPR-DOI-542070901B7899D4\|Constrained Update Projection Approach to Safe Policy Optimization]] | `2209.07089v2` | NeurIPS 2022 | Constrained Update Projection (CUP) generalizing CPO/PCPO with rigorous non-asymptotic bounds. |
| [[PPR-DOI-E13652C13832D1F4\|A Review of Safe Reinforcement Learning: Methods, Theory and Applications]] | `2205.10330v5` | IEEE TPAMI 2024 | Comprehensive SafeRL review unifying methods, theory, benchmarks, and real-world applications. |

## Foundations (2017–2025): Benchmarks, World Models, Offline, MARL & Safe-RLHF (14)

| Note | arXiv | Venue | Summary |
|---|---|---|---|
| [[PPR-DOI-FFB3595014FFFC1F\|Multi-Agent Constrained Policy Optimisation]] | `2110.02793v2` | AAAI/JMLR | Multi-Agent Constrained Policy Optimisation (MACPO & MAPPO-Lagrangian) for SafeMARL. |
| [[PPR-DOI-F18D08831363F2CA\|OmniSafe: An Infrastructure for Accelerating Safe Reinforcement Learning Research]] | `2305.09304v1` | JMLR 2024 | OmniSafe unified infrastructure implementing primal, primal-dual, offline, and model-based SafeRL. |
| [[PPR-DOI-1307B2E36D0A668D\|Datasets and Benchmarks for Offline Safe Reinforcement Learning]] | `2306.09303v2` | NeurIPS 2023 | DSRL datasets and benchmarks for Offline Safe Reinforcement Learning. |
| [[PPR-DOI-BA4D69396E4DEB7E\|SafeDreamer: Safe Reinforcement Learning with World Models]] | `2307.07176v3` | ICLR 2024 | SafeDreamer integrating Lagrangian planning and world-model imagination for vision-based SafeRL. |
| [[PPR-DOI-AC148E6487C61D39\|Safe RLHF: Safe Reinforcement Learning from Human Feedback]] | `2310.12773v1` | ICLR 2024 | Safe RLHF decoupling helpfulness reward and harmlessness cost via CMDP Lagrangian LLM post-training. |
| [[PPR-DOI-CE8E94E926C39E13\|Safe RLHF-V: Safe Reinforcement Learning from Multi-modal Human Feedback]] | `2503.17682v2` | 2025 | Safe RLHF-V extending dual-preference CMDP safety alignment to multimodal VLMs (BeaverTails-V). |
| [[PPR-DOI-B046C657DD249C21\|Off-Policy Primal-Dual Safe Reinforcement Learning]] | `2401.14758v2` | ICLR 2024 | Off-policy primal-dual SafeRL bridging sample efficiency and constrained optimization. |
| [[PPR-DOI-4C02B4FC60EEBD9D\|Feasibility Consistent Representation Learning for Safe Reinforcement Learning]] | `2405.11718v2` | ICML 2024 | Feasibility-consistent representation learning preserving safe-set structure in latent states. |
| [[PPR-DOI-05BC9F93D84D0A9C\|Dynamic Model Predictive Shielding for Provably Safe Reinforcement Learning]] | `2405.13863v2` | NeurIPS 2024 | Dynamic Model Predictive Shielding for provably safe RL. |
| [[PPR-DOI-FE9AEEE646980205\|Confidence Aware Inverse Constrained Reinforcement Learning]] | `2406.16782v1` | ICML 2024 | Confidence-aware Inverse Constrained RL for inferring unknown safety constraints from demonstrations. |
| [[PPR-DOI-A851C0F884903248\|Probabilistic Shielding for Safe Reinforcement Learning]] | `2503.07671v3` | AAAI 2025 | Probabilistic shielding for SafeRL under stochastic transitions. |
| [[PPR-DOI-FBBB5A2355837DD0\|HASARD: A Benchmark for Vision-Based Safe Reinforcement Learning in Embodied Agents]] | `2503.08241v1` | ICLR 2025 | HASARD benchmark for vision-based SafeRL in embodied agents. |
| [[PPR-DOI-189CA6A214FCE3D3\|Global Convergence for Average Reward Constrained MDPs with Primal-Dual Actor Critic Algorithm]] | `2505.15138v2` | NeurIPS 2025 | Global convergence for average-reward CMDPs with primal-dual actor-critic algorithms. |
| [[PPR-DOI-1C32684C9471031A\|PIGDreamer: Privileged Information Guided World Models for Safe Partially Observable Reinforcement Learning]] | `2508.02159v2` | ICML 2025 | PIGDreamer using privileged-information world models for safe partially observable RL. |

## Track A (2026): CMDP Theory, Last-Iterate Convergence & Parallelism (11)

| Note | arXiv | Venue | Summary |
|---|---|---|---|
| [[PPR-DOI-56652AAC04CC25DC\|Augmented Lagrangian Method for Last-Iterate Convergence for Constrained MDPs]] | `2605.11694v2` | NeurIPS 2026 | Augmented Lagrangian method proving single last-iterate policy convergence in discounted CMDPs. |
| [[PPR-DOI-5AD6863010B84D5B\|LOCU: Lowdin-Orthogonalized Constraint Updates for Multi-Constraint Policy Optimization]] | `2610.26256v1` | NeurIPS 2026 | LOCU Löwdin-orthogonalized constraint updates resolving multi-constraint gradient interference. |
| [[PPR-DOI-65CE7E9AAB7E3F41\|Subprocess-Constrained Markov Decision Processes]] | `2611.21471v1` | NeurIPS 2026 | Subprocess-Constrained MDPs (S-CMDPs) requiring feasibility after every reachable history. |
| [[PPR-DOI-596DE39187B6A5D6\|Primal-Dual Representation Learning for Low-Rank Constrained MDPs]] | `2610.30756v1` | NeurIPS 2026 | Primal-dual representation learning for low-rank continuous-state CMDPs. |
| [[PPR-DOI-289ADE96B2B9CDC9\|Accelerating Safe Reinforcement Learning with Massive Parallelism]] | `2611.08273v1` | NeurIPS 2026 | Reconciling episode-level CMDP constraints with short-rollout massively parallel GPU RL. |
| [[PPR-DOI-C313AFD00786996A\|CSPO: Constraint-Sensitive Policy Optimization for Safe Reinforcement Learning]] | `2606.14415v1` | ICML 2026 Spotlight | CSPO Constraint-Sensitive Policy Optimization reducing primal-dual delay and oscillation. |
| [[PPR-DOI-045B6544B38D1D82\|Primal-Dual Policy Optimization for Linear CMDPs with Adversarial Losses]] | `2605.11535v1` | ICLR 2026 | Primal-dual policy optimization for linear CMDPs under adversarially changing losses. |
| [[PPR-DOI-C24F4665683E5E58\|A Minimax Theory for Strictly Feasible Reinforcement Learning in Factored CMDPs]] | `2612.09261v1` | AAAI 2027 (Dec 2026) | Minimax sample-complexity theory for strictly feasible RL in factored CMDPs. |
| [[PPR-DOI-D1812C177052BAEA\|Near-Optimal Sample Complexity for Online Constrained MDPs]] | `2602.15076v1` | 2026 preprint | Near-optimal sample complexity bounds for online Constrained MDPs. |
| [[PPR-DOI-601277B36EDDE1D2\|Parametric Resonance in Primal-Dual Learning for Slowly Non-Stationary Constrained MDPs]] | `2610.23788v1` | 2026 preprint | Parametric resonance analysis of two-timescale primal-dual learning in slowly non-stationary CMDPs. |
| [[PPR-DOI-B5EA28FF5FCFD337\|A Unified Bellman Operator for Safety-Critical Reinforcement Learning]] | `2610.12420v1` | 2026 preprint | Unified Bellman operator bridging hard safety filters and soft CMDP learning. |

## Track B (2026): Zero-Violation Exploration, Tail-Risk & Distribution Shift (10)

| Note | arXiv | Venue | Summary |
|---|---|---|---|
| [[PPR-DOI-5A12B98780E0EFAD\|SHAPO: Sharpness-Aware Policy Optimization for Safe Exploration]] | `2606.10228v1` | ICLR 2026 | SHAPO sharpness-aware policy optimization using parameter sensitivity as epistemic uncertainty for safe exploration. |
| [[PPR-DOI-C7E658B02FB3D18F\|Off-Policy Safe Reinforcement Learning with Constrained Optimistic Exploration]] | `2603.23889v1` | ICLR 2026 | Off-policy SafeRL with constrained optimistic exploration reducing training violations. |
| [[PPR-DOI-860961FEFD5E295D\|Safe Multi-Objective Reinforcement Learning: Zero Constraint Violation and Primal-Averaging Convergence]] | `2610.39409v1` | 2026 preprint | Safe Multi-Objective RL guaranteeing zero constraint violation for cumulative and stepwise constraints. |
| [[PPR-DOI-4991258FD023E42A\|Learning Chance-Constrained MDPs with Bellman Distributional Certificates]] | `2609.30856v2` | NeurIPS 2026 | Learning Chance-Constrained MDPs via Bellman distributional certificates. |
| [[PPR-DOI-48F637358FBA8835\|SteinGate: Tail-Sensitive Safe Reinforcement Learning via Stein Discrepancy]] | `2607.13175v1` | UAI 2026 | SteinGate boundary-aware distributional tail-safety certificate via Stein discrepancy. |
| [[PPR-DOI-A53CAFD73E256C87\|Extreme Value Policy Optimization for Safe Reinforcement Learning]] | `2601.12008v1` | ICML 2025 / Jan 2026 | Extreme Value Policy Optimization bounding rare catastrophic tail costs in SafeRL. |
| [[PPR-DOI-EAF6F4E322A1E7E4\|Safe on Average, Unsafe in the Tail: When Is the Episodic-Cost Tail Controllable?]] | `2610.09508v1` | 2026 preprint | Characterizing when mean-safe CMDP policies hide heavy episodic-cost tails and when tails are controllable. |
| [[PPR-DOI-C61DCD0961377E74\|Safety Generalization Under Distribution Shift in Safe Reinforcement Learning: A Diabetes Testbed]] | `2601.21094v2` | ICML 2026 | Benchmarking whether SafeRL training guarantees generalize under deployment distribution shift (diabetes testbed). |
| [[PPR-DOI-89EC59A4F798BE29\|Adjustment Speed as a Safety Constraint for Nonstationary Reinforcement Learning]] | `2607.21646v1` | 2026 preprint | Formulating recovery-horizon adjustment speed as an explicit safety constraint under nonstationarity. |
| [[PPR-DOI-8EEFADA94DBC4DD4\|Kernel-Based Safe Exploration in Deep Reinforcement Learning]] | `2605.22207v1` | L4DC 2026 | Kernel-based barrier function learning for safe exploration in deep RL. |

## Track C (2026): CBFs, HJ Reachability, Shielding, Diffusion & World Models (11)

| Note | arXiv | Venue | Summary |
|---|---|---|---|
| [[PPR-DOI-CA6EE69225605E2D\|Safe Score Matching: Diffusion Policies with Hamilton-Jacobi Reachability for Online Safe Reinforcement Learning]] | `2609.33337v2` | NeurIPS 2026 | Safe Score Matching combining diffusion policies with Hamilton-Jacobi reachability for online SafeRL. |
| [[PPR-DOI-D86425613E1A9DA9\|EpiFlow: Bridging Safety and Performance in Offline Reinforcement Learning via Epigraph-Guided Flow Matching]] | `2602.08054v3` | NeurIPS 2026 | EpiFlow epigraph-guided flow matching bridging safety and performance in offline RL. |
| [[PPR-DOI-396C2502EBE73CAE\|SRL-MPC: Shape-Aware Reinforcement Learned Model Predictive Control]] | `2608.21175v2` | NeurIPS 2026 | SRL-MPC shape-aware reinforcement-learned MPC for safe crowd/multi-robot navigation. |
| [[PPR-DOI-B8525FD0F2E88D72\|SafeDojo: Safe Reinforcement Learning for VLA via Interactive World Model]] | `2606.20698v2` | CoRL 2026 | SafeDojo safe RL for Vision-Language-Action models via interactive world models. |
| [[PPR-DOI-231DBCD4C95B26D0\|BarrierFormer: Transformer-Guided Predictive Barrier Enforcement for Safe Robot Control]] | `2609.23896v2` | CoRL 2026 | BarrierFormer transformer-guided multi-step predictive barrier enforcement replacing myopic CBFs. |
| [[PPR-DOI-73A07608CB5A02CE\|How and Why to Train Your Control Barrier-Value Function]] | `2612.06244v1` | 2026 preprint | Diagnosing CBF-QP infeasibility/slack drift and training Control Barrier-Value Functions. |
| [[PPR-DOI-5D106744C199EBBC\|Recoverability-Constrained Reach-Avoid Reinforcement Learning (R3L)]] | `2612.00249v1` | 2026 preprint | R3L recoverability-constrained reach-avoid reinforcement learning. |
| [[PPR-DOI-6BC9624A5DA2A6A9\|Safe Reinforcement Learning via Recovery-based Shielding with Gaussian Process Dynamics Models]] | `2602.12444v3` | AAMAS 2026 | Recovery-based shielding with Gaussian Process dynamics models for unknown nonlinear systems. |
| [[PPR-DOI-94B9D3FFF51D8AC9\|Safe-RULE: Safe Reinforcement UnLEarning]] | `2606.09559v1` | 2026 preprint | Safe-RULE machine unlearning for offline SafeRL to remove poisoned safety trajectories. |
| [[PPR-DOI-AB1BDF3757131B43\|CDCP: Conditional Diffusion Model with Contextual Prompts for Multi-task Offline Safe Reinforcement Learning]] | `2607.03903v1` | 2026 preprint | CDCP conditional diffusion model with contextual prompts for multi-task offline SafeRL. |
| [[PPR-DOI-B64DEE404821B3A5\|Safe Reinforcement Learning using Action Projection: Safeguard the Policy or the Environment?]] | `2509.12833v2` | TMLR / OpenReview 2026 | URL-only if no arXiv ID resolved; formal comparison of action-projection placement (SE-RL vs SP-RL) analyzing action aliasing and rank-deficient Jacobians on policy gradients. |

## Track D (2026): Safe Multi-Agent RL (SafeMARL) (10)

| Note | arXiv | Venue | Summary |
|---|---|---|---|
| [[PPR-DOI-633A723D69F8FD9E\|Safe Continuous-time Multi-Agent Reinforcement Learning via Epigraph Form]] | `2602.17078v1` | ICLR 2026 | Safe continuous-time MARL via epigraph formulation for irregular/high-frequency multi-agent dynamics. |
| [[PPR-DOI-0336746142BB6AF8\|Coordination Graphs for Constrained Multi-Agent Reinforcement Learning]] | `2606.02337v1` | RLC 2026 | Coordination graphs factoring coupled multi-agent safety constraints without exponential joint action blowup. |
| [[PPR-DOI-75A9F5727B38DDF2\|Contract-Based Compositional Shielding for Safe Multi-Agent Reinforcement Learning]] | `2606.14130v2` | EUMAS 2026 | Contract-based compositional shielding for decentralized runtime safety in MARL. |
| [[PPR-DOI-AC02B54B40F7D663\|Contract-enabled Communication for Safe Multi-Agent Reinforcement Learning]] | `2612.00538v1` | 2026 preprint | Contract-enabled communication for Safe Multi-Agent Reinforcement Learning. |
| [[PPR-DOI-60DBE556E644274F\|Constrained Multi-Agent Reinforcement Learning in Imagination]] | `2610.21319v1` | 2026 preprint | CA-MAMBA constrained MARL in world-model imagination (10-20x fewer interactions on SMAC). |
| [[PPR-DOI-1CB84A1869CC364A\|SafeDiSTL: Decomposing Joint Constraints for Safe Multi-Agent Reinforcement Learning]] | `2610.13737v1` | 2026 preprint | SafeDiSTL decomposing joint team safety constraints for per-agent credit assignment in SafeMARL. |
| [[PPR-DOI-8014AE0684B6BC39\|CARGO: Causal Attribution and Responsibility-Guided Preventive Safe Multi-Agent Reinforcement Learning for Cooperative Driving]] | `2611.09139v1` | 2026 preprint | CARGO causal attribution and responsibility-guided preventive SafeMARL. |
| [[PPR-DOI-0A87224506938194\|Lagrangian or Lyapunov? Multi-Agent Reinforcement Learning under Coupled Finite-Horizon Constraints]] | `2608.01745v2` | 2026 preprint | Direct comparison of Lagrangian vs. Lyapunov MARL under trajectory-wise coupled finite-horizon budgets. |
| [[PPR-DOI-BA58C6988DABEC75\|Learning Inside Types: Epistemic Typestates for Safe Multi-Agent Reinforcement Learning]] | `2611.27631v1` | 2026 preprint | Epistemic typestates enforcing multi-agent safety by construction independent of learned weights. |
| [[PPR-DOI-732A957BC80B8DE4\|Decentralized Safe Multi-Agent Reinforcement Learning via Predictive Shielding]] | `2609.07618v1` | 2026 preprint | Decentralized SafeMARL via predictive shielding under deployment shift. |

## Track E (2026): Safe RLHF, Constrained GRPO & LLM Post-Training (8)

| Note | arXiv | Venue | Summary |
|---|---|---|---|
| [[PPR-DOI-CCBF15B6C0DDF62B\|Constrained Group Relative Policy Optimization]] | `2602.05863v4` | 2026 preprint | Constrained GRPO critic-free Lagrangian extension of GRPO for safety-constrained LLM/VLM fine-tuning. |
| [[PPR-DOI-9BD23AFFC3F34097\|Provable Last-Iterate Convergence for Multi-Objective Safe LLM Alignment via Optimistic Primal-Dual]] | `2602.22146v1` | 2026 preprint | Provable last-iterate convergence for multi-objective Safe LLM alignment via optimistic primal-dual. |
| [[PPR-DOI-65D783952719B64E\|Safe RLHF Beyond Expectation: Stochastic Dominance for Universal Spectral Risk Control]] | `2603.10938v2` | 2026 preprint | Safe RLHF beyond expectation via stochastic dominance and universal spectral risk control. |
| [[PPR-DOI-6AF173300E9B7686\|Policy Gradient Primal-Dual Method for Safe Reinforcement Learning from Human Feedback]] | `2604.19024v1` | 2026 preprint | Policy gradient primal-dual method for decoupled helpfulness/harmlessness Safe RLHF. |
| [[PPR-DOI-A3E3C267F521278D\|Safe Inference-Time Alignment via Lagrangian Reward Augmentation]] | `2607.02781v3` | COLM 2026 | Safe inference-time LLM alignment via Lagrangian reward augmentation without weight updates. |
| [[PPR-DOI-05AC4C888846827F\|Provable Zeroth-Order Safe Exploration for Reinforcement Learning from Human Feedback]] | `2611.07561v1` | 2026 preprint | Provable zeroth-order safe exploration preventing constraint violations during RLHF training. |
| [[PPR-DOI-E38B1491B23A458B\|The Weakest Link: Distilling LLM Reasoning with Worst-Case Constrained Reinforcement Learning]] | `2610.00332v1` | 2026 preprint | Distilling LLM reasoning with worst-case constrained RL to curb reward hacking. |
| [[PPR-DOI-73E3E7C98EF36BE6\|Offline Constrained RLHF with Multiple Preference Oracles]] | `2604.00200v2` | 2026 preprint | Offline constrained RLHF with multiple safety/fairness preference oracles. |

## Track F (2026): Safe In-Context RL, Meta-RL & Constraint Inference (4)

| Note | arXiv | Venue | Summary |
|---|---|---|---|
| [[PPR-DOI-A2BB2CAEB7AC50FF\|Safe In-Context Reinforcement Learning]] | `2509.25582v4` | ICML 2026 | Safe In-Context Reinforcement Learning formulating CMDP safety during parameter-free OOD adaptation. |
| [[PPR-DOI-E3D49FA732864B89\|Safe Reinforcement Learning with Preference-based Constraint Inference]] | `2603.23565v2` | ICML 2026 | SafeRL with preference-based constraint inference from human preferences without expert demos. |
| [[PPR-DOI-F451C1FD1F031BCB\|Safe Meta-Reinforcement Learning via Information Space Reachability]] | `2609.15915v1` | 2026 preprint | Safe Meta-RL via information-space reachability jointly reasoning over physical states and task beliefs. |
| [[PPR-DOI-3EBA06FCCE541BD5\|OSIL: Learning Offline Safe Imitation Policies with Safety Inferred from Non-preferred Trajectories]] | `2602.11018v1` | AAMAS 2026 | OSIL offline safe imitation learning inferring safety boundaries from non-preferred trajectories. |
