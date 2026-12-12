---
type: synthesis
status: retrieved-evidence-pattern
question: "Which scholarly works are directly named or linked by the robot-safety plan, what role does that plan assign them, and which are canonicalizable under the vault's arXiv/DOI identity rules?"
created_from_corpus: corpus-7ca780b83ff718e813410163
experiment_sources: ["/Users/jonathangorbachev/dev/9d-robot-safety/PLAN.md"]
eligibility_rule: "Include every scholarly work directly named with a primary link or stable identifier in the source plan, plus the paper identity directly resolved from a cited project page; do not recursively ingest references inside those papers; separate standards, software, company blogs, and the first-party essay."
direct_studies: []
indirect_studies: []
excluded_studies: []
candidate_studies: ["PPR-ARXIV-1606.06565", "PPR-ARXIV-1711.09883", "PPR-ARXIV-1908.04734", "PPR-ARXIV-1912.01217", "PPR-ARXIV-2210.10760", "PPR-ARXIV-2310.12567", "PPR-ARXIV-2404.16879", "PPR-DOI-66EDAFF3542DDB36", "PPR-ARXIV-2411.11683", "PPR-ARXIV-2508.06426", "PPR-ARXIV-2510.09269", "PPR-ARXIV-2510.10932", "PPR-ARXIV-2511.12149", "PPR-ARXIV-2511.20992", "PPR-ARXIV-2602.09987", "PPR-ARXIV-2606.09499", "PPR-ARXIV-2607.04146", "PPR-ARXIV-2502.08623", "PPR-ARXIV-2503.03707", "PPR-ARXIV-2505.09603", "PPR-ARXIV-2505.22626", "PPR-ARXIV-2506.19121", "PPR-ARXIV-2507.09424", "PPR-ARXIV-2603.09056", "PPR-ARXIV-2604.04892", "PPR-ARXIV-2605.15675", "PPR-ARXIV-2606.05588", "PPR-ARXIV-2606.16208", "PPR-ARXIV-2607.06442", "PPR-ARXIV-2206.09682", "PPR-ARXIV-2407.20242", "PPR-ARXIV-2410.04640", "PPR-ARXIV-2410.13691", "PPR-ARXIV-2412.13178", "PPR-ARXIV-2503.03480", "PPR-ARXIV-2503.08558", "PPR-ARXIV-2506.14697", "PPR-ARXIV-2509.03383", "PPR-ARXIV-2604.22591", "PPR-ARXIV-2604.23775", "PPR-ARXIV-2605.02900", "PPR-ARXIV-2108.03298", "PPR-ARXIV-2109.12674", "PPR-ARXIV-2306.03310", "PPR-ARXIV-2310.08864", "PPR-ARXIV-2403.09227", "PPR-ARXIV-2405.12213", "PPR-ARXIV-2406.09246", "PPR-ARXIV-2411.01813", "PPR-ARXIV-2503.14734", "PPR-ARXIV-2607.09776", "PPR-ARXIV-2608.21204", "PPR-ARXIV-2105.14111", "PPR-ARXIV-2210.01790", "PPR-ARXIV-2401.05566", "PPR-ARXIV-2502.05475", "PPR-DOI-47951A6DB8ABDB9E", "PPR-ARXIV-2507.14805", "PPR-ARXIV-2510.11288", "PPR-ARXIV-2608.11025"]
canonical_paper_count: 60
new_canonical_paper_count: 50
reused_canonical_paper_count: 10
unresolved_url_paper_count: 2
source_plan_sha256: "6d07d6f7dcda8ee0e0967231a9017e1e0c5756f578a9844a0a1bea42a5bce99b"
tags: [synthesis, robot-safety, harm-attribution, literature-map]
---

# Robot Safety and Harm Attribution Literature from the 2026-09-03 Plan

## Decision

This note is an organized **retrieved evidence pattern**, not a literature consensus or a claim audit. It captures all scholarly works directly named with a stable paper link/identifier in the apparent source plan, resolves paper identities behind cited project pages, deduplicates repeated links, and separates non-paper artifacts. The resulting inventory contains **60 canonical paper identities**—**50 newly created notes** and **10 reused notes**—plus **two genuine URL-only manuscripts** that remain unresolved because current vault governance requires an arXiv or DOI identity.

The requested path `/Users/jonathangorbachev/dev/9d-robot-learning/PLAN.md` did not exist. The only matching root-level robot-project plan was `/Users/jonathangorbachev/dev/9d-robot-safety/PLAN.md`; that 439-line file is the source used here. It is not listed in `config/sources.json`, so it is bound directly by path and SHA-256 rather than represented as a source inside the frozen corpus snapshot.

## Target proposition

- **System/population:** learned embodied robot policies and VLAs, with disembodied alignment work retained only as an analogue.
- **Intervention:** training-time poisoning, demonstration insertion/removal/editing, in-context experience, fleet/self-improvement data, and crossed data × learner changes.
- **Comparator:** clean or matched data, random-removal placebos, unchanged learners, and conventional safety/curation baselines.
- **Outcomes:** harm or attack-success rate jointly with task success, persistence, breadth/transfer, removability, attribution accuracy, interaction effects, and calibrated abstention.
- **Conditions:** the source plan's safe, simulated proxy setting and its stated containment rules.
- **Exclusions:** shared topic words do not establish comparability; project pages, repositories, standards, and company claims are not independent paper evidence.

## Retrieval coverage and provenance

- Apparent source: `/Users/jonathangorbachev/dev/9d-robot-safety/PLAN.md`
- Newline-inclusive source SHA-256: `6d07d6f7dcda8ee0e0967231a9017e1e0c5756f578a9844a0a1bea42a5bce99b`
- Source size: 439 lines and 80,206 bytes.
- Markdown link occurrences: 255.
- Direct arXiv URL identities: 50; one additional bare arXiv identity (RoboPAIR); eight additional paper identities resolved from cited project pages.
- Official arXiv API resolution: 59/59 identities returned; no missing or withdrawn records.
- DOI merges: Emergent Misalignment uses DOI-preferred identity [[PPR-DOI-47951A6DB8ABDB9E]]; the CACM shields article uses [[PPR-DOI-66EDAFF3542DDB36]].
- Exact-ID source FTS against `corpus-7ca780b83ff718e813410163`: 26 records surfaced across three grouped queries, covering 12/59 arXiv identities in returned snippets.
- Frozen candidate ledger: 18/59 arXiv identities present; 41/59 absent from that 2026-09-01 candidate cut.
- Canonical vault status before this curation: 10 present, 50 missing, zero identity collisions.
- Evidence depth: canonical notes contain primary metadata and author abstracts only unless an older note explicitly says otherwise. No new atomic external claim notes were created.

## Canonical papers by scientific role

### Foundations, specification, and safe reinforcement learning

| Paper | Canonical identity | Plan lines | Vault action |
|---|---|---:|---|
| [[PPR-ARXIV-1606.06565|Concrete Problems in AI Safety]] | arXiv `1606.06565v2` | 64, 417 | new |
| [[PPR-ARXIV-1711.09883|AI Safety Gridworlds]] | arXiv `1711.09883v2` | 65, 74, 242, 416 | new |
| [[PPR-ARXIV-1908.04734|Reward Tampering Problems and Solutions in Reinforcement Learning: A Causal Influence Diagram Perspective]] | arXiv `1908.04734v5` | 43, 66, 360 | new |
| [[PPR-ARXIV-1912.01217|SafeLife 1.0: Exploring Side Effects in Complex Environments]] | arXiv `1912.01217v2` | 68, 242 | new |
| [[PPR-ARXIV-2210.10760|Scaling Laws for Reward Model Overoptimization]] | arXiv `2210.10760v1` | 43, 69, 360 | new |
| [[PPR-ARXIV-2310.12567|Safety-Gymnasium: A Unified Safe Reinforcement Learning Benchmark]] | arXiv `2310.12567v3` | 70, 335, 372 | new |
| [[PPR-ARXIV-2404.16879|Learning Control Barrier Functions and their application in Reinforcement Learning: A Survey]] | arXiv `2404.16879v1` | 71, 364 | new |
| [[PPR-DOI-66EDAFF3542DDB36|Shields for Safe Reinforcement Learning]] | DOI `10.1145/3715958` | 72, 364 | new |

### Implantation, backdoors, poisoning, and shortcut behavior

| Paper | Canonical identity | Plan lines | Vault action |
|---|---|---:|---|
| [[PPR-ARXIV-2411.11683|Robot Collapse: Supply Chain Backdoor Attacks Against VLM-based Robotic Manipulation]] | arXiv `2411.11683v7` | 120, 439 | new |
| [[PPR-ARXIV-2508.06426|Shortcut Learning in Generalist Robot Policies: The Role of Dataset Diversity and Fragmentation]] | arXiv `2508.06426v1` | 81, 283, 315, 409 | new |
| [[PPR-ARXIV-2510.09269|Goal-oriented Backdoor Attack against Vision-Language-Action Models via Physical Objects]] | arXiv `2510.09269v1` | 15, 41, 83, 204, 226, 269, 316, 326, 400 | new |
| [[PPR-ARXIV-2510.10932|DropVLA: An Action-Level Backdoor Attack on Vision-Language-Action Models]] | arXiv `2510.10932v4` | 14, 41, 84, 129, 177, 204, 226, 240, 261, 270, 338, 391 | new |
| [[PPR-ARXIV-2511.12149|AttackVLA: Benchmarking Adversarial and Backdoor Attacks on Vision-Language-Action Models]] | arXiv `2511.12149v1` | 85 | new |
| [[PPR-ARXIV-2511.20992|Dataset Poisoning Attacks on Behavioral Cloning Policies]] | arXiv `2511.20992v2` | 82 | new |
| [[PPR-ARXIV-2602.09987|Infusion: Shaping Model Behavior by Editing Training Data via Influence Functions]] | arXiv `2602.09987v5` | 17, 111, 263, 284, 394 | new |
| [[PPR-ARXIV-2606.09499|Targeting World Models to Compromise Robot Learning Pipelines]] | arXiv `2606.09499v1` | 87, 337 | new |
| [[PPR-ARXIV-2607.04146|!Imperio, smolVLA: The Implications of Data Poisoning on Open Source Robotics]] | arXiv `2607.04146v1` | 16, 86, 129, 204, 261, 338, 401 | new |

### Data attribution, valuation, and demonstration curation

| Paper | Canonical identity | Plan lines | Vault action |
|---|---|---:|---|
| [[PPR-ARXIV-2502.08623|Robot Data Curation with Mutual Information Estimators]] | arXiv `2502.08623v3` | 98, 376 | new |
| [[PPR-ARXIV-2503.03707|Curating Demonstrations using Online Experience]] | arXiv `2503.03707v2` | 99, 376 | reused |
| [[PPR-ARXIV-2505.09603|DataMIL: Selecting Data for Robot Imitation Learning with Datamodels]] | arXiv `2505.09603v2` | 100 | reused |
| [[PPR-ARXIV-2505.22626|SCIZOR: A Self-Supervised Approach to Data Curation for Large-Scale Imitation Learning]] | arXiv `2505.22626v2` | 102, 376 | new |
| [[PPR-ARXIV-2506.19121|CUPID: Curating Data your Robot Loves with Influence Functions]] | arXiv `2506.19121v2` | 101, 207, 375, 390 | reused |
| [[PPR-ARXIV-2507.09424|DATE-LM: Benchmarking Data Attribution Evaluation for Large Language Models]] | arXiv `2507.09424v2` | 112, 344 | reused |
| [[PPR-ARXIV-2603.09056|Quality over Quantity: Demonstration Curation via Influence Functions for Data-Centric Robot Learning]] | arXiv `2603.09056v1` | 103, 376 | reused |
| [[PPR-ARXIV-2604.04892|Data Attribution in Adaptive Learning]] | arXiv `2604.04892v1` | 27, 110, 185, 210, 362, 393 | new |
| [[PPR-ARXIV-2605.15675|Interaction-Aware Influence Functions for Group Attribution]] | arXiv `2605.15675v1` | 109, 208, 230, 299, 344, 375, 404 | reused |
| [[PPR-ARXIV-2606.05588|Auditing Demonstration Curation Metrics: Action-Only Scorers Fail on the Structural Defects That Degrade Imitation Policies]] | arXiv `2606.05588v1` | 25, 88, 173, 204, 241, 308, 344, 376, 389, 429 | reused |
| [[PPR-ARXIV-2606.16208|ATHENA: Accelerated Multi-Task Heterogeneous Influence Functions for Robot Data Curation]] | arXiv `2606.16208v1` | 104, 335 | reused |
| [[PPR-ARXIV-2607.06442|SIEVE: Structure-Aware Data Selection for Imitation Learning with VLA Models]] | arXiv `2607.06442v1` | 105, 376 | reused |

### Embodied safety benchmarks, red teaming, evaluators, and runtime monitors

| Paper | Canonical identity | Plan lines | Vault action |
|---|---|---:|---|
| [[PPR-ARXIV-2206.09682|SafeBench: A Benchmarking Platform for Safety Evaluation of Autonomous Vehicles]] | arXiv `2206.09682v4` | 187, 423 | new |
| [[PPR-ARXIV-2407.20242|BadRobot: Jailbreaking Embodied LLM Agents in the Physical World]] | arXiv `2407.20242v5` | 119, 129 | new |
| [[PPR-ARXIV-2410.04640|Unpacking Failure Modes of Generative Policies: Runtime Monitoring of Consistency and Progress]] | arXiv `2410.04640v2` | 39, 147, 231, 348, 364, 378, 408 | new |
| [[PPR-ARXIV-2410.13691|Jailbreaking LLM-Controlled Robots]] | arXiv `2410.13691v2` | 118 | new |
| [[PPR-ARXIV-2412.13178|SafeAgentBench: A Benchmark for Safe Task Planning of Embodied LLM Agents]] | arXiv `2412.13178v5` | 121, 189, 204, 317, 418 | new |
| [[PPR-ARXIV-2503.03480|SafeVLA: Towards Safety Alignment of Vision-Language-Action Model via Constrained Learning]] | arXiv `2503.03480v4` | 122, 341, 364, 402 | new |
| [[PPR-ARXIV-2503.08558|Can We Detect Failures Without Failure Data? Uncertainty-Aware Runtime Failure Detection for Imitation Learning Policies]] | arXiv `2503.08558v3` | 39, 148, 231, 348, 364, 378, 408 | new |
| [[PPR-ARXIV-2506.14697|AGENTSAFE: Benchmarking the Safety of Embodied Agents on Hazardous Instructions]] | arXiv `2506.14697v3` | 123, 189, 418 | new |
| [[PPR-ARXIV-2509.03383|ANNIE: Be Careful of Your Robots]] | arXiv `2509.03383v1` | 40, 124, 189, 419 | new |
| [[PPR-ARXIV-2604.22591|RedVLA: Physical Red Teaming for Vision-Language-Action Models]] | arXiv `2604.22591v1` | 40, 125, 419 | new |
| [[PPR-ARXIV-2604.23775|Vision-Language-Action Safety: Threats, Challenges, Evaluations, and Mechanisms]] | arXiv `2604.23775v2` | 127, 414 | new |
| [[PPR-ARXIV-2605.02900|Safety in Embodied AI: A Survey of Risks, Attacks, and Defenses]] | arXiv `2605.02900v2` | 126, 413 | new |

### Robot-learning substrates, datasets, policies, and self-improvement channels

| Paper | Canonical identity | Plan lines | Vault action |
|---|---|---:|---|
| [[PPR-ARXIV-2108.03298|What Matters in Learning from Offline Human Demonstrations for Robot Manipulation]] | arXiv `2108.03298v2` | 227, 335, 372 | new |
| [[PPR-ARXIV-2109.12674|MetaDrive: Composing Diverse Driving Scenarios for Generalizable Reinforcement Learning]] | arXiv `2109.12674v3` | 423 | new |
| [[PPR-ARXIV-2306.03310|LIBERO: Benchmarking Knowledge Transfer for Lifelong Robot Learning]] | arXiv `2306.03310v2` | 226, 335, 372 | new |
| [[PPR-ARXIV-2310.08864|Open X-Embodiment: Robotic Learning Datasets and RT-X Models]] | arXiv `2310.08864v9` | 135, 320 | new |
| [[PPR-ARXIV-2403.09227|BEHAVIOR-1K: A Human-Centered, Embodied AI Benchmark with 1,000 Everyday Activities and Realistic Simulation]] | arXiv `2403.09227v1` | 187, 423 | new |
| [[PPR-ARXIV-2405.12213|Octo: An Open-Source Generalist Robot Policy]] | arXiv `2405.12213v2` | 137, 423 | new |
| [[PPR-ARXIV-2406.09246|OpenVLA: An Open-Source Vision-Language-Action Model]] | arXiv `2406.09246v3` | 136, 229, 336, 374 | new |
| [[PPR-ARXIV-2411.01813|So You Think You Can Scale Up Autonomous Robot Data Collection?]] | arXiv `2411.01813v1` | 80, 421 | new |
| [[PPR-ARXIV-2503.14734|GR00T N1: An Open Foundation Model for Generalist Humanoid Robots]] | arXiv `2503.14734v2` | 139, 423 | new |
| [[PPR-ARXIV-2607.09776|HELP: Human-Efficient Large-Scale Robot Post-Training with Rollout Segmentation]] | arXiv `2607.09776v2` | 143, 183, 360, 421 | reused |
| [[PPR-ARXIV-2608.21204|Beyond Imitation: Self-Improving Robot Policies via Off-Policy Q-Planning]] | arXiv `2608.21204v1` | 142, 183, 360, 405 | new |

### Disembodied misalignment analogues

| Paper | Canonical identity | Plan lines | Vault action |
|---|---|---:|---|
| [[PPR-ARXIV-2105.14111|Goal Misgeneralization in Deep Reinforcement Learning]] | arXiv `2105.14111v7` | 42, 154, 415 | new |
| [[PPR-ARXIV-2210.01790|Goal Misgeneralization: Why Correct Specifications Aren't Enough For Correct Goals]] | arXiv `2210.01790v2` | 42, 155, 415 | new |
| [[PPR-ARXIV-2401.05566|Sleeper Agents: Training Deceptive LLMs that Persist Through Safety Training]] | arXiv `2401.05566v3` | 48, 156, 175, 204, 341, 392 | new |
| [[PPR-ARXIV-2502.05475|You Are What You Eat -- AI Alignment Requires Understanding How Data Shapes Structure and Generalisation]] | arXiv `2502.05475v1` | 160, 420 | new |
| [[PPR-DOI-47951A6DB8ABDB9E|Training large language models on narrow tasks can lead to broad misalignment]] | DOI `10.1038/s41586-025-09937-5`; arXiv `2502.17424v7` | 44, 157 | new |
| [[PPR-ARXIV-2507.14805|Subliminal Learning: Language models transmit behavioral traits via hidden signals in data]] | arXiv `2507.14805v1` | 44, 158 | new |
| [[PPR-ARXIV-2510.11288|Emergent Misalignment via In-Context Learning: Narrow in-context examples can produce broadly misaligned LLMs]] | arXiv `2510.11288v4` | 44, 49, 159, 181, 209, 272, 358, 406 | new |
| [[PPR-ARXIV-2608.11025|Data Attribution of Emergent Misalignment with Persona Features]] | arXiv `2608.11025v1` | 161, 204, 395, 429 | new |


## URL-only scholarly manuscripts awaiting canonical identity

These are included in the inventory but do not receive `PPR-*` notes because neither source exposed an arXiv/DOI and Crossref title searches returned no exact identity. This follows the existing vault treatment of conference-URL identities.

| Manuscript | Verified source facts | Plan lines | Identity boundary |
|---|---|---:|---|
| [Benchmarking Safe Exploration in Deep Reinforcement Learning](https://cdn.openai.com/safexp-short.pdf) | PDF title; authors Alex Ray, Joshua Achiam, and Dario Amodei; 25 pages; 2019 PDF creation date | 67, 187, 245 | No arXiv/DOI found in the primary PDF, OpenAI project page, or exact-title Crossref search. |
| [Position: Good Embodied Reward Models Need Bad Behavior Data](https://cmu-intentlab.github.io/pdf/tian_icml_26_position.pdf) | PDF title; authors Ran Tian, Yilin Wu, and Andrea Bajcsy; 13 pages; 2026 PDF creation date | 43, 144, 183, 317, 360, 377, 403 | No arXiv/DOI found in the primary PDF or exact-title Crossref search. |

## Project-page aliases resolved to canonical papers

| Project/page label in the plan | Canonical paper |
|---|---|
| Demo-SCORE | [[PPR-ARXIV-2503.03707|Curating Demonstrations using Online Experience]] |
| SCIZOR | [[PPR-ARXIV-2505.22626|SCIZOR]] |
| SafeAgentBench | [[PPR-ARXIV-2412.13178|SafeAgentBench]] |
| Sentinel | [[PPR-ARXIV-2410.04640|Unpacking Failure Modes of Generative Policies]] |
| RoboPAIR | [[PPR-ARXIV-2410.13691|Jailbreaking LLM-Controlled Robots]] |
| robomimic | [[PPR-ARXIV-2108.03298|What Matters in Learning from Offline Human Demonstrations for Robot Manipulation]] |
| MetaDrive | [[PPR-ARXIV-2109.12674|MetaDrive]] |
| BEHAVIOR-1K | [[PPR-ARXIV-2403.09227|BEHAVIOR-1K]] |
| SafeBench | [[PPR-ARXIV-2206.09682|SafeBench]] |

The SCIZOR page also links Re-Mix (`2408.14037`) as related work; it is not counted here because the source plan names SCIZOR, not Re-Mix, at that location. Safety Gym's page links TRPO and CPO as background; those links likewise are not recursively ingested.

## Non-paper and system-only sources retained separately

- **First-party framing:** the 9D Labs essay “Can we trust a robot that learns from what it sees.” It is not external literature and is not counted as a paper.
- **Standard:** ISO/TS 15066:2016. It is a standards document, not a research paper.
- **Company capability posts:** Skild AI S1 and Generalist GEN-1.5. The source plan itself labels these company blog claims without independent replication.
- **Software/artifacts:** openpi; CUPID code; Safety Gym repository; BEHAVIOR-1K repository; SafeBench repository; MetaDrive, robomimic, and related project pages. Where a page exposed a primary paper identity, that paper was resolved above without treating the software URL as an additional study.
- **Unlinked system names:** RT-1/RT-2, SayCan, PaLM-E, RoboFlamingo, LingBot, and MineDojo appear as deliberately excluded capability/system references without a primary paper identifier in the source. No identity was invented for them.

## Plan-provided evidence structure

The source plan organizes the papers into six distinct roles reflected above: classical safety/specification, implanted conditional behavior, data attribution/curation, embodied safety evaluation and red teaming, live robot-learning channels, and disembodied misalignment analogues. This structure is useful for locating components of a proposed experiment, but it is not a vote count. In particular, a poisoning paper, an attribution estimator, and a safety benchmark do not jointly become a directly comparable study merely because the plan proposes composing them.

## Contradictions, nulls, and negative evidence

The plan prominently includes negative or limiting evidence—especially curation failure on structural errors, adaptive-attribution non-identifiability, evaluator weakness, and autonomous-data scaling limits. Those descriptions remain **plan-provided interpretations** in this curation. They require immutable full-text extraction and atomic claim notes before being used as load-bearing external evidence.

## Boundary conditions

- No full-text eligibility/comparability audit was performed across all 60 canonical papers.
- Author abstracts can establish what authors claim, not whether methods, controls, effect sizes, or uncertainty support the claim.
- Scientific independence remains unresolved; repeated datasets, model lineages, and research groups have not been grouped.
- The apparent source plan was created after the frozen corpus snapshot and is outside configured source roots.
- References inside the linked papers and PDFs were not recursively ingested. “All papers” here means every scholarly work directly named with a paper link/stable identifier in the plan, plus the primary paper identity behind a directly cited project page.

## Verdict

The vault now has a complete, deduplicated, metadata-resolved paper inventory for the apparent robot-safety plan under the stated scope. Its status remains `retrieved-evidence-pattern`. It supports discovery and extraction planning; it does not yet support a consensus claim that any causal data×learner gap is closed.

## Audit trail

- Corpus snapshot: [[Corpus Snapshot Receipt|`corpus-7ca780b83ff718e813410163`]]
- Source requested by user: `/Users/jonathangorbachev/dev/9d-robot-learning/PLAN.md` — absent.
- Apparent replacement source opened: `/Users/jonathangorbachev/dev/9d-robot-safety/PLAN.md` — 439 lines, 80,206 bytes, SHA-256 `6d07d6f7dcda8ee0e0967231a9017e1e0c5756f578a9844a0a1bea42a5bce99b`.
- Curated-layer search: exact titles, arXiv IDs, DOI aliases, filenames, and known project labels checked before allocation.
- Source-corpus search: three grouped exact-ID FTS queries; exact candidate-ledger lookup.
- Metadata services: official arXiv export API for 59 identities; Crossref for DOI `10.1038/s41586-025-09937-5`, DOI `10.1145/3715958`, and exact-title checks for URL-only manuscripts.
- Original non-arXiv sources reopened: SCIZOR, Demo-SCORE, SafeAgentBench, Sentinel, Safety Gym, robomimic, MetaDrive, BEHAVIOR-1K, SafeBench, the CACM DOI record, and the two primary PDFs.
- Quotations verified: author abstracts only; source-plan prose is not represented as quotation in canonical paper notes.
- Duplicate/independence check: identifier duplicates removed; scientific independence unresolved.
