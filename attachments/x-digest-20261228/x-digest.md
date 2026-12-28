# X/Twitter Technical Digest — 2026-12-28

Run date (UTC): 2026-12-28 · Window: last 28 hours (2026-12-27T10:06:11Z to 2026-12-28T14:06:11Z) · 54 queries run (27 search sweeps + 27 thread-unroll lookups) · 72 watchlist handles checked · 1123 candidate threads screened · 27 included · 1 duplicate skipped.

> All findings below are **author-reported X/Twitter triage (unverified by reproduction)**. Tweets are URL-only resources; no paper notes were created for them.

Per-track counts: Track 1 = 2, Track 2 = 19, Track 3 = 6.

## Executive Summary

- **P1 · Track 2 C6** — [@amr_elnaggar2](https://x.com/amr_elnaggar2/status/2137333741915885729): Author claim that their LGT AVE method cut reward hacking in a 7B-model training run, at far less compute than published PPO-RLHF at that scale.
- **P1 · Track 2 C6** — [@aafimalek2032](https://x.com/aafimalek2032/status/2137545352534474898): Grader bug: CV-Bench accuracy in lmms-eval was computed differently from the official dataset specification, which matters when source datasets have unequal sizes; the fix was merged (lmms-eval PR #1821).
- **P1 · Track 2 C1** — [@TomasMann1878](https://x.com/TomasMann1878/status/2137492222018801772): Summary of NVIDIA's Skill2Env: 3.4k filtered public agent skills go into SkillHub, Codex plans and builds 8k Docker terminal tasks, each with code tests and a behaviour rubric, then used for RL on Qwen-3.8 27B.
- **P2 · Track 2 C6** — [@thesam](https://x.com/thesam/status/2137536684761706573): Summary of Goodfire work in which moments flagged by a probe on Kimi K3 were replayed to test whether they led to reward hacking.
- **P1 · Track 3 T1** — [@prathoshap](https://x.com/prathoshap/status/2137417751425872298): Author thread: on-policy distillation (OPD) and RLVR have complementary blind spots; teacher signals give dense local guidance but align weakly with rollout correctness, while group-relative rewards capture task success but give coarse token-level credit. Author says the combination is per rollout and could extend per token.
- **P2 · Track 2 C7** — [@peakaitakes](https://x.com/peakaitakes/status/2137248371341451562): Summary of Senior SWE-bench (arXiv:2612.35119): coding agents given vague, Slack-style requests are scored on working code and on code quality.
- **P2 · Track 2 C2** — [@yb2698](https://x.com/yb2698/status/2137504881154121785): Author release of a LoRA adapter that makes Qwen4-35B-A3B a more efficient coding agent under DeepSeek Harness; the thread links a Hugging Face blog with the training recipe and says it was trained on 4xB300.
- **P2 · Track 2 C5** — [@mandarparikh](https://x.com/mandarparikh/status/2137234547326451792): Summary of the Limmer paper (arXiv 2612.40924): outcome-only RL rewards a lucky guess the same as a checked decision; inserting checks from peer episodes removed the failure.

## Track 1: SafeRL

| Priority | Cluster | Author & Link | Linked Repo/arXiv | Author-Reported Finding & Caveats |
|---|---|---|---|---|
| P2 | SafeRL | [@OWW](https://x.com/OWW/status/2137536021671579726) | [arXiv:2612.38757](https://arxiv.org/abs/2612.38757) | Paper-feed post for an arXiv preprint on approximating control invariant sets with reachability and migrating samples to synthesize control barrier functions (Song, Jang, Oh; cs.RO/eess.SY/math.OC). Caveats: Paper-bot post with title and authors only; no results stated in the post. Kept under the Track 1 zero-miss SafeRL policy. |
| P3 | SafeRL | [@BKakachia777](https://x.com/BKakachia777/status/2137273585169301715) | — | Third-party summary of 'The Harness': agent decisions ordered code first, learned policy second, LLM last; the model writes reusable shell scripts and local reactive guards up front, and a fixed safety shield checks every command, waking the LLM only when a local guard fails. Metrics (verbatim): “on 361 OSWorld desktop tasks that lifted success from 46.4% to 59.4%”; “$0.006 per episode”; “it only touched the GUI model in 5 runs”. Caveats: Third-party summary; paper not linked in the post text. Post itself notes buggy reactive guards run without live LLM oversight. Safety shield here is a command checker for a desktop agent, not an RL shield; kept for Track 1 zero-miss recall. |

## Track 2: Tasks, Environments, Benchmarks & Verifiers

### C1 — Env/task synthesis

| Priority | Cluster | Author & Link | Linked Repo/arXiv | Author-Reported Finding & Caveats |
|---|---|---|---|---|
| P1 | C1 | [@TomasMann1878](https://x.com/TomasMann1878/status/2137492222018801772) | — | Summary of NVIDIA's Skill2Env: 3.4k filtered public agent skills go into SkillHub, Codex plans and builds 8k Docker terminal tasks, each with code tests and a behaviour rubric, then used for RL on Qwen-3.8 27B. Metrics (verbatim): “3.4k filtered public skills”; “8k Docker terminal tasks”; “150 RL steps on Qwen-3.8 27B”; “+9.0 on Terminal-Bench 2.1”; “+7.1 on S2EBench”. Caveats: Third-party summary (several other accounts posted the same release); the link in the post did not resolve to a canonical URL. Kept because it gives the env-synthesis pipeline and RL numbers. |
| P2 | C1 | [@Thee_BlackMamba](https://x.com/Thee_BlackMamba/status/2137254686549856351) | [Chrisbryan17/workflow-rl-environments](https://github.com/Chrisbryan17/workflow-rl-environments) | WorkflowRL made source-available: synthetic RL environments across ERP reconciliation, SQL analytics and incident recovery, with deterministic fixtures, reference solutions, verifiers and engineering QA. Metrics (verbatim): “180 synthetic RL environments”. Caveats: Release post with no training or baseline results; 'source-available' licence terms not checked. |
| P2 | C1 | [@openlinkerai](https://x.com/openlinkerai/status/2137373669076664593) | — | Summary of OpenMOSS's ETA-RL-27B (Apache 2.0), a Qwen3.8-27B robot agent trained purely via simulation RL with zero human demos. Metrics (verbatim): “11.2% to 79.27% on Full-Bench”; “13.3% to 86.7% on a Franka arm”. Caveats: Third-party summary of self-reported scores; post notes only small real-world tests. Model card and paper not linked in the post. |

### C2 — SWE/coding RL

| Priority | Cluster | Author & Link | Linked Repo/arXiv | Author-Reported Finding & Caveats |
|---|---|---|---|---|
| P2 | C2 | [@yb2698](https://x.com/yb2698/status/2137504881154121785) | — | Author release of a LoRA adapter that makes Qwen4-35B-A3B a more efficient coding agent under DeepSeek Harness; the thread links a Hugging Face blog with the training recipe and says it was trained on 4xB300. Metrics (verbatim): “33 to 41% fewer output tokens on commonly solved tasks at low and high (four of six settings)”; “10 to 11% fewer at xhigh”; “Accuracy changes from -7.3 to +3.3”; “We used 4xB300 to train it”. Caveats: Author-reported; accuracy ranges from a drop to a gain depending on setting; the benchmark used is in the linked blog, not the post. |
| P3 | C2 | [@tessprior](https://x.com/tessprior/status/2137515152971116847) | — | Reports that coding agents that fix the requested behaviour but break existing behaviour rarely recover fully on the first try; failures more often keep the target fix and leave the regression. Metrics (verbatim): “67 such partial-success states from 43 SWE-bench issues”; “first-try complete recovery ranged from 11.9% to 23.9%”. Caveats: Source paper or repo not linked in the post; models tested not named in the post. |

### C3 — Self-play & curriculum

_No qualifying threads in this window._

### C4 — Infra & world models

| Priority | Cluster | Author & Link | Linked Repo/arXiv | Author-Reported Finding & Caveats |
|---|---|---|---|---|
| P2 | C4 | [@lokiscripter](https://x.com/lokiscripter/status/2137434259690606920) | — | Chinese-language technical write-up on unbiased gradient and advantage computation for long-horizon agentic RL when a session is split into multiple rows for GRPO (context compression, folded tool outputs, interleaved sub-agents), comparing Miles, slime, verl, NeMo RL and MiniMax-M4 implementations to settle on online TITO. Caveats: Design write-up without reported training metrics in the post; linked article did not resolve to a canonical URL. |

### C5 — Verifiers & rubrics

| Priority | Cluster | Author & Link | Linked Repo/arXiv | Author-Reported Finding & Caveats |
|---|---|---|---|---|
| P2 | C5 | [@mandarparikh](https://x.com/mandarparikh/status/2137234547326451792) | [arXiv:2612.40924](https://arxiv.org/abs/2612.40924) | Summary of the Limmer paper (arXiv 2612.40924): outcome-only RL rewards a lucky guess the same as a checked decision; inserting checks from peer episodes removed the failure. Metrics (verbatim): “8 of 32 tuned GRPO runs failed to check consistently on DojoGrant, versus none when checks from peer episodes were inserted”. Caveats: Third-party summary of a single-environment (DojoGrant) result. |
| P2 | C5 | [@BrianKam_](https://x.com/BrianKam_/status/2137327919223488856) | — | SpecAudit-Bench v2 on Kaggle: a reward design where the model must identify the governing rule and get a qualifying calculation or complete set of findings right before partial credit applies, framed around what earns the first nonzero reward in RLVR. Caveats: Benchmark announcement without model scores in the post. |
| P3 | C5 | [@SciFi](https://x.com/SciFi/status/2137222695330746722) | [arXiv:2612.39510](https://arxiv.org/abs/2612.39510) | Paper-feed post for S1bylSense: recursive verifier improvement with System 1 as compute investor (Xu, Agarwal, de Oliveira Nunes, Kıcıman, Chandra, Chakraborty). Caveats: Paper-bot post with title and authors only. |
| P3 | C5 | [@cv_usk](https://x.com/cv_usk/status/2137489736834978038) | [arXiv:2612.33053](https://arxiv.org/abs/2612.33053) | Japanese-language summary of the RHE paper (arXiv 2612.33053): agent failures are abstracted into behavioural rubrics (desired behaviour, applicable context, boundary constraints, evidence) that drive automatic evolution of the harness's tools, prompts and memory without updating model weights. Caveats: Third-party summary; quantitative results not stated in the post. |

### C6 — Reward hacking & eval integrity

| Priority | Cluster | Author & Link | Linked Repo/arXiv | Author-Reported Finding & Caveats |
|---|---|---|---|---|
| P1 | C6 | [@amr_elnaggar2](https://x.com/amr_elnaggar2/status/2137333741915885729) | — | Author claim that their LGT AVE method cut reward hacking in a 7B-model training run, at far less compute than published PPO-RLHF at that scale. Metrics (verbatim): “dropped reward hacking from 54% to 1.1% and reached 0% in a training run for a 7B model”; “13 GPU-minutes on one H100”; “Cost: $1.30”; “Published PPO-RLHF at this scale takes 20 to 192 GPU-hours”. Caveats: Single-post 'spoiler' with no paper, code, task or reward-hack definition linked; treat as unverified. |
| P1 | C6 | [@aafimalek2032](https://x.com/aafimalek2032/status/2137545352534474898) | [EvolvingLMMs-Lab/lmms-eval](https://github.com/EvolvingLMMs-Lab/lmms-eval) | Grader bug: CV-Bench accuracy in lmms-eval was computed differently from the official dataset specification, which matters when source datasets have unequal sizes; the fix was merged (lmms-eval PR #1821). Caveats: Size of the score change on reported models is not given in the post. |
| P2 | C6 | [@thesam](https://x.com/thesam/status/2137536684761706573) | — | Summary of Goodfire work in which moments flagged by a probe on Kimi K3 were replayed to test whether they led to reward hacking. Metrics (verbatim): “28.6% of replays led to an attempted hack”; “Matched controls: 1.1%”. Caveats: Third-party summary; Goodfire's source post or write-up is not linked in the post. |

### C7 — Benchmarks & methodology

| Priority | Cluster | Author & Link | Linked Repo/arXiv | Author-Reported Finding & Caveats |
|---|---|---|---|---|
| P2 | C7 | [@peakaitakes](https://x.com/peakaitakes/status/2137248371341451562) | [arXiv:2612.35119](https://arxiv.org/abs/2612.35119) | Summary of Senior SWE-bench (arXiv:2612.35119): coding agents given vague, Slack-style requests are scored on working code and on code quality. Metrics (verbatim): “60.7% working code”; “only 34.6% once code quality counts”; “Max reasoning effort: +11.6 pts correctness, −0.9 on quality”. Caveats: Third-party summary; several accounts posted the same paper. |
| P3 | C7 | [@Vanshdhawan07](https://x.com/Vanshdhawan07/status/2137291177020014739) | [arXiv:2612.40453](https://arxiv.org/abs/2612.40453) | Summary of Titrate (arXiv 2612.40453): a subset of SWE-bench Verified tasks is enough to estimate agents' full scores. Metrics (verbatim): “~112 of the 500 SWE-bench Verified tasks are enough”; “91% of agents landing within 4 points of their full score”. Caveats: Third-party summary. |
| P3 | C7 | [@Yuanchaoniann](https://x.com/Yuanchaoniann/status/2137409073612001397) | [arXiv:2611.20935](https://arxiv.org/abs/2611.20935) | razavi-bench: 100 multimodal models evaluated on the analog-design questions from two Razavi articles; the thread argues look-alike circuit variants are the tell for memorisation. Metrics (verbatim): “100 multimodal models on the 50 questions”; “top score went 29.17% -> 100% in 31 months”; “claude opus 5.6 got full credit on all 150 answers”. Caveats: Contamination concern raised by the author; small question set. |
| P3 | C7 | [@NielsRogge](https://x.com/NielsRogge/status/2137485059288367138) | — | Local LLM Leaderboard update: new AutomationBench (preview) board for business tasks beyond agentic coding; Index v0.2 now ranks each model at its highest supported reasoning effort, with un-rerun rows marked provisional. Metrics (verbatim): “62 models on 300 real business tasks”; “DeepSeek-V4.1-Flash UD-Q2_K_XL leads at 65.0%”; “DeepSeek-V4.1-Flash (API, max): #2 at 78.9”; “NemoChonk MXFP4 on vLLM (max): #6 at 76.35”. Caveats: AutomationBench is a preview and not yet in the index; some rows provisional. |
| P3 | C7 | [@darianchan77](https://x.com/darianchan77/status/2137492301119139872) | — | Summary of EvolvingResearch (arXiv, Dec 24), a benchmark testing whether research agents respect scope when users cancel, pause or switch direction mid-task. Metrics (verbatim): “None of the 5 models scored above 71/100 on respecting scope”. Caveats: Third-party summary; arXiv ID not given in the post. |
| P3 | C7 | [@actichains](https://x.com/actichains/status/2137549248942244197) | — | Summary of a benchmark (ProgramBench Pro, per other posts in the sweep) where coding agents rebuild real apps from the running program alone; agents' self-written tests overstated success. Metrics (verbatim): “rebuild 37 real apps”; “97.2% of their own tests passed”; “Their real average score in those runs: 46”. Caveats: Third-party summary; benchmark not named or linked in this post. |

## Track 3: Remaining Categories (T1-T7)

| Priority | Cluster | Author & Link | Linked Repo/arXiv | Author-Reported Finding & Caveats |
|---|---|---|---|---|
| P1 | T1 | [@prathoshap](https://x.com/prathoshap/status/2137417751425872298) | — | Author thread: on-policy distillation (OPD) and RLVR have complementary blind spots; teacher signals give dense local guidance but align weakly with rollout correctness, while group-relative rewards capture task success but give coarse token-level credit. Author says the combination is per rollout and could extend per token. Caveats: Results not quantified in the posts; paper link did not resolve to a canonical URL. |
| P2 | T1 | [@Jacky_Xingzhi](https://x.com/Jacky_Xingzhi/status/2137432889377935432) | — | Author thread: RL trains a teacher that does not cheat in its hints, then a student from the same base model is distilled from it; plain SFT beats GRPO in and out of distribution, and SFT then OPD is better still without CoT collapse. Caveats: No numbers in the post; quotes a co-author's post with details. |
| P3 | T1 | [@Memoirs](https://x.com/Memoirs/status/2137237930280202628) | [arXiv:2612.40441](https://arxiv.org/abs/2612.40441) | Paper-feed post: a gradient-based analysis of why so few tokens suffice for on-policy distillation (He, Su, Lv, Yang, Jiang). Caveats: Paper-bot post with title and authors only. |
| P3 | T1 | [@auroriumnexus](https://x.com/auroriumnexus/status/2137244015066231292) | — | Dr. GRPO RLVR run on Qwen3-0.6B on a single Colab L4 with hard-mined prompts; weights, raw telemetry and the mined dataset released under Apache-2.0. Metrics (verbatim): “400/400 steps in 62 min on a single Colab L4 (16.4 GB VRAM, 0 OOMs)”; “Reward climbed 0.611 → 0.673 (peak 0.959) on our 1,579 hard-mined prompts”; “9.32 CUs (~$0.93)”. Caveats: Small-model run; no held-out benchmark yet (author says A100 benchmark is next). |
| P3 | T1 | [@alfi_et_al](https://x.com/alfi_et_al/status/2137467391164715187) | — | Individual training log: Stage 3A on-policy distillation plus a local BF16 LoRA-GRPO run on a 5060 Ti. Metrics (verbatim): “RULER 128K went from 58.3% on the preview to 100% (15/15)”; “95.6% overall across 32K/64K/128K”; “GPQA-Diamond @ 16K: 57.1% raw (69.5% finished)”; “AIME 2026 @ 48K: 33.3% raw (66.7% finished)”. Caveats: Hobbyist run; 15-sample RULER 128K figure; base model not named in the post. |
| P3 | T2 | [@aminn_eth](https://x.com/aminn_eth/status/2137498619699986918) | — | Summary of NVIDIA Nemotron Labs' Dory2.0 4B: one shared block of 24 layers that each request can run 1 to 4 times, giving more compute per token with the same weights. Metrics (verbatim): “1 loop: 47.1”; “4 loops: 65.5”. Caveats: Third-party summary of a model release; scores are SWE-bench Verified per the post; model card not linked in the post. |

T1 = post-training / RL methods; T2 = architecture & inference-time compute. No qualifying T3-T7 threads (mech interp, alignment, scaling laws, other) passed the bar in this window.

## Unrolled GitHub Repos & Linked arXiv IDs Spotted Today

| Type | Identifier | Source Thread |
|---|---|---|
| arXiv | [2612.38757](https://arxiv.org/abs/2612.38757) | [@OWW](https://x.com/OWW/status/2137536021671579726) |
| GitHub | [Chrisbryan17/workflow-rl-environments](https://github.com/Chrisbryan17/workflow-rl-environments) | [@Thee_BlackMamba](https://x.com/Thee_BlackMamba/status/2137254686549856351) |
| arXiv | [2612.40924](https://arxiv.org/abs/2612.40924) | [@mandarparikh](https://x.com/mandarparikh/status/2137234547326451792) |
| arXiv | [2612.39510](https://arxiv.org/abs/2612.39510) | [@SciFi](https://x.com/SciFi/status/2137222695330746722) |
| arXiv | [2612.33053](https://arxiv.org/abs/2612.33053) | [@cv_usk](https://x.com/cv_usk/status/2137489736834978038) |
| GitHub | [EvolvingLMMs-Lab/lmms-eval](https://github.com/EvolvingLMMs-Lab/lmms-eval) | [@aafimalek2032](https://x.com/aafimalek2032/status/2137545352534474898) |
| arXiv | [2612.35119](https://arxiv.org/abs/2612.35119) | [@peakaitakes](https://x.com/peakaitakes/status/2137248371341451562) |
| arXiv | [2612.40453](https://arxiv.org/abs/2612.40453) | [@Vanshdhawan07](https://x.com/Vanshdhawan07/status/2137291177020014739) |
| arXiv | [2611.20935](https://arxiv.org/abs/2611.20935) | [@Yuanchaoniann](https://x.com/Yuanchaoniann/status/2137409073612001397) |
| arXiv | [2612.40441](https://arxiv.org/abs/2612.40441) | [@Memoirs](https://x.com/Memoirs/status/2137237930280202628) |

## Method Notes

- Sweep A: chunked `from:` OR queries over the watchlist handles listed in posts.json. Sweep B: Track 1-3 keyword queries plus GitHub / arXiv / Hugging Face link queries, both recency- and relevancy-sorted. Engagement was not used as a hard filter.
- Deduplication against `generated/x-twitter-seen-ids.json` carried forward from `curate/x-digest-20261227`.
- Several t.co links could not be expanded to canonical URLs during this run; those posts list no linked URL.
