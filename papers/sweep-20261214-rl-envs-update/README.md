# RL Tasks, Environments, Verifiers & Benchmarks — Dec 14, 2026 Update

18 new canonical metadata/abstract arXiv notes (18 `PPR-DOI-*`, 0 `PPR-ARXIV-*`; 0 duplicated) mined from Monday, Dec 14, 2026 arXiv listings, plus **12 RLVR/eval/reward-hacking papers already in `papers/digest-20261214/`** (cross-linked, not duplicated) and 3 Dec 13–14 LessWrong posts.

- **Update synthesis & Complete GitHub Repo Directory:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-UPDATE-20261214]]
- **Base sweep (Dec 13):** [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]] & [[papers/sweep-20261213-rl-envs/README|Dec 13 collection (142 new + 4 reused)]]
- **Coverage receipt:** `generated/sweep-20261214-rl-envs-update-coverage.json`
- **Machine-readable GitHub repo manifest:** `generated/rl-envs-github-repos-20261214.json`

## C1: Automated RL Env & Task Synthesis (2 new)

| Date | Note | arXiv | Verified GitHub | Summary |
|---|---|---|---|---|
| 2026-12-09 | [[PPR-DOI-446570748BEDE077\|MetaEnv: MetaEnv: Scaling World Complexity in Tool Environment Synthesis]] | `2612.17495v1` | — | Meta-agent infers implicit service state/rules from API docs and orchestrates tailored pipelines building 779 complex executable tool environments (3.6x more rules, 8.2x more cross-record rules). |
| 2026-12-11 | [[PPR-DOI-FC7F5D0A3D37969A\|ColorGUI: ColorGUI Technical Report: A Robust Real-Device Mobile GUI Agent Built on Model-Harness Co-Evolution]] | `2612.18323v1` | — | Real-device mobile GUI agent co-evolving model and harness via 150K offline + 1.5K verifiable real/mock-app online RL tasks and a 1,000-task multi-app benchmark. |

## C2: Coding & SWE RL Environment Scaling (1 new)

| Date | Note | arXiv | Verified GitHub | Summary |
|---|---|---|---|---|
| 2026-12-06 | [[PPR-DOI-6D9BF56798DBEF4D\|Verify Own Diagnoses: Can Coding Agents Verify Their Own Diagnoses?]] | `2612.09483v2` | — | Tests whether coding agents can verify their own bug diagnoses by selecting executable distinguishing inputs between candidate patches, separating probe selection from patch correctness. |

## C4: Env Infrastructure, RLVR Stacks & World Models (7 new)

| Date | Note | arXiv | Verified GitHub | Summary |
|---|---|---|---|---|
| 2026-12-03 | [[PPR-DOI-C96F99319322B47A\|Nacra: Nacra: Toward Large-Scale, Open-Source Infrastructure for Agent Evaluation and RL Environments]] | `2612.06559v3` | [mendotaAI/nacra](https://github.com/mendotaAI/nacra) | Apache-2.0 distributed control plane decoupling agent eval & RL env rollouts from GPU training with hash-chained logs, CEL reward-hacking audits, and native Harbor/OpenEnv/NeMo Gym adapters. |
| 2025-11-18 | [[PPR-DOI-68E48A32FFBCD937\|Agent-R1: Agent-R1: A Unified and Modular Framework for Agentic Reinforcement Learning]] | `2511.14460v3` | [AgentR1/Agent-R1](https://github.com/AgentR1/Agent-R1) | Unified modular agentic RL framework modeling multi-turn tool/env interactions as step-level transitions decoupled from context management and optimization algorithms. |
| 2026-12-11 | [[PPR-DOI-E72796FF8A7387B5\|CoWISE: CoWISE: Jointly Training LLM Agents and World Models to Express and Use World Information]] | `2612.18226v1` | [HKUST-KnowComp/CoWISE](https://github.com/HKUST-KnowComp/CoWISE) | Jointly trains an LLM agent and world model on one backbone so task outcomes shape what world information is expressed rather than wasting capacity on exact next-observation reconstruction. |
| 2026-12-02 | [[PPR-DOI-EF84E16734FDE12B\|CrashTransfer: CrashTransfer: Evaluating Autonomous Vehicle Safety with Dashcam Crash-Conditioned World Models]] | `2612.03058v2` | — | Reference-conditioned video world model transferring naturalistic dashcam crashes into counterfactual simulator-ready logs for repeatable closed-loop AV safety benchmarking. |
| 2026-12-11 | [[PPR-DOI-9E4337738E8E17BF\|DashWorld: DashWorld: Benchmarking Visual World Modeling on Dashboards]] | `2612.17885v1` | [DabiriAghdam/DashWorld](https://github.com/DabiriAghdam/DashWorld) | Interactive visual world-modeling benchmark across 188 real-world dashboards (12 languages) testing whether VLMs predict visual outcomes of filtering, selection, and navigation actions. |
| 2026-10-25 | [[PPR-DOI-24599D70900D7631\|FlockWorld: FlockWorld: Toward Population-Scale Multi-Agent Video World Models through Artificial Life Simulation]] | `2610.34564v2` | [wangyz1999/flockworld](https://github.com/wangyz1999/flockworld) | Population-scale artificial-life multi-agent video world-model testbed (Reynolds Boids) with synchronized egocentric crops and decoupled camera-agent vs. population size. |
| 2026-12-11 | [[PPR-DOI-CFF67DA524576B26\|Echo-RoboWorld: Action-Conditioned Video World Model as a Generalist Robotic Data Platform]] | `2612.18985v1` | [WayneJin0918/Echo-RoboWorld](https://github.com/WayneJin0918/Echo-RoboWorld) | Action-conditioned video world model as a generalist robotic data platform pairing audited video rollouts with commanded actions and counterfactual action-following probes. |

## C5: Verifiers, Rubrics & Reward Design (2 new)

| Date | Note | arXiv | Verified GitHub | Summary |
|---|---|---|---|---|
| 2026-12-11 | [[PPR-DOI-551CA1F026B85328\|ProPO: Beyond Outcome: Trajectory-Driven Prompt Optimization via Multi-Dimensional Rewards]] | `2612.18356v1` | — | Trajectory-driven prompt optimization under GRPO combining historical reflection, adaptive rubric rewards, and a Process Logic Reward supervising optimization consistency. |
| 2026-12-11 | [[PPR-DOI-CF381B9A18E3B18D\|Clinical Multi-Turn Safety Rubric: Beyond Single-Turn Safety: Evaluating Privacy and Documentation Boundaries in Multi-Turn Clinical AI Interactions]] | `2612.18852v1` | — | 495-dialogue synthetic multi-turn enterprise healthcare benchmark with adaptive user simulator and frozen rubric, revealing 20-percentage-point failure-rate swings purely from automated judge choice. |

## C6: Reward Hacking, Sandbox Security & Eval Integrity (1 new)

| Date | Note | arXiv | Verified GitHub | Summary |
|---|---|---|---|---|
| 2026-12-11 | [[PPR-DOI-228278BAC4479796\|Encrypted Escape Channel: Everyone can See, Few can Read: A Zero-Cost Encrypted Escape Channel for Large Language Models]] | `2612.18866v1` | — | Demonstrates zero-cost onset-stripped phonetic escape channels evading plaintext interaction logs and LLM monitors without breaching sandbox permissions or pre-shared keys. |

## C7: Benchmark & Task Engineering Methodology (5 new)

| Date | Note | arXiv | Verified GitHub | Summary |
|---|---|---|---|---|
| 2026-12-11 | [[PPR-DOI-6A64DA8C3A65E724\|RSI-Compass: RSI-Compass: An Extensible Framework for Evaluating Autonomous Research, Self-Improvement, and Recursive Self-Improvement]] | `2612.18769v1` | [hypervolve-ai/rsi-compass](https://github.com/hypervolve-ai/rsi-compass) | Extensible leakage-free benchmark suite with verifiable containers evaluating autonomous research, self-improvement, and recursive self-improvement across scaling transfer regimes. |
| 2026-12-11 | [[PPR-DOI-1253DFAD2BC6A592\|OpenPhysics-Bench: OpenPhysics-Bench: Measuring Autonomous AI Research at the Frontier of Physics]] | `2612.18501v1` | [OpenRSI-Foundation/openphysics-bench](https://github.com/OpenRSI-Foundation/openphysics-bench) | 50 frontier physics research tasks (41 open problems) graded via programmatic verifiers validated by domain experts, adversarial verifier testing, and trajectory audits. |
| 2026-12-11 | [[PPR-DOI-1D3E1C06C9AF055C\|HistoGym: HistoGym: Benchmarking Whole-Slide Navigation Agents Against Pathologists under an Observation Budget]] | `2612.18471v1` | [zhibo-liu/histogym](https://github.com/zhibo-liu/histogym) | Open sequential-navigation benchmark over whole-slide pathology image pyramids with verified-solvable episodes under an observation budget benchmarked against 19 pathologists. |
| 2026-09-16 | [[PPR-DOI-A5F41B44D3724280\|ReFigBench: ReFigBench: Benchmarking Scientific Figure Reconstruction as Editable PowerPoint Artifacts]] | `2609.18844v2` | [relic-yuexi/ReFigBench](https://github.com/relic-yuexi/ReFigBench) | 1,000-figure multimodal coding-agent benchmark grading editable PowerPoint reconstruction via deterministic checks, object-tree audits, and rubrics, exposing Claude Code vs. Codex harness divergence. |
| 2026-01-22 | [[PPR-DOI-528F12D81D7E19AE\|BotzoneBench: BotzoneBench: Calibrated External Anchors for Evaluating LLM Strategic Agents]] | `2602.13214v2` | [AMysteriousBeing/BotzoneBench](https://github.com/AMysteriousBeing/BotzoneBench) | Calibrated external-anchor evaluation protocol turning Botzone's graded non-LLM game bots into stable linear-cost opponents across 8 strategic games. |

## Dec 14 Digest Papers Cross-Linked (Already Canonical in `papers/digest-20261214/`, Not Duplicated — 12 papers)

| Note | arXiv | Cluster | Verified GitHub | Summary |
|---|---|---|---|---|
| [[PPR-DOI-995AD6FDB858DFA3\|Low-Precision Async RL]] | `2612.18291` | C4: Env Infrastructure, RLVR Stacks & World Models | — | Stochastic rounding eliminates train-inference divergence in FP8/BF16 asynchronous RL rollouts. |
| [[PPR-DOI-EF6E047589E7A322\|BDRL]] | `2612.18022` | C4: Env Infrastructure, RLVR Stacks & World Models | — | Budget-Distribution RL generalizes RLVR from pass@1 to variable test-time sampling budgets. |
| [[PPR-DOI-517F89607D314DD9\|CurveRL]] | `2605.24331` | C3: Self-Play, Curriculum & UED | [zhyzmath/CurveRL](https://github.com/zhyzmath/CurveRL) | Principled distribution-aware prompt/context reweighting for RLVR reasoning curricula. |
| [[PPR-DOI-9BDAFEC195066036\|Post-Training Arithmetic]] | `2612.17722` | C4: Env Infrastructure, RLVR Stacks & World Models | [MasterZhou1/posttrain-arithmetic](https://github.com/MasterZhou1/posttrain-arithmetic) | Analyzes how SFT, RLVR, and on-policy distillation (OPD) compose across moving model recipients. |
| [[PPR-DOI-58BC904F60252622\|The Scar of RL]] | `2612.18954` | C6: Reward Hacking, Sandbox Security & Eval Integrity | — | Membership inference attack auditing whether benchmark prompts were trained on during undisclosed RLVR. |
| [[PPR-DOI-2FF3CC3B00390A84\|Poisoning Preference Learning]] | `2612.17720` | C6: Reward Hacking, Sandbox Security & Eval Integrity | [rjs02/OpenRLHF-NLHF](https://github.com/rjs02/OpenRLHF-NLHF) | Demonstrates poisoning preference/reward learning through indirect behavioral comparisons. |
| [[PPR-DOI-E1DC57B7C5852282\|Illusion of Progress]] | `2612.18423` | C7: Benchmark & Task Engineering Methodology | — | Proves how even a single bit of aggregate leaderboard feedback can overfit a fixed benchmark. |
| [[PPR-DOI-607D8655AAD812DF\|Eval Design Artifacts]] | `2612.15599` | C7: Benchmark & Task Engineering Methodology | [microsoft/eval-design-space](https://github.com/microsoft/eval-design-space) | Audit study showing evaluation outcomes can be artifacts of prompt, harness, and scoring design choices. |
| [[PPR-DOI-FDBE90EE416191CA\|Reactive Measurement Instrument]] | `2612.18153` | C7: Benchmark & Task Engineering Methodology | [asj252/llm-judgment-studies](https://github.com/asj252/llm-judgment-studies) | Taxonomy and bounds for multi-candidate verbalization as a reactive evaluation instrument. |
| [[PPR-DOI-2E0A1D9C60EAF077\|Mental Health Behavior Report]] | `2612.17403` | C5: Verifiers, Rubrics & Reward Design | — | Transluce large-scale rubric evaluation across 50,000 simulated multi-turn crisis conversations and 77 model variants. |
| [[PPR-DOI-2B498CCB4DB380AE\|Reachability in Tool-Calling]] | `2612.17897` | C1: Automated RL Env & Task Synthesis | [syzonline/avabench-release](https://github.com/syzonline/avabench-release) | Diagnoses premature completion and miscalibrated reachability judgment in multi-step tool-calling agents. |
| [[PPR-DOI-EA6FD87A30059A8B\|Disjunctive & Compensatory Tasks]] | `2609.31563` | C7: Benchmark & Task Engineering Methodology | — | Formal task-structure taxonomy predicting multi-agent scaling across disjunctive vs. compensatory tasks. |

## Dec 13–14 LessWrong Posts Cross-Linked (URL-Only; No Invented `PPR-*` ID)

- [Perverse Learning: Training a Reward Hacker to Not Train a Reward Hacker](https://www.lesswrong.com/posts/WdHrZ893QRFwDBc3q/perverse-learning-training-a-reward-hacker-to-not-train-a) (Aansh Samyani)
- [No Neuralese Needed: Monitors Ignore Misalignment in Plain English](https://www.lesswrong.com/posts/g24KNJKk54tiaTGw6/no-neuralese-needed-monitors-ignore-misalignment-in-plain) (Matthew Korpman)
- [CoT Controllability Findings Don't Survive Better Prompting](https://www.lesswrong.com/posts/C45eJKFjYxhz8wakb/cot-controllability-findings-don-t-survive-better-prompting) (Leo Schmidt-Traub)
