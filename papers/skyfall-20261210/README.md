# Skyfall AI Blog & Nominated Papers Sweep (2026-12-10)

11 new canonical DOI-verified arXiv paper notes (`PPR-DOI-*`; 0 already in vault, 0 duplicated), plus 4 URL-only Skyfall resources (including the user-nominated OpenReview paper **MORPHEUS**, `31P1VAfLkJ`, with no invented `PPR-*` ID per [[Note Creation and ID Rules]]) and explicit exclusion records for 3 out-of-scope arXiv citations and 4 historical/non-ML references discovered across all 9 blog posts on `https://skyfall.ai/blog`.

- **Sweep synthesis:** [[SYN-SKYFALL-WORLD-MODELS-AND-CONTINUAL-RL-20261210]]
- **Frozen Skyfall blog text captures:** `attachments/skyfall-20261210/` (verified by `MANIFEST.sha256` and `SOURCE.json`)
- **Coverage receipt:** `generated/skyfall-20261210-coverage.json`
- **Verification boundary:** All 11 arXiv/DOI identities were verified verbatim against official arXiv export-API XML, DataCite DOI JSON, and live arXiv abs HTML. Five flagship papers (`2601.22130v2` WoW, `2512.09897v1` SCOPE, `2601.18620v1` CASSANDRA, `2511.15830v3` MAPs, and `2402.10877v7` Richens & Everitt) were full-text extracted in memory (`pdftotext`, zero PDFs stored on disk); the remaining 6 are metadata/abstract-level records. No experiment was reproduced.

## Skyfall AI Papers (4 canonical arXiv notes)

| Note | arXiv | Depth | Blog Source | Summary |
|---|---|---|---|---|
| [[PPR-DOI-B6371D6C4E0B341D\|World of Workflows: A Benchmark for Bringing World Models to Enterprise Systems]] | `2601.22130v2` | FT (in-memory) | `wow-bridging-ai-safety-gap-in-enterprises-via-world-models` | ServiceNow-based enterprise world-model & safety benchmark (4,000+ rules, 55 workflows, 234 tasks) exposing dynamics blindness and silent constraint violations in frontier LLMs. |
| [[PPR-DOI-300D8657EFD7AD0C\|SCOPE: Language Models as One-Time Teacher for Hierarchical Planning in Text Environments]] | `2512.09897v1` | FT (in-memory) | `scope-hierarchical-planner-55x-faster-than-llms` | One-shot LLM subgoal distillation + world-model RL refinement achieving 0.56 vs 0.52 (ADaPT) on TextCraft at 3.0s vs 164.4s inference (~55× faster). |
| [[PPR-DOI-175AB58B33A4768B\|CASSANDRA: Programmatic and Probabilistic Learning and Inference for Stochastic World Modeling]] | `2601.18620v1` | FT (in-memory) | `pioneering-steps-towards-building-world-models-for-planning-in-enterprise` | Neurosymbolic world model combining LLM-synthesized code for deterministic dynamics with LLM-guided causal PGM structure learning for stochastic variables (95%±5% 50-day MAPs survival). |
| [[PPR-DOI-96F8939F5C240B80\|Mini Amusement Parks (MAPs): A Testbed for Modelling Business Decisions]] | `2511.15830v3` | FT (in-memory) | `building-the-foundations-of-an-ai-ceo` | Mini Amusement Parks simulator unifying open-ended objectives, long-horizon planning, active world-model learning, spatial reasoning, and stochasticity; expert humans beat SotA AI by 11.4× (easy) and 15.3× (medium). |

## Relevant Papers Cited on `skyfall.ai/blog` (7 canonical arXiv notes)

| Note | arXiv | Depth | Topic Lane | Summary |
|---|---|---|---|---|
| [[PPR-DOI-FDDB36DEF9476537\|Robust agents learn causal world models]] | `2402.10877v7` | FT (in-memory) | Model dynamics and physics / AI safety and alignment | ICLR 2024 theorem proving that any agent robust across local distributional shifts must implicitly encode an (approximate) causal world model of the data-generating process (Π*_C = L2). |
| [[PPR-DOI-56FE7399AA573B69\|WALL-E 2.0: World Alignment by NeuroSymbolic Learning improves World Model-based LLM Agents]] | `2504.15785v1` | Metadata/abstract | Broader ML / Neurosymbolic world models | Neurosymbolic world alignment combining LLM priors with learned symbolic rules/knowledge graphs to align LLM world models with environment dynamics. |
| [[PPR-DOI-9F9572CAAC3C23A6\|One Life to Learn: Inferring Symbolic World Models for Stochastic Environments from Unguided Exploration]] | `2510.12088v2` | Metadata/abstract | Broader ML / Symbolic world models & exploration | Inferring executable symbolic world models for stochastic environments from a single life of unguided exploration without resets. |
| [[PPR-DOI-B2FF82C47A5B3505\|Recursive Language Models]] | `2512.24601v3` | Metadata/abstract | Post-training / Test-time recursive inference | Recursive Language Models (RLMs) treating long prompts as an external REPL environment with recursive self-calls to scale inference context and computation. |
| [[PPR-DOI-614235CED262FD53\|THREAD: Thinking Deeper with Recursive Spawning]] | `2405.17402v2` | Metadata/abstract | Post-training / Recursive agent execution | NAACL 2025 framework letting an LLM dynamically spawn recursive child threads to isolate sub-problem context and deepen multi-step reasoning. |
| [[PPR-DOI-35BE30533DFC3434\|Genie: Generative Interactive Environments]] | `2402.15391v1` | Metadata/abstract | Pre-training / Generative world models | Unsupervised 11B foundation world model trained on unlabelled Internet videos with latent action discovery to generate playable interactive environments. |
| [[PPR-DOI-E9A8AD9D594AE126\|Reasoning Under Uncertainty: Exploring Probabilistic Reasoning Capabilities of LLMs]] | `2509.10739v2` | Metadata/abstract | Model dynamics and physics / Probabilistic reasoning in LLMs | Systematic evaluation of LLM probabilistic reasoning and uncertainty updating under stochastic/Bayesian decision settings. |

## URL-Only Resources (No Canonical `PPR-*` ID per [[Note Creation and ID Rules]])

Per [[Note Creation and ID Rules]], canonical `PPR-*` notes are created only for verified DOI or arXiv identities. The following four Skyfall resources have neither an arXiv ID nor a DOI and are recorded here (and in [[Literature Map]]) without inventing `PPR-*` identifiers:

- **[MORPHEUS: A Persistent Enterprise Benchmark for Continual Reinforcement Learning in the Big World](https://openreview.net/forum?id=31P1VAfLkJ)** **(User-nominated)** — Pavan Seshadri, Ankit Kumar, Anish Chhabra, Shashank Tonpekar, Sriram Ganapathi Subramanian, Kaheer Suleman, Sam Pasupalak, Sumit Pasupalak (Skyfall AI). RLC Big Worlds Workshop (OpenReview `31P1VAfLkJ`).
  - Blog post: https://skyfall.ai/blog/llms-are-not-continual-learners | Platform: https://skyfall.ai/morpheus | Local frozen capture: `attachments/skyfall-20261210/llms-are-not-continual-learners.txt`
  - **Access / verification boundary:** OpenReview PDF and API2 returned HTTP 403 / browser-verification anti-bot challenge (`Verifying your browser | OpenReview`), which was NOT bypassed. Summary numbers are sourced strictly from Skyfall's own blog post (`llms-are-not-continual-learners`, frozen locally).
  - **Summary:** Persistent non-resetting enterprise continual RL platform grounded in the Big World Hypothesis (2 tasks: Dynamic Resource Allocation & Scheduling Under Drift × Process-Outbound/Process-Inbound across 3 configuration regimes: normal, EDI failure spike, WMS capacity drop). Skyfall's blog reports that off-the-shelf GPT-5.5 and Gemini 3.1 Pro hold flat reward on Task 1 (0.918 and 0.864 overall, 1.0 adaptation speed — reflecting pre-training coverage rather than policy updates, with persistent 8–13% unrealised reward gaps), while on Task 2 delayed-credit shifts Gemini inbound reward collapses 95% and GPT-5.5 IN exhibits >25-step detection lag and hits zero twice (93–98% unrealised reward), whereas PPO closes 99.3% (Task 1) and 99.96% (Task 2) of the upper-bound gap and the best CRL method halves PPO's adaptation speed (21.8 vs 45.2 steps).
- **[Introducing SKY-001: The First World Model for Engineering](https://skyfall.ai/blog/introducing-sky-001)** — Skyfall AI. Skyfall AI Technical Blog (2026-10-19; no arXiv/OpenReview paper).
  - Local frozen capture: `attachments/skyfall-20261210/introducing-sky-001.txt`
  - **Access / verification boundary:** Frozen blog text only; no peer-reviewed paper or released weights/evals verified here.
  - **Summary:** Hierarchical spatial world model planning directly in visual/geometric space for CAD (image -> hierarchy of assemblies, parts, sketches, and construction operations) and BIM (building outline -> unit layouts -> rooms), maintaining geometric consistency across hundreds to thousands of construction steps.
- **[Introducing OpenRCT2: Why can Claude & GPT ace ARC-AGI but fail running a business?](https://skyfall.ai/blog/claude-gpt-arc-agi-vs-business-failure)** — Skyfall AI. Skyfall AI Technical Blog (2026-03-30; code: https://github.com/Skyfall-Research/OpenRCT2-public).
  - Local frozen capture: `attachments/skyfall-20261210/claude-gpt-arc-agi-vs-business-failure.txt`
  - **Access / verification boundary:** Frozen blog text only; no benchmark runs reproduced here.
  - **Summary:** Critiques REPL + recursive LLM methods (citing RLMs `2512.24601` and THREAD `2405.17402`) by testing frontier models on an OpenRCT2 business-management environment: argues trial-and-error REPL loops work in forgiving ARC puzzles but fail under irreversible business risk, spatial reasoning, and long-horizon safety constraints.
- **[Introducing Steve (v8.8)](https://skyfall.ai/blog/introducing-steve)** — Skyfall AI. Skyfall AI Technical Blog (2026-11-03; no arXiv/OpenReview paper).
  - Local frozen capture: `attachments/skyfall-20261210/introducing-steve.txt`
  - **Access / verification boundary:** Frozen blog text only; product announcement without paper benchmarks.
  - **Summary:** Describes Skyfall's multi-function enterprise agent ('Steve') framing business operation as a multi-quarter long-horizon planning problem rather than isolated minutes-to-hours agent subtasks (citing Vending-Bench, METR task-horizon curves, and TheAgentCompany).

## Explicitly Excluded References from `skyfall.ai/blog`

| Identifier | Title | Source Blog Post | Exclusion Reason |
|---|---|---|---|
| `arXiv:2412.19808v1` | AI-driven Automation as a Pre-condition for Eudaimonia | `how-enterprise-world-models-lead-to-eudaimonia-and-global-prosperity` | Out of technical ML/safety scope (philosophy / future-of-work thesis cited in Skyfall's philosophical essay). |
| `arXiv:2502.12769v4` | How Much Do LLMs Hallucinate across Languages? On Multilingual Estimation of LLM Hallucination in the Wild | `building-the-foundations-of-an-ai-ceo` | Narrow multilingual hallucination survey cited tangentially as background on LLM unreliability; outside core scope. |
| `arXiv:2403.18802v4` | Long-form factuality in large language models | `building-the-foundations-of-an-ai-ceo` | General open-domain factuality benchmark (SAFE) cited tangentially as background; outside core scope. |
| `Historical / Non-ML (4 items)` | Turing (1936), Shannon (1948), Dartmouth Proposal (1956), Nature Comms Eng s44172-024-00175-7 | `how-enterprise-world-models-lead-to-eudaimonia-and-global-prosperity` | Historical/background essay citations rather than current ML/safety research papers. |
