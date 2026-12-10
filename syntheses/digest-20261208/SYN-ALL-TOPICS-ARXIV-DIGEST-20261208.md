---
type: synthesis
status: retrieved-evidence-pattern
provenance: first-party-digest-import
synthesis_id: SYN-ALL-TOPICS-ARXIV-DIGEST-20261208
question: "What does the frozen December 8, 2026 topic-scoped arXiv & LessWrong digest add to this vault, identity by identity, and what may and may not be read from it?"
created_from_corpus: corpus-92b04db81c08890e2d3e26df
digest_artifact: attachments/arxiv-digest-20261208/digest.md
digest_sha256: e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4
digest_dates: ["2026-12-08"]
experiment_sources: []
eligibility_rule: "An arXiv identity enters the collection as PPR-DOI-* only if it resolves through the official arXiv export API and its DataCite repository-DOI record agrees on title, ordered authors, year, landing page and Submitted/v1 date, with live abstract page captured; if DataCite is not yet minted or disagrees, an API-verified arXiv record enters as PPR-ARXIV-* with identity_status: verified-arxiv-api-only. LessWrong/Alignment Forum posts enter as URL-only typed resources with no invented PPR-* ID."
direct_studies: []
indirect_studies: []
excluded_studies: []
coverage_receipt: generated/all-topics-arxiv-digest-20261208-coverage.json
collection_readme: papers/digest-20261208/README.md
recall_gate: "RECALL_GATE_BLOCKED for any new experiment; this is a curation import and authorizes no spend"
tags: [synthesis, digest-import, topic-scoped, coverage, provenance, first-party]
---

# December 8, 2026 topic-scoped arXiv & LessWrong digest: import, reconciliation and boundary

## Decision

**The digest is imported, and its declared counts reconcile with an independent enumeration.** 208 annotated arXiv identities for a closed denominator of 208: **196 new canonical active notes** (196 `PPR-DOI-*` DataCite-verified, 0 `PPR-ARXIV-*` API-only), **0 ineligible withdrawn notes**, **2 identities already canonical in the vault and not duplicated**, and **10 identities reused within this 5-digest import**. Per-section counts checked across 7 topic sections (0 mismatches). In addition, **7 LessWrong / Alignment Forum technical posts** (Dec 7–8, 2026) are preserved as URL-only typed resources with no invented `PPR-*` ID.

Two things a reader should take from this synthesis rather than from the collection:

1. **This is a catalogue, not evidence.** Every new note is metadata/abstract-level. 40 ledger rows carry targeted full-text reviews *by the search pipeline* — first-party, agent-drafted and mechanically quote-verified — which is not a vault audit. No paper text was independently audited for these notes.
2. **The digest's own triage is the part most likely to be mistaken for evidence.** Its cells are frozen first-party judgment, reproduced in each note under an explicit `NOT verified by this note` heading and excluded from every claim path in this vault.

## Retrieval coverage and the closed-world denominator

| Quantity | Digest's own declaration | Independently enumerated here | Agreement |
|---|---|---|---|
| Screened unique records | `3144` (declared) | **not recounted** | declared only |
| Shortlisted records | `673` (declared) | **not recounted** | declared only |
| Annotated arXiv identities | 208 | 208 ledger rows | yes |
| Targeted full text | 40 | 40 | yes |
| Abstract only | 168 | 168 | yes |
| P1 priority rows | 105 | 105 | yes |
| † rows (pre-window holds) | — | 8 | enumerated |
| **arXiv Denominator** | 208 annotated | **208** | closed |
| LessWrong / AF posts (URL-only) | 7 | 7 | yes (no `PPR-*` ID) |

Denominator hash (sorted arXiv ids, newline-joined): `569b7ec6880098bef6aef3fdab24ab9db204d2d117cf6fb2f22bd6bf6778d5b4`.

## What the digest adds to each section

| Section | Annotated | Full text | P1 | P1 reading order (priority, not evidence) |
|---|---|---|---|---|
| Pre-training | 22 | 6 | 12 | `2510.14095`, `2606.06888`, `2608.18261`, `2610.14423`, `2610.37647`, `2611.30634` … |
| Mid-training | 7 | 2 | 1 | `2612.10052` |
| Post-training | 40 | 7 | 20 | `2508.00901`, `2603.16140`, `2612.02058`, `2612.08251`, `2612.08461`, `2612.08718` … |
| Mechanistic interpretability | 53 | 8 | 30 | `2602.04896`, `2605.09693`, `2605.13329`, `2605.17231`, `2608.10566`, `2609.01924` … |
| AI safety and alignment | 47 | 8 | 26 | `2510.07626`, `2602.00619`, `2603.11149`, `2604.23488`, `2605.28591`, `2606.15385` … |
| Model dynamics and physics | 19 | 5 | 8 | `2603.29262`, `2607.20594`, `2607.23967`, `2612.08401`, `2612.09576`, `2612.09583` … |
| Broader very interesting machine learning | 20 | 4 | 8 | `2611.30835`, `2612.08138`, `2612.09490`, `2612.10221`, `2612.11105`, `2612.11286` … |

## Reused identities (pre-existing in vault)

- `2610.14423` [[papers/digest-20261110/PPR-DOI-16444A390E1FB4BA.md\|Scaling Laws for Multimodal Data Mixtures]] — SHA-256 `18d8f64eb726b46c418f05f7d0bffefee23304b4f789edf5ce776fbc6691283d`; version drift recorded, note left byte-identical.
- `2610.25596` [[papers/digest-20261109/PPR-DOI-E2F453D382F30FF4.md\|Cognitive Maps in Large Language Models]] — SHA-256 `7745084438f8248d04482c3b0bffc746816fb1aaf1337865cba0316f17654840`; version drift recorded, note left byte-identical.

## Reused within this 5-digest import

- `2611.25780` → [[papers/digest-20261130-20261203/PPR-DOI-6BB4DD4977B45F2C.md\|PPR-DOI-6BB4DD4977B45F2C]] (collection of November 30–December 3)
- `2611.37500` → [[papers/digest-20261130-20261203/PPR-DOI-0CDB44D928F9F07E.md\|PPR-DOI-0CDB44D928F9F07E]] (collection of November 30–December 3)
- `2611.37511` → [[papers/digest-20261130-20261203/PPR-DOI-9D34A04BCC73D512.md\|PPR-DOI-9D34A04BCC73D512]] (collection of November 30–December 3)
- `2611.38614` → [[papers/digest-20261130-20261203/PPR-DOI-37BDC8BF4A717515.md\|PPR-DOI-37BDC8BF4A717515]] (collection of November 30–December 3)
- `2611.38925` → [[papers/digest-20261130-20261203/PPR-DOI-CF685165CD31D528.md\|PPR-DOI-CF685165CD31D528]] (collection of November 30–December 3)
- `2611.40896` → [[papers/digest-20261130-20261203/PPR-DOI-95F13970C3661411.md\|PPR-DOI-95F13970C3661411]] (collection of November 30–December 3)
- `2611.41324` → [[papers/digest-20261130-20261203/PPR-DOI-FE177101364DC013.md\|PPR-DOI-FE177101364DC013]] (collection of November 30–December 3)
- `2612.02058` → [[papers/digest-20261130-20261203/PPR-DOI-D1088E21378E2841.md\|PPR-DOI-D1088E21378E2841]] (collection of November 30–December 3)
- `2612.02199` → [[papers/digest-20261130-20261203/PPR-DOI-0429AB7194B4E3C3.md\|PPR-DOI-0429AB7194B4E3C3]] (collection of November 30–December 3)
- `2612.07921` → [[papers/digest-20261207/PPR-DOI-23A55536371BFE7B.md\|PPR-DOI-23A55536371BFE7B]] (collection of December 7)

## LessWrong & Alignment Forum URL-only resources (Dec 7–8, 2026; no invented `PPR-*` ID)

| Priority | Topic | Post (Author, Forum) | Author-reported finding (triage, NOT vault-audited) |
|---|---|---|---|
| P2 | Mid-training (T2.1) | [Expanding LoRA science by calculating how many LoRAs are actually needed to isolate the mean update](https://www.lesswrong.com/posts/bYsFvKibixKhBmhmd/expanding-lora-science-by-calculating-how-many-loras-are) (nesiacel, LW) | Splitting 2860 weird-generalisation LoRAs trained on MLP downprojections into a 2348-LoRA reference mean and a 512-LoRA pool, the author finds that averaging 64 LoRAs reaches 0.95 cosine similarity with the 2348-LoRA mean while estimating that about 2/3rds ... |
| P2 | Post-training (T3.1) | [How to one-shot language unlearning](https://www.lesswrong.com/posts/Rff49ZcDsSFsf8JXP/how-to-one-shot-language-unlearning) (That Ethan Nguyen, LW) | The author introduces sRSPD, a closed-form, gradient-free parameter decomposition method for feature localization and concept erasure, reporting that on Gemma 4 31B Instruct evaluated on Global-MMLU with a 1,000-token forget set it removes 25.0 points of Du... |
| P2 | Post-training (T3.1) | [Investigating the Propensity for Spontaneous Prompt Injections Across Model Families](https://www.lesswrong.com/posts/7Kpyb2DhXEFGpeZQi/investigating-the-propensity-for-spontaneous-prompt) (simgo, LW) | The author introduces DerailBench to measure Spontaneous Prompt Injections (SPIs) across 19 models from the Claude, DeepSeek, GLM, Kimi, MiMo, and Qwen families by prefilling a planted mistake (either an extra key or a minimal comma, space, and opening quot... |
| P2 | Pre-training (T1.1) | [On distilling subliminal steering vectors into J-space](https://www.lesswrong.com/posts/axtM5wT3ByPLuKChh/on-distilling-subliminal-steering-vectors-into-j-space) (Silvix9, LW) | Using Qwen2.5-7B-Instruct and a 32-token J-lens decomposition, the author finds that Blank et al.'s released cat steering vector mostly reflects a generic prompt direction (cosine 0.955 with owl and 0.790 with mathematics; only 32% cat-specific length), whi... |
| P2 | Post-training (T3.1) | [Open-weight replication of Redwood’s trusted monitoring protocol yields higher safety scores when employing white-box methods](https://www.lesswrong.com/posts/KzjFEF6GboGtXrB94/open-weight-replication-of-redwood-s-trusted-monitoring-2) (Raphael Khalid, LW) | Replicating Redwood Research's trusted monitoring protocol on APPS interview problems with Qwen3.5-27B (U) and Qwen3.5-4B (T), the authors report 72.8% safety and 97.8% usefulness for black-box T (versus Redwood's 62% and 97%), rising to 100% safety for a l... |
| P2 | Post-training (T3.1) | [The Assistant Axis Is Mostly a Register Axis](https://www.lesswrong.com/posts/xyTDrFEjMsajvjf9D/the-assistant-axis-is-mostly-a-register-axis) (Nathan Delisle, LW) | Nathan Delisle argues that the Assistant Axis across Gemma 2 27B, Qwen 3 32B, and Llama 3.3 70B primarily measures linguistic register (plain professional prose versus expressive theatrical prose) rather than persona identity, showing that a contrast of 20 ... |
| P2 | Mechanistic interpretability (T4.1) | [The Autoresearch Residual](https://www.lesswrong.com/posts/ysCZPrdbTD7yZBqwm/the-autoresearch-residual-2) (Chinar Joshi, LW) | Chinar Joshi argues that long-horizon computer-use agency and automated AI research are precision-bound rather than coverage-bound, noting that Composer 2 matched base Kimi K2.5 on pass@128 coding evals while winning on consistency, MiMo-v2.6 used 30 steps ... |

## Contradictions, nulls and negative evidence carried in

Nothing in this import is a replication or a contradiction test. Author-stated nulls, reversals and failed controls in the digest cells are preserved verbatim in the notes under the triage heading and are not promoted here. No eligible independent study set was assembled, so this synthesis states no consensus.

## Digest-proposed tests (reproduced; neither executed nor adopted)

- **>=1B Muon bf16/fp16 & stage-transition clearing benchmark:** Run multi-seed >=1B ablations comparing bf16 (1% vs. 2% safety margin) and fp16 Polar Express on KDA and fine-grained MoEs from [Muon can fail silently on small blocks](https://arxiv.org/pdf/2612.08388v1), combined with matrix-momentum clearing at real stage transitions from [When Momentum Becomes Stale](https://arxiv.org/pdf/2612.10927v1) using re-tuned learning rates and downstream benchmarks beyond 1,000 updates.
- **Frontier-scale reachable-first RLVR auditing & oracle-free hacking detection:** Test the reachable-first vs. disagreement-first audit rule from [Imitation Imports a Teacher's Mistakes; Selection Entrenches the Student's Own](https://arxiv.org/pdf/2612.11691v1) under full-parameter frontier RLVR, paired with early-update dynamical RL probing and oracle-free KL/advantage shaping from [What Do Imperfect Verifiers Teach Models?](https://arxiv.org/pdf/2612.10167v1) on natural coding/math verifier loopholes.
- **Concurrent MIG side-channel mitigations & adaptive white-box NXDirection/monitor tests:** Evaluate hardware bandwidth/PCIe traffic shaping and timing jitter that preserve simultaneous MIG utilization against [Sandboxed Agents Autonomously Discover Ways To Communicate Through Hardware Side Channels](https://arxiv.org/pdf/2612.10130v1), test adaptive white-box injections against [NXDirection](https://arxiv.org/pdf/2612.11013v1) (after adding code/tool spans to its 175-example extraction set), and test adaptive evasion on transferred monitors from [Keeping Safety Monitors When the Model Changes](https://arxiv.org/pdf/2612.11554v1).
- **Hybrid CLB + learned dictionaries & matched-scale CoT commit checks:** Combine word-anchored atoms from [Words as Coordinates](https://arxiv.org/pdf/2612.09835v1) (extended to code/punctuation/affixes) with learned cross-word features under equal-displacement causal edits, and track a single pre-RLVR base checkpoint across multiple model families under RLVR vs. matched-scale SFT in [Commit Then Explore](https://arxiv.org/pdf/2612.09047v1) to isolate what drives early commitment.
- **Multi-node DDP/FSDP RNG isolation & sparse-topology swarm benchmarks:** Extend the pairing-audit and per-rank RNG isolation protocol of [Silent Unpairing](https://arxiv.org/pdf/2612.11286v1) to distributed DDP/FSDP training, and benchmark static k = 3 vs. island-partitioned vs. full-visibility swarms from [Full Visibility Makes Agent Swarms Converge Prematurely](https://arxiv.org/pdf/2612.10221v1) across >= 5 optimization/coding tasks and >= 3 frontier models.
- **Causal low-k DCT filtering & full-model AdamW sampling equilibrium tests:** Filter low- vs. high-frequency central-layer DCT modes from [Universality in LLM representations](https://arxiv.org/pdf/2612.11262v1) during inference to test whether long-wavelength modes causally drive cross-lingual semantics and monitor transfer, and test importance-weighted vs. uniform token sampling from [Residence and Escape in Stochastic AdamW](https://arxiv.org/pdf/2612.09576v1) on full multi-layer LMs rather than 16 frozen logit offsets.

## Provenance

- Frozen artifact: `attachments/arxiv-digest-20261208/digest.md` SHA-256 `e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4`; annotations, appendix, coverage and receipt frozen beside it (`SOURCE.json` binds every hash).
- Identity captures: `.cache/arxiv-digest-20261130-20261209/20261208/` (and `shared/` for cross-run overlap IDs); every note records the SHA-256 of its own captures.
- Corpus binding: `corpus-92b04db81c08890e2d3e26df`, the exact id in [[Corpus Snapshot Receipt]].

## Claim boundary

- No note here is evidence for a claim. `positive_evidence_eligible: false` and `scientific_claim_eligibility: not-assessed` are set on every new note.
- Digest finding and relevance cells are first-party triage, not independently audited paper findings.
- Repository DOIs establish no journal publication and no peer review.
- The recall gate stays blocked: this import authorizes no experiment and no spend.

## Verdict

Retrieved evidence pattern, not consensus. Imported with a closed arXiv denominator of 208 identities (196 new active notes, 0 withdrawn-ineligible, 2 pre-existing reused, 10 reused within import) plus 7 LessWrong/AF URL-only resources. Nothing here establishes a scientific claim.

## Related work

- [[maps/Literature Map]] — dated digest entries.
- [[syntheses/README]] — synthesis index.
- [[papers/digest-20261208/README]] — the collection index for this digest.

