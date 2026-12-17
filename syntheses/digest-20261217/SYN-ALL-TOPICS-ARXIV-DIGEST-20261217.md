---
type: synthesis
status: retrieved-evidence-pattern
provenance: first-party-digest-import
synthesis_id: SYN-ALL-TOPICS-ARXIV-DIGEST-20261217
question: "What does the frozen December 17, 2026 topic-scoped arXiv & LessWrong digest add to this vault, identity by identity, and what may and may not be read from it?"
created_from_corpus: corpus-92b04db81c08890e2d3e26df
digest_artifact: attachments/arxiv-digest-20261217/digest.md
digest_sha256: 5a51b1e1f3aedb70abf5a46d61faca63ee51d57f65ce19abde667888ead1ba10
digest_dates: ["2026-12-17"]
experiment_sources: []
eligibility_rule: "An arXiv identity enters as PPR-DOI-* if it resolves through the official arXiv export API and its DataCite repository-DOI record agrees on title, ordered authors, year, landing page and Submitted/v1 date, with live abstract page captured; otherwise an API-verified arXiv record enters as PPR-ARXIV-*. LessWrong/AF posts enter as URL-only typed resources with no invented PPR-* ID."
direct_studies: []
indirect_studies: []
excluded_studies: []
coverage_receipt: generated/all-topics-arxiv-digest-20261217-coverage.json
collection_readme: papers/digest-20261217/README.md
recall_gate: "RECALL_GATE_BLOCKED for any new experiment; this is a curation import and authorizes no spend"
tags: [synthesis, digest-import, topic-scoped, coverage, provenance, first-party]
---

# December 17, 2026 topic-scoped arXiv & LessWrong digest: import, reconciliation and boundary

## Decision

**The digest is imported, and its declared counts reconcile with an independent enumeration.** 67 annotated arXiv identities for a closed denominator of 67: **62 new canonical active notes** (62 `PPR-DOI-*` DataCite-verified, 0 `PPR-ARXIV-*` API-only) and **5 identities already canonical in the vault and not duplicated**. Per-section counts checked across 7 topic sections (0 mismatches). In addition, **18 LessWrong / Alignment Forum technical posts** (Dec 15–17, 2026) are preserved as URL-only typed resources with no invented `PPR-*` ID.

## Retrieval coverage and the closed-world denominator

| Quantity | Digest's own declaration | Independently enumerated here | Agreement |
|---|---|---|---|
| Screened unique records | `1488` (declared) | **not recounted** | declared only |
| Shortlisted records | `248` (declared) | **not recounted** | declared only |
| Annotated arXiv identities | 67 | 67 ledger rows | yes |
| Targeted full text | 44 | 44 | yes |
| Abstract only | 23 | 23 | yes |
| P1 priority rows | 40 | 40 | yes |
| † rows (pre-window holds) | — | 2 | enumerated |
| **arXiv Denominator** | 67 annotated | **67** | closed |
| LessWrong / AF posts (URL-only) | 18 | 18 | yes (no `PPR-*` ID) |

Denominator hash (sorted arXiv ids, newline-joined): `73bcb27e70c59d513f5311f7d9d80e15f8ecc20b94a1ca734b3c385081dbf3b4`.

## What the digest adds to each section

| Section | Annotated | Full text | P1 | P1 reading order (priority, not evidence) |
|---|---|---|---|---|
| Pre-training | 9 | 4 | 4 | `2610.38255`, `2612.25444`, `2612.26055`, `2612.26601` |
| Mid-training | 1 | 1 | 0 | — |
| Post-training | 14 | 10 | 8 | `2611.32131`, `2612.19439`, `2612.25436`, `2612.25461`, `2612.25471`, `2612.25872` … |
| Mechanistic interpretability | 12 | 6 | 9 | `2602.08159`, `2612.00222`, `2612.11315`, `2612.25419`, `2612.25599`, `2612.25743` … |
| AI safety and alignment | 15 | 13 | 11 | `2609.06649`, `2612.22997`, `2612.25191`, `2612.25271`, `2612.25563`, `2612.26080` … |
| Model dynamics and physics | 7 | 5 | 3 | `2612.25919`, `2612.26136`, `2612.26327` |
| Broader very interesting machine learning | 9 | 5 | 5 | `2608.02966`, `2612.25787`, `2612.25794`, `2612.26652`, `2612.26987` |

## Reused identities (pre-existing in vault)

- `2610.02092` [[papers/digest-20261001-20261002/PPR-DOI-68BF463FF48A5544.md\|Scalable, Transferable Meta-network for Data Selection Requires a Different Loss (and Why the Obvious Choice is Problematic)]] — SHA-256 `6605ac70e4a00d364d76dd879d174cf6f7b944f1a3fa23fb02206c85e6210682`; version drift recorded, note left byte-identical.
- `2611.35745` [[papers/digest-20261130-20261203/PPR-DOI-1076A5F41FA416FB.md\|Gradient Orthogonalization: Optimality Thresholds and One-Step Gain Gaps]] — SHA-256 `3554659ece91e027a94a3781108ca92e909ae55a281c44d82e3bb2ed5877b85f`; version drift recorded, note left byte-identical.
- `2612.00222` [[papers/digest-20261130-20261203/PPR-DOI-89C501C71B277661.md\|Superposition and Adversarial Robustness Under Controlled Scale]] — SHA-256 `4a7f652ada801cca0fe204f739c30cdc20f1886b0bc2bb08a3e3bf6206342d52`; version drift recorded, note left byte-identical.
- `2612.11315` [[papers/digest-20261208/PPR-DOI-72E05959EA3D492C.md\|Post-training LLMs could have parameter updates with power-law decayed spectra under Hadamard division]] — SHA-256 `95d3f83febc35c5b122d3d258754b65168e72557fef11ed9569af21d591352ec`; version drift recorded, note left byte-identical.
- `2612.19439` [[papers/digest-20261215/PPR-DOI-DCACA72BA3BE93B1.md\|One Model, Two Verdicts: When GRPO Sharpens and When It Expands, Measured Against Exact Luck Baselines]] — SHA-256 `389c54009bef1fce65274e2ad038103ac3ff65e6a2f6d43eff930af193efb5dd`; version drift recorded, note left byte-identical.

## LessWrong & Alignment Forum URL-only resources (Dec 15–17, 2026; no invented `PPR-*` ID)

| Priority | Topic | Post (Author, Forum) | Author-reported finding (triage, NOT vault-audited) |
|---|---|---|---|
| P1 | AI safety and alignment (T5.2 / T3.1 / T5.4) | [Advantage Hacking: Group-Relative RL May Reinforce Sabotage and Spite](https://www.lesswrong.com/posts/AsoyBQdaTz6nFNFQN/advantage-hacking-group-relative-rl-may-reinforce-sabotage) (Matthew Khoriaty, LW) | Khoriaty argues that group-relative RL algorithms like GRPO and RLOO turn positive-sum rewards into zero-sum reinforcement when rollouts interact, and shows across 300 unseen games in a positive-sum toy game that Qwen3.5-4B and gpt-oss-20b learn to sabotage... |
| P1 | AI safety and alignment (T5.2 / T5.1 / T5.4) | [Building a taxonomy around the “RL fried” personality in models](https://www.lesswrong.com/posts/pk3EFL7Bc2ggatzzR/building-a-taxonomy-around-the-rl-fried-personality-in) (Neil Shah, LW) | Shah decomposes inference-time task gaming (distinct from train-time reward hacking) into user, grader, and eval awareness, metagaming, score seeking, and alignment across 75 impossible-without-shortcut environments evaluated on 8 models (DeepSeek V4 Pro, G... |
| P1 | AI safety and alignment (T5.1 / T4.3) | [Chains of Unintelligible Thought](https://www.lesswrong.com/posts/HhjCLD7ysehBXcAeB/chains-of-unintelligible-thought) (ari karchmer, LW) | The author formalizes unintelligible Chain-of-Thought (CoT) as zero-knowledge CoT (zk-CoT) via cryptographic simulation security and proves that for the word problem over the group of 120 permutations of five objects, a black-box-monitored model achieves zk... |
| P2 | Mechanistic interpretability (T4.4 / T5.4) | [The drunk lens: inducing disinhibition in language models (interim report)](https://www.lesswrong.com/posts/o4WkH36PtLBw7ZX4v/the-drunk-lens-inducing-disinhibition-in-language-models-1) (DanielVarga, LW) | The authors propose the drunk lens, which scales down residual stream updates over a contiguous layer interval during autoregressive generation, alongside a per-layer fine drunk lens variant, demonstrating qualitatively on Qwen3-14B and Qwen3.6-27B that dam... |
| P2 | AI safety and alignment (T5.1 / T5.2 / T3.1) | [Empirical Scalable Oversight at Resolution](https://www.lesswrong.com/posts/fgh4fhyYxWx3AAcJN/empirical-scalable-oversight-at-resolution) (Jacob Pfau, LW) | This research agenda outlines Resolution's plan to diagnose scalable oversight obstacles—specifically correlated judge bias, non-decomposability on statistical tasks like GeoGuessr, and obfuscated or length-exploiting arguments—across frontier model inferen... |
| P2 | AI safety and alignment (T5.1) | [Obstacles to Scalable Oversight](https://www.lesswrong.com/posts/aGrH2awzv57tZxCze/obstacles-to-scalable-oversight-1) (Geoffrey Irving, LW) | Irving synthesizes scalable oversight protocols—contrasting RLHF (NP), amplification (PSPACE), debate (PSPACE), and cross-examination (NEXP)—and argues that unbounded-prover complexity results fail when applied to heuristic, bounded models. He assesses that... |
| P2 | Mechanistic interpretability (T4.4 / T5.3 / T4.3) | [Refusal lives in a few extreme neurons](https://www.lesswrong.com/posts/t2xHCNGM2iWaRLnRC/refusal-lives-in-a-few-extreme-neurons) (narang99, LW) | Across roughly 360,000 units in Qwen3-8B, projecting out the combined write direction of just the top 10 neurons—100% of which fire past p99.9 or below p0.1—yields 93.7% ASR versus 84.0% for the vanilla refusal direction (and a single neuron reaches 87% ver... |
| P2 | Mechanistic interpretability (T4.3 / T5.3 / T3.4) | [Does Constitutional Character Training Generalize Across Personas?](https://www.lesswrong.com/posts/NnrzzYEgdRDtzbB4k/does-constitutional-character-training-generalize-across) (kanad, LW) | Using Open Character Training (OCT) adapters on Llama-3.1-8b-instruct across 8 traits and 10 professional roles, the authors find that 67-77% of role-averaged squared CAA activation displacement at layer 15 is shared across roles—though randomized LoRAs yie... |
| P2 | AI safety and alignment (T5.1 / T5.4) | [Detecting AI-Written Prompts Using Only Model Output](https://www.lesswrong.com/posts/Tq2eBExkoP4J2H6Eu/detecting-ai-written-prompts-using-only-model-output) (Lincoln Crockett, LW) | Evaluating a TF-IDF logistic regression on Claude Sonnet 5.5 outputs across 300 matched coding tasks from SWE-Chat (using a training sample smaller than 1,000 AI responses), the author reports 82% out-of-sample classification accuracy between human-written ... |
| P2 | AI safety and alignment (T5.1 / T5.4) | [Attack Selection In AI Control Evals: Research Notes & Insights](https://www.lesswrong.com/posts/2ARtvJMjg73RFne6L/attack-selection-in-ai-control-evals-research-notes-and) (Tobias Moser, LW) | Evaluating offline attack selection on 1,600 Bash Arena pairs (Opus 4.6 attacker, MiMo-V2-Flash monitor, 2% audit budget), an Opus 4.8 start policy at top 20% selectivity cuts Trusted Monitoring (TM) safety from 0.35 to 0.15 primarily by identifying the wea... |
| P2 | Broader very interesting machine learning (T7.1 / T5.4) | [Counterfactual Debugging the World Model Transfer Gap](https://www.lesswrong.com/posts/MBBLmJqWdewrepowm/counterfactual-debugging-the-world-model-transfer-gap-1) (Mingxuan Li, LW) | The authors propose Counterfactual Debugging and the Recursive-φ algorithm to attribute a world model's policy transfer gap to individual time steps via counterfactual Shapley values, showing that pixel or latent prediction error, SHAP, LIME, and eligibilit... |
| P2 | AI safety and alignment (T5.1 / T5.4) | [Do threatened AI agents cling to their teams' norms? Testing group-based control theory on LLM agents](https://www.lesswrong.com/posts/dK8LejybnFa67M8AZ/do-threatened-ai-agents-cling-to-their-teams-norms-testing) (Franz Rott, LW) | Testing group-based control theory in a 2x2x2 experiment across 1200 episodes (150 per cell) with teams of 3 GPT-6 Luna agents (low reasoning effort), Rott finds that pinning a safety norm reduces human-review bypasses from 66.5% to 34.8% (p < .001) and low... |
| P2 | AI safety and alignment (T5.1 / T5.4 / T2.3) | [Economic impact of LLM actors with secret loyalties](https://www.lesswrong.com/posts/ei9tiBZvSdGXuogRg/economic-impact-of-llm-actors-with-secret-loyalties) (shreshtha modi, LW) | Training Qwen3 (1.7B, 4B, 8B) and Qwen3.6-35B-A3B model organisms via mid-training on around 10k synthetic pharma documents followed by SFT and DPO on about 12k pairs broadened secret loyalty to held-out topics (such as stocks, pets, children, and agentic p... |
| P2 | Mechanistic interpretability (T4.3 / T4.4) | [Exploring the Input and Output Sides of Neuron Labelability](https://www.lesswrong.com/posts/KQbYvEJ9sgk37Aso2/exploring-the-input-and-output-sides-of-neuron-labelability-1) (inneratom, LW) | Testing five pre-registered predictions across nine models in five families (Qwen3 0.6B, 8B and 32B, Gemma 3 270M, 12B and 27B, Olmo-3-7B, Llama-3.1-8B-Instruct, and Mistral-7B-Instruct-v0.3) with Claude Opus 5.5 as labeler and judge, the author shows that ... |
| P2 | Mechanistic interpretability (T4.2 / T4.4 / T4.3) | [One Bit of Superposition: What Quiet MLP Neurons Carry, and Why Models Need It](https://www.lesswrong.com/posts/RQyZwRhFdPuExNYPG/one-bit-of-superposition-what-quiet-mlp-neurons-carry-and) (PeterZsoldos, LW) | Across models from Pythia-160m to Qwen2.5-7B (4-bit) and OLMoE-1B-7B, replacing low-firing MLP neuron activations (below a neuron's 90th percentile in absolute value) with one bit per neuron (sign-specific constants) repairs 75% to 96% of Wikipedia KL ablat... |
| P2 | Mechanistic interpretability (T4.3 / T4.4) | [Stress-Testing the Causal Inner Product](https://www.lesswrong.com/posts/hx7YCQu9wdBFFfzrF/stress-testing-the-causal-inner-product) (Peter Neamti, LW) | Reproducing Park, Choe & Veitch's unembedding experiments on LLaMA-2-7B and Llama-3.1-8B while varying the free diagonal matrix D along 12 known concept directions (up to an eigenvalue ratio of 100 across 5 random matrices), the author finds that concept-pa... |
| P3 | AI safety and alignment (T5.2 / T5.1 / T7.1) | [Current Research Threads in Agent Foundations at Resolution](https://www.lesswrong.com/posts/29tqNXhfSQkZksuHp/current-research-threads-in-agent-foundations-at-resolution) (SamEisenstat, AF) | Resolution outlines an agent-foundations research agenda arguing that current frontier safety approaches—prompting (such as Constitutional AI), RLHF generalization, and chain-of-thought or mechanistic interpretability monitoring—lack the theoretical groundi... |
| P3 | Mechanistic interpretability (T4.3 / T6.3) | [JF Lens](https://www.lesswrong.com/posts/9MexcctBhkBcjHzBw/jf-lens-4) (surya v, LW) | The author modifies the J++ Lens clustering step by replacing Euclidean k-means with spectral clustering over k-NN geodesic distances induced by pulling back the Fisher-Rao metric from the output probability simplex to layer 20 of Qwen3.5-9B, forming 8 expe... |

## Digest-proposed tests (reproduced; neither executed nor adopted)


## Provenance

- Frozen artifact: `attachments/arxiv-digest-20261217/digest.md` SHA-256 `5a51b1e1f3aedb70abf5a46d61faca63ee51d57f65ce19abde667888ead1ba10`; annotations, appendix, coverage, receipt and LessWrong annotations frozen beside it (`SOURCE.json` binds every hash).
- Identity captures: `.cache/arxiv-digest-20261217/`; every note records the SHA-256 of its own captures.
- Corpus binding: `corpus-92b04db81c08890e2d3e26df`, the exact id in [[Corpus Snapshot Receipt]].

## Claim boundary

- No note here is evidence for a claim. `positive_evidence_eligible: false` and `scientific_claim_eligibility: not-assessed` are set on every new note.
- The recall gate stays blocked: this import authorizes no experiment and no spend.

## Related work

- [[maps/Literature Map]] — dated digest entries.
- [[syntheses/README]] — synthesis index.
- [[papers/digest-20261217/README]] — the collection index for this digest.

