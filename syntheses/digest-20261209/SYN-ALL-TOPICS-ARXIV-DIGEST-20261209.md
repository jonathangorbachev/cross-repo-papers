---
type: synthesis
status: retrieved-evidence-pattern
provenance: first-party-digest-import
synthesis_id: SYN-ALL-TOPICS-ARXIV-DIGEST-20261209
question: "What does the frozen December 9, 2026 topic-scoped arXiv & LessWrong digest add to this vault, identity by identity, and what may and may not be read from it?"
created_from_corpus: corpus-92b04db81c08890e2d3e26df
digest_artifact: attachments/arxiv-digest-20261209/digest.md
digest_sha256: d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e
digest_dates: ["2026-12-09"]
experiment_sources: []
eligibility_rule: "An arXiv identity enters the collection as PPR-DOI-* only if it resolves through the official arXiv export API and its DataCite repository-DOI record agrees on title, ordered authors, year, landing page and Submitted/v1 date, with live abstract page captured; if DataCite is not yet minted or disagrees, an API-verified arXiv record enters as PPR-ARXIV-* with identity_status: verified-arxiv-api-only. LessWrong/Alignment Forum posts enter as URL-only typed resources with no invented PPR-* ID."
direct_studies: []
indirect_studies: []
excluded_studies: []
coverage_receipt: generated/all-topics-arxiv-digest-20261209-coverage.json
collection_readme: papers/digest-20261209/README.md
recall_gate: "RECALL_GATE_BLOCKED for any new experiment; this is a curation import and authorizes no spend"
tags: [synthesis, digest-import, topic-scoped, coverage, provenance, first-party]
---

# December 9, 2026 topic-scoped arXiv & LessWrong digest: import, reconciliation and boundary

## Decision

**The digest is imported, and its declared counts reconcile with an independent enumeration.** 80 annotated arXiv identities for a closed denominator of 80: **70 new canonical active notes** (70 `PPR-DOI-*` DataCite-verified, 0 `PPR-ARXIV-*` API-only), **0 ineligible withdrawn notes**, **1 identities already canonical in the vault and not duplicated**, and **9 identities reused within this 5-digest import**. Per-section counts checked across 7 topic sections (0 mismatches). In addition, **6 LessWrong / Alignment Forum technical posts** (Dec 8–9, 2026) are preserved as URL-only typed resources with no invented `PPR-*` ID.

Two things a reader should take from this synthesis rather than from the collection:

1. **This is a catalogue, not evidence.** Every new note is metadata/abstract-level. 36 ledger rows carry targeted full-text reviews *by the search pipeline* — first-party, agent-drafted and mechanically quote-verified — which is not a vault audit. No paper text was independently audited for these notes.
2. **The digest's own triage is the part most likely to be mistaken for evidence.** Its cells are frozen first-party judgment, reproduced in each note under an explicit `NOT verified by this note` heading and excluded from every claim path in this vault.

## Retrieval coverage and the closed-world denominator

| Quantity | Digest's own declaration | Independently enumerated here | Agreement |
|---|---|---|---|
| Screened unique records | `1559` (declared) | **not recounted** | declared only |
| Shortlisted records | `303` (declared) | **not recounted** | declared only |
| Annotated arXiv identities | 80 | 80 ledger rows | yes |
| Targeted full text | 36 | 36 | yes |
| Abstract only | 44 | 44 | yes |
| P1 priority rows | 51 | 51 | yes |
| † rows (pre-window holds) | — | 8 | enumerated |
| **arXiv Denominator** | 80 annotated | **80** | closed |
| LessWrong / AF posts (URL-only) | 6 | 6 | yes (no `PPR-*` ID) |

Denominator hash (sorted arXiv ids, newline-joined): `889f1b66260ed7ff672880c9327dc8365fa902ef7ea8ba67e0e121bb6618fddf`.

## What the digest adds to each section

| Section | Annotated | Full text | P1 | P1 reading order (priority, not evidence) |
|---|---|---|---|---|
| Pre-training | 13 | 7 | 12 | `2506.12543`, `2608.17286`, `2612.11735`, `2612.12284`, `2612.12433`, `2612.12468` … |
| Mid-training | 1 | 1 | 1 | `2612.12150` |
| Post-training | 13 | 5 | 9 | `2610.07405`, `2611.32884`, `2612.02142`, `2612.02954`, `2612.11854`, `2612.13306` … |
| Mechanistic interpretability | 11 | 6 | 5 | `2608.07852`, `2612.12529`, `2612.12575`, `2612.12852`, `2612.13196` |
| AI safety and alignment | 19 | 8 | 14 | `2608.08212`, `2609.36570`, `2612.07857`, `2612.08340`, `2612.09551`, `2612.11947` … |
| Model dynamics and physics | 10 | 4 | 3 | `2605.10019`, `2612.12053`, `2612.13412` |
| Broader very interesting machine learning | 13 | 5 | 7 | `2608.17713`, `2612.11852`, `2612.11906`, `2612.11940`, `2612.11997`, `2612.12308` … |

## Reused identities (pre-existing in vault)

- `2610.07405` [[papers/digest-20261007/PPR-DOI-F666DED16F9FCEB8.md\|What pass@k Cannot Measure: Evaluating Diversity and Capability Retention after Post-Training]] — SHA-256 `e8635eecb0fd0f59de7b5ca46fe3dc95b09b113e6565d0f3b237b23675e3cc57`; version drift recorded, note left byte-identical.

## Reused within this 5-digest import

- `2608.08212` → [[papers/digest-20261207/PPR-DOI-C6D16508138DF580.md\|PPR-DOI-C6D16508138DF580]] (collection of December 7)
- `2611.23049` → [[papers/digest-20261130-20261203/PPR-DOI-80BCB3B091352E30.md\|PPR-DOI-80BCB3B091352E30]] (collection of November 30–December 3)
- `2612.02954` → [[papers/digest-20261130-20261203/PPR-DOI-2598CBDD632DB2F5.md\|PPR-DOI-2598CBDD632DB2F5]] (collection of November 30–December 3)
- `2612.06002` → [[papers/digest-20261204/PPR-DOI-018C99D114885DAF.md\|PPR-DOI-018C99D114885DAF]] (collection of December 4)
- `2612.06379` → [[papers/digest-20261207/PPR-DOI-C5BC054C2A58AA95.md\|PPR-DOI-C5BC054C2A58AA95]] (collection of December 7)
- `2612.07857` → [[papers/digest-20261207/PPR-DOI-C8057F3C1436B83A.md\|PPR-DOI-C8057F3C1436B83A]] (collection of December 7)
- `2612.08340` → [[papers/digest-20261208/PPR-DOI-88E5614D3B47B6A1.md\|PPR-DOI-88E5614D3B47B6A1]] (collection of December 8)
- `2612.09551` → [[papers/digest-20261208/PPR-DOI-D9B9AA6D34EF0C10.md\|PPR-DOI-D9B9AA6D34EF0C10]] (collection of December 8)
- `2612.09773` → [[papers/digest-20261208/PPR-DOI-A8AD0BDD2A251ADF.md\|PPR-DOI-A8AD0BDD2A251ADF]] (collection of December 8)

## LessWrong & Alignment Forum URL-only resources (Dec 8–9, 2026; no invented `PPR-*` ID)

| Priority | Topic | Post (Author, Forum) | Author-reported finding (triage, NOT vault-audited) |
|---|---|---|---|
| P1 | Pre-training (T1.1) | [Rare Events May Dominate Misalignment Risk](https://www.lesswrong.com/posts/bm7R7p7ijXiTevBm8/rare-events-may-dominate-misalignment-risk) (Jérémy Scheurer, LW) | The authors argue that declining visible misbehavior rates do not imply falling total harm when rare, severe events dominate risk, showing across Apollo's 25,400 internal coding-agent sessions that the costliest 10% account for 57% of estimated mistake cost... |
| P2 | Mid-training (T2.1) | [Alignment training via grafting avoids post-training erosion](https://www.lesswrong.com/posts/ea43zomAe5zFCbsEN/alignment-training-via-grafting-avoids-post-training-erosion) (StevenWagter, LW) | Building on Nutter and Roytburg et al., where a grafted model achieved a 1.2% post-SFT blackmail rate versus 31.5% for a midtrained model, the author argues that adding independently trained alignment weight diffs ("grafts") after post-training avoids erosi... |
| P2 | Post-training (T3.1) | [Amazon Ergo & Mistral Large 4: A Study of Labelability and Sparsity](https://www.lesswrong.com/posts/uEon4h8rxZbFiHm5y/amazon-ergo-and-mistral-large-4-a-study-of-labelability-and) (inneratom, LW) | Evaluating neuron labelability using Claude Opus 5.5 on 20-snippet top-0.1% activation sets, the authors find routed-neuron one-main-job shares of 0.47 in Amazon Ergo (1.1T) and 0.52 in Mistral Large 4 (1.05T)—within the 0.46 to 0.61 range of 0.6B to 32B de... |
| P2 | Pre-training (T1.1) | [How Will AIs Respond to Moral Uncertainty?](https://www.lesswrong.com/posts/rdJqNS5tAt55bY9Xy/how-will-ais-respond-to-moral-uncertainty) (Zach Thornton, LW) | Thornton argues that as AIs become more reason-responsive, rational doubts about trained values (such as moral skepticism) can undermine value stability and cause value drift, especially during recursive self-improvement. In an exploratory Petri eval across... |
| P2 | Pre-training (T1.1) | [Midtraining is still underexplored](https://www.lesswrong.com/posts/5kAepJALsk5SfyLnE/midtraining-is-still-underexplored) (MilesTS, LW) | The author argues that recent papers such as Stress-Testing Alignment Midtraining provide only moderate evidence against alignment midtraining—training on synthetic pretraining-style documents around the last 1% of pretraining—and that it remains promising ... |
| P2 | Mid-training (T2.1) | [To Think or To Hide? That is the question. How well does CoT monitorability fare in looped transformers?](https://www.lesswrong.com/posts/me7tuLpgXjGt89DqK/to-think-or-to-hide-that-is-the-question-how-well-does-cot) (Shagun Chadha, LW) | Chadha synthesizes evidence on CoT monitorability in looped transformers, contrasting Thinking Machines Lab's Inkling 2 Mini (26.4B) and TML-d24-varloop-research—where default GPQA Diamond reasoning stayed readable while shrinking from 3700 tokens at one pa... |

## Contradictions, nulls and negative evidence carried in

Nothing in this import is a replication or a contradiction test. Author-stated nulls, reversals and failed controls in the digest cells are preserved verbatim in the notes under the triage heading and are not promoted here. No eligible independent study set was assembled, so this synthesis states no consensus.

## Digest-proposed tests (reproduced; neither executed nor adopted)

- **Equal-FLOP looped MoE vs. hybrid LT→FLT & pointer-addressing supervision:** Benchmark the 700B expert-tied looped MoE from [Scaling Looped Language Models](https://arxiv.org/pdf/2612.13385v1) at equal training FLOPs and wall-clock time against vanilla and upcycled baselines (including non-repeated SFT), while testing end-to-end hybrid LT→FLT schedules from [Expressivity Gains and Frozen-KV Bottlenecks in Looped Transformers](https://arxiv.org/pdf/2612.12433v1) and auxiliary pointer/stack-height supervision from [Depth Is Not Enough](https://arxiv.org/pdf/2612.12889v1).
- **Fused Certunda RL loop & >=7B REBUILD_M crash recovery:** Integrate certified rounding from [Certunda](https://arxiv.org/pdf/2612.12468v1) into a fused FlashAttention-3/CUTLASS kernel for an asynchronous MI300X-actor / H100-learner RL loop, and run >= 10,000-step multi-seed crash-recovery benchmarks at >= 7B scale validating `REBUILD_M_BF16` from [Newer Is Not Always Better](https://arxiv.org/pdf/2612.11735v1).
- **Cross-architecture metagradient attacks, DPO target-stripping & WMDP imatrix defense:** Test cross-model transfer and full-parameter SFT for [Programming Model Behavior with Metagradient-Optimized Data](https://arxiv.org/pdf/2612.11947v1), test whether real-world domain-narrow judges trigger unmoored hostility under production prompts in [From Hating Owls to Hating People](https://arxiv.org/pdf/2612.12235v1), and evaluate signed calibration manifests plus multi-epoch unlearning on 7B–8B WMDP/MUSE against [Importance-Matrix Control and the Recovery of Unlearned Behavior in llama.cpp](https://arxiv.org/pdf/2612.13071v1).
- **Full-parameter format-matched safety RL & >30B SP-OPD over-refusal audit:** Test whether Stage-1 format matching from [Explain First, Abstain Less](https://arxiv.org/pdf/2612.13306v1) protects safety refusals under full-parameter reasoning RL, and evaluate [SP-OPD](https://arxiv.org/pdf/2612.12969v1) plus multi-step adversarial trait transfer from [Recovery, Transfer and Forgetting with On-Policy Distillation](https://arxiv.org/pdf/2612.13544v1) at >30B scale with over-refusal controls (XSTest/OR-Bench).
- **End-to-end logit-only FP32/BF16 extraction & MoE adversarial routing:** Extend [Parameter Recovery of Parallel-Residual Transformers under Finite Precision](https://arxiv.org/pdf/2612.13092v1) to strictly post-Final-LN logits on Pythia-70M/160M under FP32 and BF16, and test router freezing from [Do Mixture-of-Experts Transformers Repair Routing Errors?](https://arxiv.org/pdf/2612.12529v1) on downstream task accuracy under multi-token adversarial misroutes.
- **Mandatory EvalSpec-R/ToxTrace & online loop-exit serving:** Serialize the 13-field EvalSpec-R metadata from [LLM Evaluation Discrepancies and How to Prevent Them](https://arxiv.org/pdf/2612.11906v1) and ToxTrace schema from [The Mismeasure of Toxicity](https://arxiv.org/pdf/2612.13623v1) in standard eval harnesses, and benchmark online vLLM serving of calibrated 4-bit/3-bit models with live causal loop-exit from [How Compression Breaks Long Chain-of-Thought](https://arxiv.org/pdf/2612.11997v1).

## Provenance

- Frozen artifact: `attachments/arxiv-digest-20261209/digest.md` SHA-256 `d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e`; annotations, appendix, coverage and receipt frozen beside it (`SOURCE.json` binds every hash).
- Identity captures: `.cache/arxiv-digest-20261130-20261209/20261209/` (and `shared/` for cross-run overlap IDs); every note records the SHA-256 of its own captures.
- Corpus binding: `corpus-92b04db81c08890e2d3e26df`, the exact id in [[Corpus Snapshot Receipt]].

## Claim boundary

- No note here is evidence for a claim. `positive_evidence_eligible: false` and `scientific_claim_eligibility: not-assessed` are set on every new note.
- Digest finding and relevance cells are first-party triage, not independently audited paper findings.
- Repository DOIs establish no journal publication and no peer review.
- The recall gate stays blocked: this import authorizes no experiment and no spend.

## Verdict

Retrieved evidence pattern, not consensus. Imported with a closed arXiv denominator of 80 identities (70 new active notes, 0 withdrawn-ineligible, 1 pre-existing reused, 9 reused within import) plus 6 LessWrong/AF URL-only resources. Nothing here establishes a scientific claim.

## Related work

- [[maps/Literature Map]] — dated digest entries.
- [[syntheses/README]] — synthesis index.
- [[papers/digest-20261209/README]] — the collection index for this digest.

