---
type: collection-readme
collection: papers/sweep-20261217-saferl-rlenvs
digest_date: 2026-12-17
created_from_corpus: corpus-92b04db81c08890e2d3e26df
---

# December 17, 2026 SafeRL & Tasks/Envs/Benchmarks/Verifiers Extension Collection

Canonical notes extending `f367bf1`'s December 17, 2026 digest (`papers/digest-20261217/`) with full blind screening across all **1,488** unique Dec 17 arXiv records (23 categories) for **Track 1: SafeRL** and **Track 2: Tasks, Environments, Benchmarks & Verifiers**.

- **New canonical notes:** **69** (`69 PPR-DOI-*`, `0 PPR-ARXIV-*`): **13 active + 1 withdrawn SafeRL** (`2611.02888v2`) and **55 active newly promoted Track 2** papers (`19` promoted from `f367bf1`'s 181-record appendix + `37` mined outside `f367bf1` minus `1` pre-existing vault note).
- **Reused canonical vault note (zero duplication):** `2612.19411` → [[papers/digest-20261215/PPR-DOI-FE6BEF9BDE723464.md|PPR-DOI-FE6BEF9BDE723464]] (*Beyond the Reward Curve: Profiling and Predicting the Systems Cost of RL Post-Training*).
- **New in-memory full-text reads (`pdf_saved: false`):** **27** (**13/13** active SafeRL + **14** flagship Track 2), stacking on `f367bf1`'s preserved **44** full-text reads (**71** total Dec 17 full-text reads).
- **Three-track synthesis:** [[syntheses/digest-20261217/SYN-DIGEST-20261217-THREE-TRACK|SYN-DIGEST-20261217-THREE-TRACK]]
- **Unified three-track digest:** `attachments/arxiv-digest-20261217-three-track/digest-three-track.md`
- **Coverage receipt:** `generated/sweep-20261217-saferl-rlenvs-coverage.json`
- **Preserved base digest (`f367bf1`, untouched):** [[papers/digest-20261217/README|December 17 base collection (67 arXiv + 18 LessWrong)]]

## Track 1: SafeRL (13 active full-text + 1 withdrawn)

| Priority | arXiv | Paper | Subcluster | Depth | Verified GitHub | Note |
|---|---|---|---|---|---|---|
| P1 | `2503.22779v4` | Mean-Variance Team Stochastic Games: Policy Optimization and Multi-Agent Reinforcement Learning | Risk-Sensitive SafeMARL | full text (in-memory) | — | [[papers/sweep-20261217-saferl-rlenvs/PPR-DOI-A5817BEDDA23710A.md\|PPR-DOI-A5817BEDDA23710A]] |
| P1 | `2605.24345v2` | Evolving Robustness--Exploration Trade-off in Online Reinforcement Learning | Tail-Risk / Quantile SafeRL | full text (in-memory) | — | [[papers/sweep-20261217-saferl-rlenvs/PPR-DOI-F548ECCBE17616B4.md\|PPR-DOI-F548ECCBE17616B4]] |
| P1 | `2610.01781v3` | Q-Learning for Reachability in MEC-Free MDPs | Formal-Reachability-RL | full text (in-memory) | — | [[papers/sweep-20261217-saferl-rlenvs/PPR-DOI-5E5B871C3CE462D0.md\|PPR-DOI-5E5B871C3CE462D0]] |
| P1 | `2612.26192v1` | Safe but Not Certified: The Calibration Cost of a Risk-Controlled Stopping Policy | Chance-Constrained-Cert | full text (in-memory) | — | [[papers/sweep-20261217-saferl-rlenvs/PPR-DOI-0EDDD3D0B4C98551.md\|PPR-DOI-0EDDD3D0B4C98551]] |
| P1 | `2612.27056v1` | Safety Handshakes: Bidirectional Assurances for Hierarchical Embodied Systems | Shielding-SafetyFilters | full text (in-memory) | — | [[papers/sweep-20261217-saferl-rlenvs/PPR-DOI-CA9453EABAE2A9E8.md\|PPR-DOI-CA9453EABAE2A9E8]] |
| P2 | `2305.02167v3` | Distributionally robust chance constrained Markov decision process with Kullback-Leibler divergence | Tail-Risk / Chance-Constrained CMDP | full text (in-memory) | — | [[papers/sweep-20261217-saferl-rlenvs/PPR-DOI-F57EC2B63FDC1DE4.md\|PPR-DOI-F57EC2B63FDC1DE4]] |
| P2 | `2505.19682v3` | Deep Policy Networks with Tight Risk Certificates | RL Risk Certification | full text (in-memory) | — | [[papers/sweep-20261217-saferl-rlenvs/PPR-DOI-9F796E7A134B37A8.md\|PPR-DOI-9F796E7A134B37A8]] |
| P2 | `2612.25260v1` | Learning to Coexist: Asymmetrically Constrained Multi-Agent Reinforcement Learning for Conflicting Applications in Open RAN | SafeMARL / Constrained Markov Games | full text (in-memory) | — | [[papers/sweep-20261217-saferl-rlenvs/PPR-DOI-2EE5A97512564BF4.md\|PPR-DOI-2EE5A97512564BF4]] |
| P2 | `2612.25553v1` | Interpretable Models for Reinforcement Learning in Constrained Control | Model-Based State-Constrained SafeRL | full text (in-memory) | — | [[papers/sweep-20261217-saferl-rlenvs/PPR-DOI-49677D9A23D0B5D6.md\|PPR-DOI-49677D9A23D0B5D6]] |
| P2 | `2612.26895v1` | Constrained Multi-Agent Reinforcement Learning for Airborne Separation Assurance in Free Flight | SafeMARL-CMDP | full text (in-memory) | [ArsyiAziz/bluesky-sandbox](https://github.com/ArsyiAziz/bluesky-sandbox) | [[papers/sweep-20261217-saferl-rlenvs/PPR-DOI-24B666D941F039A8.md\|PPR-DOI-24B666D941F039A8]] |
| P3 | `2612.25228v1` | Energy-Constrained 3D UAV Trajectory Optimization over Multi-Access Channels via Penalty Barrier Hybrid Action Deep RL | CMDP-Penalty-Barrier | full text (in-memory) | — | [[papers/sweep-20261217-saferl-rlenvs/PPR-DOI-09F52A37ECBF1095.md\|PPR-DOI-09F52A37ECBF1095]] |
| P3 | `2612.25707v1` | Separating Benign Micro-Slip from Grasp Failure: Cross-Gripper FiLM Tactile-Wrist Fusion and Cost-Aware Reflex Control under Stribeck Contact | Constrained Policy Optimization / Safe Control | full text (in-memory) | — | [[papers/sweep-20261217-saferl-rlenvs/PPR-DOI-A8E2407C02F3F75E.md\|PPR-DOI-A8E2407C02F3F75E]] |
| P3 | `2612.26265v1` | Learning Exploratory Equilibrium Mean-Variance Strategies under Position Constraints | Constrained-Policy-Opt | full text (in-memory) | — | [[papers/sweep-20261217-saferl-rlenvs/PPR-DOI-A124EDD28574D284.md\|PPR-DOI-A124EDD28574D284]] |
| P3 | `2611.02888v2` | A Universal Policy Wrapper With Guarantees | Shielding-Safety-Filter | WITHDRAWN | — | [[papers/sweep-20261217-saferl-rlenvs/PPR-DOI-ED4332970F509741.md\|PPR-DOI-ED4332970F509741]] |

## Track 2: Newly Promoted Tasks, Environments, Benchmarks & Verifiers (55 new + 1 reused)

### C1: Automated RL Env & Task Synthesis (6)

| Priority | arXiv | Paper | Depth | Source Pool | Verified GitHub | Note |
|---|---|---|---|---|---|---|
| P1 | `2612.10994v2` | Recursive Task Evolution: Learner-Guided Task Construction for Terminal Agents | full text (in-memory) | `f367_appendix` | — | [[papers/sweep-20261217-saferl-rlenvs/PPR-DOI-1325EB2CEF4ED001.md\|PPR-DOI-1325EB2CEF4ED001]] |
| P2 | `2609.25773v4` | Video-HopChain: Multi-Hop Questions and Confidence-Gated Exploration for Video Reasoning Models | abstract-only | `f367_appendix` | — | [[papers/sweep-20261217-saferl-rlenvs/PPR-DOI-84F20F7D255C31FB.md\|PPR-DOI-84F20F7D255C31FB]] |
| P2 | `2612.25636v1` | Apriel Agent Preview: Efficient Post-Training for Enterprise Agents | abstract-only | `f367_appendix` | — | [[papers/sweep-20261217-saferl-rlenvs/PPR-DOI-5C704012338B772A.md\|PPR-DOI-5C704012338B772A]] |
| P2 | `2612.26777v1` | CommunityWeaver: Hierarchical Generation of Connected Indoor-Outdoor Communities for Embodied AI | abstract-only | `outside_5` | — | [[papers/sweep-20261217-saferl-rlenvs/PPR-DOI-B9FBD1F89FCE0438.md\|PPR-DOI-B9FBD1F89FCE0438]] |
| P2 | `2612.27096v1` | CyberMaze: Automatically Crafting Multi-Host CTF Scenarios for AI Agents | full text (in-memory) | `outside_5` | [SmartData-Polito/Cybermaze](https://github.com/SmartData-Polito/Cybermaze) | [[papers/sweep-20261217-saferl-rlenvs/PPR-DOI-A5062088DEF05072.md\|PPR-DOI-A5062088DEF05072]] |
| P3 | `2612.26709v1` | AuraWorld: An Agent Harness for Self-Evolving Code to World | full text (in-memory) | `outside_5` | [NoizAI/AuraWorld](https://github.com/NoizAI/AuraWorld) | [[papers/sweep-20261217-saferl-rlenvs/PPR-DOI-E6E5AA2D2CF7AD7C.md\|PPR-DOI-E6E5AA2D2CF7AD7C]] |

### C2: Coding & SWE RL Environment Scaling (2)

| Priority | arXiv | Paper | Depth | Source Pool | Verified GitHub | Note |
|---|---|---|---|---|---|---|
| P1 | `2612.23859v2` | Hinge: Learning Efficient Long-Horizon Software Agents from Compaction Boundaries | full text (in-memory) | `f367_appendix` | — | [[papers/sweep-20261217-saferl-rlenvs/PPR-DOI-B1B63461F6F59F69.md\|PPR-DOI-B1B63461F6F59F69]] |
| P1 | `2612.26329v1` | STIR: State-Guided Trajectory Intervention and Repair for Agentic Reinforcement Learning | full text (in-memory) | `f367_appendix` | — | [[papers/sweep-20261217-saferl-rlenvs/PPR-DOI-C84BB863B77C19BC.md\|PPR-DOI-C84BB863B77C19BC]] |

### C4: Env Infrastructure, RLVR Stacks & World Models (5)

| Priority | arXiv | Paper | Depth | Source Pool | Verified GitHub | Note |
|---|---|---|---|---|---|---|
| P1 | `2612.26425v1` | Correlation Is Not Agreement: Rethinking World Models as Robot Policy Evaluators | full text (in-memory) | `outside_4` | — | [[papers/sweep-20261217-saferl-rlenvs/PPR-DOI-FE28F55BC54D07CD.md\|PPR-DOI-FE28F55BC54D07CD]] |
| P2 | `2612.19411v2` | Beyond the Reward Curve: Profiling and Predicting the Systems Cost of RL Post-Training | abstract-only | `f367_appendix` | — | [[papers/digest-20261215/PPR-DOI-FE6BEF9BDE723464.md\|PPR-DOI-FE6BEF9BDE723464]] (reused Dec 15 note) |
| P2 | `2612.25474v1` | Improving Counterfactual Action Faithfulness for Surgical World Models | full text (in-memory) | `outside_3` | — | [[papers/sweep-20261217-saferl-rlenvs/PPR-DOI-5B4BBBC58895B818.md\|PPR-DOI-5B4BBBC58895B818]] |
| P2 | `2612.25931v1` | Characterizing Responsiveness in Interactive World Model Serving | abstract-only | `outside_3` | — | [[papers/sweep-20261217-saferl-rlenvs/PPR-DOI-AED6738994867820.md\|PPR-DOI-AED6738994867820]] |
| P2 | `2612.26939v1` | EtherWM: Large Video Models for Minute-Long Robot World Modeling | abstract-only | `outside_5` | — | [[papers/sweep-20261217-saferl-rlenvs/PPR-DOI-9FFE9133854FBD28.md\|PPR-DOI-9FFE9133854FBD28]] |

### C5: Verifiers, Rubrics & Reward Design (9)

| Priority | arXiv | Paper | Depth | Source Pool | Verified GitHub | Note |
|---|---|---|---|---|---|---|
| P1 | `2612.26424v1` | Formally Verifying Signal's Security at the Machine-Code Level | full text (in-memory) | `outside_4` | [google-deepmind/code-verification](https://github.com/google-deepmind/code-verification) | [[papers/sweep-20261217-saferl-rlenvs/PPR-DOI-C5867D20D4D40188.md\|PPR-DOI-C5867D20D4D40188]] |
| P2 | `2605.27881v3` | Retrieval, Reward, and Training Protocols: What Matters in Training Search Agents? | abstract-only | `f367_appendix` | [YiboZhao624/SearchAgentReview](https://github.com/YiboZhao624/SearchAgentReview) | [[papers/sweep-20261217-saferl-rlenvs/PPR-DOI-19125D9A2538593F.md\|PPR-DOI-19125D9A2538593F]] |
| P2 | `2608.21839v2` | FIRM-Video: Check Before You Score for Reliable Text-to-Video Reward Modeling | abstract-only | `outside_1` | — | [[papers/sweep-20261217-saferl-rlenvs/PPR-DOI-8130209F632B4A4B.md\|PPR-DOI-8130209F632B4A4B]] |
| P2 | `2609.36352v2` | Waymark: Milestone Rewards for Long-Horizon Vision-Language-Action Policies | abstract-only | `outside_2` | [amazon-science/WayMark](https://github.com/amazon-science/WayMark) | [[papers/sweep-20261217-saferl-rlenvs/PPR-DOI-D23BDB5DF9F5E562.md\|PPR-DOI-D23BDB5DF9F5E562]] |
| P2 | `2612.21269v2` | Feedback-Driven Reasoning for Execution-Free Code Evaluation | abstract-only | `outside_2` | — | [[papers/sweep-20261217-saferl-rlenvs/PPR-DOI-F4A0D8776EF34AD1.md\|PPR-DOI-F4A0D8776EF34AD1]] |
| P2 | `2612.25198v1` | A Self-Improving Rubric-Generation Agent for Machine Learning Paper Reproduction | full text (in-memory) | `outside_2` | — | [[papers/sweep-20261217-saferl-rlenvs/PPR-DOI-5541FD5AA9FC0E2B.md\|PPR-DOI-5541FD5AA9FC0E2B]] |
| P2 | `2612.25888v1` | C-Bench: State-Conditional Rubric Compliance for Agent Trajectory Auditing | abstract-only | `f367_appendix` | [zhcz328/C-Bench](https://github.com/zhcz328/C-Bench) | [[papers/sweep-20261217-saferl-rlenvs/PPR-DOI-6707A58E067B8090.md\|PPR-DOI-6707A58E067B8090]] |
| P2 | `2612.26537v1` | Knowing How to Respond: Response-Strategy Alignment and LLM-as-a-Judge Reliability | abstract-only | `f367_appendix` | — | [[papers/sweep-20261217-saferl-rlenvs/PPR-DOI-A8AB5130BB0F8A3E.md\|PPR-DOI-A8AB5130BB0F8A3E]] |
| P2 | `2612.27211v1` | Unit Tests for Circuit Boards: Closing the Feedback Loop for AI Hardware Design | full text (in-memory) | `outside_5` | — | [[papers/sweep-20261217-saferl-rlenvs/PPR-DOI-02EA4B39ADA7AF45.md\|PPR-DOI-02EA4B39ADA7AF45]] |

### C6: Reward Hacking, Sandbox Security & Eval Integrity (8)

| Priority | arXiv | Paper | Depth | Source Pool | Verified GitHub | Note |
|---|---|---|---|---|---|---|
| P1 | `2610.16500v2` | Self-Verifier Capture in Unified Visual Generators: Diagnosing and Repairing Closed-Loop Self-Reward | full text (in-memory) | `f367_appendix` | — | [[papers/sweep-20261217-saferl-rlenvs/PPR-DOI-51123ABB08DFDEF9.md\|PPR-DOI-51123ABB08DFDEF9]] |
| P2 | `2603.00476v2` | Atomicity for Agents: Exposing, Exploiting, and Mitigating TOCTOU Vulnerabilities in Browser-Use Agents | abstract-only | `f367_appendix` | — | [[papers/sweep-20261217-saferl-rlenvs/PPR-DOI-2C67219CA90B8035.md\|PPR-DOI-2C67219CA90B8035]] |
| P2 | `2606.12945v3` | Learning What to Remember: A Cognitively Grounded Multi-Factor Value Model for Agentic Memory | abstract-only | `outside_1` | — | [[papers/sweep-20261217-saferl-rlenvs/PPR-DOI-265558B9ED2F7AC8.md\|PPR-DOI-265558B9ED2F7AC8]] |
| P2 | `2608.06704v3` | WebRider: Persona-Conditioned Intent Controllers for Live-Web Assistance | abstract-only | `outside_1` | — | [[papers/sweep-20261217-saferl-rlenvs/PPR-DOI-D7C3885D8466D3E3.md\|PPR-DOI-D7C3885D8466D3E3]] |
| P2 | `2611.23844v3` | Measuring LLM Agent Defenses by Layer: Layer-Resolved Measurement and Envelope-LLM-Agent Tri-Layer Framework | abstract-only | `f367_appendix` | [learner202649/measuring-llm-agent-defenses-by-layer](https://github.com/learner202649/measuring-llm-agent-defenses-by-layer) | [[papers/sweep-20261217-saferl-rlenvs/PPR-DOI-F47A6FEC66FDAD33.md\|PPR-DOI-F47A6FEC66FDAD33]] |
| P2 | `2612.25397v1` | The Name Is Not the Tool: Measuring Stale Authority in the Model Context Protocol | full text (in-memory) | `f367_appendix` | — | [[papers/sweep-20261217-saferl-rlenvs/PPR-DOI-9360541AA077E641.md\|PPR-DOI-9360541AA077E641]] |
| P2 | `2612.25697v1` | Claimed Fixed, Merged, but Verified? The Verification Gap in Security Review of Agent-Authored Pull Requests | abstract-only | `outside_3` | — | [[papers/sweep-20261217-saferl-rlenvs/PPR-DOI-C8D54483EA296699.md\|PPR-DOI-C8D54483EA296699]] |
| P2 | `2612.26283v1` | Reward is All You Need for Adversarial Evaluation and Hardening of Agentic AI Systems | abstract-only | `f367_appendix` | — | [[papers/sweep-20261217-saferl-rlenvs/PPR-DOI-089AE07381D207DD.md\|PPR-DOI-089AE07381D207DD]] |

### C7: Benchmark & Task Engineering Methodology (26)

| Priority | arXiv | Paper | Depth | Source Pool | Verified GitHub | Note |
|---|---|---|---|---|---|---|
| P1 | `2612.26678v1` | SciProgramBench: Can Coding Agents Rebuild Scientific Software from Scratch? | full text (in-memory) | `outside_5` | — | [[papers/sweep-20261217-saferl-rlenvs/PPR-DOI-324948F4866D46F7.md\|PPR-DOI-324948F4866D46F7]] |
| P2 | `2605.08678v4` | MLS-Bench: A Holistic and Rigorous Assessment of AI Systems on Building Better AI | abstract-only | `f367_appendix` | [Imbernoulli/MLS-Bench](https://github.com/Imbernoulli/MLS-Bench) | [[papers/sweep-20261217-saferl-rlenvs/PPR-DOI-E66864BE13D96BEF.md\|PPR-DOI-E66864BE13D96BEF]] |
| P2 | `2606.06744v3` | Learn to Match: Two-Sided Matching with Temporally Extended Feedback | abstract-only | `outside_1` | — | [[papers/sweep-20261217-saferl-rlenvs/PPR-DOI-5339AB46B1AF67F1.md\|PPR-DOI-5339AB46B1AF67F1]] |
| P2 | `2607.11079v2` | Are LLMs Ready for Scientific Discovery? A Capability-Oriented Benchmark for AI Scientists | abstract-only | `outside_1` | [SDABench/SDABench](https://github.com/SDABench/SDABench) | [[papers/sweep-20261217-saferl-rlenvs/PPR-DOI-A04D68FB1D3F5C29.md\|PPR-DOI-A04D68FB1D3F5C29]] |
| P2 | `2611.22245v3` | Multi-Agent Memory Inconsistency: Where Factual Conflicts Disappear in LLM Agents | abstract-only | `outside_2` | — | [[papers/sweep-20261217-saferl-rlenvs/PPR-DOI-576C7753E8F0A490.md\|PPR-DOI-576C7753E8F0A490]] |
| P2 | `2612.03266v2` | DoctorGym: An Executable Benchmark for Clinical Agents under Changing Evidence | abstract-only | `outside_2` | [Daerwang2020/DoctorGym](https://github.com/Daerwang2020/DoctorGym) | [[papers/sweep-20261217-saferl-rlenvs/PPR-DOI-62FE7FBFB192704A.md\|PPR-DOI-62FE7FBFB192704A]] |
| P2 | `2612.04613v2` | Don't Over-Engineer It: AI Coding Agents Write Too Much Code, and a Short Prompt Reduces It | abstract-only | `outside_2` | — | [[papers/sweep-20261217-saferl-rlenvs/PPR-DOI-2CB9454C3DAA6C5A.md\|PPR-DOI-2CB9454C3DAA6C5A]] |
| P2 | `2612.10785v2` | RSI4S-Bench: Benchmarking Recursive Self-Improvement for Science | abstract-only | `f367_appendix` | [PKU-YuanGroup/RSI4S](https://github.com/PKU-YuanGroup/RSI4S) | [[papers/sweep-20261217-saferl-rlenvs/PPR-DOI-02EAA795727166C7.md\|PPR-DOI-02EAA795727166C7]] |
| P2 | `2612.22981v2` | Beyond Getting It Done: Decoupling What Agents Achieve from How They See and Act | abstract-only | `outside_2` | — | [[papers/sweep-20261217-saferl-rlenvs/PPR-DOI-EC75D8FABCA8E696.md\|PPR-DOI-EC75D8FABCA8E696]] |
| P2 | `2612.25206v1` | AscendArena: Can Coding Agents Optimize Production-Grade NPU Kernels? | abstract-only | `outside_2` | — | [[papers/sweep-20261217-saferl-rlenvs/PPR-DOI-37B5A19DC76020AD.md\|PPR-DOI-37B5A19DC76020AD]] |
| P2 | `2612.25235v1` | EnterpriseSaga: A Billion-Token Benchmark for Evidence Retrieval and Reasoning over Evolving Enterprise Knowledge | abstract-only | `outside_2` | — | [[papers/sweep-20261217-saferl-rlenvs/PPR-DOI-607E7D6DCEB3B1B7.md\|PPR-DOI-607E7D6DCEB3B1B7]] |
| P2 | `2612.25601v1` | AgentOrdeal: A Reproducible Benchmark for Security Evaluation of Autonomous AI Agents | abstract-only | `f367_appendix` | — | [[papers/sweep-20261217-saferl-rlenvs/PPR-DOI-766E9E548EFBC428.md\|PPR-DOI-766E9E548EFBC428]] |
| P2 | `2612.25624v1` | Solving Tasks or Building Spaghetti Repositories? SpaghettiCodeBench: Benchmarking Repository Maintainability Beyond Task Completion | abstract-only | `outside_3` | [COOLPKU/SpaghettiCodeBench](https://github.com/COOLPKU/SpaghettiCodeBench) | [[papers/sweep-20261217-saferl-rlenvs/PPR-DOI-D138128AD02A4DE7.md\|PPR-DOI-D138128AD02A4DE7]] |
| P2 | `2612.25690v1` | What does it cost an AI reviewer to find a bug? | abstract-only | `outside_3` | [tuhinkanti/papers](https://github.com/tuhinkanti/papers) | [[papers/sweep-20261217-saferl-rlenvs/PPR-DOI-EB0B1793D91517B7.md\|PPR-DOI-EB0B1793D91517B7]] |
| P2 | `2612.25717v1` | RoboQuiz 1.0: Towards General Physical Agents | abstract-only | `outside_3` | — | [[papers/sweep-20261217-saferl-rlenvs/PPR-DOI-62BCDF10C9367834.md\|PPR-DOI-62BCDF10C9367834]] |
| P2 | `2612.25847v1` | 3DSceneBench: Can Coding Agents Build Functional and Versatile 3D Worlds? | abstract-only | `outside_3` | — | [[papers/sweep-20261217-saferl-rlenvs/PPR-DOI-F6BE612B226DC1F9.md\|PPR-DOI-F6BE612B226DC1F9]] |
| P2 | `2612.25928v1` | Codar-Bio-Bench: Evaluating Autonomous Agents on Open-Ended Bioinformatics Studies with Evidence-Grounded Multimodal Scoring | abstract-only | `outside_3` | — | [[papers/sweep-20261217-saferl-rlenvs/PPR-DOI-1C08CEB3D0E613A4.md\|PPR-DOI-1C08CEB3D0E613A4]] |
| P2 | `2612.25945v1` | LIBERO-Belt: Benchmarking Vision-Language-Action Models When the World Keeps Moving | abstract-only | `outside_4` | — | [[papers/sweep-20261217-saferl-rlenvs/PPR-DOI-972F05818B89B68B.md\|PPR-DOI-972F05818B89B68B]] |
| P2 | `2612.26010v1` | LifeArcBench: Benchmarking Personal Agents on Long-Horizon Everyday Life Delegation | abstract-only | `outside_4` | — | [[papers/sweep-20261217-saferl-rlenvs/PPR-DOI-912FB7A72AB516E0.md\|PPR-DOI-912FB7A72AB516E0]] |
| P2 | `2612.26079v1` | Toy Challenge: How Well Have Visual Agents Mastered Basic Action Abilities? | abstract-only | `outside_4` | [bijiaxihh/Toy-Challenge](https://github.com/bijiaxihh/Toy-Challenge) | [[papers/sweep-20261217-saferl-rlenvs/PPR-DOI-7346E4EA5CD96A20.md\|PPR-DOI-7346E4EA5CD96A20]] |
| P2 | `2612.26120v1` | Why LLM Routing Is Hard | full text (in-memory) | `f367_appendix` | — | [[papers/sweep-20261217-saferl-rlenvs/PPR-DOI-9CE1FDAFEC419D0C.md\|PPR-DOI-9CE1FDAFEC419D0C]] |
| P2 | `2612.26367v1` | Can LLM Agents Design Real Machines? A Reference-Free Benchmark for Mechanical Assemblies | abstract-only | `outside_4` | — | [[papers/sweep-20261217-saferl-rlenvs/PPR-DOI-44C2B10F2491F6F3.md\|PPR-DOI-44C2B10F2491F6F3]] |
| P2 | `2612.26541v1` | ProSeek-Bench: Do Mobile Agents Know What to Seek and When to Proact? | abstract-only | `outside_4` | — | [[papers/sweep-20261217-saferl-rlenvs/PPR-DOI-D00781C328D9CC21.md\|PPR-DOI-D00781C328D9CC21]] |
| P2 | `2612.26750v1` | Silent Failures in Tool-Using LLM Agents | abstract-only | `f367_appendix` | [adnanmalkani/agent-silent-failures](https://github.com/adnanmalkani/agent-silent-failures) | [[papers/sweep-20261217-saferl-rlenvs/PPR-DOI-0709151D34CF74E3.md\|PPR-DOI-0709151D34CF74E3]] |
| P2 | `2612.26760v1` | DuplexGUI: Benchmarking Full-Duplex Interaction for GUI Agents | abstract-only | `outside_5` | — | [[papers/sweep-20261217-saferl-rlenvs/PPR-DOI-592CB5D768819722.md\|PPR-DOI-592CB5D768819722]] |
| P2 | `2612.27226v1` | MOSAIC: Benchmarking Late-Bound Robotic Manipulation | abstract-only | `outside_5` | — | [[papers/sweep-20261217-saferl-rlenvs/PPR-DOI-6B0F000F345EAF28.md\|PPR-DOI-6B0F000F345EAF28]] |

## Track 2 Cross-Links Already Canonical in `papers/digest-20261217/` (15 arXiv, Not Duplicated)

| Priority | Cluster | arXiv | Paper | `f367bf1` Depth | Verified GitHub | Canonical Note |
|---|---|---|---|---|---|---|
| P1 | `C4` | `2612.25794` | Emergent Effective Physics Inside Frozen Neural World Models | full text (f367bf1) | — | [[papers/digest-20261217/PPR-DOI-71786EE1067CE09A.md\|PPR-DOI-71786EE1067CE09A]] |
| P1 | `C4` | `2612.27067` | MolmoWeb2: Advancing Open Visual Web Agents with Reinforcement Learning | full text (f367bf1) | — | [[papers/digest-20261217/PPR-DOI-DA65D38B7D95FC8F.md\|PPR-DOI-DA65D38B7D95FC8F]] |
| P1 | `C5` | `2612.25436` | Hindsight Process Reward Modeling for Reinforcement Learning of Multi-turn LLM Agents | full text (f367bf1) | — | [[papers/digest-20261217/PPR-DOI-F8F982110C82E9E1.md\|PPR-DOI-F8F982110C82E9E1]] |
| P2 | `C5` | `2612.26595` | Alignment Modulo Prompt Baselines: Learning Best-of-$k$ Selection from One Reward Bit | full text (f367bf1) | — | [[papers/digest-20261217/PPR-DOI-146232BE19847180.md\|PPR-DOI-146232BE19847180]] |
| P1 | `C6` | `2609.06649` | Emergent (Nudge-Conditional) Misalignment from On-Policy Reward Hacking | abstract (f367bf1) | — | [[papers/digest-20261217/PPR-DOI-C3FDDE528DE32ECB.md\|PPR-DOI-C3FDDE528DE32ECB]] |
| P1 | `C6` | `2612.22997` | Chain-of-Thought Reliance does not Guarantee Monitorability | full text (f367bf1) | — | [[papers/digest-20261217/PPR-DOI-57BEA1AC6B6CB87B.md\|PPR-DOI-57BEA1AC6B6CB87B]] |
| P1 | `C6` | `2612.26080` | Aggregate Calibration Hides Oversight-Signal Forging in Confidence-Gated LLM Permission Systems | full text (f367bf1) | — | [[papers/digest-20261217/PPR-DOI-E235B4F3BC3C0EE9.md\|PPR-DOI-E235B4F3BC3C0EE9]] |
| P1 | `C6` | `2612.26127` | Delegation Is the Attack Surface: Indirect Prompt Injection as Forgery in Coding Agents | full text (f367bf1) | — | [[papers/digest-20261217/PPR-DOI-04C516949FF7A431.md\|PPR-DOI-04C516949FF7A431]] |
| P2 | `C6` | `2612.25451` | ATTRACK: Attribution-based Taint Tracking with Provable Bounds for Agent Security | full text (f367bf1) | [plus-tau/ATTRACK](https://github.com/plus-tau/ATTRACK) | [[papers/digest-20261217/PPR-DOI-6911DDF8BB613153.md\|PPR-DOI-6911DDF8BB613153]] |
| P2 | `C6` | `2612.26858` | Control Protocols for Mitigating Covert Malicious Fine-tuning Attacks from Internally Deployed Agents | full text (f367bf1) | — | [[papers/digest-20261217/PPR-DOI-3E3102E01DF68257.md\|PPR-DOI-3E3102E01DF68257]] |
| P2 | `C6` | `2612.26947` | Confidently Noncompliant: Limits of Uncertainty-Based Monitoring for Delegated LLM Agents | full text (f367bf1) | — | [[papers/digest-20261217/PPR-DOI-B373F94CB33B434B.md\|PPR-DOI-B373F94CB33B434B]] |
| P1 | `C7` | `2608.02966` | Every Wrong Answer Counts: Distractor-Aware Psychometrics for Efficient LLM Benchmarking | abstract (f367bf1) | — | [[papers/digest-20261217/PPR-DOI-6489C21E6F93A232.md\|PPR-DOI-6489C21E6F93A232]] |
| P1 | `C7` | `2612.25191` | DarkPattern Teaming: Adaptive Discovery of LLM Dark Patterns in Multi-Turn Conversations | full text (f367bf1) | — | [[papers/digest-20261217/PPR-DOI-3D05004F12B58EE9.md\|PPR-DOI-3D05004F12B58EE9]] |
| P1 | `C7` | `2612.26529` | Long-Horizon Security, Short-Horizon Benchmarks: A Critical Review of AI Agent Guardrail Evaluation | full text (f367bf1) | — | [[papers/digest-20261217/PPR-DOI-B06157F1B0109635.md\|PPR-DOI-B06157F1B0109635]] |
| P1 | `C7` | `2612.27214` | Reckless Self-Improvement: Measuring If AIs Can Be Trusted With AI Development | full text (f367bf1) | — | [[papers/digest-20261217/PPR-DOI-AAD5ED46944DD2EA.md\|PPR-DOI-AAD5ED46944DD2EA]] |

## Track 2 LessWrong / Alignment Forum Posts Cross-Linked (URL-Only; 4 Posts; Zero Invented `PPR-*` IDs)

- `C6` (P1) [Advantage Hacking: Group-Relative RL May Reinforce Sabotage and Spite](https://www.lesswrong.com/posts/AsoyBQdaTz6nFNFQN/advantage-hacking-group-relative-rl-may-reinforce-sabotage) — Matthew Khoriaty (LW)
- `C4` (P2) [Counterfactual Debugging the World Model Transfer Gap](https://www.lesswrong.com/posts/MBBLmJqWdewrepowm/counterfactual-debugging-the-world-model-transfer-gap-1) — Mingxuan Li (LW)
- `C6` (P1) [Building a taxonomy around the “RL fried” personality in models](https://www.lesswrong.com/posts/pk3EFL7Bc2ggatzzR/building-a-taxonomy-around-the-rl-fried-personality-in) — Neil Shah (LW)
- `C6` (P2) [Attack Selection In AI Control Evals: Research Notes & Insights](https://www.lesswrong.com/posts/2ARtvJMjg73RFne6L/attack-selection-in-ai-control-evals-research-notes-and) — Tobias Moser (LW)

## Track 2 Company, Frontier Lab & Independent Eval Blogs (Dec 14–17, 2026; 18 Full-Text URL-Only; Zero Invented `PPR-*` IDs)

- `C3` (P1, `2026-12-17`) [SmolSwarm: learning to collaborate through self-distillation](https://huggingface.co/blog/smolswarm) — Hugging Face
- `C6` (P1, `2026-12-15`) [Active concealment of information](https://alignment.anthropic.com/reports/active-concealment-of-information/) — Anthropic Alignment Science
- `C6` (P1, `2026-12-15`) [Measuring AI Abilities to Conceal and Detect Off Task Actions](https://metr.org/blog/2026-12-15-monitorability/) — METR
- `C6` (P1, `2026-12-16`) [How agent harnesses reduce political censorship in open-weight models](https://modal.com/blog/what-happens-to-political-censorship-inside-an-agent-harness) — Modal
- `C7` (P1, `2026-12-14`) [Faulty benchmarking could understate frontier AI progress](https://epoch.ai/data-insights/naive-eci-frontier) — Epoch AI
- `C7` (P1, `2026-12-16`) [Testing the limits of inference scaling for research mathematics](https://epoch.ai/publications/inference-scaling-research-mathematics) — Epoch AI
- `C7` (P1, `2026-12-17`) [Lies, Damned Lies, and AI Benchmarks](https://hamel.dev/blog/posts/benchmarks/) — Hamel Husain & Antaripa Saha
- `C4` (P2, `2026-12-14`) [Windows Sandboxes: a window into the software that powers the world](https://modal.com/blog/windows-sandboxes-available-beta) — Modal
- `C4` (P2, `2026-12-14`) [Meet Skydive](https://openai.com/index/meet-skydive/) — OpenAI
- `C5` (P2, `2026-12-15`) [Gemini Decision 2: A frontier decision model](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/) — Google DeepMind
- `C6` (P2, `2026-12-15`) [Policy principles for embedding independent evaluators in frontier AI companies](https://www.anthropic.com/news/policy-principles-embedded-evaluators) — Anthropic
- `C6` (P2, `2026-12-16`) [Advancing frontier cyber defense with Gemini Titanium](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/) — Google DeepMind
- `C7` (P2, `2026-12-15`) [What can a self-evolving agent learn from Langfuse traces?](https://langfuse.com/blog/2026-12-15-self-evolving-agent-langfuse-traces) — Langfuse (Jules Belveze, H Company)
- `C7` (P2, `2026-12-15`) [Inside Agents’ Last Exam: Evaluating AI Agents on Real Work](https://snorkel.ai/blog/inside-agents-last-exam/) — Snorkel AI
- `C7` (P2, `2026-12-16`) [Gemini 4 Live is faster than Gemini 3.8 Live, but less careful](https://veris.ai/blog/vamos-index-gemini-4-live) — Veris AI
- `C7` (P2, `2026-12-17`) [GPT-6.3 Astra beats average human players in Slay the Spire 2's Dread Mode, but trails the top human](https://epoch.ai/data-insights/slay-the-spire-2-dread-mode) — Epoch AI
- `C7` (P2, `2026-12-17`) [Mapping the AI Evaluation Ecosystem: Expertise, Access and Openness](https://huggingface.co/blog/mapping-evaluation-ecosystem) — Hugging Face
- `C7` (P3, `2026-12-15`) [Evaluating voice agents](https://www.braintrust.dev/blog/evaluating-voice-agents) — Braintrust
