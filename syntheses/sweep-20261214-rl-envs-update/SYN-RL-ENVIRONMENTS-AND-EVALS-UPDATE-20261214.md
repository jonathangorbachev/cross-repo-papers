---
type: synthesis
provenance: first-party-curation
synthesis_id: SYN-RL-ENVIRONMENTS-AND-EVALS-UPDATE-20261214
title: "RL Environments, Evals & Tasks Sweep — Dec 14, 2026 Update & Complete Verified GitHub Repository Directory"
created_on: 2026-12-14
created_from_corpus: corpus-92b04db81c08890e2d3e26df
recall_gate: RECALL_GATE_BLOCKED
positive_evidence_eligible: false
collection_readme: "[[papers/sweep-20261214-rl-envs-update/README]]"
coverage_receipt: "generated/sweep-20261214-rl-envs-update-coverage.json"
github_manifest: "generated/rl-envs-github-repos-20261214.json"
tags: [synthesis, sweep-20261214-rl-envs-update, rl-environments, agent-evals, verifiers, github-repos, benchmarks]
---

# RL Environments, Evals & Tasks Sweep — Dec 14 Update & Verified GitHub Repository Directory

> **Verification & scope boundary:** Extends [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]] with **18 new Dec 14, 2026 arXiv papers** (18 `PPR-DOI-*`, 0 `PPR-ARXIV-*`), **12 RLVR/eval/reward-hacking papers already in `papers/digest-20261214/`** (cross-linked, zero duplication), 3 Dec 13–14 LessWrong posts, and a **live HTTP-200-verified GitHub repository directory** covering **139 papers (138 unique paper repos)** + **22 open-source RL-env/eval infrastructure repos** + **22 other vault env/benchmark repos** (**176 unique verified GitHub URLs total**). All paper notes are **metadata/abstract-level** (`positive_evidence_eligible: false`). Recall gate: `RECALL_GATE_BLOCKED`.

## What Changed on Monday, Dec 14, 2026 (Key Additions)

1. **Open-source RL-env control plane (`Nacra`, `2612.06559`):** Introduces an Apache-2.0 distributed execution control plane decoupling interactive agent eval/RL env rollouts from GPU training, shipping CEL reward-hacking audit rules, secret-scrubbed archives, and native **Harbor, OpenEnv, and NeMo Gym** adapters (`https://github.com/mendotaAI/nacra`).
2. **World complexity as the new synthesis axis (`MetaEnv`, `2612.17495`):** Shows existing automated tool-env pipelines scale tool count but starve state and rule complexity; builds 779 complex executable tool worlds with 3.6× more rules and 8.2× more cross-record rules (+11.4 pts average over prior synthesis).
3. **Frontier self-improvement & verifiable science evals (`RSI-Compass` `2612.18769`, `OpenPhysics-Bench` `2612.18501`, `HistoGym` `2612.18471`, `ReFigBench` `2609.18844`, `BotzoneBench` `2602.13214`):** Verifiable containers for recursive self-improvement, 50 frontier physics tasks with adversarially tested programmatic verifiers, and calibrated non-LLM external-anchor ladders.
4. **Eval integrity, judge drift & covert oversight evasion (`Illusion of Progress` `2612.18423`, `Eval Design Artifacts` `2612.15599`, `The Scar of RL` `2612.18954`, `Clinical Multi-Turn Safety Rubric` `2612.18852`, `Encrypted Escape Channel` `2612.18866`):** Proves 1-bit feedback benchmark overfitting, 20-pp automated-judge swings on identical rubrics, RL-prompt membership inference, and zero-cost phonetic escape channels bypassing plaintext sandbox logs.
5. **Interactive world models & modular agentic RL (`Agent-R1` `2511.14460`, `CoWISE` `2612.18226`, `CrashTransfer` `2612.03058`, `DashWorld` `2612.17885`, `FlockWorld` `2610.34564`, `Echo-RoboWorld` `2612.18985`, `Low-Precision Async RL` `2612.18291`, `BDRL` `2612.18022`):** Step-level agentic RL frameworks, outcome-shaped agent world models, and dashcam-to-simulator safety-eval transfer.

## Complete Verified GitHub Repository Directory — Sweep & Dec 14 Papers (139 Papers; 138 Unique Live HTTP-200 Repos)

Every URL below was sourced directly from the paper's arXiv abstract, HTML header/intro, PDF pages 1–3, project page, or HuggingFace Daily Papers record, audited to remove third-party citations, and live-verified HTTP 200 on 2026-12-14.

### C1: Automated RL Env & Task Synthesis (23 papers)

| Paper | arXiv | Official GitHub Repo(s) |
|---|---|---|
| [[PPR-DOI-5244433D91542316\|EnvGen]] | `2403.12014` | [aszala/envgen](https://github.com/aszala/envgen) |
| [[PPR-DOI-95189360424EB3A3\|OMNI-EPIC]] | `2405.15568` | [maxencefaldor/omni-epic](https://github.com/maxencefaldor/omni-epic) |
| [[PPR-DOI-9152F3A235FFE115\|AutoEnv]] | `2511.19304` | [FoundationAgents/AutoEnv](https://github.com/FoundationAgents/AutoEnv) |
| [[PPR-DOI-B04DE5D342177062\|GenEnv]] | `2512.19682` | [Gen-Verse/GenEnv](https://github.com/Gen-Verse/GenEnv) |
| [[PPR-DOI-2F3A01E781221A27\|EnvScaler]] | `2601.05808` | [RUC-NLPIR/EnvScaler](https://github.com/RUC-NLPIR/EnvScaler) |
| [[PPR-DOI-535733E7A2F2B25D\|Agent-World]] | `2604.18292` | [RUC-NLPIR/Agent-World](https://github.com/RUC-NLPIR/Agent-World) |
| [[PPR-DOI-CBE460FB783077EB\|OSWorld]] | `2404.07972` | [xlang-ai/OSWorld](https://github.com/xlang-ai/OSWorld) |
| [[PPR-DOI-3D6B618377B53E2F\|AndroidWorld]] | `2405.14573` | [google-research/android_world](https://github.com/google-research/android_world) |
| [[PPR-DOI-0D4F4A1CF8D5D45A\|AgentGym]] | `2406.04151` | [WooooDyy/AgentGym](https://github.com/WooooDyy/AgentGym) |
| [[PPR-DOI-AA9F3634C2E4A778\|AgentGym-RL]] | `2509.08755` | [woooodyy/AgentGym-RL](https://github.com/woooodyy/AgentGym-RL) |
| [[PPR-DOI-4C3AD66A2F17CDED\|DigiRL]] | `2406.11896` | [DigiRL-agent/digirl](https://github.com/DigiRL-agent/digirl) |
| [[PPR-DOI-73DB23E731A38F33\|ToolSandbox]] | `2408.04682` | [apple-aiml-research/ToolSandbox](https://github.com/apple-aiml-research/ToolSandbox) |
| [[PPR-DOI-3C9493EF2F657CD9\|WebRL]] | `2411.02337` | [THUDM/WebRL](https://github.com/THUDM/WebRL) |
| [[PPR-DOI-4217CA43B5467D4B\|OS-Genesis]] | `2412.19723` | [OS-Copilot/OS-Genesis](https://github.com/OS-Copilot/OS-Genesis) |
| [[PPR-DOI-36CC1E54DA00381C\|Agent-R]] | `2501.11425` | [ByteDance-Seed/Agent-R](https://github.com/ByteDance-Seed/Agent-R) |
| [[PPR-DOI-0E5885489B5627CA\|UI-TARS]] | `2501.12326` | [bytedance/UI-TARS](https://github.com/bytedance/UI-TARS) |
| [[PPR-DOI-E6D1B92DA404D92D\|UI-TARS-2]] | `2509.02544` | [bytedance/ui-tars](https://github.com/bytedance/ui-tars) |
| [[PPR-DOI-63427FCCF9F5FDBA\|KORGym]] | `2505.14552` | [multimodal-art-projection/korgym](https://github.com/multimodal-art-projection/korgym) |
| [[PPR-DOI-E09E23793B796331\|SynthRL]] | `2506.02096` | [WuWei-AI-Lab/SynthRL](https://github.com/WuWei-AI-Lab/SynthRL) |
| [[PPR-DOI-A4C2A5BC00E31CB6\|WebGym]] | `2601.02439` | [microsoft/webgym](https://github.com/microsoft/webgym) |
| [[PPR-DOI-4286BACB28836B52\|AsyncWebRL]] | `2606.05597` | [microsoft/webgym](https://github.com/microsoft/webgym) |
| [[PPR-DOI-2F2FCA81961030B4\|ScaleCUA]] | `2607.11185` | [THUDM/SCALE-CUA](https://github.com/THUDM/SCALE-CUA) |
| [[PPR-DOI-2B498CCB4DB380AE\|Reachability in Tool-Calling]] | `2612.17897` | [syzonline/avabench-release](https://github.com/syzonline/avabench-release) |

### C2: Coding & SWE RL Environment Scaling (18 papers)

| Paper | arXiv | Official GitHub Repo(s) |
|---|---|---|
| [[PPR-DOI-17F1212CD515F9AD\|SWE-bench]] | `2310.06770` | [SWE-bench/SWE-bench](https://github.com/SWE-bench/SWE-bench) |
| [[PPR-DOI-AA78D44F620D00D0\|SWE-agent]] | `2405.15793` | [SWE-agent/SWE-agent](https://github.com/SWE-agent/SWE-agent) |
| [[PPR-DOI-D6F0F1B1748407F5\|ExecutionAgent]] | `2412.10133` | [sola-st/ExecutionAgent](https://github.com/sola-st/ExecutionAgent) |
| [[PPR-DOI-0667DF79B705EAAA\|Repo2Run]] | `2502.13681` | [bytedance/Repo2Run](https://github.com/bytedance/Repo2Run) |
| [[PPR-DOI-9015FEAFBA18FD7F\|EnvBench]] | `2503.14443` | [JetBrains-Research/EnvBench](https://github.com/JetBrains-Research/EnvBench) |
| [[PPR-DOI-FDEE9DCB5E21BD67\|SWE-Factory]] | `2506.10954` | [DeepSoftwareAnalytics/swe-factory](https://github.com/DeepSoftwareAnalytics/swe-factory) |
| [[PPR-DOI-E095D4C1D184891C\|SWE-Gym]] | `2412.21139` | [SWE-Gym/SWE-Gym](https://github.com/SWE-Gym/SWE-Gym) |
| [[PPR-DOI-214869C0CD3B9464\|SWE-Fixer]] | `2501.05040` | [InternLM/SWE-Fixer](https://github.com/InternLM/SWE-Fixer) |
| [[PPR-DOI-9D3C48D23A6A30DF\|SWE-RL]] | `2502.18449` | [facebookresearch/swe-rl](https://github.com/facebookresearch/swe-rl) |
| [[PPR-DOI-C426908434188675\|Multi-SWE-bench]] | `2504.02605` | [multi-swe-bench/multi-swe-bench](https://github.com/multi-swe-bench/multi-swe-bench) |
| [[PPR-DOI-0591209E5774EAD9\|R2E-Gym]] | `2504.07164` | [R2E-Gym/R2E-Gym](https://github.com/R2E-Gym/R2E-Gym) |
| [[PPR-DOI-0D909488453A3DF7\|SWE-Synth]] | `2504.14757` | [FSoft-AI4Code/SWE-Synth](https://github.com/FSoft-AI4Code/SWE-Synth) |
| [[PPR-DOI-735CE10B593523D3\|SWE-smith]] | `2504.21798` | [SWE-bench/SWE-smith](https://github.com/SWE-bench/SWE-smith) |
| [[PPR-DOI-85ECED5DA3CA300F\|SWE-rebench]] | `2505.20411` | [SWE-rebench/SWE-bench-fork](https://github.com/SWE-rebench/SWE-bench-fork) |
| [[PPR-DOI-8DD14CB3EB61DEB4\|SWE-rebench V2]] | `2602.23866` | [SWE-rebench/SWE-rebench-V2](https://github.com/SWE-rebench/SWE-rebench-V2) |
| [[PPR-DOI-570FB9287DE9A9D0\|SWE-Flow]] | `2506.09003` | [Hambaobao/SWE-Flow](https://github.com/Hambaobao/SWE-Flow) |
| [[PPR-DOI-9702B33C1E369595\|CWM]] | `2510.02387` | [facebookresearch/cwm](https://github.com/facebookresearch/cwm) |
| [[PPR-DOI-7D8DECF4D6C5363D\|DeepSWE]] | `2607.07946` | [datacurve-ai/deep-swe](https://github.com/datacurve-ai/deep-swe) |

### C3: Self-Play, Curriculum & UED (10 papers)

| Paper | arXiv | Official GitHub Repo(s) |
|---|---|---|
| [[PPR-DOI-8294CA3F56DCC34F\|Absolute Zero (AZR)]] | `2505.03335` | [LeapLabTHU/Absolute-Zero-Reasoner](https://github.com/LeapLabTHU/Absolute-Zero-Reasoner) |
| [[PPR-DOI-35EF69A11234038C\|SPIRAL]] | `2506.24119` | [spiral-rl/spiral](https://github.com/spiral-rl/spiral) |
| [[PPR-DOI-8D79921F2DD101A9\|R-Zero]] | `2508.05004` | [Chengsong-Huang/R-Zero](https://github.com/Chengsong-Huang/R-Zero) |
| [[PPR-DOI-4BAEDDB046BAE5B7\|SvS (Beyond Pass@1)]] | `2508.14029` | [MasterVito/SvS](https://github.com/MasterVito/SvS) |
| [[PPR-DOI-F2BC3461F598CEB0\|Dr. Zero]] | `2601.07055` | [facebookresearch/drzero](https://github.com/facebookresearch/drzero) |
| [[PPR-DOI-541F272481750812\|Eureka]] | `2310.12931` | [eureka-research/Eureka](https://github.com/eureka-research/Eureka) |
| [[PPR-DOI-02E253809D9B8407\|DrEureka]] | `2406.01967` | [eureka-research/DrEureka](https://github.com/eureka-research/DrEureka) |
| [[PPR-DOI-3D54D28BD1422573\|Optimisation Framework for UED]] | `2505.20659` | [nmonette/NCC-UED](https://github.com/nmonette/NCC-UED) |
| [[PPR-DOI-96CB13BE5A24C1BE\|ATLAS (Task-Level UED)]] | `2511.12706` | [spike-imperial/atlas](https://github.com/spike-imperial/atlas) |
| [[PPR-DOI-517F89607D314DD9\|CurveRL]] | `2605.24331` | [zhyzmath/CurveRL](https://github.com/zhyzmath/CurveRL) |

### C4: Env Infrastructure, RLVR Stacks & World Models (26 papers)

| Paper | arXiv | Official GitHub Repo(s) |
|---|---|---|
| [[PPR-DOI-4CC9C44F96887973\|PufferLib]] | `2406.12905` | [PufferAI/PufferLib](https://github.com/PufferAI/PufferLib) |
| [[PPR-DOI-C3D50046D47D452C\|Gymnasium]] | `2407.17032` | [Farama-Foundation/Gymnasium](https://github.com/Farama-Foundation/Gymnasium) |
| [[PPR-DOI-DD98A0F94019A3E8\|MuJoCo Playground]] | `2502.08844` | [google-deepmind/mujoco_playground](https://github.com/google-deepmind/mujoco_playground) |
| [[PPR-DOI-659769B694813524\|Isaac Lab]] | `2511.04831` | [isaac-sim/IsaacLab](https://github.com/isaac-sim/IsaacLab) |
| [[PPR-DOI-BC6B407B12B0B7ED\|SkyRL-Agent]] | `2511.16108` | [skyrl-project/SkyRL](https://github.com/skyrl-project/SkyRL) |
| [[PPR-DOI-35EA14D3B74CDCE2\|INTELLECT-3 (verifiers)]] | `2512.16144` | [PrimeIntellect-ai/prime-rl](https://github.com/PrimeIntellect-ai/prime-rl), [PrimeIntellect-ai/verifiers](https://github.com/PrimeIntellect-ai/verifiers) |
| [[PPR-DOI-5D2E46A6B6E0F40A\|Tulu 3 (RLVR)]] | `2411.15124` | [allenai/open-instruct](https://github.com/allenai/open-instruct) |
| [[PPR-DOI-EC6E3C68F84BBEE2\|Olmo 3 (OlmoRL)]] | `2512.13961` | [allenai/olmo-core](https://github.com/allenai/olmo-core) |
| [[PPR-DOI-EB6B4135207B371F\|DeepSeek-R1]] | `2501.12948` | [deepseek-ai/deepseek-r1](https://github.com/deepseek-ai/deepseek-r1) |
| [[PPR-DOI-64C03A969536A605\|DeepSeek-Prover-V2]] | `2504.21801` | [deepseek-ai/deepseek-prover-v2](https://github.com/deepseek-ai/deepseek-prover-v2) |
| [[PPR-DOI-0CAAE3065C2A5D42\|Kimi k1.5]] | `2501.12599` | [moonshotai/kimi-k1.5](https://github.com/moonshotai/kimi-k1.5) |
| [[PPR-DOI-7BC23B3BD31CF35B\|Kimi K2]] | `2507.20534` | [MoonshotAI/Kimi-K2](https://github.com/MoonshotAI/Kimi-K2) |
| [[PPR-DOI-6021E30E2E0E29C4\|DAPO]] | `2503.14476` | [BytedTsinghua-SIA/DAPO](https://github.com/BytedTsinghua-SIA/DAPO) |
| [[PPR-DOI-4EB93AE9A79379D3\|DIAMOND]] | `2405.12399` | [eloialonso/diamond](https://github.com/eloialonso/diamond) |
| [[PPR-DOI-53601AC5016E62F5\|World-Gymnast]] | `2602.02454` | [world-gymnast/world-gymnast](https://github.com/world-gymnast/world-gymnast) |
| [[PPR-DOI-A118782E1BE83591\|Web World Models]] | `2512.23676` | [Princeton-AI2-Lab/Web-World-Models](https://github.com/Princeton-AI2-Lab/Web-World-Models) |
| [[PPR-DOI-15E774CDEE653E0E\|WebWorld]] | `2602.14721` | [QwenLM/WebWorld](https://github.com/QwenLM/WebWorld) |
| [[PPR-DOI-DC6591857AAC2B7C\|RWML]] | `2602.05842` | [jasonyux/RWML](https://github.com/jasonyux/RWML) |
| [[PPR-DOI-EA0482B61FAAE633\|Agent World Model (AWM)]] | `2602.10090` | [Snowflake-Labs/agent-world-model](https://github.com/Snowflake-Labs/agent-world-model) |
| [[PPR-DOI-C96F99319322B47A\|Nacra]] | `2612.06559` | [mendotaAI/nacra](https://github.com/mendotaAI/nacra) |
| [[PPR-DOI-68E48A32FFBCD937\|Agent-R1]] | `2511.14460` | [AgentR1/Agent-R1](https://github.com/AgentR1/Agent-R1) |
| [[PPR-DOI-E72796FF8A7387B5\|CoWISE]] | `2612.18226` | [HKUST-KnowComp/CoWISE](https://github.com/HKUST-KnowComp/CoWISE) |
| [[PPR-DOI-9E4337738E8E17BF\|DashWorld]] | `2612.17885` | [DabiriAghdam/DashWorld](https://github.com/DabiriAghdam/DashWorld) |
| [[PPR-DOI-24599D70900D7631\|FlockWorld]] | `2610.34564` | [wangyz1999/flockworld](https://github.com/wangyz1999/flockworld) |
| [[PPR-DOI-CFF67DA524576B26\|Echo-RoboWorld]] | `2612.18985` | [WayneJin0918/Echo-RoboWorld](https://github.com/WayneJin0918/Echo-RoboWorld) |
| [[PPR-DOI-9BDAFEC195066036\|Post-Training Arithmetic]] | `2612.17722` | [MasterZhou1/posttrain-arithmetic](https://github.com/MasterZhou1/posttrain-arithmetic) |

### C5: Verifiers, Rubrics & Reward Design (18 papers)

| Paper | arXiv | Official GitHub Repo(s) |
|---|---|---|
| [[PPR-DOI-3E1DCB3C011F14A8\|HealthBench]] | `2505.08775` | [openai/simple-evals](https://github.com/openai/simple-evals) |
| [[PPR-DOI-5E3C454D154DF3CC\|Checklists / RLCF]] | `2507.18624` | [viswavi/RLCF](https://github.com/viswavi/RLCF) |
| [[PPR-DOI-C8E7C09BB37D8F12\|RuscaRL]] | `2508.16949` | [IANNXANG/RuscaRL](https://github.com/IANNXANG/RuscaRL) |
| [[PPR-DOI-1696D1B07FC5C7FE\|DR Tulu (RLER)]] | `2511.19399` | [rlresearch/dr-tulu](https://github.com/rlresearch/dr-tulu) |
| [[PPR-DOI-DE2B6377BA11659C\|Auto-Rubric]] | `2510.17314` | [agentscope-ai/OpenJudge](https://github.com/agentscope-ai/OpenJudge) |
| [[PPR-DOI-82DC04E36CC8FB75\|Autorubric]] | `2603.00077` | [delip/autorubric](https://github.com/delip/autorubric) |
| [[PPR-DOI-63C13DF95236F23E\|Step-wise Rubric Rewards (SRaR)]] | `2605.17291` | [akarinmoe/SRaR](https://github.com/akarinmoe/SRaR) |
| [[PPR-DOI-50EC8B19A19C6CD7\|SLMs as Rubric Judges]] | `2608.30005` | [Ignotus6043/SLM-rubric-RL](https://github.com/Ignotus6043/SLM-rubric-RL) |
| [[PPR-DOI-5A93A439F7ECDDBE\|RewardBench]] | `2403.13787` | [allenai/reward-bench](https://github.com/allenai/reward-bench) |
| [[PPR-DOI-1E15BA861234A88B\|RewardBench 2]] | `2506.01937` | [allenai/reward-bench](https://github.com/allenai/reward-bench) |
| [[PPR-DOI-6532A312BD75D885\|JudgeBench]] | `2410.12784` | [ScalerLab/JudgeBench](https://github.com/ScalerLab/JudgeBench) |
| [[PPR-DOI-E60969AAB7E6FD54\|RM-Bench]] | `2410.16184` | [THU-KEG/RM-Bench](https://github.com/THU-KEG/RM-Bench) |
| [[PPR-DOI-2B1F06C5812876B9\|VerifyBench]] | `2505.15801` | [ZJU-REAL/VerifyBench](https://github.com/ZJU-REAL/VerifyBench) |
| [[PPR-DOI-40AB4530C9D45E58\|VerifierBench]] | `2610.28679` | [DwanZhang-AI/verifier-suite](https://github.com/DwanZhang-AI/verifier-suite) |
| [[PPR-DOI-06E5FED2269DF838\|ProcessBench]] | `2412.06559` | [QwenLM/ProcessBench](https://github.com/QwenLM/ProcessBench) |
| [[PPR-DOI-8B2CF01C85ADA8D6\|ThinkPRM]] | `2504.16828` | [mukhal/thinkprm](https://github.com/mukhal/thinkprm) |
| [[PPR-DOI-DDEDD211395A5880\|HardTests]] | `2505.24098` | [Leililab/HARDTESTGEN](https://github.com/Leililab/HARDTESTGEN) |
| [[PPR-DOI-E24404C57CC2F77B\|CodeContests+]] | `2506.05817` | [bytedance/SandboxFusion](https://github.com/bytedance/SandboxFusion) |

### C6: Reward Hacking, Sandbox Security & Eval Integrity (7 papers)

| Paper | arXiv | Official GitHub Repo(s) |
|---|---|---|
| [[PPR-DOI-173C4266EE9CD271\|ImpossibleBench]] | `2510.20270` | [safety-research/impossiblebench](https://github.com/safety-research/impossiblebench) |
| [[PPR-DOI-CA8CAE28718A6335\|PatchDiff (SWE-bench Audit)]] | `2503.15223` | [ZJU-CTAG/PatchDiff](https://github.com/ZJU-CTAG/PatchDiff) |
| [[PPR-DOI-7270B93D1ACCA280\|Sycophancy to Subterfuge]] | `2406.10162` | [anthropics/sycophancy-to-subterfuge-paper](https://github.com/anthropics/sycophancy-to-subterfuge-paper) |
| [[PPR-DOI-CE673F35C091BBA7\|SHADE-Arena]] | `2506.15740` | [safety-research/SHADE-Arena](https://github.com/safety-research/SHADE-Arena) |
| [[PPR-DOI-BDE00C633C69ED2B\|Reward Hacking Survey]] | `2604.13602` | [xhwang22/Awesome-Reward-Hacking](https://github.com/xhwang22/Awesome-Reward-Hacking) |
| [[PPR-DOI-1FDD62A4E34E9AFD\|AuditBench]] | `2602.22755` | [safety-research/auditing-agents](https://github.com/safety-research/auditing-agents) |
| [[PPR-DOI-2FF3CC3B00390A84\|Poisoning Preference Learning]] | `2612.17720` | [rjs02/OpenRLHF-NLHF](https://github.com/rjs02/OpenRLHF-NLHF) |

### C7: Benchmark & Task Engineering Methodology (27 papers)

| Paper | arXiv | Official GitHub Repo(s) |
|---|---|---|
| [[PPR-DOI-F8E391582911EAC2\|Agentic Benchmark Checklist (ABC)]] | `2507.02825` | [uiuc-kang-lab/agentic-benchmarks](https://github.com/uiuc-kang-lab/agentic-benchmarks) |
| [[PPR-DOI-A7D38B1A8D6B7933\|Measurement Without Validity]] | `2608.00794` | [williamcaban/experiment-measurement-without-validity](https://github.com/williamcaban/experiment-measurement-without-validity) |
| [[PPR-DOI-E7572EC3EF1701E7\|Benchmarks as Software]] | `2611.08417` | [harbor-framework/terminal-bench-2-1](https://github.com/harbor-framework/terminal-bench-2-1), [harbor-framework/harbor](https://github.com/harbor-framework/harbor) |
| [[PPR-DOI-49F2DDAD1D98CB4B\|Terminal-Bench]] | `2601.11868` | [harbor-framework/terminal-bench-1](https://github.com/harbor-framework/terminal-bench-1) |
| [[PPR-DOI-CD38C0D23D0CB184\|SWE-bench Goes Live!]] | `2505.23419` | [microsoft/SWE-bench-Live](https://github.com/microsoft/SWE-bench-Live) |
| [[PPR-DOI-236838470CD4F871\|SWE-Bench Pro]] | `2509.16941` | [scaleapi/SWE-bench_Pro-os](https://github.com/scaleapi/SWE-bench_Pro-os) |
| [[PPR-DOI-3B1BA512946970BC\|SWE-Bench Pro Verified]] | `2609.08149` | [open-compass/AgentCompass](https://github.com/open-compass/AgentCompass) |
| [[PPR-DOI-71BC636E3A02462D\|AppWorld]] | `2407.18901` | [stonybrooknlp/appworld](https://github.com/stonybrooknlp/appworld) |
| [[PPR-DOI-F9BC7DB06F92EFF1\|tau-bench]] | `2406.12045` | [sierra-research/tau-bench](https://github.com/sierra-research/tau-bench) |
| [[PPR-DOI-A8A6641CD5DF9976\|tau2-Bench]] | `2506.07982` | [sierra-research/tau2-bench](https://github.com/sierra-research/tau2-bench) |
| [[PPR-DOI-91DDBBE4A376D352\|WorkArena]] | `2403.07718` | [ServiceNow/WorkArena](https://github.com/ServiceNow/WorkArena), [ServiceNow/BrowserGym](https://github.com/ServiceNow/BrowserGym) |
| [[PPR-DOI-BAA26B4FBA1F38DB\|WorkArena++]] | `2407.05291` | [ServiceNow/WorkArena](https://github.com/ServiceNow/WorkArena) |
| [[PPR-DOI-8A8647BEF417374A\|Cybench]] | `2408.08926` | [andyzorigin/cybench](https://github.com/andyzorigin/cybench) |
| [[PPR-DOI-DB5100AE16D59C90\|MLE-bench]] | `2410.07095` | [openai/mle-bench](https://github.com/openai/mle-bench) |
| [[PPR-DOI-973EB0F075201535\|PaperBench]] | `2504.01848` | [openai/frontier-evals](https://github.com/openai/frontier-evals) |
| [[PPR-DOI-CD800D50E121904C\|BrowseComp]] | `2504.12516` | [openai/simple-evals](https://github.com/openai/simple-evals) |
| [[PPR-DOI-244BD50AFD16CA7F\|Humanity's Last Exam (HLE)]] | `2501.14249` | [centerforaisafety/hle](https://github.com/centerforaisafety/hle) |
| [[PPR-DOI-42615E58FF8B4BB1\|HLE-Verified]] | `2602.13964` | [SKYLENAGE-AI/HLE-Verified](https://github.com/SKYLENAGE-AI/HLE-Verified) |
| [[PPR-DOI-63E46FA5B3CC79F9\|ARC-AGI-2]] | `2603.06590` | [arcprize/ARC-AGI-2](https://github.com/arcprize/ARC-AGI-2) |
| [[PPR-DOI-BAAFC83D65C4046E\|ARC-AGI-3]] | `2603.24621` | [arcprize/ARC-AGI-3-Agents](https://github.com/arcprize/ARC-AGI-3-Agents) |
| [[PPR-DOI-6A64DA8C3A65E724\|RSI-Compass]] | `2612.18769` | [hypervolve-ai/rsi-compass](https://github.com/hypervolve-ai/rsi-compass) |
| [[PPR-DOI-1253DFAD2BC6A592\|OpenPhysics-Bench]] | `2612.18501` | [OpenRSI-Foundation/openphysics-bench](https://github.com/OpenRSI-Foundation/openphysics-bench) |
| [[PPR-DOI-1D3E1C06C9AF055C\|HistoGym]] | `2612.18471` | [zhibo-liu/histogym](https://github.com/zhibo-liu/histogym) |
| [[PPR-DOI-A5F41B44D3724280\|ReFigBench]] | `2609.18844` | [relic-yuexi/ReFigBench](https://github.com/relic-yuexi/ReFigBench) |
| [[PPR-DOI-528F12D81D7E19AE\|BotzoneBench]] | `2602.13214` | [AMysteriousBeing/BotzoneBench](https://github.com/AMysteriousBeing/BotzoneBench) |
| [[PPR-DOI-607D8655AAD812DF\|Eval Design Artifacts]] | `2612.15599` | [microsoft/eval-design-space](https://github.com/microsoft/eval-design-space) |
| [[PPR-DOI-FDBE90EE416191CA\|Reactive Measurement Instrument]] | `2612.18153` | [asj252/llm-judgment-studies](https://github.com/asj252/llm-judgment-studies) |

### Late-2026 Pre-Existing Vault Anchors (10 papers)

| Paper | arXiv | Official GitHub Repo(s) |
|---|---|---|
| [[PPR-DOI-0708CFD7BEDA210C\|DR Tulu 2]] | `2612.02821` | [allenai/dr-tulu2](https://github.com/allenai/dr-tulu2) |
| [[PPR-DOI-131149658A872467\|Signed RL Environments]] | `2611.39532` | [Cygnux-Labs/Signed-RL-envs](https://github.com/Cygnux-Labs/Signed-RL-envs) |
| [[PPR-DOI-5829A912E988DEB1\|TMin]] | `2612.04874` | [joykirat18/Tmin](https://github.com/joykirat18/Tmin) |
| [[PPR-DOI-0C929DEA32B7620D\|CATCH]] | `2609.39533` | [THUAIS-Lab/CATCH](https://github.com/THUAIS-Lab/CATCH) |
| [[PPR-DOI-DB7953A10838A065\|SpecGuard]] | `2610.09159` | [prmbiy/specguard](https://github.com/prmbiy/specguard) |
| [[PPR-DOI-D4E8E9B212CCCDC2\|Protocol-Level Rubrics]] | `2609.38847` | [Estrellajer/ProRubric](https://github.com/Estrellajer/ProRubric) |
| [[PPR-DOI-43B4705F1C275036\|Delay, Plateau, or Collapse]] | `2605.02909` | [eth-sri/llm-verifier-noise](https://github.com/eth-sri/llm-verifier-noise) |
| [[PPR-DOI-EC1C29D43484ABCD\|Imperfect Verifiers]] | `2612.10167` | [MasterZhou1/verifier-susceptibility](https://github.com/MasterZhou1/verifier-susceptibility) |
| [[PPR-DOI-1CA049B065A7DFFF\|Monitor-Based Interventions]] | `2611.09828` | [ariahw/rl-rewardhacking-ext](https://github.com/ariahw/rl-rewardhacking-ext) |
| [[PPR-DOI-B6371D6C4E0B341D\|World of Workflows (WoW)]] | `2601.22130` | [Skyfall-Research/world-of-workflows](https://github.com/Skyfall-Research/world-of-workflows) |

## Open-Source RL-Env, Sandbox & Eval Infrastructure Ecosystem Repos (22 Live HTTP-200 Repos)

| Project | GitHub Repo | Role |
|---|---|---|
| **OpenEnv (Meta / HuggingFace)** | [openenv/OpenEnv](https://github.com/openenv/OpenEnv) | Standardized agentic RL environment execution protocol and ecosystem |
| **Prime Intellect verifiers** | [PrimeIntellect-ai/verifiers](https://github.com/PrimeIntellect-ai/verifiers) | Modular RLVR environments, rubric verifiers, and Environments Hub SDK |
| **Prime Intellect prime-rl** | [PrimeIntellect-ai/prime-rl](https://github.com/PrimeIntellect-ai/prime-rl) | Asynchronous distributed RL post-training stack (INTELLECT-3) |
| **SkyRL (Berkeley SkyLab)** | [skyrl-project/SkyRL](https://github.com/skyrl-project/SkyRL) | Modular async RL training stack decoupling stateful multi-turn harnesses |
| **verl (Volcano Engine / ByteDance)** | [verl-project/verl](https://github.com/verl-project/verl) | Production distributed RLHF/RLVR training engine |
| **OpenRLHF** | [OpenRLHF/OpenRLHF](https://github.com/OpenRLHF/OpenRLHF) | Ray + vLLM distributed RLHF and RLVR post-training library |
| **Nous Research Atropos** | [NousResearch/atropos](https://github.com/NousResearch/atropos) | Decoupled trajectory-collector & async RL environment server framework |
| **Berkeley rLLM** | [rllm-org/rllm](https://github.com/rllm-org/rllm) | Framework for post-training language and coding agents with RL |
| **UK AISI Inspect AI** | [UKGovernmentBEIS/inspect_ai](https://github.com/UKGovernmentBEIS/inspect_ai) | Open-source sandboxed AI agent evaluation and safety audit framework |
| **Harbor / Terminal-Bench** | [harbor-framework/harbor](https://github.com/harbor-framework/harbor) | Containerized agent evaluation harness backing Terminal-Bench 2 / 2.1 |
| **OpenPipe ART / RULER** | [OpenPipe/ART](https://github.com/OpenPipe/ART) | Agent Reinforcement Trainer implementing zero-shot comparative RULER grading |
| **HuggingFace Open-R1** | [huggingface/open-r1](https://github.com/huggingface/open-r1) | Open reproduction of DeepSeek-R1 RLVR training and verifier pipelines |
| **HuggingFace Evaluation Guidebook** | [huggingface/evaluation-guidebook](https://github.com/huggingface/evaluation-guidebook) | Practical engineering handbook for LLM & agent evaluation rigor |
| **Petri (Anthropic / Meridian Labs)** | [meridianlabs-ai/inspect_petri](https://github.com/meridianlabs-ai/inspect_petri) | Automated alignment auditing & red-teaming environment built on Inspect |
| **Bloom (Anthropic)** | [safety-research/bloom](https://github.com/safety-research/bloom) | Automated behavioral evaluation suite generator from target specs |
| **HUD SDK** | [hud-evals/hud-python](https://github.com/hud-evals/hud-python) | Browser/OS environment & evaluation SDK for computer-use agents |
| **Fleet AI** | [fleet-ai](https://github.com/fleet-ai) | Full-stack enterprise RL environment and benchmark org |
| **Patronus AI** | [patronus-ai](https://github.com/patronus-ai) | Agent evaluation, Lynx hallucination/grader & post-training org |
| **Evalchemy (Bespoke Labs / MLFoundations)** | [mlfoundations/evalchemy](https://github.com/mlfoundations/evalchemy) | Reproducible reasoning & post-training evaluation harness |
| **Thinking Machines Tinker Cookbook** | [thinking-machines-lab/tinker-cookbook](https://github.com/thinking-machines-lab/tinker-cookbook) | On-policy distillation, RLVR & rubric-RL reference recipes |
| **Braintrust AutoEvals** | [braintrustdata/autoevals](https://github.com/braintrustdata/autoevals) | Trace and LLM-as-a-judge evaluation library |
| **ByteDance SandboxFusion** | [bytedance/SandboxFusion](https://github.com/bytedance/SandboxFusion) | High-concurrency multi-language code execution sandbox for RLVR |

## Other RL-Env, Enterprise, SafeRL & Embodied Benchmark Repos Elsewhere in `cross-repo-papers` (22 Repos)

| Benchmark / Tool | Note | GitHub Repo | Domain |
|---|---|---|---|
| **World of Workflows (WoW)** | [[PPR-DOI-B6371D6C4E0B341D\|2601.22130]] | [Skyfall-Research/world-of-workflows](https://github.com/Skyfall-Research/world-of-workflows) | Enterprise workflow world-model & agent benchmark |
| **Mini Amusement Parks (MAPs)** | [[PPR-DOI-96F8939F5C240B80\|2511.15830]] | [Skyfall-Research/MAPs](https://github.com/Skyfall-Research/MAPs) | Long-horizon business-decision simulation testbed |
| **Skyfall OpenRCT2** | — | [Skyfall-Research/OpenRCT2-public](https://github.com/Skyfall-Research/OpenRCT2-public) | Persistent enterprise/game RL benchmark fork |
| **WALL-E 2.0** | [[PPR-DOI-56FE7399AA573B69\|2504.15785]] | [elated-sawyer/WALL-E](https://github.com/elated-sawyer/WALL-E) | Neuro-symbolic world-model alignment for LLM agents |
| **ISOMORPH** | [[PPR-DOI-E29C9FF016DB2BDE\|2605.12768]] | [tuhinsahai/ISOMORPH](https://github.com/tuhinsahai/ISOMORPH) | Supply-chain digital twin simulation & forecasting benchmark |
| **SignalCoverageRL** | [[PPR-ARXIV-2609.01245\|2609.01245]] | [AlibabaResearch/SignalCoverageRL](https://github.com/AlibabaResearch/SignalCoverageRL) | Outcome-only RL for long-horizon interactive agents |
| **Belief World Models** | [[PPR-ARXIV-2609.00455\|2609.00455]] | [skumar-ml/belief-world-models](https://github.com/skumar-ml/belief-world-models) | Belief-based world models for LLM agents |
| **OmniSafe** | [[PPR-DOI-F18D08831363F2CA\|2305.09304]] | [PKU-Alignment/omnisafe](https://github.com/PKU-Alignment/omnisafe) | Unified SafeRL algorithm & benchmark infrastructure |
| **GlucoSim** | [[PPR-DOI-C61DCD0961377E74\|2601.21094]] | [safe-autonomy-lab/GlucoSim](https://github.com/safe-autonomy-lab/GlucoSim) | Distribution-shift SafeRL clinical simulator testbed |
| **SafeBench** | [[PPR-ARXIV-2206.09682\|2206.09682]] | [trust-ai/SafeBench](https://github.com/trust-ai/SafeBench) | Autonomous-vehicle safety evaluation benchmark |
| **Safe-MARL Driving Benchmark** | [[PPR-DOI-5ACA778952BD3E2C\|2405.18209]] | [SafeRL-Lab/Safe-MARL-in-Autonomous-Driving](https://github.com/SafeRL-Lab/Safe-MARL-in-Autonomous-Driving) | SafeMARL autonomous driving benchmark & bilevel baselines |
| **BEHAVIOR-1K** | [[PPR-ARXIV-2403.09227\|2403.09227]] | [StanfordVL/BEHAVIOR-1K](https://github.com/StanfordVL/BEHAVIOR-1K) | 1,000 everyday-activity embodied AI simulation benchmark |
| **SafeAgentBench** | [[PPR-ARXIV-2412.13178\|2412.13178]] | [shengyin1224/SafeAgentBench](https://github.com/shengyin1224/SafeAgentBench) | Safe task-planning benchmark for embodied LLM agents |
| **LIBERO-PRO** | [[PPR-ARXIV-2510.03827\|2510.03827]] | [Zxy-MLlab/LIBERO-PRO](https://github.com/Zxy-MLlab/LIBERO-PRO) | Anti-memorization VLA evaluation benchmark |
| **LIBERO-RECOVER** | [[PPR-DOI-CFEDB286429FF8CF\|2609.05178]] | [liulin815/LIBERO-Recovery](https://github.com/liulin815/LIBERO-Recovery) | Failure-recovery benchmark for robotic manipulation |
| **Behavior-Skill** | [[PPR-ARXIV-2608.30536\|2608.30536]] | [nubot-nudt/Behavior-Skill](https://github.com/nubot-nudt/Behavior-Skill) | Fine-grained long-horizon VLA policy benchmark |
| **FolDeX / Foldbench** | — | [midea-ai/Foldbench](https://github.com/midea-ai/Foldbench) | Physical-world deformable manipulation benchmark |
| **ANNIE** | [[PPR-ARXIV-2509.03383\|2509.03383]] | [RLCLab/Annie](https://github.com/RLCLab/Annie) | Embodied robot safety benchmark |
| **BadRobot** | [[PPR-ARXIV-2407.20242\|2407.20242]] | [Rookie143/BadRobot](https://github.com/Rookie143/BadRobot) | Physical-world embodied LLM agent jailbreak benchmark |
| **OpenGVL** | [[PPR-ARXIV-2509.17321\|2509.17321]] | [budzianowski/opengvl](https://github.com/budzianowski/opengvl) | Visual temporal progress evaluation benchmark |
| **Robot_World_Model Eval** | [[PPR-ARXIV-2609.02811\|2609.02811]] | [rdharini2001/Robot_World_Model](https://github.com/rdharini2001/Robot_World_Model) | Controlled world-model evaluation under closed-loop feedback |
| **FluxVLA Engine** | [[PPR-DOI-70ACA272FE314E94\|2609.17210]] | [FluxVLA/FluxVLA](https://github.com/FluxVLA/FluxVLA) | One-stop embodied VLA training & evaluation platform |

## Links & Artifacts

- Dec 14 Update Collection: [[papers/sweep-20261214-rl-envs-update/README|RL Environments, Evals & Tasks Dec 14 Update]]
- Base Sweep Collection: [[papers/sweep-20261213-rl-envs/README|RL Tasks, Environments, Verifiers & Benchmarks Sweep (2024–2026)]]
- Base Sweep Synthesis: [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]]
- Dec 14 Daily Digest Synthesis: [[SYN-ALL-TOPICS-ARXIV-DIGEST-20261214]]
- Coverage receipt: `generated/sweep-20261214-rl-envs-update-coverage.json`
- Machine-readable GitHub manifest: `generated/rl-envs-github-repos-20261214.json`
