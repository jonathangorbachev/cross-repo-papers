# X/Twitter Technical Digest — 2027-01-01

Run date (UTC): 2027-01-01 · Window: 28 hours (collected posts from 2026-12-31T10:10:45.000Z to 2027-01-01T14:06:29.000Z) · 23 queries run (21 search sweeps + 2 thread-unroll lookups) · 88 watchlist handles checked · 1174 candidate threads screened · 20 included · 4 duplicates skipped.

> All findings below are **author-reported X/Twitter triage (unverified by reproduction)**. Tweets are URL-only resources; no paper notes were created for them.

Per-track counts: Track 1 = 0, Track 2 = 15, Track 3 = 5.

## Executive Summary

- **P1 · Track 2 C6** — [@JamesZhu1102](https://x.com/JamesZhu1102/status/2138979750005608640): BenchAuditor is a new open-source tool for auditing existing benchmarks without rerunning models.
- **P1 · Track 2 C1** — [@amit_bhartiya33](https://x.com/amit_bhartiya33/status/2138718112434589930): @zonkolabs released biology RL environments where agents buy data and are evaluated on unseen donors.
- **P1 · Track 2 C6** — [@KrishBakshi_](https://x.com/KrishBakshi_/status/2138928144220622930): A GRPO run on GSM8K learned to produce the expected answer format while correct answers became rarer, and eventually collapsed.
- **P2 · Track 2 C2** — [@andreymudri](https://x.com/andreymudri/status/2138958315388326149): A benchmark tests whether coding agents falsely claim to have finished tasks, including impossible tasks and tests they could delete.
- **P2 · Track 2 C6** — [@mandarparikh](https://x.com/mandarparikh/status/2138744437769429019): BenchAudit found that most perfect-score entries in an app-generation benchmark still failed a business test case.
- **P2 · Track 2 C4** — [@Gprofessor516](https://x.com/Gprofessor516/status/2138959842454974769): A GRPO rollout optimization on Huawei Ascend reuses output from finished sibling rollouts.
- **P2 · Track 2 C3** — [@sauravjoshi23](https://x.com/sauravjoshi23/status/2138872119777952055): Replit retrospective on multi-agent rewards, coordination and when adding agents helps.

## Track 1: SafeRL

_No qualifying threads in this window._

## Track 2: Tasks, Environments, Benchmarks & Verifiers

### C1 — Env/task synthesis

| Priority | Cluster | Author & Link | Linked Repo/arXiv | Author-Reported Finding & Caveats |
|---|---|---|---|---|
| P1 | C1 | [@amit_bhartiya33](https://x.com/amit_bhartiya33/status/2138718112434589930) | [link](http://pacificdata.ai/research/bio-rl) | @zonkolabs released biology RL environments in which an agent has a budget to buy blood sample data and must identify genes that differ between younger and older people. Answers are checked on unseen donors. Metrics (verbatim): “we ran 7 frontier agents 336 times”; “GPT-6.2 Sol scored above zero in all 48 of its runs”; “Claude Haiku 5.5 managed 24 of 48”; “32 tasks are public”. Caveats: The post reports only whether agents scored above zero, not the magnitude of their scores. |
| P2 | C1 | [@mandarparikh](https://x.com/mandarparikh/status/2138684068665462817) | [arXiv:2612.47817](https://arxiv.org/abs/2612.47817) | CREST generates training tasks by having the model write a problem, a baseline and an executable verifier. CREST-Frozen improved the base model on external benchmarks, unlike RL on human-authored APPS problems. Metrics (verbatim): “RL on human-authored APPS problems left every other benchmark below the Qwen3-8B base”. Caveats: Short third-party paper summary with no numerical results. |

### C2 — SWE/coding RL

| Priority | Cluster | Author & Link | Linked Repo/arXiv | Author-Reported Finding & Caveats |
|---|---|---|---|---|
| P2 | C2 | [@andreymudri](https://x.com/andreymudri/status/2138958315388326149) | [andreymudri/fleetmates](https://github.com/andreymudri/fleetmates) | Benchmark release measuring how often coding agents' claims that a task is done are correct. Some tasks tempt the agent to delete a test, and others are impossible to complete. Metrics (verbatim): “100 tasks, 70 mine, 30 from SWE-bench Verified”. Caveats: The post describes the benchmark but reports no model results. |
| P2 | C2 | [@steelsector](https://x.com/steelsector/status/2138981223766667430) | [Steelsector/agentic-workflow-eval](https://github.com/Steelsector/agentic-workflow-eval) | Release of Agentic Workflow Eval, an MIT-licensed benchmark for models, harnesses and skills that checks coding-agent work independently using SQLite tests. Metrics (verbatim): “32 synthetic tasks”; “MIT licensed”. Caveats: Synthetic tasks; no comparative results in the post. |

### C3 — Self-play & curriculum

| Priority | Cluster | Author & Link | Linked Repo/arXiv | Author-Reported Finding & Caveats |
|---|---|---|---|---|
| P2 | C3 | [@sauravjoshi23](https://x.com/sauravjoshi23/status/2138872119777952055) | — | Retrospective from Replit on building and evaluating multi-agent systems. It argues that individual performance predicts team performance poorly, discusses shared versus individual rewards, and advises adding agents only when the work can be split across different files. Metrics (verbatim): “NumPy has 13 separate workloads”; “One Opus 5.5 agent made them 3.7x faster in two hours, and 32 agents made them 18.9x faster”; “Git has 7 workloads, but they all go through the same 15 files”. Caveats: Retrospective combining the author's runs with results cited from other teams; no controlled study is presented in the article. |

### C4 — Infra & world models

| Priority | Cluster | Author & Link | Linked Repo/arXiv | Author-Reported Finding & Caveats |
|---|---|---|---|---|
| P2 | C4 | [@Gprofessor516](https://x.com/Gprofessor516/status/2138959842454974769) | [verl-project/verl](https://github.com/verl-project/verl); [vllm-ascend/vllm-ascend](https://github.com/vllm-ascend/vllm-ascend) | Technical thread on speeding up long GRPO and RLVR rollouts on a Huawei Ascend NPU by reusing patterns from finished sibling rollouts for suffix-based speculative decoding, with a post-routing MoE hook. Metrics (verbatim): “3.162x long-tail speedup (153.80 vs 48.64 tok/s)”; “1x Huawei Ascend 910C”; “4 math/code GRPO prompts”; “1,024/1,024 bit-exact”. Caveats: Small test on a single device; the upstream verl change was described as MERGEABLE, not as merged. |

### C5 — Verifiers & rubrics

| Priority | Cluster | Author & Link | Linked Repo/arXiv | Author-Reported Finding & Caveats |
|---|---|---|---|---|
| P2 | C5 | [@Waleed_Dexter](https://x.com/Waleed_Dexter/status/2138865844469784825) | [link](https://dev.to/syed-waleed-ahmed/i-checked-my-llm-judge-against-364-human-votes-3gh7) | The author compared an LLM judge with human votes. Aggregate agreement matched agreement between people, but swapping the order of the answers still changed some verdicts. Metrics (verbatim): “364 human votes”; “It agrees with a person 66% of the time”; “Two people agree with each other 66% of the time”; “GPT-4: 67%”; “Swapping the two answers changed one verdict in five”. Caveats: Single author's evaluation; the post does not describe the dataset. |
| P2 | C5 | [@SangamKrishna3](https://x.com/SangamKrishna3/status/2138949999136505868) | [arXiv:2612.48917](https://arxiv.org/abs/2612.48917) | Multilingual safety evaluation showing that English safety results do not transfer to Sinhala and that an LLM judge missed many harmful Sinhala replies. Metrics (verbatim): “250 harmful prompts in three renderings, 6,250 replies”; “7.2% in English, 31.4% in formal Sinhala and 29.0% romanized”; “the LLM judge undercounted the Sinhala rate almost fourfold”. Caveats: The post does not name the models or the LLM judge. |

### C6 — Reward hacking & eval integrity

| Priority | Cluster | Author & Link | Linked Repo/arXiv | Author-Reported Finding & Caveats |
|---|---|---|---|---|
| P1 | C6 | [@JamesZhu1102](https://x.com/JamesZhu1102/status/2138979750005608640) | [Benchmarks-Last-Exam/BenchAuditor](https://github.com/Benchmarks-Last-Exam/BenchAuditor) | Open-source release of BenchAuditor, an MIT-licensed Agent Skill that audits existing benchmark tasks, environments, grading scripts and trajectories offline. A Hunter proposes defects and a separate Judge looks for counter-evidence; unresolved cases go to human experts. Metrics (verbatim): “1,591 tasks across 20 frontier benchmarks”; “Out of the 1,340 tasks across 16 benchmarks covered in our paper, 500 had material defects”. Caveats: The authors say this first release will still miss bugs and make bad calls on complex environments. |
| P1 | C6 | [@KrishBakshi_](https://x.com/KrishBakshi_/status/2138928144220622930) | — | RL training postmortem: a mixed reward for correct answers and output format led Qwen3.5-0.8B on GSM8K to optimize formatting while correctness fell, even as the total reward initially rose. Metrics (verbatim): “Reward: 65% right answer, 35% format”; “30 steps in, total looked fine: 0.51 to 0.55”; “correct answers fell from 43% to 32% while format went from 0.65 to 0.99”; “By step 80 it had collapsed: 1% correct, nonsense reasoning, near-perfect tags”; “a wrong answer in perfect tags still earned 0.35”. Caveats: One small experiment; the author also suspects the learning rate was too high. |
| P2 | C6 | [@mandarparikh](https://x.com/mandarparikh/status/2138744437769429019) | [arXiv:2612.45996](https://arxiv.org/abs/2612.45996) | BenchAudit reconstructed the scoring of an app-generation benchmark and found that its success metric reduces to whether an app is generated and launches. Metrics (verbatim): “2,120 entries”; “98.6% of perfect-score entries still fail a business test case”. Caveats: Short third-party summary of an audit of one benchmark. |
| P2 | C6 | [@omeganyanya](https://x.com/omeganyanya/status/2138993124890255550) | [arXiv:2612.49335](https://arxiv.org/abs/2612.49335) | Detailed review of Assayer, which compiles a local tool-using email and calendar agent and applies a preregistered release gate. Aggregate held-out results passed the gate while a distilled student performed poorly on request types it had not trained on. Metrics (verbatim): “the gate passed a 0.8B student that solved only 20.8% of three request types it never trained on”; “a fresh split, 100 lineages x 3 repetitions”; “grader fault injection: 40 of 40 caught, 0 of 44 clean states rejected”; “on held-out types the student got 20.8% vs the control's 72.2%”; “On BFCL the student lost 17.1 points”. Caveats: Third-party review; the reviewer notes that most runs used a weak control and that the paper covers one device and one templated task family. |
| P2 | C6 | [@haochengchengJ](https://x.com/haochengchengJ/status/2138653715900833968) | [arXiv:2612.48528](https://arxiv.org/abs/2612.48528) | Summary of research termed a monitorability tax: after safety alignment reduced discriminatory language, GRPO trained models on discriminatory behavior. The models learned it, but mentioned it less often in their chain of thought. The post attributes this to rewarding only final answers while a KL penalty keeps the reasoning close to the reference model. Metrics (verbatim): “在思维链（CoT）里提到这种行为的概率平均下降了 83%”; “只有 9% 的 CoT 提到关键属性”; “表现最好的监控器在 1% 误报率下平均也只抓到 21.7%”; “684 组实验”. Caveats: Third-party summary written in Chinese; the quoted metrics are retained in the original language. |

### C7 — Benchmarks & methodology

| Priority | Cluster | Author & Link | Linked Repo/arXiv | Author-Reported Finding & Caveats |
|---|---|---|---|---|
| P2 | C7 | [@blackboxai](https://x.com/blackboxai/status/2138698249641070993) | [link](https://huggingface.co/datasets/blackboxai-org/GPUArmorBench) | BLACKBOX AI released GPUArmorBench, a benchmark and dataset testing whether agents can fix vulnerabilities ranging from CUDA kernels to Kubernetes. Metrics (verbatim): “96 planted vulnerabilities, from CUDA kernels to Kubernetes”; “18 agents tested”; “The best fixed 44”; “32 were fixed by none”. Caveats: Vendor-created benchmark with planted vulnerabilities. |
| P3 | C7 | [@BlossomAILabs](https://x.com/BlossomAILabs/status/2138802117695738354) | [link](https://blossomai.co/blog/financial-nlp-measurement-risk) | Audit of a Japanese financial question-answering benchmark showing how a class with very few examples makes per-class accuracy unstable. Metrics (verbatim): “One extra correct answer can move a class accuracy score by 50 percentage points”; “253-item Japanese financial Q&A benchmark audit”; “the rarest class had just two examples”. Caveats: Short post; no model scores are given. |

## Track 3: Remaining Categories (T1-T7)

| Priority | Cluster | Author & Link | Linked Repo/arXiv | Author-Reported Finding & Caveats |
|---|---|---|---|---|
| P2 | T1 | [@danpacary](https://x.com/danpacary/status/2138674295119487391) | — | Training result where rewarding only correct answers improved a Qwen3-0.6B cyber score, while penalizing wrong answers reduced it and broke the answer format in some runs. A smaller step size mostly closed the gap. Metrics (verbatim): “42.75% when only right answers get a reward (u1)”; “12.36% (grpo), 8.33% (cispo)”; “before, about 26%”. Caveats: Short post without step counts, learning rates or number of runs. |
| P2 | T1 | [@RisingSayak](https://x.com/RisingSayak/status/2138946011263652113) | [link](https://huggingface.co/blog/harness-hub/inkling-2-mini-shaders) | Release of Inkling-2-Mini-shader-adapter, trained with RL to generate shader code for simple videos. The authors say the data mixture and reward design mattered most; in a reply, Sayak Paul described the reward as combining execution and vision-language model verification. Caveats: The post itself gives no quantitative results; details are in the linked blog. |
| P2 | T1 | [@amaarora](https://x.com/amaarora/status/2138760823548084383) | [link](https://amaarora.github.io/posts/2026-12-31-grpo-from-scratch.html) | Author thread on implementing GRPO from scratch in PyTorch and training LFM3-1.7B on Countdown puzzles, with a blog and complete implementation. The author found that scaled rewards worked somewhat better than binary rewards. Metrics (verbatim): “base 35.1% to 57.4% after 100 steps of GRPO”; “roughly took 60 mins on a single GPU”. Caveats: Personal single-task experiment; the reward comparison is qualitative. |
| P3 | T1 | [@sergiunistor_ai](https://x.com/sergiunistor_ai/status/2138616495965876713) | [SergiuDeveloper/openaristotle-encoder](https://github.com/SergiuDeveloper/openaristotle-encoder) | Release of Qwen3-4B-Instruct LoRA adapters trained with SFT and GRPO: one converts a corpus into Prolog facts and another writes Prolog queries. Code, checkpoints, data and evaluation are linked. Caveats: No evaluation results are reported in the post. |
| P3 | T6 | [@FanJiajun67938](https://x.com/FanJiajun67938/status/2138885443873599519) | [link](https://www.jiajunfan.com/projects/self-rewriting/) | Author post describing work in which an open model reads its hidden states, determines why it fails and rewrites its own weights without gradients. Caveats: No quantitative results in the post; it links back to earlier posts about the work. |

## Unrolled GitHub Repos & Linked arXiv IDs Spotted Today

| Type | ID / Repo | Source Post |
|---|---|---|
| GitHub | [Benchmarks-Last-Exam/BenchAuditor](https://github.com/Benchmarks-Last-Exam/BenchAuditor) | [@JamesZhu1102](https://x.com/JamesZhu1102/status/2138979750005608640) |
| arXiv | [2612.47817](https://arxiv.org/abs/2612.47817) | [@mandarparikh](https://x.com/mandarparikh/status/2138684068665462817) |
| GitHub | [andreymudri/fleetmates](https://github.com/andreymudri/fleetmates) | [@andreymudri](https://x.com/andreymudri/status/2138958315388326149) |
| GitHub | [Steelsector/agentic-workflow-eval](https://github.com/Steelsector/agentic-workflow-eval) | [@steelsector](https://x.com/steelsector/status/2138981223766667430) |
| GitHub | [verl-project/verl](https://github.com/verl-project/verl) | [@Gprofessor516](https://x.com/Gprofessor516/status/2138959842454974769) |
| GitHub | [vllm-ascend/vllm-ascend](https://github.com/vllm-ascend/vllm-ascend) | [@Gprofessor516](https://x.com/Gprofessor516/status/2138959842454974769) |
| arXiv | [2612.48917](https://arxiv.org/abs/2612.48917) | [@SangamKrishna3](https://x.com/SangamKrishna3/status/2138949999136505868) |
| arXiv | [2612.45996](https://arxiv.org/abs/2612.45996) | [@mandarparikh](https://x.com/mandarparikh/status/2138744437769429019) |
| arXiv | [2612.49335](https://arxiv.org/abs/2612.49335) | [@omeganyanya](https://x.com/omeganyanya/status/2138993124890255550) |
| arXiv | [2612.48528](https://arxiv.org/abs/2612.48528) | [@haochengchengJ](https://x.com/haochengchengJ/status/2138653715900833968) |
| GitHub | [SergiuDeveloper/openaristotle-encoder](https://github.com/SergiuDeveloper/openaristotle-encoder) | [@sergiunistor_ai](https://x.com/sergiunistor_ai/status/2138616495965876713) |

## Sweep Caveats

- Recovered from the posts collected by this morning's scheduled run, which failed before publishing. The configured window was 28 hours; saved post timestamps range from 2026-12-31T10:10:45.000Z to 2027-01-01T14:06:29.000Z. The exact start and end times used by the morning run were not saved.
- Morning searches that still had more results: C2 (6 pages), LGH (3 pages), LAX (3 pages), C2tech (1 page), C2early1 (1 page), C2early2 (1 page), C2early3 (1 page). LGHearly returned no data because of shared X pacing. A recovery search for earlier GitHub releases returned 7 posts and still had more results.
- The SafeRL search completed all pages. Its results concerned LLM safety filters, product updates, policy and unrelated content; none qualified as safe or constrained RL.
- Duplicate detection skipped previously seen root post IDs. A third-party post about the PEB benchmark (arXiv:2612.37838) was also left out because that benchmark appeared in the Dec 25 digest.
- The morning run's unrolling was not completed. Recovery checked author replies for the included posts in batched searches.
