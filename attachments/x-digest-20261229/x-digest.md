# X/Twitter Technical Digest — 2026-12-29

Run date (UTC): 2026-12-29 · Window: last 28 hours (2026-12-28T10:07:03Z to 2026-12-29T14:07:03Z) · 57 queries run (31 search sweeps + 26 thread-unroll lookups) · 78 watchlist handles checked · 2614 candidate threads screened · 22 included · 9 duplicates skipped.

> All findings below are **author-reported X/Twitter triage (unverified by reproduction)**. Tweets are URL-only resources; no paper notes were created for them.

Per-track counts: Track 1 = 0, Track 2 = 15, Track 3 = 7.

## Executive Summary

- **P1 · Track 2 C6** — [@AI21Labs](https://x.com/AI21Labs/status/2137896427892437211): AI21's ADR finds reward hacks offline before RL training: ~80 rollouts vs 5,000–10,000 on Terminal Bench 2.0; recovered the same hack on 84.6% of hacked Terminal Wrench tasks, and the Fixer closed every hack it found.
- **P1 · Track 2 C6** — [@ergodicworlds](https://x.com/ergodicworlds/status/2137692691295015399): Peregrine 1.1 surfaced 10 grader flaws across tau2-bench, AutomationBench, FrontierSWE v2 and Terminal-Bench 4.1 for $1.69 in blind-judging costs.
- **P1 · Track 2 C7** — [@WuMinghao_nlp](https://x.com/WuMinghao_nlp/status/2137900889906291171): MT-Marathon (arXiv:2612.44844): long-horizon agentic translation benchmark; GPT-6-Astra (medium) reaches a 10.8% task pass rate.
- **P2 · Track 2 C1** — [@_meme_saheb_](https://x.com/_meme_saheb_/status/2137906404853940722): Heptapod Gym state-checking enterprise environment: Qwen3-4B goes from 46% to 80% on 1,000 unseen tasks; GRPO could not fix a same-name customer failure, and SFT on verified examples did.
- **P2 · Track 2 C1** — [@tapodhana_](https://x.com/tapodhana_/status/2137892641958400445): Physics-verified bridge environment documents two reward hacks and a policy collapse before SFT + gentler GRPO gave 27/30 unseen bridges held.
- **P2 · Track 3 T1** — [@honglin_mu](https://x.com/honglin_mu/status/2137582597400305945): 72-hour agent-driven autonomous post-training on Qwen3.8-27B beat the prior SFT baseline on tool use (57.45% → 65.39%) with ¼ of the training tokens.
- **P2 · Track 3 T4** — [@initc3org](https://x.com/initc3org/status/2137552524316213281): Certified Taps (arXiv:2612.31144): exporting white-box monitors as narrow certified safety signals, evaluated on ImpossibleBench.
- **P2 · Track 3 T2** — [@tommyyu](https://x.com/tommyyu/status/2137750390825267574): 7-agent DeepSeek V4.1 Flash swarm with sandboxed judges: Terminal-Bench 4.1 57% → 67.2% at $1.32/task.

## Track 1: SafeRL

_No qualifying threads in this window._ Two posts surfaced by the SafeRL keywords concerned LLM safety filters (a math-test refusal anecdote and a third-party summary of a multilingual input-filter study), not safe or constrained RL, and were excluded.

## Track 2: Tasks, Environments, Benchmarks & Verifiers

### C1 — Env/task synthesis

| Priority | Cluster | Author & Link | Linked Repo/arXiv | Author-Reported Finding & Caveats |
|---|---|---|---|---|
| P2 | C1 | [@feng_kairui17](https://x.com/feng_kairui17/status/2137642720386744712) | — | Physical Gym open-sourced: a GPU-native JAX framework for testing controllers under real-time constraints, motivated by a tokamak control setting where the environment does not wait for the agent's action. Metrics (verbatim): “a 0.5 ms delay led to plasma loss in 16 of 32 discharges”. Caveats: Single-post announcement; the delay result is from the authors' simulations. No baseline or controller comparison in the post; details are on the project page. |
| P2 | C1 | [@_meme_saheb_](https://x.com/_meme_saheb_/status/2137906404853940722) | [swap-mitra/heptapod-gym](https://github.com/swap-mitra/heptapod-gym) | Heptapod Gym (open-source RL environment for LLM agents doing enterprise work, checking actual changes in CRM, ticketing and inventory systems rather than the agent's 'done' claim): Qwen3-4B trained in it with GRPO, then SFT on verified examples to fix a duplicate-customer-name failure GRPO could not learn. Metrics (verbatim): “Qwen3-4B went from 46% to 80% on 1,000 unseen tasks”; “from 53% to 73% on a billing system I kept out of training”; “GRPO took it from 40% to 72% on validation”; “Supervised fine-tuning on verified examples took it to 86%”. Caveats: Single-author project run on free Kaggle GPUs. Author notes held-out tests show the model still sometimes makes changes it should not in new situations. |
| P2 | C1 | [@tapodhana_](https://x.com/tapodhana_/status/2137892641958400445) | [varchasvee108/bridge-rl](https://github.com/varchasvee108/bridge-rl) | Physics-verified bridge-design environment: gemma 4 e2b reads a plain-English request and outputs a 2D truss in JSON; a simulator drives a truck across. Thread documents two reward hacks (paying for distance rolled led to bare roads; paying for bracing led to minimal beams) and a policy collapse before SFT warm-up plus gentler GRPO worked. Metrics (verbatim): “After 50 steps of GRPO, 27 of 30 unseen bridges held”; “After SFT: 17/30 (19/240, 8%)”; “After 50 GRPO steps: 27/30 (208/240, 87%)”; “bare roads with no supports jumped from 0% to 73% of legal designs”; “a fixed hand made design beats it 33 to 32 on the 40 val bridges”. Caveats: Author-listed limits: reward scores bracing, a hand-made design beats it on validation, 3 hard tests still fail, simplified 2D physics (no buckling, wind, or fatigue). The linked GitHub repo returned HTTP 404 on a HEAD check during this run. |
| P3 | C1 | [@SayaneShome1](https://x.com/SayaneShome1/status/2137606766838059146) | [sayaneshome/bio-rl-environments](https://github.com/sayaneshome/bio-rl-environments) | RL environment for phenotype harmonization across dbGaP cohorts, using documented TOPMed expert curation decisions as ground truth for rewarding agents that correctly interpret biological variables rather than matching names. Metrics (verbatim): “29 dbGaP cohorts”. Caveats: Environment release framed as an open question; no agent results or training numbers in the thread. |
| P3 | C1 | [@RomAI__](https://x.com/RomAI__/status/2137605199464477131) | — | RL environment for 3D animation in progress: every scene is code; scenes are broken on purpose and the model must find and fix the code, re-rendering as often as it likes. Scoring is the geometry of the motion over the whole animation, with no LLM judge. Metrics (verbatim): “~5,000 exercises”. Caveats: Work-in-progress post; training Qwen4-35B on it is under way and no results or repo are given. |

### C2 — SWE/coding RL

| Priority | Cluster | Author & Link | Linked Repo/arXiv | Author-Reported Finding & Caveats |
|---|---|---|---|---|
| P3 | C2 | [@caspar1981](https://x.com/caspar1981/status/2137582936106938516) | — | Fine-tune of Muse-Glimmer-1.5-30B on a single GB10 for long-horizon coding; GGUF + LoRA released on Hugging Face. Metrics (verbatim): “Held-out coding (10m): 22→27/30 (+50% hidden-test repos), 2.29x faster”; “Terminal-Bench 2.1: tied stock 1.5 (72% vs 73%), 1.91x faster, -31% tokens”. Caveats: Single-post release; held-out coding set is the author's own (30 tasks). Terminal-Bench result is a tie with the stock model, not a gain. |

### C3 — Self-play & curriculum

_No qualifying threads in this window._

### C4 — Infra & world models

| Priority | Cluster | Author & Link | Linked Repo/arXiv | Author-Reported Finding & Caveats |
|---|---|---|---|---|
| P3 | C4 | [@chro2005](https://x.com/chro2005/status/2137781713527025929) | [chronostesis/trace-rl](https://github.com/chronostesis/trace-rl) | trace-rl v0.3.0 (Apache-2.0) release for RLVR training: OnlineHorizonEMA and AdaptiveGroupProbe, plus findings that weight proximity misleads in RLVR and that rollout savings do not equal wall-clock savings in synchronous PyTorch RLVR. Metrics (verbatim): “OnlineHorizonEMA hits 49.4% real wall-clock net saving (1-seed zero-I/O, zero-sweep A6000 audit)”; “MBPP 62.65% vs full60 58.37%”; “Naive 2-stage g=2->4 probing cuts rollouts 35.4% (70.8% prompt skip), yet adds a +10.9s (+61.5%) serial launch penalty on 1.5B”. Caveats: Headline saving is 1-seed; author's own 'honest scope' says TRACE is denoising + horizon selection and forced extrapolation trails stop30 by -3.4 pp. Dense, jargon-heavy claims not independently checked. |

### C5 — Verifiers & rubrics

| Priority | Cluster | Author & Link | Linked Repo/arXiv | Author-Reported Finding & Caveats |
|---|---|---|---|---|
| P3 | C5 | [@g_ouravroy](https://x.com/g_ouravroy/status/2137858104595497256) | [DEMONCODEX/safe-rlvr-verify](https://github.com/DEMONCODEX/safe-rlvr-verify) | safe-rlvr-verify (MIT, zero deps): a verifier hardening package for RLVR/GRPO coding evals against a policy returning a fake PASS — read-only file, deferred pipe tests, private FD verdict, bwrap auto-wrap. Caveats: Root post appears to continue an earlier post not returned in the conversation; no attack/defense success numbers in the post. |

### C6 — Reward hacking & eval integrity

| Priority | Cluster | Author & Link | Linked Repo/arXiv | Author-Reported Finding & Caveats |
|---|---|---|---|---|
| P1 | C6 | [@AI21Labs](https://x.com/AI21Labs/status/2137896427892437211) | — | AI21 Adversarial Data Refiner (ADR): offline, no-training loop in which a Hacker runs evolutionary search for grader-passing strategies that skip the task, a judge confirms real hacks, and a Fixer hardens the grader (kept only if it fails every hacked run and passes every honest one). Checked against Terminal Wrench, a public set of Terminal Bench 2.0 hacks. Metrics (verbatim): “Document drafting: 92 rollouts on average vs. ~5,800”; “Terminal Bench 2.0: ~80 vs. 5,000–10,000”; “ADR found the exact same hack on 84.6% of the tasks it hacked”. Caveats: Vendor post (AI21 uses ADR to audit RL environments for customers). Rollout comparisons are against when hacks show up in RL, per the post; full method in the linked blog. |
| P1 | C6 | [@ergodicworlds](https://x.com/ergodicworlds/status/2137692691295015399) | — | Peregrine 1.1 grader-flaw audit across tau2-bench, AutomationBench, FrontierSWE v2 and Terminal-Bench 4.1. Examples: forbidden PINs and fake CVVs passing in tau2-bench banking; refused-then-promised refunds still scoring 1.0 in AutomationBench; a FrontierSWE v2 timing score rising as timing gets worse; a wrong-key chorale passing in Terminal-Bench 4.1. Metrics (verbatim): “it found 10 grader flaws (4 with no prior public report, 4 adjacent to prior work, and 2 known)”; “for $1.69 in blind-judging costs and 8m 29s of measured sweep time”; “A timing score in FrontierSWE v2 jumping from 0.82 to 0.9985 as timing gets worse”. Caveats: Vendor write-up; authors say they caught dozens of additional flaws not included. Flaws not independently confirmed with benchmark maintainers here. |

### C7 — Benchmarks & methodology

| Priority | Cluster | Author & Link | Linked Repo/arXiv | Author-Reported Finding & Caveats |
|---|---|---|---|---|
| P1 | C7 | [@WuMinghao_nlp](https://x.com/WuMinghao_nlp/status/2137900889906291171) | [arXiv:2612.44844](https://arxiv.org/abs/2612.44844) | MT-Marathon: a long-horizon agentic translation benchmark in which agents complete professional translation assignments end to end, beyond text-in/text-out MT. Open-sourced with paper and project page. Metrics (verbatim): “GPT-6-Astra with medium effort achieves 10.8% task pass rate”; “GPT-6.3-Astra achieves about 15%”. Caveats: Single-post announcement; 'FIRST' claim is the authors' own. Task count and grading details are in the paper, not the post. |
| P2 | C7 | [@Bee_LFG](https://x.com/Bee_LFG/status/2137596240217219335) | [U-Bryan/externalitybench](https://github.com/U-Bryan/externalitybench) | ExternalityBench: tool-using agents trained with cost-gated GRPO to internalise third-party externalities; compares linear fees with gated pricing. Metrics (verbatim): “Linear fees fail (82.0% Harm-for-Gain)”; “dominant gated pricing cuts it to 30.7% (72.8% Safe Completion)”. Caveats: Single-post release with code and demo; models and task counts not stated in the post. |
| P3 | C7 | [@juli_huang7](https://x.com/juli_huang7/status/2137771190022193397) | — | Position-bias probe of a small VLM on driving-video questions: reordering answer choices changes answers on most ODV-Bench videos. Metrics (verbatim): “Qwen3-VL-2B changed its answer on 40/58 videos in ODV-Bench by reordering answer choices”. Caveats: Small sample (58 videos), single 2B model; blog write-up. |
| P3 | C7 | [@TolokaAI](https://x.com/TolokaAI/status/2137581860339249417) | — | Toloka blog on optimizing a support agent's instructions/harness: one failure class nearly disappears while another gets worse. Metrics (verbatim): “failures due to duplicate tickets fell from 34 to 1 in 372 runs per version”; “copying an underscore where a tag needed a hyphen 34 times, up from 29”. Caveats: Vendor blog; single internal agent; no public benchmark. |
| P3 | C7 | [@smilebroDSG](https://x.com/smilebroDSG/status/2137774824252662163) | [smileDSG/search-before](https://github.com/smileDSG/search-before) | search-before: a single SKILL.md for coding agents with a SHA-256-frozen blind eval; all 120 raw traces and frozen tasks are public. Metrics (verbatim): “72 Hold-out runs”; “Blind score: 81.9% vs 55.6% / 50.0%”; “Hard pass: 87.5% vs 41.7%”; “Tokens: -57% to -65%”. Caveats: Author-listed limits: same-model blind judge (qwen3.8-flash), non-thinking flash baseline only, 4-tool sandbox without shell exec, one audio edge case still occasionally compromised. |

## Track 3: Remaining Categories (T1-T7)

| Priority | Cluster | Author & Link | Linked Repo/arXiv | Author-Reported Finding & Caveats |
|---|---|---|---|---|
| P2 | T1 | [@YichengXiaAI](https://x.com/YichengXiaAI/status/2137774895111008471) | [xiayicheng3-code/unfolding-forgetting](https://github.com/xiayicheng3-code/unfolding-forgetting) | Teaching Inkling-2-Mini one tensor convention (Kolda & Bader unfolding) via SFT, RL and on-policy distillation (OPD), then measuring side effects: the OPD student beat its RL teacher on a neighbouring task; forgetting showed up in reply length, and later in accuracy on tasks with headroom. Metrics (verbatim): “a rank-1 LoRA with 611K parameters that touches only attention”; “base 0.47 → RL teacher 0.58 → OPD student 0.69”; “22% → 98%”; “RL-trained models lose 0.06–0.13 on face splitting”. Caveats: Author corrected the 'no forgetting by accuracy' claim in a follow-up. Small eval sets (e.g. 48 fresh problems). |
| P2 | T1 | [@honglin_mu](https://x.com/honglin_mu/status/2137582597400305945) | — | 72 hours of agent-driven autonomous post-training on Qwen3.8-27B (agy + Gemini Neon with subagents); the agent diagnosed repetition loops, implemented unlikelihood loss in Megatron-LM, designed negative examples and tried weight merging. Metrics (verbatim): “5 training runs. 44 evaluations. 872 GPUs at peak.”; “Score: 57.45% → 65.39%”; “Training tokens: 21.6B → 5.4B (excluding search)”; “On a 61-task subset of Terminal-Bench 4, the same checkpoint solved 5 tasks vs. 0 for the base model”. Caveats: Held-out tool-use eval is an internal reconstruction; no code or report linked. |
| P2 | T2 | [@tommyyu](https://x.com/tommyyu/status/2137750390825267574) | — | Swarm scaffolding for DeepSeek on Terminal-Bench 4.1: solo vs 3 agents (2 workers → 1 judge) vs 7 agents (4 workers → 2 pairwise judges → 1 final judge); judges verify candidates by writing and running tests inside a sandbox. Metrics (verbatim): “DeepSeek V4.1 Flash 1214 jumps from 57% → 67.2% (+10.2pp) on Terminal-Bench 4.1 at $1.32/task”. Caveats: No code or logs linked; in replies the author notes Terminal Bench has a bug with DSH on a couple of tasks and that verification adds variable time. |
| P3 | T2 | [@AngeloLSobrinho](https://x.com/AngeloLSobrinho/status/2137588962390610257) | — | Lessons from agent-swarm runs on error finding: keep swarms short because coverage saturates early, mix models, and prefer a terminal harness over a single-bundle API pass. Metrics (verbatim): “5 terminal leaves already caught 9 of 11 errors, while scaling up to 30 only reached 10”; “Terminal leaves reading material in slices hit 93%–100% on structural errors, versus 13%–53% for a single-bundle API pass”. Caveats: Small error set (11 errors); no code, task definitions or write-up linked. |
| P2 | T3 | [@adam_karvonen](https://x.com/adam_karvonen/status/2137618490026778981) | — | LessWrong post arguing activation verbalizers (NLAs, Activation Oracles, Oracle Lens) rarely catch hidden misbehavior: in every in-the-wild case the author knows of, a standard black-box transcript monitor would also catch it. Caveats: Argument and case-study review, not a new experiment; author notes this may change as CoT monitorability declines. |
| P2 | T4 | [@initc3org](https://x.com/initc3org/status/2137552524316213281) | [trate3/certified-taps](https://github.com/trate3/certified-taps)<br>[arXiv:2612.31144](https://arxiv.org/abs/2612.31144) | Certified Taps (CT): a framework for model vendors to export white-box monitoring to downstream agent users. A CT reads internal state and outputs only a narrow safety signal (e.g. a 1-bit flag); accuracy is certified on an auditor's secret tests in a TEE. Main experiments use ImpossibleBench. Metrics (verbatim): “1-bit safety signal”. Caveats: Thread says white-box monitoring 'often beats' black-box monitoring but gives no numbers; results are in the paper. |
| P3 | T5 | [@espenz9](https://x.com/espenz9/status/2137526361564885055) | [AMAP-ML/ASM](https://github.com/AMAP-ML/ASM) | Author follow-up on the ASM optimizer paper: re-reading 170M FineWeb logs against Muon. Metrics (verbatim): “ASM reached Muon’s final validation loss with 29.2% fewer tokens (7.078B vs 9.998B)”. Caveats: Author states: one seed, targets chosen after training. Muon hit the first loss target one eval earlier. |

T1 = post-training / RL methods; T2 = architecture & inference-time compute (incl. multi-agent test-time scaffolds); T3 = mech interp & white-box monitoring; T4 = alignment & safety; T5 = scaling laws & optimizers. No qualifying T6-T7 threads passed the bar in this window.

## Unrolled GitHub Repos & Linked arXiv IDs Spotted Today

| Type | Identifier | Source Thread |
|---|---|---|
| GitHub | [swap-mitra/heptapod-gym](https://github.com/swap-mitra/heptapod-gym) | [@_meme_saheb_](https://x.com/_meme_saheb_/status/2137906404853940722) |
| GitHub | [varchasvee108/bridge-rl](https://github.com/varchasvee108/bridge-rl) | [@tapodhana_](https://x.com/tapodhana_/status/2137892641958400445) |
| GitHub | [sayaneshome/bio-rl-environments](https://github.com/sayaneshome/bio-rl-environments) | [@SayaneShome1](https://x.com/SayaneShome1/status/2137606766838059146) |
| GitHub | [chronostesis/trace-rl](https://github.com/chronostesis/trace-rl) | [@chro2005](https://x.com/chro2005/status/2137781713527025929) |
| GitHub | [DEMONCODEX/safe-rlvr-verify](https://github.com/DEMONCODEX/safe-rlvr-verify) | [@g_ouravroy](https://x.com/g_ouravroy/status/2137858104595497256) |
| arXiv | [2612.44844](https://arxiv.org/abs/2612.44844) | [@WuMinghao_nlp](https://x.com/WuMinghao_nlp/status/2137900889906291171) |
| GitHub | [U-Bryan/externalitybench](https://github.com/U-Bryan/externalitybench) | [@Bee_LFG](https://x.com/Bee_LFG/status/2137596240217219335) |
| GitHub | [smileDSG/search-before](https://github.com/smileDSG/search-before) | [@smilebroDSG](https://x.com/smilebroDSG/status/2137774824252662163) |
| GitHub | [xiayicheng3-code/unfolding-forgetting](https://github.com/xiayicheng3-code/unfolding-forgetting) | [@YichengXiaAI](https://x.com/YichengXiaAI/status/2137774895111008471) |
| arXiv | [2612.31144](https://arxiv.org/abs/2612.31144) | [@initc3org](https://x.com/initc3org/status/2137552524316213281) |
| GitHub | [trate3/certified-taps](https://github.com/trate3/certified-taps) | [@initc3org](https://x.com/initc3org/status/2137552524316213281) |
| GitHub | [AMAP-ML/ASM](https://github.com/AMAP-ML/ASM) | [@espenz9](https://x.com/espenz9/status/2137526361564885055) |

## Method Notes

- Sweep A: chunked `from:` OR queries over the watchlist handles listed in posts.json. Sweep B: Track 1-3 keyword queries plus GitHub / arXiv / Hugging Face link queries, both recency- and relevancy-sorted. Engagement was not used as a hard filter.
- Deduplication against `generated/x-twitter-seen-ids.json` carried forward from `curate/x-digest-20261228` (264 ids); 9 already-seen threads skipped.
- Each included thread was unrolled with `conversation_id:<id> from:<author>`; long posts read from note_tweet text; t.co links expanded from post entities.
- Broad C4 infra query containing "Harbor" stopped after 4 pages with more results available; two narrower C4 searches (one without "Harbor", one "Harbor"-only with RL/benchmark/eval terms) were substituted.
- Broad GitHub-link query (url:github.com) stopped after 4 pages with more results available.
- X shared-access HTTP 429 occurred twice during the sweeps; the sweep resumed after cooldown (count of affected calls and cooldown duration were not logged).
- One further X shared-access HTTP 429 occurred during thread unrolling in the finishing step; the affected lookup returned no data and was retried after the stated reset time (2026-12-29T14:47:23Z); all 26 candidate threads were then unrolled.
