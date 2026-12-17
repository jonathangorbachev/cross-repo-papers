---
type: registry
title: "External Web Sources, Feeds, APIs, and Research Blogs"
updated_on: 2026-12-17
taxonomy_sha256: cb1d03e747d8abf5704ac693141f9c0e65b19612deed920180a9a0dccea584db
tags: [registry, sources, feeds, arxiv, lesswrong, blogs, daily-digest]
---

# External Web Sources, Feeds, APIs, and Research Blogs

Master catalog of every external website, preprint feed, metadata API, and research/engineering blog fetched by our daily digests and targeted literature sweeps.

> **Scope note:** For the **11 local first-party Git repositories** indexed by SQLite FTS5, see [[maps/Source Repositories]] and `config/sources.json`. This file tracks **external web sources only**. Blog posts and LessWrong/Alignment Forum posts enter the vault as **URL-only typed resources** (no invented `PPR-*` IDs); only officially resolved arXiv/DOI papers receive canonical `PPR-DOI-*` or `PPR-ARXIV-*` notes.

---

## 1. Daily Digest Automated Feeds

Every daily digest captures and screens **three primary automated streams** across the active three-track & 7-topic taxonomy (`SafeRL`, `Tasks/Envs/Benchmarks/Verifiers C1–C7`, and `Remaining T1–T7`), chaining submission windows continuously with zero gaps.

### 1.1 arXiv Daily Listings (`23` Topic-Scoped Categories)

- **Listing URL template:** `https://arxiv.org/list/<category>/new?skip=0&show=2000`
- **Coverage:** All `new`, `cross-list`, and `replacement` entries posted on the target announcement day, deduplicated by canonical arXiv ID and enriched via the arXiv Export API.

| Domain Group | Category | Official Listing Feed | Primary Relevance |
|---|---|---|---|
| **Core ML & AI** | `cs.LG` | https://arxiv.org/list/cs.LG/new?skip=0&show=2000 | Pre/mid/post-training, mech interp, safety, dynamics, broad ML (`T1`–`T7`) |
| **Core ML & AI** | `cs.AI` | https://arxiv.org/list/cs.AI/new?skip=0&show=2000 | Reasoning, agents, safety, alignment, planning (`T3`, `T5`, `T7`) |
| **Core ML & AI** | `stat.ML` | https://arxiv.org/list/stat.ML/new?skip=0&show=2000 | Statistical learning theory, scaling, uncertainty, auditing (`T1`, `T6`, `T7`) |
| **Language, Vision & Neural** | `cs.CL` | https://arxiv.org/list/cs.CL/new?skip=0&show=2000 | LLM pre/mid/post-training, RLVR, CoT, mech interp, evals (`T1`–`T5`, `T7`) |
| **Language, Vision & Neural** | `cs.CV` | https://arxiv.org/list/cs.CV/new?skip=0&show=2000 | Multimodal/VLM grounding, vision encoders, world models (`T1`, `T4`, `T5`, `T7`) |
| **Language, Vision & Neural** | `cs.NE` | https://arxiv.org/list/cs.NE/new?skip=0&show=2000 | Neural architectures, plasticity, neuro-inspired learning (`T1`, `T6`) |
| **Safety, Security & Multi-Agent** | `cs.CR` | https://arxiv.org/list/cs.CR/new?skip=0&show=2000 | Prompt injection, jailbreaks, poisoning, watermarking, auditing (`T5`, `T7`) |
| **Safety, Security & Multi-Agent** | `cs.CY` | https://arxiv.org/list/cs.CY/new?skip=0&show=2000 | Safety governance audits, evaluation integrity, risk assessments (`T5`, `T7`) |
| **Safety, Security & Multi-Agent** | `cs.MA` | https://arxiv.org/list/cs.MA/new?skip=0&show=2000 | Multi-agent coordination, collusion, SafeMARL, emergent behavior (`T5`, `T6`, `T7`) |
| **Information, Optimization & Math** | `cs.IT` | https://arxiv.org/list/cs.IT/new?skip=0&show=2000 | Information geometry, compression, capacity bounds, coding (`T1`, `T6`) |
| **Information, Optimization & Math** | `math.OC` | https://arxiv.org/list/math.OC/new?skip=0&show=2000 | Optimization theory, constrained RL/CMDPs, second-order methods (`T1`, `T3`, `T6`) |
| **Information, Optimization & Math** | `math.NA` | https://arxiv.org/list/math.NA/new?skip=0&show=2000 | Numerical stability, low-precision/floating-point kernels, spectral methods (`T1`, `T6`) |
| **Information, Optimization & Math** | `math.ST` | https://arxiv.org/list/math.ST/new?skip=0&show=2000 | Statistical inference, hypothesis testing, calibration, auditing (`T6`, `T7`) |
| **Information, Optimization & Math** | `math.PR` | https://arxiv.org/list/math.PR/new?skip=0&show=2000 | Random matrix theory, concentration, stochastic processes (`T6`) |
| **Dynamics, Spectra & Physics** | `math.DS` | https://arxiv.org/list/math.DS/new?skip=0&show=2000 | Dynamical systems, attractors, Koopman operators, bifurcations (`T6`) |
| **Dynamics, Spectra & Physics** | `math-ph` | https://arxiv.org/list/math-ph/new?skip=0&show=2000 | Mathematical physics of learning, operator spectra, mean-field limits (`T6`) |
| **Dynamics, Spectra & Physics** | `math.SP` | https://arxiv.org/list/math.SP/new?skip=0&show=2000 | Spectral theory, pseudospectra, nonnormal operators (`T6`) |
| **Dynamics, Spectra & Physics** | `math.FA` | https://arxiv.org/list/math.FA/new?skip=0&show=2000 | Functional analysis, kernel spaces, Hardy/rational bases (`T1`, `T6`) |
| **Dynamics, Spectra & Physics** | `cond-mat.stat-mech` | https://arxiv.org/list/cond-mat.stat-mech/new?skip=0&show=2000 | Statistical mechanics of neural networks, phase transitions, spin glasses (`T6`) |
| **Dynamics, Spectra & Physics** | `cond-mat.dis-nn` | https://arxiv.org/list/cond-mat.dis-nn/new?skip=0&show=2000 | Disordered systems, associative memory, Hopfield/DAM networks (`T6`) |
| **Dynamics, Spectra & Physics** | `nlin.CD` | https://arxiv.org/list/nlin.CD/new?skip=0&show=2000 | Chaotic dynamics, edge of chaos, nonlinear recurrence (`T6`) |
| **Dynamics, Spectra & Physics** | `nlin.AO` | https://arxiv.org/list/nlin.AO/new?skip=0&show=2000 | Adaptation and self-organizing learning systems (`T6`) |
| **Neuroscience** | `q-bio.NC` | https://arxiv.org/list/q-bio.NC/new?skip=0&show=2000 | Biological/computational memory, plasticity, neural representations (`T4`, `T6`) |

### 1.2 LessWrong & Alignment Forum

- **Websites:** https://www.lesswrong.com and https://www.alignmentforum.org
- **Fetch endpoint:** `https://www.lesswrong.com/graphql` (fetches recent non-event posts across both LessWrong and Alignment Forum via `af` flag, deduplicated against all prior digest runs).
- **Screening & output:** Every newly published technical post relevant to `T1`–`T7` is read in full, mechanically number-checked against its source text, included in Section 8 of each daily digest, and ingested as a **URL-only resource** (no invented `PPR-*` ID).

### 1.3 Company, Frontier Lab, RL-Env & Independent Eval Blogs (`46` Organizations / `47` Endpoints)

- **Registry & watcher CLI:** `config/company_blogs.json` and `scripts/fetch_company_blogs.py` (stdlib-only; unit-tested in `tests/test_company_blogs.py`).
- **Invocation:** `python3 scripts/fetch_company_blogs.py --since <YYYY-MM-DD> --until <YYYY-MM-DD> --output <report.json>`
- **Discovery & anti-bot discipline:** Checks explicit and auto-discovered RSS/Atom feeds first, then falls back to public XML sitemaps and top-of-index HTML metadata (`JSON-LD`, `article:published_time`, `<time>`). Cleanly detects and skips Cloudflare/CAPTCHA/anti-bot challenges (`status: "blocked_antibot"`) without bypassing them.
- **Screening & output:** Newly published technical posts on RL environments, benchmarks, task/verifier creation, reward hacking, sandboxes, SafeRL, or core ML/safety are read in full, number-checked against the fetched post text, folded into Track 2 (`C1`–`C7`) or Track 3 (`T1`–`T7`) of each daily digest, and curated strictly as **URL-only typed resources** (zero invented `PPR-*` IDs). Full source table lives in **Section 3** below.

### 1.4 Active 7-Topic Screening Taxonomy (`T1`–`T7`)

Frozen taxonomy SHA-256: `cb1d03e747d8abf5704ac693141f9c0e65b19612deed920180a9a0dccea584db`

| Bucket | Scope & Subcodes |
|---|---|
| **T1 Pre-training** | `T1.1` Scaling laws & emergence · `T1.2` Architectures (attention/SSM/MoE/hybrid/looped) · `T1.3` Pre-training data curation & mixtures · `T1.4` Optimizers (Muon/Shampoo/muP), stability & low precision |
| **T2 Mid-training** | `T2.1` Continual pre-training & cooldown/annealing · `T2.2` Long-context extension & RoPE/NoPE adaptation · `T2.3` Synthetic trajectories & forgetting vs. acquisition |
| **T3 Post-training** | `T3.1` RL for LLMs / RLVR / GRPO / PPO & credit assignment · `T3.2` SFT, preference optimization (DPO/RLHF/RLAIF) & reward models · `T3.3` Distillation, self-play, TTT & inference-time search · `T3.4` Post-training curricula, sharpening vs. expansion & multi-objective trade-offs |
| **T4 Mechanistic Interpretability** | `T4.1` Circuits, activation patching & causal validity · `T4.2` SAEs, transcoders & superposition · `T4.3` Representation geometry, probing & weight diffs · `T4.4` Steering, editing, ablation & recoverability |
| **T5 AI Safety & Alignment** | `T5.1` Monitoring, control, deception, sandbagging, collusion & backdoors · `T5.2` Reward hacking, specification gaming, sycophancy & emergent misalignment · `T5.3` Refusal, jailbreaks, prompt injection, unlearning & robustness · `T5.4` Safety evals, red-teaming & deployment failure modes |
| **T6 Model Dynamics & Physics** | `T6.1` Grokking, phase transitions, feature learning & loss landscapes · `T6.2` Statistical mechanics, replica/cavity, RMT & DMFT · `T6.3` Singular learning theory (SLT), information geometry & optimal transport · `T6.4` Spectral, pseudospectral, nonnormal & Koopman dynamics |
| **T7 Broader Very Interesting ML** | `T7.1` High-novelty negative results, measurement/eval validity audits, paradigm-shifting ML theory or empirics outside `T1`–`T6` (strict bar; routine applications, robotics/VLAs, medical/finance wrappers excluded unless contributing a core mechanism to `T1`–`T6`) |

---

## 2. Metadata, Identity Verification & Targeted Search APIs

Used for canonical paper resolution, deduplication, and targeted topic sweeps (e.g., SafeRL, RL environments/evals, nominated papers).

| Source | Endpoint / URL | Role & Policy |
|---|---|---|
| **arXiv Export API** | `https://export.arxiv.org/api/query` | Authoritative metadata (title, ordered authors, categories, timestamps, versions, comments/withdrawals) and targeted arXiv search sweeps |
| **arXiv Live Abstract** | `https://arxiv.org/abs/<id>` | Live version label and withdrawal-notice verification |
| **arXiv Versioned PDF** | `https://arxiv.org/pdf/<id>v<n>` | In-memory full-text extraction via `pdftotext` for targeted full-text reads; **zero `.pdf` files saved to disk** |
| **DataCite DOI API** | `https://api.datacite.org/dois/10.48550/arxiv.<id>` | Repository-DOI reconciliation required to mint canonical `PPR-DOI-*` IDs (falls back to `PPR-ARXIV-*` if unavailable or mismatched) |
| **OpenReview** | `https://openreview.net` | Checked for nominated venue papers (ICLR/NeurIPS/ICML); when gated behind browser anti-bot challenges, **not bypassed** (curated URL-only from secondary sources with explicit access boundary) |
| **alphaXiv** | `https://www.alphaxiv.org` | Discovery/user-nominated links resolved directly back to canonical arXiv IDs |
| **Proceedings / Venues** | `https://proceedings.mlr.press`, `https://proceedings.neurips.cc` | Secondary conference-proceedings resolution when referenced by nominated works |
| **GitHub** | `https://github.com` | Verification of companion open-source RL environments, verifiers, eval harnesses, and benchmarks (see `generated/rl-envs-github-repos-20261214.json`) |

---

## 3. Tracked AI Lab, Startup, Eval & Independent Research Blogs

Used during targeted literature sweeps and thematic reviews (curated as **URL-only resources** unless linking to an officially verified arXiv paper).

### 3.1 Frontier Labs & Open-Weight Research Organizations

| Organization | Blog / Docs URL | Tracked Topics |
|---|---|---|
| **OpenAI** | https://openai.com/research · https://developers.openai.com/api/docs/guides/evaluation-best-practices | Evals, graders, RFT, CoT monitoring, benchmark audits |
| **Anthropic** | https://www.anthropic.com/research · https://www.anthropic.com/engineering · https://alignment.anthropic.com · https://alignment.anthropic.com/reports/ | Agent evals, mech interp, alignment audits (Petri, Bloom, active concealment), sabotage/reward hacking |
| **Google DeepMind** | https://deepmind.google/discover/blog/ (`https://deepmind.google/blog/rss.xml`) | World models (Genie, SIMA), verifiers (AlphaEvolve, Gemini Decision 2), cyber/safety (Gemini Titanium) |
| **Thinking Machines Lab** | https://thinkingmachines.ai/blog/ | Batch-invariant inference kernels, on-policy distillation, post-training science |
| **Hugging Face** | https://huggingface.co/blog (`https://huggingface.co/blog/feed.xml`) | OpenEnv, Open-R1, SmolSwarm, eval ecosystem mapping, open post-training & dataset engineering |
| **Berkeley SkyLab / NovaSky** | https://sky.cs.berkeley.edu/ · https://novasky-ai.github.io/ | SkyRL, rLLM, async RLVR & post-training systems |

### 3.2 RL Environment, Post-Training & World-Model Startups

| Organization | Blog / Research URL | Tracked Topics |
|---|---|---|
| **Preference Model** | https://www.preferencemodel.com/blog | RL environment design, Karotte sandboxing, terminal/game benchmarks |
| **Proximal AI** | https://www.proximal.ai/blog/ | Post-training infra, FrontierSWE, CyberGym/CyberRL |
| **Patronus AI** | https://www.patronus.ai/blog | Post-training stacks, reward-hacking steering, TRAIL, GlobeBench, SpeedrunBench |
| **Prime Intellect** | https://www.primeintellect.ai/blog | Environments Hub, Verifiers, Prime Sandboxes, INTELLECT RLVR |
| **Mechanize** | https://www.mechanize.work/blog/ | RL task quality vs. compute waste, software-engineering RL environments |
| **Mercor** | https://www.mercor.com/blog | Large-scale SkyRL guides, evals, TaskNet |
| **HUD** | https://www.hud.ai/blog | Agent evaluation & improvement, RL environment data market |
| **Bespoke Labs** | https://bespokelabs.ai/blog | Reward-hacking mitigation, EnvOpt, Evalchemy |
| **Skyfall AI** | https://skyfall.ai/blog | Enterprise world models (WoW, CASSANDRA, SCOPE), continual RL (MORPHEUS) |
| **OpenPipe** | https://openpipe.ai/blog | Relative rubric verifiers (RULER) & RL post-training |
| **Nous Research** | https://nousresearch.com/blog | Atropos async RL environment framework |
| **Abundant AI** | https://www.abundant.ai/blog | RL environment QA & verification |
| **Goodfire** | https://www.goodfire.com/research · https://www.goodfire.com/blog | Mechanistic interpretability, features-as-rewards (RLFR), safety monitors |
| **Halluminate** | https://halluminate.ai/research/ | RL environments & agentic evaluation research |
| **Applied Compute** | https://www.appliedcompute.com/blog/ (posts under `/research/`) | RL environments, post-training compute, monitors & routing |
| **Osmosis** | https://osmosis.ai/blog (posts under `/blogs/`) | RL post-training & reward systems |
| **Veris AI** | https://veris.ai/blog/ | Simulated RL environments for agent training |

### 3.3 Post-Training Data, Eval Platforms, Sandbox Infra & Practitioners

| Organization / Author | Blog URL | Category |
|---|---|---|
| **Surge AI** | https://surgehq.ai/blog | Post-training data, reward hacking, EnterpriseBench/CoreCraft, HANDBOOK.md |
| **Scale AI / Scale Labs** | https://scale.com/blog · https://labs.scale.com/research | AgentEnv, Agentic Rubrics, Rubrics as Rewards (RaR) |
| **Snorkel AI** | https://snorkel.ai/blog | Agentic RL environments, rubric design, Terminal-Bench 2.0 |
| **Handshake AI** | https://joinhandshake.com/blog/ai-research | Verifiers (Gandalf) & expert data |
| **Toloka** | https://toloka.ai/blog | Human evaluation & post-training data |
| **Labelbox** | https://labelbox.com/blog | Rubric evaluations for RL |
| **Turing** | https://www.turing.com/resources | Post-training & coding evals |
| **Braintrust** | https://www.braintrust.dev/blog | Sandboxed agent evals (Harbor), trace grading |
| **Arize** | https://arize.com/blog | Agent-as-a-Judge & observability |
| **Langfuse** | https://langfuse.com/blog | Agent trace evaluation |
| **Confident AI** | https://www.confident-ai.com/blog | Agent evaluation metrics & workflows |
| **Galileo** | https://www.galileo.ai/blog *(redirects to Splunk Agent Observability)* | Agent reliability & leaderboards |
| **Modal** | https://modal.com/blog | RL rollout infrastructure, sandbox sidecars |
| **Morph** | https://morph.so/blog | RL rollout infrastructure & branching sandboxes (Infinibranch) |
| **Daytona** | https://www.daytona.io/blog | Coding-agent sandbox state search |
| **Vercel** | https://vercel.com/blog | Production agent evals |
| **Hamel Husain** | https://hamel.dev/blog/ | Applied LLM evals & error analysis |
| **Eugene Yan** | https://eugeneyan.com/writing/ | Applied LLM evals & systems |
| **Shreya Shankar** | https://sh-reya.com/blog/ | Data-centric eval criteria & human-LLM alignment |

### 3.4 Independent Safety, Alignment & Theory Organizations

| Organization | URL | Tracked Topics |
|---|---|---|
| **METR** | https://metr.org/blog/ | Frontier reward hacking, METR Task Standard, autonomous capability evals |
| **UK AISI** | https://www.aisi.gov.uk/blog | Inspect AI & secure sandboxing toolkits for agent safety evals |
| **Epoch AI** | https://epoch.ai/gradient-updates | Scaling trends, compute/data projections, benchmark design critiques |
| **Simplex** | https://simplex.pub/ | Computational mechanics, nonergodic geometry, belief-state interpretability |

---

## 4. Maintenance & Provenance Conventions

1. **Adding a daily feed or blog:** Append the source both to the relevant table in Section 3 above and to `config/company_blogs.json` (with exact URL, optional `feed_urls`, and `post_url_patterns`). Daily digests pull automatically from **Section 1** (`23` arXiv categories + LessWrong/Alignment Forum + `scripts/fetch_company_blogs.py` over `config/company_blogs.json`); deep historical sweeps additionally draw from **Section 2**.
2. **Identity discipline:**
   - arXiv papers verified via arXiv Export API + DataCite DOI → `PPR-DOI-<SHA256[:16]>`
   - arXiv papers verified via arXiv Export API only → `PPR-ARXIV-<id>`
   - Blog posts, LessWrong/AF posts, and non-DOI web guides → **URL-only resources** (never mint synthetic `PPR-*` IDs).
3. **Storage & access discipline:** Keep `0` `.pdf` files on disk (extract PDFs in memory only), verify hashes in `SOURCE.json` / coverage receipts, and never bypass anti-bot or CAPTCHA challenges.
4. **Related vault indexes:**
   - [[maps/Literature Map]] — dated digests and targeted sweep syntheses
   - [[maps/Source Repositories]] — local first-party Git repositories (`config/sources.json`)
   - [[SAFERL-ALL-PAPERS]] — complete cross-repo SafeRL paper catalog (`164` papers)
   - [[syntheses/sweep-20261213-rl-envs/SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]] — full RL-env/eval blog & arXiv synthesis
