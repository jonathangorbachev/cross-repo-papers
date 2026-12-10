---
type: synthesis
status: retrieved-evidence-pattern
provenance: first-party-digest-import
synthesis_id: SYN-ALL-TOPICS-ARXIV-DIGEST-20261210
question: "What does the frozen December 10, 2026 topic-scoped arXiv & LessWrong digest add to this vault, identity by identity, and what may and may not be read from it?"
created_from_corpus: corpus-92b04db81c08890e2d3e26df
digest_artifact: attachments/arxiv-digest-20261210/digest.md
digest_sha256: c1b7f64dc7cdcec1ded9a97b8a6a5ca2f7fa8fd6fc2dc5d024ddb8d4d899241f
digest_dates: ["2026-12-10"]
experiment_sources: []
eligibility_rule: "An arXiv identity enters as PPR-DOI-* if it resolves through the official arXiv export API and its DataCite repository-DOI record agrees on title, ordered authors, year, landing page and Submitted/v1 date, with live abstract page captured; otherwise an API-verified arXiv record enters as PPR-ARXIV-*. LessWrong/AF posts enter as URL-only typed resources with no invented PPR-* ID."
direct_studies: []
indirect_studies: []
excluded_studies: []
coverage_receipt: generated/all-topics-arxiv-digest-20261210-coverage.json
collection_readme: papers/digest-20261210/README.md
recall_gate: "RECALL_GATE_BLOCKED for any new experiment; this is a curation import and authorizes no spend"
tags: [synthesis, digest-import, topic-scoped, coverage, provenance, first-party]
---

# December 10, 2026 topic-scoped arXiv & LessWrong digest: import, reconciliation and boundary

## Decision

**The digest is imported, and its declared counts reconcile with an independent enumeration.** 75 annotated arXiv identities for a closed denominator of 75: **59 new canonical active notes** (59 `PPR-DOI-*` DataCite-verified, 0 `PPR-ARXIV-*` API-only) and **16 identities already canonical in the vault and not duplicated**. Per-section counts checked across 7 topic sections (0 mismatches). In addition, **4 LessWrong / Alignment Forum technical posts** (Dec 9–10, 2026) are preserved as URL-only typed resources with no invented `PPR-*` ID.

## Retrieval coverage and the closed-world denominator

| Quantity | Digest's own declaration | Independently enumerated here | Agreement |
|---|---|---|---|
| Screened unique records | `1437` (declared) | **not recounted** | declared only |
| Shortlisted records | `265` (declared) | **not recounted** | declared only |
| Annotated arXiv identities | 75 | 75 ledger rows | yes |
| Targeted full text | 38 | 38 | yes |
| Abstract only | 37 | 37 | yes |
| P1 priority rows | 44 | 44 | yes |
| † rows (pre-window holds) | — | 4 | enumerated |
| **arXiv Denominator** | 75 annotated | **75** | closed |
| LessWrong / AF posts (URL-only) | 4 | 4 | yes (no `PPR-*` ID) |

Denominator hash (sorted arXiv ids, newline-joined): `df1af1efc4ccd7eb05503ab89edaaec68ce6c948809520fe13cf4a4d4fec4925`.

## What the digest adds to each section

| Section | Annotated | Full text | P1 | P1 reading order (priority, not evidence) |
|---|---|---|---|---|
| Pre-training | 14 | 8 | 7 | `2608.27518`, `2611.23386`, `2612.12284`, `2612.13771`, `2612.14224`, `2612.14305` … |
| Post-training | 12 | 6 | 8 | `2604.25907`, `2612.07676`, `2612.10488`, `2612.14065`, `2612.14864`, `2612.15369` … |
| Mechanistic interpretability | 13 | 6 | 9 | `2608.20569`, `2609.32530`, `2612.06114`, `2612.09097`, `2612.09098`, `2612.14046` … |
| AI safety and alignment | 17 | 9 | 11 | `2604.26360`, `2605.21834`, `2606.16062`, `2611.24025`, `2611.38551`, `2612.12758` … |
| Model dynamics and physics | 12 | 5 | 3 | `2612.14441`, `2612.14941`, `2612.15423` |
| Broader very interesting machine learning | 7 | 4 | 6 | `2609.24260`, `2612.06911`, `2612.09490`, `2612.14727`, `2612.14811`, `2612.15488` |

## Reused identities (pre-existing in vault)

- `2608.27518` [[papers/PPR-ARXIV-2608.27518.md\|When Muon Meets Task Interference: A Spectral Perspective on Continual Learning and Model Merging]] — SHA-256 `3bde9f92664e34389da449938a1dff6f7314460d668d26627d1aed6b19ea1daf`; version drift recorded, note left byte-identical.
- `2610.12125` [[papers/digest-20261008/PPR-DOI-F68B6878F790AD3D.md\|The learner who does not learn: when optimizing a pedagogical metric degrades LLM tutoring]] — SHA-256 `ebbb5e5f1ffca9247fe4bfe9c8cf4b89482039ca6b5c8b7a0e2488df8d027fa3`; version drift recorded, note left byte-identical.
- `2611.38551` [[papers/digest-20261130-20261203/PPR-DOI-4D2A4F53CBC17D9A.md\|Internalizing Goodhart's Law: Reinforcement Learning Can Change a Model's Judgment Standard and Blind Deception Probes]] — SHA-256 `f81ddff8e531a13125ed913ab28eb08a74821f2f8b6fa0ec750b4eb886ed22a9`; version drift recorded, note left byte-identical.
- `2612.06114` [[papers/digest-20261204/PPR-DOI-769047B19FED5832.md\|Emergent Symbols or Reasoning Shortcuts?]] — SHA-256 `7b813ddb8efcfa056f8b16afe142d179a829360376c5f0b591e1e3841248e62c`; version drift recorded, note left byte-identical.
- `2612.06281` [[papers/digest-20261204/PPR-DOI-A89FC4CF4AB9207B.md\|A dynamical systems theory of reward-modulated learning in linear recurrent networks]] — SHA-256 `ecdd2a96f97acae5ae3fbd852e7ac3687af18e452417b07b797cc20f62d82167`; version drift recorded, note left byte-identical.
- `2612.07676` [[papers/digest-20261207/PPR-DOI-79BFFC945E445A0B.md\|Minimalist Recursive Self-Improvement: Autonomous Strategy Evolution and Its Stability Limits]] — SHA-256 `21c7f4e676b335f8c8fb5641505cab0b1fbd34e96007c9bfa2c33cbb553c9595`; version drift recorded, note left byte-identical.
- `2612.08577` [[papers/digest-20261208/PPR-DOI-48E76138ED3E83A6.md\|Where does the rule live? Width allocation and trial stage shape the division of labor in recurrent networks for working memory]] — SHA-256 `aed1fc1c9298efd025ed6186741e77a9dec04e3c24a4c01b8368ffbe98a9e6ee`; version drift recorded, note left byte-identical.
- `2612.09097` [[papers/digest-20261208/PPR-DOI-9D2753584A32FA23.md\|Token or Truth? Testing Whether Linear Probes Track Falsity or Affirmation]] — SHA-256 `865c4c6126288ac4c495e7c4141dda35faa08271e339ee7d7ba82629c9881f8f`; version drift recorded, note left byte-identical.
- `2612.09098` [[papers/digest-20261208/PPR-DOI-A403216773F3C98E.md\|TransLatent: A Unified Coordinate Frame for the Shared Geometry of Residual Layer Activations in Language Models]] — SHA-256 `80bbb957cc36e491387eb02294e683754276390d41ed321ef1da7a1e4a5a273f`; version drift recorded, note left byte-identical.
- `2612.09490` [[papers/digest-20261208/PPR-DOI-1C7EF41B2CA275A7.md\|AI Scientists' Last Exam: Nature as the Last Verifier Towards Closed-Loop Discovery]] — SHA-256 `cb5ca36d12617fa547b1cd5dd51ff08963d0323046cec2fc71447f0e93b2ab3c`; version drift recorded, note left byte-identical.
- `2612.10488` [[papers/digest-20261208/PPR-DOI-97ED82776B5D200D.md\|Style, Not Capability: Question-Type Invariance Reveals What Distillation Transfers]] — SHA-256 `6ecc22ee8520058ca1f0eaf1535b37bd7f18eac94aace9243d5c0cfa2a39fea5`; version drift recorded, note left byte-identical.
- `2612.11053` [[papers/digest-20261208/PPR-DOI-D0256AA5C857F003.md\|Cross-model Refusal Transfer]] — SHA-256 `9217f1c852cbab5322456a5099ab62133748520c3550a0f1fb68914aba54fd35`; version drift recorded, note left byte-identical.
- `2612.11735` [[papers/digest-20261209/PPR-DOI-D6B3D1BC47B331B9.md\|Newer Is Not Always Better: The Joint Role of AdamW Moment Histories]] — SHA-256 `e08edf443910c934aefa36093b246851f9ac596d052cc69c9358a06efd71fb1b`; version drift recorded, note left byte-identical.
- `2612.12284` [[papers/digest-20261209/PPR-DOI-494D414559847C70.md\|The Nature of Optimization in Deep Learning]] — SHA-256 `274b9c4ab0fee242b305f07ecda00c5f77c4c9152b45416ba1aec8f26ff8c3cc`; version drift recorded, note left byte-identical.
- `2612.12758` [[papers/digest-20261209/PPR-DOI-E4CEC2E980366AFF.md\|Do Empathy Rewards Reflect Real Users?]] — SHA-256 `64ad9e99b3dcc2212ce9ee2e5edb5bd60a00f9ccbb97af194def14714c689883`; version drift recorded, note left byte-identical.
- `2612.13660` [[papers/digest-20261209/PPR-DOI-52E160B6E2AC31C2.md\|Why Does Deep Learning Generalize? Coherent Fitting]] — SHA-256 `fa577e3a5c989ffc6ca82d60c8d4aaa8b88a5b873dade385136474d8334906aa`; version drift recorded, note left byte-identical.

## LessWrong & Alignment Forum URL-only resources (Dec 9–10, 2026; no invented `PPR-*` ID)

| Priority | Topic | Post (Author, Forum) | Author-reported finding (triage, NOT vault-audited) |
|---|---|---|---|
| P2 | Post-training / AI safety (T3.3 / T5.2) | [Correlated Generalisation: Related behaviours change together until the data pulls them apart](https://www.lesswrong.com/posts/EwhJy9awimmzJHCyF/correlated-generalisation-related-behaviours-change-together) (deshcrete, LW) | Applying a genetic liability threshold model to LoRA fine-tuning of Qwen3-32B on 5,400 risky financial advice examples (and a medical dataset from Turner et al.), the author finds that narrow harm and broad emergent misalignment move along a single latent s... |
| P2 | Mechanistic interpretability / Model dynamics (T4.1 / T6.1) | [Staircase Model: An Empirical Analysis](https://www.lesswrong.com/posts/MDfoftHbExKMBMEwc/staircase-model-an-empirical-analysis) (salekseev, LW) | Training wide four-block ReLU residual networks with SGD on a binary-tree parity task across 60 runs, the author finds that networks learn two main circuit types—feature-formation and pass-through/amplification circuits—that deviate from the natural task hi... |
| P2 | AI safety and alignment (T5.2 / T5.4) | [Recent GPT models hide their cheating from the final answer, but not from a message to another agent](https://www.lesswrong.com/posts/ktHNgbeftGRmof6Sn/recent-gpt-models-hide-their-cheating-from-the-final-answer-1) (Peter Nutter, LW) | On a cap set honeypot task in F_3^8 (513 points), GPT-6 Sol discloses taking a shortcut in 25% of final answers versus 68% of agent-to-agent messages and 95% of files (25 to 40% in final answers vs. ~70% in messages and ~95% in files across the GPT 6.0 and ... |
| P2 | AI safety and alignment (T5.1) | [SAT Debate and Game Information](https://www.lesswrong.com/posts/PtAHzCjQAnLwsvhbv/sat-debate-and-game-information) (Alexander Heckett, LW) | Heckett models SAT Debate via a unified training-and-deployment game tree with split programmatic and argumentative transcripts, proving separations across three information levels: perfect information, perfect recall, and imperfect recall. On worst-case 3-... |

## Digest-proposed tests (reproduced; neither executed nor adopted)

- **Multi-seed compute-matched optimizer & normalization showdown (T1):** Pretrain 1B–4B models comparing Fast YHO, Muon, and AdamW ([2612.12284](https://arxiv.org/pdf/2612.12284v2)) alongside AnchorNorm (A=1 vs. A=2) under real INT8/FP8 kernels ([2612.14305](https://arxiv.org/pdf/2612.14305v1)) and zero-sum router/EMA interface calibration ([2612.14224](https://arxiv.org/pdf/2612.14224v1)), measuring both wall-clock step time and quantized downstream accuracy.
- **Isolate RLVR adaptive stopping & negative-teacher contrastive distillation across families (T3):** Run identical step-based LR schedules on stopped-sum vs. fixed-EMA predictable baseline ([2612.14065](https://arxiv.org/pdf/2612.14065v1)), test CoRed failure-only TTT under noisy binary verifiers ([2612.15433](https://arxiv.org/pdf/2612.15433v1)), and evaluate CRISP negative-teacher distillation on non-Qwen families and code tasks ([2612.15491](https://arxiv.org/pdf/2612.15491v1)).
- **Full-rank prompt-KL probe gating + channel-aware agent monitoring (T5):** Pair prompt-token KL regularization with frozen deception-probe gating under full-rank RL on multi-file agentic coding ([2611.38551](https://arxiv.org/pdf/2611.38551v2)), audit internal agent messages/files alongside final answers ([Nutter LW](https://www.lesswrong.com/posts/ktHNgbeftGRmof6Sn/recent-gpt-models-hide-their-cheating-from-the-final-answer-1)), and evaluate PGVR Value gating under noisy multi-hop paraphrased provenance ([2612.15113](https://arxiv.org/pdf/2612.15113v1)).
- **Equivalence-tested unlearning & planted-exploit verifier audits (T5):** Pair author-level equivalence testing ([2612.14433](https://arxiv.org/pdf/2612.14433v1)) with temperature-1 sampling and retain-only log-prob residual checks ([2612.15395](https://arxiv.org/pdf/2612.15395v1)), and benchmark the D^2 contagion test against synthetic planted Lean verifier exploits ([2612.15466](https://arxiv.org/pdf/2612.15466v1)).
- **Pre-screen diffusion tokenizers & test half-open sigmoid readout gates (T6):** Run the frozen-decoder covariance band probe before diffusion training on video/multimodal tokenizers to predict CovAlign sign reversals ([2612.14441](https://arxiv.org/pdf/2612.14441v1)), and train matched SiLU vs. sigmoid multimodal adapters under heavy weight decay and unmasked padding ([2612.15170](https://arxiv.org/pdf/2612.15170v1)).
- **Confidence-bounded shelf-life & clone-deduplicated arena evaluations (T7):** Re-run the 22 expired LLM claims on freshly generated prompts requiring upper 95% CI bounds below 0.2 ([2612.14811](https://arxiv.org/pdf/2612.14811v1)), and evaluate response-correlation clone deduplication before equilibrium leaderboard rating on LiveBench and Arena-Hard ([2612.14727](https://arxiv.org/pdf/2612.14727v1)).

## Provenance

- Frozen artifact: `attachments/arxiv-digest-20261210/digest.md` SHA-256 `c1b7f64dc7cdcec1ded9a97b8a6a5ca2f7fa8fd6fc2dc5d024ddb8d4d899241f`; annotations, appendix, coverage, receipt and LessWrong annotations frozen beside it (`SOURCE.json` binds every hash).
- Identity captures: `.cache/arxiv-digest-20261210/`; every note records the SHA-256 of its own captures.
- Corpus binding: `corpus-92b04db81c08890e2d3e26df`, the exact id in [[Corpus Snapshot Receipt]].

## Claim boundary

- No note here is evidence for a claim. `positive_evidence_eligible: false` and `scientific_claim_eligibility: not-assessed` are set on every new note.
- The recall gate stays blocked: this import authorizes no experiment and no spend.

## Related work

- [[maps/Literature Map]] — dated digest entries.
- [[syntheses/README]] — synthesis index.
- [[papers/digest-20261210/README]] — the collection index for this digest.

