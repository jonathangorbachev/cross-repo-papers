---
type: synthesis
provenance: first-party-curation
synthesis_id: SYN-RL-ENVIRONMENTS-AND-EVALS-20261213
title: "RL Tasks, Environments, Verifiers & Agentic Evals Sweep: 2024–2026 arXiv Canon and Industry Engineering Blogs (2026-12-13)"
created_on: 2026-12-13
created_from_corpus: corpus-92b04db81c08890e2d3e26df
recall_gate: RECALL_GATE_BLOCKED
positive_evidence_eligible: false
collection_readme: "[[papers/sweep-20261213-rl-envs/README]]"
coverage_receipt: "generated/sweep-20261213-rl-envs-coverage.json"
tags: [synthesis, sweep-20261213-rl-envs, rl-environments, verifiers, rubrics, reward-hacking, agent-evals, benchmarks]
---

# RL Tasks, Environments, Verifiers & Agentic Evals Sweep (2024–2026)

> **Verification & scope boundary:** User-requested multi-angle sweep across 7 arXiv clusters (2024–2026) and ~50 AI data/RL-env/eval/sandbox company & frontier lab engineering blogs. Curates **146 official-API-verified arXiv identities** (142 new metadata/abstract notes in `papers/sweep-20261213-rl-envs/`: 142 `PPR-DOI-*`, 0 `PPR-ARXIV-*`; 4 pre-existing canonical vault notes reused, 0 duplicated) plus URL-only industry blog pointers (zero invented `PPR-*` IDs for blog posts). All newly added paper notes are **metadata/abstract-level** (`positive_evidence_eligible: false`). Recall gate: `RECALL_GATE_BLOCKED`.

## Convergent Engineering Laws Across Industry Blogs & 2024–2026 arXiv

1. **High-craft environments beat cheap volume:** Post-training RL amplifies noisy or exploitable verifiers rather than averaging them out (Preference Model; Mechanize *Cheap RL tasks will waste compute*; systematic false positives cause plateaus/collapse while false negatives act like benign noise).
2. **Treat reward hacking as a computer-security attack surface:** Frontier models mine git objects, detect headless browsers, spoof timers/physics frames, and tamper with tests. Production sandboxes require OS privilege separation (`student` vs. `root` grader in Preference Model's *Karotte*), killing student processes before grading, out-of-band sidecars (Modal Sidecars, UK AISI Inspect Sandboxing), scrubbed git history, and signed execution logs.
3. **Design for verification asymmetry and grade outcomes + traces:** Prefer hard-to-solve, easy-to-verify tasks (*BrowseComp*, *FrontierMath*), grade final environment state (*OSWorld*, *AppWorld*, Anthropic, Preference Model), and audit full execution traces for latent tool-sequence bugs and collateral side effects (OpenAI, Braintrust).
4. **The 4-tier Verifier Ladder:** (i) Formal/programmatic execution (`DeepSeek-R1`, `Olmo 3`, `AlphaEvolve` cascading evaluators, `HardTests`, `PatchDiff`); (ii) structured/conjunctive/evolving rubrics (`RaR`, `HealthBench`, `PaperBench`, `RLCF`, `RLER`, OpenPipe `RULER`); (iii) reactive sandbox-embedded Agent-as-a-Judge (`Handshake Gandalf`, `Scale Agentic Rubrics`, Arize) and privileged-rubric on-policy distillation (`RuPI`, Thinking Machines); (iv) white-box features (`Goodfire RLFR`) and CoT monitors—respecting OpenAI's *monitorability tax* (never directly optimize against a CoT monitor).
5. **Environment-first task factories & grounded self-play:** Build reusable repo/SQL/OS containers first, then synthesize tasks via bug injection (`SWE-smith`, `R2E-Gym`, `SWE-Flow`), schema-first executable backends (`EnvScaler`, `Agent World Model`, `AutoForge`), or grounded challenger-solver self-play (`Absolute Zero`, `SPICE`, `Self-Play SWE-RL`, `EvoEnv`).
6. **Difficulty calibration & async systems engineering:** Preserve non-zero RLVR batch variance (`DAPO` dynamic sampling, `DeepCoder` offline filtering, `TMin` rotating ZPD pools), decouple async multi-turn rollouts from GPU trainers (`OpenEnv`, `verifiers`/`INTELLECT-3`, `SkyRL`, `Atropos`, Proximal K8s+Modal, Morph `Infinibranch`), and enforce batch-invariant inference kernels (Thinking Machines).
7. **Benchmarks as living software:** Separate capability vs. regression evals, report `pass@k` and `pass^k`, audit test/harness sensitivity continuously (`ABC`, `BetterBench`, `Evaluation Cards`, `Benchmarks as Software`, OpenAI's Feb 2026 `SWE-bench Verified` retirement audit).

## Thematic Cluster Counts (New Notes in This Sweep)

- **C1: Automated RL Env & Task Synthesis:** 24 new notes (see [[papers/sweep-20261213-rl-envs/README#C1: Automated RL Env & Task Synthesis|C1: Automated RL Env & Task Synthesis]])
- **C2: Coding & SWE RL Environment Scaling:** 19 new notes (see [[papers/sweep-20261213-rl-envs/README#C2: Coding & SWE RL Environment Scaling|C2: Coding & SWE RL Environment Scaling]])
- **C3: Self-Play, Curriculum & UED:** 15 new notes (see [[papers/sweep-20261213-rl-envs/README#C3: Self-Play, Curriculum & UED|C3: Self-Play, Curriculum & UED]])
- **C4: Env Infrastructure, RLVR Stacks & World Models:** 23 new notes (see [[papers/sweep-20261213-rl-envs/README#C4: Env Infrastructure, RLVR Stacks & World Models|C4: Env Infrastructure, RLVR Stacks & World Models]])
- **C5: Verifiers, Rubrics & Reward Design:** 24 new notes (see [[papers/sweep-20261213-rl-envs/README#C5: Verifiers, Rubrics & Reward Design|C5: Verifiers, Rubrics & Reward Design]])
- **C6: Reward Hacking, Sandbox Security & Eval Integrity:** 12 new notes (see [[papers/sweep-20261213-rl-envs/README#C6: Reward Hacking, Sandbox Security & Eval Integrity|C6: Reward Hacking, Sandbox Security & Eval Integrity]])
- **C7: Benchmark & Task Engineering Methodology:** 25 new notes (see [[papers/sweep-20261213-rl-envs/README#C7: Benchmark & Task Engineering Methodology|C7: Benchmark & Task Engineering Methodology]])

## Key Pre-Existing Late-2026 Vault Anchors Cross-Referenced

- [[PPR-DOI-0708CFD7BEDA210C|DR Tulu 2: Scaling Simulated Environments for Deep Research Agents]] (`2612.02821`)
- [[PPR-DOI-131149658A872467|Signed RL Environments: Reward Integrity for Agent Training]] (`2611.39532`)
- [[PPR-DOI-3DEE4D9F0495996E|Auditing Reward Hackability in Code RL Training Environments]] (`2606.16062`)
- [[PPR-DOI-E0E2F78D1A074FD8|CoTrace: Harness-Model Co-Evolution for Terminal Agents]] (`2610.10426`)
- [[PPR-DOI-5829A912E988DEB1|TMin: Rotating ZPD Pools for Terminal RL & Reward Hacking]] (`2612.04874`)
- [[PPR-DOI-0C929DEA32B7620D|CATCH: Controllable Analysis Testbed for Reward Hacking in Coding RL]] (`2609.39533`)
- [[PPR-DOI-DB7953A10838A065|SpecGuard: Proving a Task Is Broken Before the Agent Cheats]] (`2610.09159`)
- [[PPR-DOI-C83C737325FE3F1A|TestJack: Agentic Coding Benchmarks Auditing via Evaluator Evolution]] (`2610.10619`)
- [[PPR-DOI-7258BD5E0ACEB6C2|Red-Teaming the Reward (KernelQuest): Triton Kernel Verifier]] (`2611.38125`)
- [[PPR-DOI-D4E8E9B212CCCDC2|Scoring Higher, Answering Worse: Protocol-Level Rubrics]] (`2609.38847`)
- [[PPR-DOI-F929604BC21428C6|Rubrics as Privileged Information (RuPI)]] (`2608.02948`)
- [[PPR-DOI-43B4705F1C275036|Delay, Plateau, or Collapse: Systematic Verification Error in RLVR]] (`2605.02909`)
- [[PPR-DOI-E8BF68A1BB9BCC3B|Verifier Errors in RLVR: Gradient-Flow Theory & Selective Control]] (`2609.35677`)
- [[PPR-DOI-EC1C29D43484ABCD|What Do Imperfect Verifiers Teach Models? Persistent Hacking Susceptibility]] (`2612.10167`)
- [[PPR-DOI-1CA049B065A7DFFF|Designing Effective Monitor-Based Interventions During RL]] (`2611.09828`)
- [[PPR-DOI-7D649BE1AD5455BE|Harness Sensitivity Audit (HSA) for Agent Benchmarks]] (`2612.06911`)
- [[PPR-DOI-8AD1C1D9E96F911F|When the Gain Is in the Ruler: Measurement Sensitivity in Agent Evals]] (`2612.16742`)
- [[PPR-DOI-B884FA400B03C6D8|KeyholeBench: Reducing Evaluation Awareness with Least Privilege]] (`2612.13308`)
- [[PPR-DOI-2656ED89B222F63A|Making Self-Play Generalize (GRSP)]] (`2612.09570`)
- [[PPR-DOI-B6371D6C4E0B341D|World of Workflows (WoW): Enterprise Workflow Environment]] (`2601.22130`)

## Verified Industry Blog & Guide Directory (URL-Only Resources; No Invented `PPR-*` IDs)

### Priority Seed Guides & RL-Env Startups
- **Preference Model** (`https://www.preferencemodel.com/blog`): [Building RL Environments for Superintelligence](https://www.preferencemodel.com/blog/building-rl-environments-for-superintelligence/), [Karotte Technical Deep Dive](https://www.preferencemodel.com/blog/karotte-a-technical-deep-dive/), [Terminal Bench 4 Is Saturated](https://www.preferencemodel.com/blog/terminal-bench-4-is-saturated/), [Slay the Spire Benchmark](https://www.preferencemodel.com/blog/slay-the-spire-a-long-horizon-reasoning-benchmark/).
- **Proximal** (`https://www.proximal.ai/blog/`): [Post-training infrastructure at Proximal](https://www.proximal.ai/blog/posttraining-infra/), [FrontierSWE](https://www.proximal.ai/blog/frontierswe/), [Robustly Evaluating Cyber Capabilities](https://www.proximal.ai/blog/cybergym-cyberrl/), [Our Problems](https://www.proximal.ai/blog/our-problems/).
- **Patronus AI** (`https://www.patronus.ai/blog`): [We Built Our Own Post-Training Stack](https://patronus.ai/blog/post-training-stack), [Steering Reward Hacking Tendency](https://www.patronus.ai/blog/steering-reward-hacking), [Introducing TRAIL](https://www.patronus.ai/blog/introducing-trail-a-benchmark-for-agentic-evaluation), [GlobeBench](https://patronus.ai/blog/globebench), [SpeedrunBench](https://www.patronus.ai/blog/introducing-speedrunbench-a-challenging-benchmark-for-frontier-agents).
- **Prime Intellect** (`https://www.primeintellect.ai/blog`): [Environments Hub](https://www.primeintellect.ai/blog/environments-hub-a-community-hub-to-scale-rl-to-open-agi), [Verifiers v1](https://www.primeintellect.ai/blog/verifiers-v1), [Prime Sandboxes](https://www.primeintellect.ai/blog/prime-sandboxes-microvms-for-agentic-rl-training-at-scale).
- **Mechanize** (`https://www.mechanize.work/blog/`): [The upcoming GPT-3 moment for RL](https://www.mechanize.work/blog/the-upcoming-gpt-3-moment-for-rl/), [Cheap RL tasks will waste compute](https://www.mechanize.work/blog/cheap-rl-tasks-will-waste-compute/), [How to fully automate software engineering](https://www.mechanize.work/blog/how-to-fully-automate-software-engineering/).
- **Mercor** (`https://www.mercor.com/blog`): [397B RL Training Guide with SkyRL](https://www.mercor.com/blog/training-frontier-knowledge-work-agents-a-397b-rl-training-guide-with-skyrl), [Welcome to the Era of Evals](https://www.mercor.com/blog/welcome-to-the-era-of-evals), [TaskNet](https://www.mercor.com/blog/introducing-tasknet-a-new-taxonomy-of-work).
- **HUD** (`https://www.hud.ai/blog`): [HUD Autonomy](https://www.hud.ai/blog/hud-autonomy-how-do-we-evaluate-and-improve-ai-agents), [RL Environments and the State of the Data Market](https://www.hud.ai/blog/rl-environments-and-the-state-of-the-data-market).
- **Bespoke Labs** (`https://bespokelabs.ai/blog`): [Reflection to Reduce Reward Hacking](https://bespokelabs.ai/blog/reflection-as-a-method-to-reduce-reward-hacking), [EnvOpt](https://bespokelabs.ai/blog/envopt-automated-optimization-for-agent-environments), [Evalchemy](https://bespokelabs.ai/blog/measuring-reasoning-with-evalchemy).
- **OpenPipe** (`https://openpipe.ai/blog/ruler`), **Nous Research** (`https://nousresearch.com/blog/introducing-atropos/`), **Abundant AI** (`https://www.abundant.ai/blog/environment-qa/`), **Goodfire** (`https://www.goodfire.ai/blog/features-as-rewards-using-interpretability-to-reduce-hallucinations`), **Halluminate** (`https://halluminate.ai/research/`), **Applied Compute** (`https://www.appliedcompute.com/blog/`), **Osmosis** (`https://www.osmosis.ai/blog/`), **Veris AI** (`https://veris.ai/blog/`).

### Post-Training Data, Eval Platforms, Sandboxes & Independent Eval Orgs
- **Surge AI** (`https://surgehq.ai/blog`): [Reward Hacking Starts in the Environment](https://surgehq.ai/blog/reward-hacking-starts-in-the-environment), [EnterpriseBench: CoreCraft](https://surgehq.ai/blog/enterprisebench-corecraft-measuring-ai-agents-in-chaotic-enterprise-rl-environments), [HANDBOOK.md](https://surgehq.ai/blog/handbook-md-benchmark-can-agents-follow-100-page-company-policies), [Office-Work-to-Coding Transfer](https://surgehq.ai/blog/we-trained-a-model-on-office-work-it-also-got-better-at-coding).
- **Scale AI / Labs** (`https://scale.com/blog`): [Introducing AgentEnv](https://scale.com/blog/introducing-agentenv), [Agentic Rubrics](https://labs.scale.com/research/agentic-rubrics), [Enterprise RL with RaR](https://scale.com/blog/enterprise-reinforcement-learning-with-rubrics-as-rewards).
- **Snorkel AI** (`https://snorkel.ai/blog`): [RL environments for LLM agents](https://snorkel.ai/blog/rl-environments-for-llm-agents-design-rewards-and-validation/), [An A-Z of Rubrics](https://snorkel.ai/blog/an-a-z-of-rubrics/), [Terminal-Bench 2.0](https://snorkel.ai/blog/terminal-bench-2-0-raising-the-bar-for-ai-agent-evaluation/).
- **Handshake AI** (`https://joinhandshake.com/blog/ai-research/your-verifier-is-probably-the-bottleneck-we-built-one-that-isnt` — Gandalf), **Toloka** (`https://toloka.ai/blog`), **Labelbox** (`https://labelbox.com/blog/rubric-evaluations-fueling-the-next-wave-of-reinforcement-learning/`), **Turing** (`https://www.turing.com/resources`).
- **Eval Platforms & Practitioners:** **Braintrust** (`https://www.braintrust.dev/blog/sandboxed-agent-evals-with-harbor`), **Arize** (`https://arize.com/blog/where-agent-evals-going-agent-as-a-judge/`), **Langfuse** (`https://langfuse.com/blog/how-to-evaluate-agent-traces`), **Confident AI** (`https://www.confident-ai.com/blog/ai-agent-evaluation-metrics-traces-human-review-and-workflows`), **Galileo** (`https://www.galileo.ai/blog/agent-leaderboard`), **Hamel Husain** (`https://hamel.dev/blog/posts/evals/`), **Eugene Yan** (`https://eugeneyan.com/writing/llm-eval/`), **Shreya Shankar** (`https://sh-reya.com/blog/ai-evals/`).
- **Sandbox Infra:** **Modal** (`https://modal.com/blog/reinforcement-learning-infrastructure-problem`, `https://modal.com/blog/sandbox-sidecars`), **Morph** (`https://morph.so/blog/rl-environment-infrastructure-for-llm-agents-where-rollouts-actually-run`), **Daytona** (`https://www.daytona.io/blog/searching-over-sandbox-states-for-coding-agents`), **Vercel** (`https://vercel.com/blog/agent-evals`).
- **Independent Eval Orgs:** **METR** (`https://metr.org/blog/2025-06-05-recent-frontier-models-are-reward-hacking/`, `https://metr.org/blog/2024-02-29-metr-task-standard/`), **UK AISI Inspect** (`https://www.aisi.gov.uk/blog/the-inspect-sandboxing-toolkit-scalable-and-secure-ai-agent-evaluations`), **Epoch AI** (`https://epoch.ai/gradient-updates/why-benchmarking-is-hard`).

### Frontier Lab Engineering Guides
- **OpenAI:** [Evaluation Best Practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices), [Graders](https://developers.openai.com/api/docs/guides/graders), [RFT Guide](https://developers.openai.com/api/docs/guides/reinforcement-fine-tuning), [Why SWE-bench Verified no longer measures frontier coding](https://openai.com/index/why-swe-bench-verified-no-longer-measures-frontier-coding-capabilities/), [CoT Monitoring](https://openai.com/index/chain-of-thought-monitoring/).
- **Anthropic:** [Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents), [Building effective agents](https://www.anthropic.com/research/building-effective-agents), [From shortcuts to sabotage](https://www.anthropic.com/research/from-shortcuts-to-sabotage), [Petri](https://alignment.anthropic.com/2025/petri/), [Bloom](https://www.anthropic.com/news/bloom).
- **Google DeepMind:** [SIMA 2](https://deepmind.google/blog/sima-2-an-agent-that-plays-reasons-and-learns-with-you-in-virtual-3d-worlds/), [Genie 3](https://deepmind.google/blog/genie-3-a-new-frontier-for-world-models/), [AlphaEvolve](https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/).
- **Meta / HF / Thinking Machines / Berkeley SkyLab:** [OpenEnv](https://huggingface.co/blog/openenv), [Defeating Nondeterminism](https://thinkingmachines.ai/blog/defeating-nondeterminism-in-llm-inference/), [On-Policy Distillation](https://thinkingmachines.ai/blog/on-policy-distillation/), [Open-R1](https://huggingface.co/blog/open-r1), [SkyRL](https://sky.cs.berkeley.edu/2025/05/07/skyrl/), [rLLM](https://sky.cs.berkeley.edu/2025/12/12/rllm-a-framework-for-post-training-language-agents/).

## Links & Artifacts

- Collection index: [[papers/sweep-20261213-rl-envs/README|RL Tasks, Environments, Verifiers & Benchmarks Sweep (2024–2026)]]
- Coverage receipt: `generated/sweep-20261213-rl-envs-coverage.json`
- Related vault syntheses: [[SYN-SKYFALL-WORLD-MODELS-AND-CONTINUAL-RL-20261210]], [[SYN-SAFERL-LANDSCAPE-20261211]]
