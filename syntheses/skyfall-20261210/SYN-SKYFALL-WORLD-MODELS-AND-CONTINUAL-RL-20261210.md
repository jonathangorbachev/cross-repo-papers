---
type: synthesis
provenance: first-party-curation
synthesis_id: SYN-SKYFALL-WORLD-MODELS-AND-CONTINUAL-RL-20261210
title: "Skyfall AI Blog & Nominated Papers Sweep: Enterprise World Models, Safety, and Continual RL (2026-12-10)"
created_on: 2026-12-10
created_from_corpus: corpus-92b04db81c08890e2d3e26df
recall_gate: RECALL_GATE_BLOCKED
positive_evidence_eligible: false
collection_readme: "[[papers/skyfall-20261210/README]]"
coverage_receipt: "generated/skyfall-20261210-coverage.json"
tags: [synthesis, skyfall-20261210, world-models, continual-rl, ai-safety, enterprise-agents]
---

# Skyfall AI Blog & Nominated Papers Sweep: Enterprise World Models, Safety, and Continual RL (2026-12-10)

> **Scope & verification boundary:** Closed-world audit of the two user-nominated papers (`arXiv:2601.22130` WoW and OpenReview `31P1VAfLkJ` MORPHEUS) plus all **9 blog posts** published on `https://skyfall.ai/blog` as of 2026-12-10. All **11 included arXiv papers** passed exact DataCite DOI + arXiv export-API + live abs verification (0 pre-existing in vault, 0 duplicated). Five flagship papers received first-party in-memory full-text extraction; six cited papers are metadata/abstract-level only. OpenReview's PDF/API2 for MORPHEUS (`31P1VAfLkJ`) was gated behind OpenReview's browser-verification anti-bot check and was **not** bypassed; MORPHEUS is curated URL-only from Skyfall's frozen blog capture with no invented `PPR-*` ID. Recall gate: `RECALL_GATE_BLOCKED` (scoped strictly to Skyfall's blog and user nominations, not a whole-literature systematic review).

## Closed-World Accounting of `https://skyfall.ai/blog` (All 9 Posts)

| # | Date | Blog Post Slug | Papers / Technical Outputs Found | Vault Disposition |
|---|---|---|---|---|
| 1 | 2026-11-03 | `introducing-steve` | Steve v8.8 enterprise agent (links Vending-Bench, METR, TheAgentCompany) | URL-only blog report (frozen text) |
| 2 | 2026-10-19 | `introducing-sky-001` | SKY-001 CAD/BIM spatial world model (no arXiv/OpenReview paper) | URL-only blog report (frozen text) |
| 3 | 2026-10-05 | `how-enterprise-world-models-lead-to-eudaimonia-and-global-prosperity` | `2412.19808` (Siapka), Turing 1936, Shannon 1948, Dartmouth 1956, `s44172-024-00175-7` | Excluded (philosophy / historical) |
| 4 | 2026-07-10 | `llms-are-not-continual-learners` | **MORPHEUS** (OpenReview `31P1VAfLkJ`, user-nominated; `hub.morpheus.skyfall.ai`) | URL-only resource (no arXiv/DOI; OpenReview anti-bot not bypassed) |
| 5 | 2026-03-30 | `claude-gpt-arc-agi-vs-business-failure` | OpenRCT2 harness + `2512.24601` (RLMs), `2405.17402` (THREAD / NAACL 2025) | OpenRCT2 URL-only; 2 new `PPR-DOI-*` notes |
| 6 | 2026-02-02 | `wow-bridging-ai-safety-gap-in-enterprises-via-world-models` | **`2601.22130v2` (WoW, user-nominated)** | New `PPR-DOI-*` note (FT extracted) |
| 7 | 2026-01-07 | `scope-hierarchical-planner-55x-faster-than-llms` | `2512.09897v1` (SCOPE) | New `PPR-DOI-*` note (FT extracted) |
| 8 | 2025-12-01 | `pioneering-steps-towards-building-world-models-for-planning-in-enterprise` | `2601.18620v1` (CASSANDRA / OR `NuV7Vb3yZz`), `2504.15785` (WALL-E 2.0), `2510.12088` (One Life to Learn), `2402.15391` (Genie) | 4 new `PPR-DOI-*` notes (CASSANDRA FT extracted) |
| 9 | 2025-11-19 | `building-the-foundations-of-an-ai-ceo` | `2511.15830v3` (MAPs / OR `nJF0A933EO`), `2402.10877v7` (Richens & Everitt / OR `pOoKI3ouv1`), `2509.10739`, `2502.12769`, `2403.18802` | 3 new `PPR-DOI-*` notes (MAPs & Richens FT extracted); 2 excluded |

## Thematic Synthesis Across the Five Flagship Pillars

### 1. Enterprise Safety & Dynamics Blindness — World of Workflows (WoW)
- [[PPR-DOI-B6371D6C4E0B341D|World of Workflows (WoW)]] (`2601.22130v2`, user-nominated) demonstrates on a ServiceNow MCP sandbox (4,000+ business rules, 55 active workflows, 234 tasks) that standard tool-calling LLMs appear moderately capable on surface task completion (`22–38%` TSR under `O_tool`) while collapsing on constraint-respecting completion (`2–8%` TSRUC under `O_tool`; rising only to `14–30%` even when full table audits `O_audit` are exposed).
- Error analysis isolates three distinct bottlenecks: a **Representation Gap** (`73.5%` of errors conflate names with relational IDs like `sys_id`), a **Dynamics Gap** (`<30%` accuracy on audit/action prediction), and a **Causal Gap** (greedy single-step planning missing `Action -> Workflow A -> Workflow B -> Violation` cascades).

### 2. Why Fixed-Weight LLMs Are Not Continual Learners — MORPHEUS (URL-only)
- **MORPHEUS** ([OpenReview `31P1VAfLkJ`](https://openreview.net/forum?id=31P1VAfLkJ), user-nominated; [Skyfall blog](https://skyfall.ai/blog/llms-are-not-continual-learners); frozen local text `attachments/skyfall-20261210/llms-are-not-continual-learners.txt`) extends the critique from static hidden workflows to **persistent, non-resetting, drifting enterprise environments** under the Big World Hypothesis.
- Across Skyfall's two benchmark tasks (Dynamic Resource Allocation and Scheduling Under Drift) × two operations pipelines (Process-Outbound, Process-Inbound) × three configuration regimes (normal, EDI failure spike, WMS capacity drop), Skyfall reports a striking diagnostic contrast: on easier Task 1 configurations, GPT-5.5 (`0.918`) and Gemini 3.1 Pro (`0.864`) hold flat reward (`1.0` adaptation speed) merely because fixed pre-training heuristics cover those regimes — still leaving `8–13%` unrealised reward. On Task 2's longer delayed-credit chains, Gemini inbound reward collapses **95%** and GPT-5.5 IN exhibits **>25-step detection lag** and hits zero twice (`93–98%` unrealised reward), whereas PPO closes `99.3%` (Task 1) and `99.96%` (Task 2) of the upper-bound gap and the best continual RL method halves PPO's adaptation speed (`21.8` vs `45.2` steps on Task 1).
- **Access boundary (explicit):** Because OpenReview's PDF/API2 returned HTTP 403 / browser-verification challenge (`Verifying your browser | OpenReview`), the MORPHEUS paper PDF itself was **not** downloaded or audited; all MORPHEUS numbers above are attributed strictly to Skyfall's own blog post.

### 3. Neurosymbolic & Hierarchical World-Model Architectures — CASSANDRA, SCOPE, and Cited Comparators
- [[PPR-DOI-175AB58B33A4768B|CASSANDRA]] (`2601.18620v1`) shows how to use LLMs offline as knowledge priors rather than online simulators: LLM-synthesized & refined Python code handles deterministic transitions (`σ_acc = 0.945`, `σ_F1 = 0.948` on MAPs action validity), while LLM-guided causal PGM structure learning models stochastic dependencies — yielding `9951.0 ± 820.0` final budget in CoffeeShopSim (vs `4853.3 ± 3689.0` without causal edges) and `95% ± 5%` 50-day MAPs survival (vs `27% ± 14%` for `MCTS+WALL-E-MAPs` and `29% ± 14%` without causal structure).
- [[PPR-DOI-300D8657EFD7AD0C|SCOPE]] (`2512.09897v1`) applies the same 'LLM as one-time teacher' principle to hierarchical planning: extracting imperfect subgoals once from demonstrations to pretrain a small student planner refined by world-model RL beats ADaPT on TextCraft (`0.56` vs `0.52`) while cutting episode latency from `164.4 s` to `3.0 s` (~55× faster on one A10 GPU).
- Cited world-model comparators captured at metadata/abstract level: [[PPR-DOI-56FE7399AA573B69|WALL-E 2.0]] (`2504.15785v1`, neurosymbolic world alignment), [[PPR-DOI-9F9572CAAC3C23A6|One Life to Learn]] (`2510.12088v2`, single-life reset-free symbolic stochastic world models), and [[PPR-DOI-35BE30533DFC3434|Genie]] (`2402.15391v1`, 11B pixel-space foundation world model with latent actions).

### 4. Causal Necessity & Long-Horizon Business Benchmarks — Richens & Everitt, MAPs, and Recursive Execution
- [[PPR-DOI-FDDB36DEF9476537|Robust agents learn causal world models]] (`2402.10877v7`, Richens & Everitt, ICLR 2024) supplies the theoretical backbone: **Theorem 1** proves that optimal policies across mixtures of local domain shifts are **L2-complete** (`Π*_C = L2`), reconstructing the causal DAG and joint distribution over `Anc_U` up to measure zero (with **Theorems 2–3** extending to regret-bounded policies). In short, strong distributional-shift robustness necessitates learning an internal causal world model.
- [[PPR-DOI-96F8939F5C240B80|Mini Amusement Parks (MAPs)]] (`2511.15830v3`) operationalizes this gap in a stochastic business simulator where expert humans outperform frontier AI agents by **`11.4×` (easy)** and **`15.3×` (medium)**, complemented by [[PPR-DOI-E9A8AD9D594AE126|Reasoning Under Uncertainty]] (`2509.10739v2`).
- Skyfall's OpenRCT2 post ([blog](https://skyfall.ai/blog/claude-gpt-arc-agi-vs-business-failure)) contrasts this world-model program against symbolic REPL / recursive-spawning test-time methods — [[PPR-DOI-B2FF82C47A5B3505|Recursive Language Models]] (`2512.24601v3`) and [[PPR-DOI-614235CED262FD53|THREAD]] (`2405.17402v2`) — arguing that trial-and-error REPL loops thrive in forgiving puzzles like ARC-AGI but fail under irreversible business risk without counterfactual forward simulation.

## Links & Artifacts

- Collection index: [[papers/skyfall-20261210/README|Skyfall AI blog & nominated papers collection (2026-12-10)]]
- Coverage receipt: `generated/skyfall-20261210-coverage.json`
- Frozen Skyfall blog captures: `attachments/skyfall-20261210/` (`MANIFEST.sha256`)
