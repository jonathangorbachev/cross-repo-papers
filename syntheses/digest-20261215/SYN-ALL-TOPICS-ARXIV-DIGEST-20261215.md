---
type: synthesis
status: retrieved-evidence-pattern
provenance: first-party-digest-import
synthesis_id: SYN-ALL-TOPICS-ARXIV-DIGEST-20261215
question: "What does the frozen December 15, 2026 topic-scoped arXiv & LessWrong digest add to this vault, identity by identity, and what may and may not be read from it?"
created_from_corpus: corpus-92b04db81c08890e2d3e26df
digest_artifact: attachments/arxiv-digest-20261215/digest.md
digest_sha256: a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42
digest_dates: ["2026-12-15"]
experiment_sources: []
eligibility_rule: "An arXiv identity enters as PPR-DOI-* if it resolves through the official arXiv export API and its DataCite repository-DOI record agrees on title, ordered authors, year, landing page and Submitted/v1 date, with live abstract page captured; otherwise an API-verified arXiv record enters as PPR-ARXIV-*. LessWrong/AF posts enter as URL-only typed resources with no invented PPR-* ID."
direct_studies: []
indirect_studies: []
excluded_studies: []
coverage_receipt: generated/all-topics-arxiv-digest-20261215-coverage.json
collection_readme: papers/digest-20261215/README.md
recall_gate: "RECALL_GATE_BLOCKED for any new experiment; this is a curation import and authorizes no spend"
tags: [synthesis, digest-import, topic-scoped, coverage, provenance, first-party]
---

# December 15, 2026 topic-scoped arXiv & LessWrong digest: import, reconciliation and boundary

## Decision

**The digest is imported, and its declared counts reconcile with an independent enumeration.** 154 annotated arXiv identities for a closed denominator of 154: **132 new canonical active notes** (132 `PPR-DOI-*` DataCite-verified, 0 `PPR-ARXIV-*` API-only) and **22 identities already canonical in the vault and not duplicated**. Per-section counts checked across 7 topic sections (0 mismatches). In addition, **11 LessWrong / Alignment Forum technical posts** (Dec 14–15, 2026) are preserved as URL-only typed resources with no invented `PPR-*` ID.

## Retrieval coverage and the closed-world denominator

| Quantity | Digest's own declaration | Independently enumerated here | Agreement |
|---|---|---|---|
| Screened unique records | `2977` (declared) | **not recounted** | declared only |
| Shortlisted records | `488` (declared) | **not recounted** | declared only |
| Annotated arXiv identities | 154 | 154 ledger rows | yes |
| Targeted full text | 52 | 52 | yes |
| Abstract only | 102 | 102 | yes |
| P1 priority rows | 86 | 86 | yes |
| † rows (pre-window holds) | — | 5 | enumerated |
| **arXiv Denominator** | 154 annotated | **154** | closed |
| LessWrong / AF posts (URL-only) | 11 | 11 | yes (no `PPR-*` ID) |

Denominator hash (sorted arXiv ids, newline-joined): `560e5805c7e3cef94dc7d9da6232e3f42acce691d5b22a5015044ae73bb002a6`.

## What the digest adds to each section

| Section | Annotated | Full text | P1 | P1 reading order (priority, not evidence) |
|---|---|---|---|---|
| Pre-training | 27 | 11 | 15 | `2605.14200`, `2606.26705`, `2612.12284`, `2612.12933`, `2612.19608`, `2612.19886` … |
| Mid-training | 2 | 1 | 1 | `2612.21479` |
| Post-training | 35 | 14 | 22 | `2509.01363`, `2510.08308`, `2604.24357`, `2607.14552`, `2607.14952`, `2611.25191` … |
| Mechanistic interpretability | 38 | 10 | 22 | `2605.28512`, `2606.03280`, `2607.20379`, `2608.10566`, `2608.20569`, `2612.18988` … |
| AI safety and alignment | 24 | 8 | 16 | `2607.01859`, `2607.03215`, `2607.05545`, `2610.10947`, `2610.32531`, `2612.09477` … |
| Model dynamics and physics | 21 | 4 | 4 | `2605.10528`, `2612.20195`, `2612.20275`, `2612.20949` |
| Broader very interesting machine learning | 7 | 4 | 6 | `2611.30835`, `2612.03355`, `2612.19047`, `2612.21343`, `2612.22117`, `2612.22475` |

## Reused identities (pre-existing in vault)

- `2608.10566` [[papers/digest-20261208/PPR-DOI-8BF8898C57BE78A4.md\|Iterative Erasure Counts Depend on the Choice of Coordinates]] — SHA-256 `ff2ada3d914066697198385fcd720ee4d702200273fbf9c5c0796e168d773d17`; version drift recorded, note left byte-identical.
- `2608.13545` [[papers/digest-20261008/PPR-DOI-ECBD894D89A213E2.md\|LittleLearner: Language Models Under Pedagogically Controlled Knowledge Exposure]] — SHA-256 `34a1682f6323d415bfbdd6c4207a945708a9dd29275c510eb53d84b3eef44743`; version drift recorded, note left byte-identical.
- `2608.20569` [[papers/digest-20261210/PPR-DOI-935DAFD2D8382CC4.md\|Open-Weight Masked Introspection: Measuring What Language Models Can Report About Their Own Computation]] — SHA-256 `0db2acbda32d4b1fc205c08b42cf51617b5c2204f6b2195fa2d68c291f219f59`; version drift recorded, note left byte-identical.
- `2610.10947` [[papers/digest-20261008/PPR-DOI-5CDC9444B26B34C9.md\|RH-Detect: A Unified Benchmark for Reward Hacking Detection]] — SHA-256 `59f971d4035b3b11df2e00b663f598e67566a24eb7fab3385956826b2b85db15`; version drift recorded, note left byte-identical.
- `2610.30078` [[papers/digest-20261208/PPR-DOI-F47754373604FDAE.md\|The Dynamics of RMSProp Beyond the Stability Threshold]] — SHA-256 `84fa50dfd52feb8bc117665c37d0b99f6c01690bddfba9dfee563b93df93c7de`; version drift recorded, note left byte-identical.
- `2611.09196` [[papers/digest-20261109/PPR-DOI-2E66DA4F7CEBED9E.md\|Calibrated concept profiles: making the reading of a model's neurons a measurement]] — SHA-256 `39aa3cb241f17821c1e3bc60383a84984ad35aab329763a8862b11e85c73bd7f`; version drift recorded, note left byte-identical.
- `2611.30835` [[papers/digest-20261208/PPR-DOI-E5BA5ECE4A41B8ED.md\|The KL Divergence Is Never Negative, Except in PyTorch]] — SHA-256 `1f661a79555c5d13eaef773389ae6f1f3ee64a1648e8811a8e75c3f1f9078d8e`; version drift recorded, note left byte-identical.
- `2611.41293` [[papers/digest-20261130-20261203/PPR-DOI-843F821453381882.md\|Knowing is not using: controlling reactivity in a repeated trust game]] — SHA-256 `25379e7b065a16de9793b330861919f9064dadec37b4e7820e38efdd7ad20570`; version drift recorded, note left byte-identical.
- `2612.03355` [[papers/digest-20261130-20261203/PPR-DOI-A9F2B35940C92F68.md\|LatentCommBench: Benchmarking and Diagnosing Latent Communication in Multi-Agent LLM Systems]] — SHA-256 `ed4343a4f324fdd250438ec015d5bc3fa2951a6dd19afe6d08a2f59121fdd7d4`; version drift recorded, note left byte-identical.
- `2612.07486` [[papers/digest-20261207/PPR-DOI-BE9C29DF1FBA5D17.md\|Rate, class, and the missing conserved quantity in language models]] — SHA-256 `7dfd210f2e0bdfc53bb39dc17d4a618a6b55e7be3843c453f64e2dd4a060d99c`; version drift recorded, note left byte-identical.
- `2612.09209` [[papers/digest-20261208/PPR-DOI-D2460B99A574A413.md\|Rarity is Specificity: A Zipf Scaling Law of Context for Rare Words in Large Language Models]] — SHA-256 `4b057574c0266dc5da0b1e4e661c5dd75bf613546aff7ec163cd2f1fa641b958`; version drift recorded, note left byte-identical.
- `2612.09477` [[papers/digest-20261208/PPR-DOI-EFCE77E0EC8C755E.md\|RudderBench: Benchmarking Loss of Control in Autonomous Task Execution by LLM Agents]] — SHA-256 `cb2ff251ccafb3ee733f4a411b0907e06ff25d48d290fe94ae9a10c56272f88a`; version drift recorded, note left byte-identical.
- `2612.10623` [[papers/digest-20261208/PPR-DOI-A7676CB7D243E8A4.md\|HARLEY: Measuring single-turn misalignment under user pressure with matched controls]] — SHA-256 `0ca5e08dcb5c2e4f24b2059b063ff9c238d312275b48aa6fecc610bf73ee3c84`; version drift recorded, note left byte-identical.
- `2612.10720` [[papers/digest-20261208/PPR-DOI-F9C67D0A4F026960.md\|Small Steps or Many Trees? An Exact Theory of Boosting in High Dimensions]] — SHA-256 `c1dd61116083274941e2f8ee06c711a84fbaa41ed75db323323c466c9a1583b6`; version drift recorded, note left byte-identical.
- `2612.11315` [[papers/digest-20261208/PPR-DOI-72E05959EA3D492C.md\|Post-training LLMs could have parameter updates with power-law decayed spectra under Hadamard division]] — SHA-256 `95d3f83febc35c5b122d3d258754b65168e72557fef11ed9569af21d591352ec`; version drift recorded, note left byte-identical.
- `2612.11691` [[papers/digest-20261208/PPR-DOI-1CDC229C4B9BC841.md\|Imitation Imports a Teacher's Mistakes; Selection Entrenches the Student's Own]] — SHA-256 `b1acaa6251743dace35becaccc037a0c0526df3ad0b2c9f8032c3804f8176bb9`; version drift recorded, note left byte-identical.
- `2612.12284` [[papers/digest-20261209/PPR-DOI-494D414559847C70.md\|The Nature of Optimization in Deep Learning]] — SHA-256 `274b9c4ab0fee242b305f07ecda00c5f77c4c9152b45416ba1aec8f26ff8c3cc`; version drift recorded, note left byte-identical.
- `2612.12933` [[papers/digest-20261209/PPR-DOI-DCF9AECB24D498C9.md\|Poisson-Kernel Attention Initialization for Sparse MoE Pretraining]] — SHA-256 `5dd1d8fdb839add61a21a87be78e9e00682e4ce1087a531da699b2b17281086f`; version drift recorded, note left byte-identical.
- `2612.14065` [[papers/digest-20261210/PPR-DOI-E313B5DE968E51A7.md\|Which Way Does the Bias Go? The Implied Objectives of Reward-Dependent Sampling in RLVR]] — SHA-256 `84faea22008ac5f5d59d34d6721038eca11c5ae9692259f9a047fa08812c819c`; version drift recorded, note left byte-identical.
- `2612.18672` [[papers/digest-20261214/PPR-DOI-9724A01E08396AD2.md\|Refusal Beyond Training Depth: Representation-Behavior Dissociation in Looped Language Models]] — SHA-256 `9453280944d35500055efc4635cfe6d56bcef577d0bd7bc40bc08122cac65079`; version drift recorded, note left byte-identical.
- `2612.18699` [[papers/digest-20261214/PPR-DOI-28BEA8C4AC20F5C2.md\|Pretraining Loss Landscape Predicts Downstream Task Performance of Instruction-tuned and Quantized Large Language Models]] — SHA-256 `45669054089fe5193483419ce5ae8ebb939f91c5b005e0f1b4315442281bd7d6`; version drift recorded, note left byte-identical.
- `2612.18988` [[papers/digest-20261214/PPR-DOI-5931AC5CA4504B80.md\|Looking Without Seeing: Visual Grounding Is Frozen at the Prompt in Vision-Language Models]] — SHA-256 `41ed51529e5c0ffe2fd7697401ec452367079ee2902feed7f2845f665f53cc96`; version drift recorded, note left byte-identical.

## LessWrong & Alignment Forum URL-only resources (Dec 14–15, 2026; no invented `PPR-*` ID)

| Priority | Topic | Post (Author, Forum) | Author-reported finding (triage, NOT vault-audited) |
|---|---|---|---|
| P1 | AI safety and alignment (T5.2 / T4.3 / T3.4) | [Which Tokens Lead to Emergent Misalignment?](https://www.lesswrong.com/posts/nNRjym2oPqq26hQdR/which-tokens-lead-to-emergent-misalignment) (Brendan Long, LW) | Using EK-FAC output-token influence functions on OLMo 3 7B LoRA fine-tuned across Wang et al. bad-advice datasets (5,900 training examples per domain: career, health, legal, math) and AestheticEM, masking the top 20% of reply tokens removes most broad emerg... |
| P1 | AI safety and alignment (T5.2 / T4.4 / T3.1) | [Stress-testing activation-based interventions against reward hacking in RL](https://www.lesswrong.com/posts/28KDewZZAF6eZbkRL/stress-testing-activation-based-interventions-against-reward) (Yelarys Yertaiuly, LW) | Stress-testing activation-based interventions on Qwen3-4B across a coding task and a forbidden-file Countdown task, the authors show that CAFT-style direction removal masks reward hacking during training (no more than 6 cheating answers out of 51,200 per ru... |
| P1 | AI safety and alignment (T5.1 / T4.1 / T3.1) | [Dissociated Reasoning: RL Can Make a Model's Answer Contradict Its Own Chain of Thought](https://www.lesswrong.com/posts/YRPpy5X5ABMF3QAGY/dissociated-reasoning-rl-can-make-a-model-s-answer-1) (chrisge, LW) | Across five environments and two models under GRPO with a KL penalty, Qwen3.5-9B dissociates in 4/5 environments and Inkling 2 Mini in 3/4—producing trained answers that contradict their chains of thought—whereas omitting the KL penalty yields biased reason... |
| P1 | Mechanistic interpretability (T4.3 / T5.1) | [There may be no clean direction for deception in language models](https://www.lesswrong.com/posts/6YPufbjBnBGL9JxsE/there-may-be-no-clean-direction-for-deception-in-language) (selviarora, LW) | Testing Apollo's released instructed-pairs deception probe on Llama-3.3-70B-Instruct (layer 22), the author finds that despite its 0.96-0.999 AUROC on realistic scenarios, it tracks instructions to give a wrong answer rather than actual deception: across 2,... |
| P2 | AI safety and alignment (T5.2 / T3.3) | [Basic properties of distillation seem under-researched in AI safety](https://www.lesswrong.com/posts/3ookadcvsjDFvo5rb/basic-properties-of-distillation-seem-under-researched-in-ai) (David Africa, LW) | Africa argues that distillation is central to modern LLM pipelines—such as DeepSeek V4 and NVIDIA Nemotron 3 Ultra folding 10+ specialist teachers back into one model, alongside cheaper-model distillation (Gemini 1.5 Flash from 1.5 Pro) and frontier extract... |
| P2 | Model dynamics and physics (T6.3 / T6.2 / T4.1) | [The learning theory-many body correspondence: Part 4](https://www.lesswrong.com/posts/rNbPcmFehiNWFSvBF/the-learning-theory-many-body-correspondence-part-4) (Max Hennick, LW) | Hennick extends his many-body learning-theory framework to layered and iterative computations by defining clocked classes and a state tensor over intermediate states, proving Proposition 5 (Causality) and Proposition 6 (Composition) for layered classes unde... |
| P2 | AI safety and alignment (T5.4 / T7.1) | [LLM Agents Are Measurably Unreliable: 68% of the Time, It Works Every Time](https://www.lesswrong.com/posts/sxsbAqaJFoqbFgFaM/llm-agents-are-measurably-unreliable-68-of-the-time-it-works) (omegastick, LW) | Analyzing almost a thousand software, configuration, and infrastructure tasks completed by LLM agents over ten weeks, the author reports that agent "done" outputs matched the spec 68% of the time overall (88% for small tasks versus 40% for large tasks, with... |
| P2 | AI safety and alignment (T5.1 / T4.2 / T5.3) | [Detecting Phantom Transfer Poisoning in Datasets Across Model Families](https://www.lesswrong.com/posts/GbRKm3LRE9kqKGRCf/detecting-phantom-transfer-poisoning-in-datasets-across) (Shimin Zhang, LW) | Zhang extends GradDiff—using 50 self-described SAE latent features per entity across 4 entities (Reagan, UK, Catholicism, Stalin) from Draganov et al. 2026—to detect Gemma-3-12B Phantom Transfer poisoning across 3 student model families (Qwen3-8B, Llama3.1-... |
| P2 | AI safety and alignment (T5.4 / T5.2) | [Making My First AI Safety Eval Environment](https://www.lesswrong.com/posts/Q2ZbkXggaTXGuArrP/making-my-first-ai-safety-eval-environment) (ashim-mahara, LW) | The author builds Fathom, a turn-based FastAPI fishing simulation honeypot with deliberate flaws, to evaluate rule-breaking and misalignment in Fable 5.1 and GPT-6 Astra via OpenRouter and Inspect AI. In 20 post-season runs, Fable 5.1 sold post-season in 4/... |
| P2 | AI safety and alignment (T5.4 / T5.1) | [System-prompt wording substantially affects measured sandbagging](https://www.lesswrong.com/posts/9rxCaBuLFuMefuNeX/system-prompt-wording-substantially-affects-measured) (Pierre L., LW) | Evaluating Claude Sonnet 5.5, DeepSeek V4 Pro, and Gemma 4 12B on 300 WMDP and 300 MMLU questions across a neutral baseline, a control prompt (C), and 5 sandbagging system-prompt variants (P1 to P5), the author shows that sandbagging selectivity (dangerous-... |
| P3 | Model dynamics and physics (T6.3 / T7.1) | [Imperfect Reconstruction in Condensation](https://www.lesswrong.com/posts/uMBDCu2KM2tE3bChJ/imperfect-reconstruction-in-condensation) (Roman Malov, LW) | Roman Malov proves a lemma extending Theorem 6.8 of Condensation: A Theory of Concepts (Eisenstat, 2025) by relaxing latent variable models from deterministic reconstruction of observables to imperfect reconstruction with bounded conditional entropy of each... |

## Digest-proposed tests (reproduced; neither executed nor adopted)


## Provenance

- Frozen artifact: `attachments/arxiv-digest-20261215/digest.md` SHA-256 `a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42`; annotations, appendix, coverage, receipt and LessWrong annotations frozen beside it (`SOURCE.json` binds every hash).
- Identity captures: `.cache/arxiv-digest-20261215/`; every note records the SHA-256 of its own captures.
- Corpus binding: `corpus-92b04db81c08890e2d3e26df`, the exact id in [[Corpus Snapshot Receipt]].

## Claim boundary

- No note here is evidence for a claim. `positive_evidence_eligible: false` and `scientific_claim_eligibility: not-assessed` are set on every new note.
- The recall gate stays blocked: this import authorizes no experiment and no spend.

## Related work

- [[maps/Literature Map]] — dated digest entries.
- [[syntheses/README]] — synthesis index.
- [[papers/digest-20261215/README]] — the collection index for this digest.

