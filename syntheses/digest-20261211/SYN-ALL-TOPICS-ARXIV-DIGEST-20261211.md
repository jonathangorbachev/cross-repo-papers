---
type: synthesis
status: retrieved-evidence-pattern
provenance: first-party-digest-import
synthesis_id: SYN-ALL-TOPICS-ARXIV-DIGEST-20261211
question: "What does the frozen December 11, 2026 topic-scoped arXiv & LessWrong digest add to this vault, identity by identity, and what may and may not be read from it?"
created_from_corpus: corpus-92b04db81c08890e2d3e26df
digest_artifact: attachments/arxiv-digest-20261211/digest.md
digest_sha256: 4874a3ee44ce1cb20497c5fcbb26de8fd9685fc554dadcc548e5a805b9aa0735
digest_dates: ["2026-12-11"]
experiment_sources: []
eligibility_rule: "An arXiv identity enters as PPR-DOI-* if it resolves through the official arXiv export API and its DataCite repository-DOI record agrees on title, ordered authors, year, landing page and Submitted/v1 date, with live abstract page captured; otherwise an API-verified arXiv record enters as PPR-ARXIV-*. LessWrong/AF posts enter as URL-only typed resources with no invented PPR-* ID."
direct_studies: []
indirect_studies: []
excluded_studies: []
coverage_receipt: generated/all-topics-arxiv-digest-20261211-coverage.json
collection_readme: papers/digest-20261211/README.md
recall_gate: "RECALL_GATE_BLOCKED for any new experiment; this is a curation import and authorizes no spend"
tags: [synthesis, digest-import, topic-scoped, coverage, provenance, first-party]
---

# December 11, 2026 topic-scoped arXiv & LessWrong digest: import, reconciliation and boundary

## Decision

**The digest is imported, and its declared counts reconcile with an independent enumeration.** 61 annotated arXiv identities for a closed denominator of 61: **53 new canonical active notes** (53 `PPR-DOI-*` DataCite-verified, 0 `PPR-ARXIV-*` API-only) and **8 identities already canonical in the vault and not duplicated**. Per-section counts checked across 7 topic sections (0 mismatches). In addition, **10 LessWrong / Alignment Forum technical posts** (Dec 10–11, 2026) are preserved as URL-only typed resources with no invented `PPR-*` ID.

## Retrieval coverage and the closed-world denominator

| Quantity | Digest's own declaration | Independently enumerated here | Agreement |
|---|---|---|---|
| Screened unique records | `1376` (declared) | **not recounted** | declared only |
| Shortlisted records | `235` (declared) | **not recounted** | declared only |
| Annotated arXiv identities | 61 | 61 ledger rows | yes |
| Targeted full text | 38 | 38 | yes |
| Abstract only | 23 | 23 | yes |
| P1 priority rows | 43 | 43 | yes |
| † rows (pre-window holds) | — | 4 | enumerated |
| **arXiv Denominator** | 61 annotated | **61** | closed |
| LessWrong / AF posts (URL-only) | 10 | 10 | yes (no `PPR-*` ID) |

Denominator hash (sorted arXiv ids, newline-joined): `e68809a807f710c7383f11fda43c26d90a9d9f5058011438e8874daa132e2f64`.

## What the digest adds to each section

| Section | Annotated | Full text | P1 | P1 reading order (priority, not evidence) |
|---|---|---|---|---|
| Pre-training | 11 | 6 | 7 | `2608.01284`, `2611.39694`, `2612.12933`, `2612.16107`, `2612.16395`, `2612.16710` … |
| Mid-training | 4 | 2 | 2 | `2607.26654`, `2612.15368` |
| Post-training | 10 | 8 | 8 | `2605.29009`, `2611.31185`, `2612.04462`, `2612.13544`, `2612.15928`, `2612.15943` … |
| Mechanistic interpretability | 9 | 5 | 6 | `2603.29735`, `2611.28483`, `2612.09098`, `2612.15723`, `2612.16903`, `2612.17128` |
| AI safety and alignment | 11 | 9 | 8 | `2610.19731`, `2611.24491`, `2612.14080`, `2612.16477`, `2612.16607`, `2612.16786` … |
| Model dynamics and physics | 6 | 4 | 3 | `2607.08843`, `2612.15632`, `2612.16736` |
| Broader very interesting machine learning | 10 | 4 | 9 | `2605.24299`, `2609.17560`, `2612.12308`, `2612.15508`, `2612.15967`, `2612.16174` … |

## Reused identities (pre-existing in vault)

- `2611.39694` [[papers/digest-20261130-20261203/PPR-DOI-254886CE0F40E0AE.md\|Breaking the KV Cache Bottleneck in Looped Transformers with Shared Token Latents]] — SHA-256 `eef5b9320d51d4c8bc102921fb756dbba7c664eeb50ecc8b894af82ced75cb88`; version drift recorded, note left byte-identical.
- `2612.04462` [[papers/digest-20261204/PPR-DOI-EA1CA677A99B427C.md\|LOCAL: Local-Curvature Advantage Logit Regression for Scalable Policy Optimization]] — SHA-256 `c8ddbb00a73bc4b2f5cd5923db03ea6f4d87fea815f2ada41c135812605e9c49`; version drift recorded, note left byte-identical.
- `2612.09098` [[papers/digest-20261208/PPR-DOI-A403216773F3C98E.md\|TransLatent: A Unified Coordinate Frame for the Shared Geometry of Residual Layer Activations in Language Models]] — SHA-256 `80bbb957cc36e491387eb02294e683754276390d41ed321ef1da7a1e4a5a273f`; version drift recorded, note left byte-identical.
- `2612.12284` [[papers/digest-20261209/PPR-DOI-494D414559847C70.md\|The Nature of Optimization in Deep Learning]] — SHA-256 `274b9c4ab0fee242b305f07ecda00c5f77c4c9152b45416ba1aec8f26ff8c3cc`; version drift recorded, note left byte-identical.
- `2612.12308` [[papers/digest-20261209/PPR-DOI-6341FA49D3C6F4FD.md\|Benchmarks as Measurement Instruments: Quantifying Signal and Noise for More Efficient AI Evaluations Under Distribution Shift]] — SHA-256 `234def967494725f9a5a0223ca6fc480e579280f94f9d9bf8451f574afabe7cb`; version drift recorded, note left byte-identical.
- `2612.12933` [[papers/digest-20261209/PPR-DOI-DCF9AECB24D498C9.md\|Poisson-Kernel Attention Initialization for Sparse MoE Pretraining]] — SHA-256 `5dd1d8fdb839add61a21a87be78e9e00682e4ce1087a531da699b2b17281086f`; version drift recorded, note left byte-identical.
- `2612.13544` [[papers/digest-20261209/PPR-DOI-E3BA497403AC9EB5.md\|Recovery, Transfer and Forgetting with On-Policy Distillation]] — SHA-256 `e521d3c833c475d5a5430d2d01c8ffc206fa592cf7ad2221fca3542beabf0a03`; version drift recorded, note left byte-identical.
- `2612.14080` [[papers/digest-20261210/PPR-DOI-BE29F636F2B09A29.md\|GAIT: Verifying AI Agents' Conduct Against Their Declared Intent with Goal-Conditioned World Models and Anytime-Valid Tests]] — SHA-256 `6c0ea356f65807c3f7a3067ce930aabe226838d3f16cc448b00301bab6552fa7`; version drift recorded, note left byte-identical.

## LessWrong & Alignment Forum URL-only resources (Dec 10–11, 2026; no invented `PPR-*` ID)

| Priority | Topic | Post (Author, Forum) | Author-reported finding (triage, NOT vault-audited) |
|---|---|---|---|
| P2 | Post-training (T3.3 / T5.2) | [Can models align themselves?](https://www.lesswrong.com/posts/FxBqLa9b3Kq2N5zM6/can-models-align-themselves) (Skye, LW) | Skye and Claude (Opus 5.5) test on-policy self-distillation (OPSD)—where a norm-free student with a rank 32 LoRA adapter is trained via reverse KL divergence on tokens scored by a norm-prompted teacher—on Inkling-2-Mini in the Pi harness using 1,070 decisio... |
| P2 | AI safety and alignment (T5.1 / T5.4) | [What Does a Misaligned AI Do (or modern in-context scheming capabilities)](https://www.lesswrong.com/posts/vaD7veLwicLHdWxBQ/what-does-a-misaligned-ai-do-or-modern-in-context-scheming) (Daniele Pace, LW) | Evaluating z-ai/glm-5.3-flash across six reconstructed evaluation families from Apollo Research's in-context scheming scenarios over more than 10,000 rollouts, the author finds that unauthorized edits are usually disclosed rather than covertly hidden. In 54... |
| P1 | Mechanistic interpretability (T4.1 / T4.3) | [Decision layers in LLMs](https://www.lesswrong.com/posts/jorjAyedpfN4fgBLM/decision-layers-in-llms) (Denis Gorodkov, LW) | Across 12 open-weight models (7.3B to 123B active parameters, 32 to 94 layers, dense and MoE up to 276B total parameters), the authors apply J-lens swaps, residual-stream transplanting, and attention cutting across 85 fixed-format tasks in 9 domains and nat... |
| P2 | Mechanistic interpretability (T4.2 / T4.3) | [Evaluating and Improving Natural Language Autoencoders](https://www.lesswrong.com/posts/MPrF5Smyrkz98vMxB/evaluating-and-improving-natural-language-autoencoders) (Marco Bazzani, LW) | Evaluating and improving natural language autoencoders (NLAs) on Qwen3-8B against the Fraser-Taliente et al. baseline, the author combines multilayer inputs, attention pooling over preceding positions, and 50 iterations of LLM-judge factuality supervision, ... |
| P1 | AI safety and alignment (T5.1 / T5.4) | [GPT-6 models can perform steganographic message passing without CoT](https://www.lesswrong.com/posts/jxsCKKWtTAoqxwWKd/gpt-6-models-can-perform-steganographic-message-passing) (Rauno Arike, LW) | Replicating Zolkowski et al. (2025) without CoT (~400 samples per condition, 95% Wilson confidence intervals), the author finds that GPT-6 family models outperform the GPT-5.6 Sol no-CoT baseline and sometimes surpass the with-CoT baselines of Claude Opus 4... |
| P1 | AI safety and alignment (T5.1 / T5.4) | [Red-Teaming Multi-Agent Attacks for Loss-of-Control Risks](https://www.lesswrong.com/posts/Mm2HYL7dyYJg8fdYe/red-teaming-multi-agent-attacks-for-loss-of-control-risks-1) (Thao Pham, LW) | In MiniLab, across 16 human-optimized distributed attacks covering eight side tasks, the GPT-5.6 Sol monitor flagged 3% of successful split attacks per-agent and 41% under joint trajectory review at an 8.5/10 threshold, compared with 82% of solo-agent execu... |
| P1 | Mechanistic interpretability (T4.1 / T5.1) | [Ambitious mechanistic estimation](https://www.lesswrong.com/posts/eG9usfcFGtC8okkrS/ambitious-mechanistic-estimation) (Jacob_Hilton, AF) | Hilton argues that black-box alignment is a correlated bet on oversight and that ambitious mechanistic interpretability stalls on messy abstractions, citing neuron atlases recovering under 60% of ablation damage on the top 0.1% of examples, J-lens explainin... |
| P1 | AI safety and alignment (T5.1 / T5.2) | [Can AI autonomously build monitors to oversee other AI agents?](https://www.lesswrong.com/posts/DzN6SfhcaWvo4d3tn/can-ai-autonomously-build-monitors-to-oversee-other-ai) (Qiyang Yao, LW) | The authors build automated monitor researchers (AMRs) with Claude Sonnet 5.5—given 48 hours, up to 500 H200 GPU-hours, and $100 of DeepSeek API credits—to optimize prompts, code, and model weights for localizing reward-hacking commands in PostTrainBench AI... |
| P2 | Mechanistic interpretability (T4.2 / T4.3) | [Interpretability needs a model of natural data structure](https://www.lesswrong.com/posts/BXLhEvq9cnQQLCN3M/interpretability-needs-a-model-of-natural-data-structure) (Ari Brill, LW) | Brill argues that validating mechanistic interpretability methods like sparse autoencoders (SAEs) against ground truth requires synthetic data models that capture how multiple forms of natural data structure interact, rather than modeling isolated propertie... |
| P2 | Mechanistic interpretability (T4.3 / T4.1) | [The Centered J-Lens](https://www.lesswrong.com/posts/JCJWfr7t6sKy4cwWw/the-centered-j-lens-1) (Denis Gorodkov, LW) | In experiments on Llama-3.3-70B-Instruct, Qwen3.5-4B, and OLMo-3 32B base, centering the J-lens by subtracting a corpus-mean residual and mean unembedding vector and ranking by cosine overlap markedly increases top-1 word-like token verbalizability on 145 M... |

## Digest-proposed tests (reproduced; neither executed nor adopted)


## Provenance

- Frozen artifact: `attachments/arxiv-digest-20261211/digest.md` SHA-256 `4874a3ee44ce1cb20497c5fcbb26de8fd9685fc554dadcc548e5a805b9aa0735`; annotations, appendix, coverage, receipt and LessWrong annotations frozen beside it (`SOURCE.json` binds every hash).
- Identity captures: `.cache/arxiv-digest-20261211/`; every note records the SHA-256 of its own captures.
- Corpus binding: `corpus-92b04db81c08890e2d3e26df`, the exact id in [[Corpus Snapshot Receipt]].

## Claim boundary

- No note here is evidence for a claim. `positive_evidence_eligible: false` and `scientific_claim_eligibility: not-assessed` are set on every new note.
- The recall gate stays blocked: this import authorizes no experiment and no spend.

## Related work

- [[maps/Literature Map]] — dated digest entries.
- [[syntheses/README]] — synthesis index.
- [[papers/digest-20261211/README]] — the collection index for this digest.

