---
type: synthesis
status: retrieved-evidence-pattern
provenance: first-party-digest-import
synthesis_id: SYN-ALL-TOPICS-ARXIV-DIGEST-20261204
question: "What does the frozen December 4, 2026 topic-scoped arXiv & LessWrong digest add to this vault, identity by identity, and what may and may not be read from it?"
created_from_corpus: corpus-92b04db81c08890e2d3e26df
digest_artifact: attachments/arxiv-digest-20261204/digest.md
digest_sha256: 7eabfb69b61d8bc4c7a2817361a9d197f0fc53ccabcb6f8b134121540bdbb784
digest_dates: ["2026-12-04"]
experiment_sources: []
eligibility_rule: "An arXiv identity enters the collection as PPR-DOI-* only if it resolves through the official arXiv export API and its DataCite repository-DOI record agrees on title, ordered authors, year, landing page and Submitted/v1 date, with live abstract page captured; if DataCite is not yet minted or disagrees, an API-verified arXiv record enters as PPR-ARXIV-* with identity_status: verified-arxiv-api-only. LessWrong/Alignment Forum posts enter as URL-only typed resources with no invented PPR-* ID."
direct_studies: []
indirect_studies: []
excluded_studies: []
coverage_receipt: generated/all-topics-arxiv-digest-20261204-coverage.json
collection_readme: papers/digest-20261204/README.md
recall_gate: "RECALL_GATE_BLOCKED for any new experiment; this is a curation import and authorizes no spend"
tags: [synthesis, digest-import, topic-scoped, coverage, provenance, first-party]
---

# December 4, 2026 topic-scoped arXiv & LessWrong digest: import, reconciliation and boundary

## Decision

**The digest is imported, and its declared counts reconcile with an independent enumeration.** 81 annotated arXiv identities for a closed denominator of 81: **71 new canonical active notes** (71 `PPR-DOI-*` DataCite-verified, 0 `PPR-ARXIV-*` API-only), **0 ineligible withdrawn notes**, **2 identities already canonical in the vault and not duplicated**, and **8 identities reused within this 5-digest import**. Per-section counts checked across 7 topic sections (0 mismatches). In addition, **5 LessWrong / Alignment Forum technical posts** (Dec 4, 2026) are preserved as URL-only typed resources with no invented `PPR-*` ID.

Two things a reader should take from this synthesis rather than from the collection:

1. **This is a catalogue, not evidence.** Every new note is metadata/abstract-level. 36 ledger rows carry targeted full-text reviews *by the search pipeline* — first-party, agent-drafted and mechanically quote-verified — which is not a vault audit. No paper text was independently audited for these notes.
2. **The digest's own triage is the part most likely to be mistaken for evidence.** Its cells are frozen first-party judgment, reproduced in each note under an explicit `NOT verified by this note` heading and excluded from every claim path in this vault.

## Retrieval coverage and the closed-world denominator

| Quantity | Digest's own declaration | Independently enumerated here | Agreement |
|---|---|---|---|
| Screened unique records | `1470` (declared) | **not recounted** | declared only |
| Shortlisted records | `311` (declared) | **not recounted** | declared only |
| Annotated arXiv identities | 81 | 81 ledger rows | yes |
| Targeted full text | 36 | 36 | yes |
| Abstract only | 45 | 45 | yes |
| P1 priority rows | 50 | 50 | yes |
| † rows (pre-window holds) | — | 6 | enumerated |
| **arXiv Denominator** | 81 annotated | **81** | closed |
| LessWrong / AF posts (URL-only) | 5 | 5 | yes (no `PPR-*` ID) |

Denominator hash (sorted arXiv ids, newline-joined): `a334ee9bdd5cd897d9c6709157c066c265fb1b2cf2f9f70eb6a3c954a4631bf3`.

## What the digest adds to each section

| Section | Annotated | Full text | P1 | P1 reading order (priority, not evidence) |
|---|---|---|---|---|
| Pre-training | 10 | 5 | 7 | `2508.08289`, `2611.36917`, `2612.05253`, `2612.05476`, `2612.06003`, `2612.06223` … |
| Mid-training | 6 | 2 | 0 | — |
| Post-training | 11 | 6 | 9 | `2605.07105`, `2611.26756`, `2612.04365`, `2612.04462`, `2612.04560`, `2612.04920` … |
| Mechanistic interpretability | 14 | 7 | 11 | `2604.12128`, `2610.07514`, `2611.08469`, `2612.04866`, `2612.05012`, `2612.05179` … |
| AI safety and alignment | 21 | 8 | 14 | `2604.28031`, `2607.04510`, `2607.14888`, `2609.26174`, `2610.18727`, `2611.27920` … |
| Model dynamics and physics | 12 | 4 | 3 | `2612.03180`, `2612.05007`, `2612.06303` |
| Broader very interesting machine learning | 7 | 4 | 6 | `2605.02038`, `2612.04366`, `2612.04570`, `2612.04601`, `2612.05083`, `2612.06167` |

## Reused identities (pre-existing in vault)

- `2609.39788` [[papers/digest-20261001-20261002/PPR-DOI-4AED1DE021B46817.md\|Safety of Latent Communication in Multi-Agent Systems]] — SHA-256 `b9110259b047acb73375becc83bed631ccd6a76fa30d899882b6a7a749bb747f`; version drift recorded, note left byte-identical.
- `2610.07514` [[papers/digest-20261007/PPR-DOI-CD4FED29F486885C.md\|From Local Evidence to Safety Verdicts: Causal Tracing in Vision-Language Models]] — SHA-256 `cc879c7565b48d5d86037ea54f6c249ea2541e838394bcfe2d2ccd6654492107`; version drift recorded, note left byte-identical.

## Reused within this 5-digest import

- `2605.02038` → [[papers/digest-20261130-20261203/PPR-DOI-21DBFDBD8E4EE7ED.md\|PPR-DOI-21DBFDBD8E4EE7ED]] (collection of November 30–December 3)
- `2610.18727` → [[papers/digest-20261130-20261203/PPR-DOI-8B7AD8B043FEBAC0.md\|PPR-DOI-8B7AD8B043FEBAC0]] (collection of November 30–December 3)
- `2611.26756` → [[papers/digest-20261130-20261203/PPR-DOI-F48333D859990DC7.md\|PPR-DOI-F48333D859990DC7]] (collection of November 30–December 3)
- `2611.36917` → [[papers/digest-20261130-20261203/PPR-DOI-A1DDB20CA40A299D.md\|PPR-DOI-A1DDB20CA40A299D]] (collection of November 30–December 3)
- `2612.01625` → [[papers/digest-20261130-20261203/PPR-DOI-E30EC87AD6B57120.md\|PPR-DOI-E30EC87AD6B57120]] (collection of November 30–December 3)
- `2612.02466` → [[papers/digest-20261130-20261203/PPR-DOI-A3D0CE652B891DD1.md\|PPR-DOI-A3D0CE652B891DD1]] (collection of November 30–December 3)
- `2612.03180` → [[papers/digest-20261130-20261203/PPR-DOI-B7967956AF74F80C.md\|PPR-DOI-B7967956AF74F80C]] (collection of November 30–December 3)
- `2612.03672` → [[papers/digest-20261130-20261203/PPR-DOI-A85D6ACE93D93CD0.md\|PPR-DOI-A85D6ACE93D93CD0]] (collection of November 30–December 3)

## LessWrong & Alignment Forum URL-only resources (Dec 4, 2026; no invented `PPR-*` ID)

| Priority | Topic | Post (Author, Forum) | Author-reported finding (triage, NOT vault-audited) |
|---|---|---|---|
| P1 | Mechanistic interpretability (T4.1) | [Adversarial Training Makes Scheming Monitors Harder to Evade](https://www.lesswrong.com/posts/YRE7Chpfnmp2rknh2/adversarial-training-makes-scheming-monitors-harder-to-evade) (Kilian Merkelbach, LW) | The author trains a Qwen3-235B-A22B-Instruct-2507 attacker via SFT and GRPO to rewrite true-positive scheming transcripts into 200 integrity-verified adversarial samples, then adversarially fine-tunes a Qwen/Qwen3-8B black-box scheming monitor over 3 epochs... |
| P2 | Pre-training (T1.1) | [Does RLVR make Olmo a reward seeker? No](https://www.lesswrong.com/posts/2pg5GLSY33DDjaRZT/does-rlvr-make-olmo-a-reward-seeker-no) (vigji, LW) | Testing Apollo Research and OpenAI's contrastive belief updates method on Olmo-3-32B-Think-DPO (pre-RL) versus Olmo-3.1-32B-Think (post-RL) using synthetic document finetuning (about 8,800 documents, 19.8M tokens) on for loops vs list comprehensions across ... |
| P2 | Post-training (T3.1) | [LLM Introspection: Where are we now?](https://www.lesswrong.com/posts/2fW9SL6d7xiabFumR/llm-introspection-where-are-we-now) (derek shiller, LW) | Replicating Lindsey's (2025) concept-injection paradigm across open-weight models and reviewing follow-ups, the author argues there is no sufficient publicly-verifiable evidence that LLMs have genuine introspective access to residual-stream steering, findin... |
| P2 | Post-training (T3.1) | [Understanding compositional representation learning with the staircase model](https://www.lesswrong.com/posts/gKcntpv2sJQzAEGEb/understanding-compositional-representation-learning-with-the) (Jennifer Lin, LW) | Using mean-field theory, the author analyzes a two-hidden-layer quadratic MLP with symmetric initializations trained with MSE loss on a staircase dataset with four input bits. An early-time perturbative expansion reveals a sequential learning hierarchy—prog... |
| P2 | Post-training (T3.1) | [What Is a Feature?](https://www.lesswrong.com/posts/yDQzMbbLdFaCTjCeJ/what-is-a-feature) (Lauren Greenspan, LW) | In late 2026, Lauren Greenspan and coauthors synthesized a Lighthaven workshop (PrincInt and Learning Mechanics, Open Directions 4 and 11) to argue that useful “features” for interpretability and deep learning science must satisfy four properties: reflectin... |

## Contradictions, nulls and negative evidence carried in

Nothing in this import is a replication or a contradiction test. Author-stated nulls, reversals and failed controls in the digest cells are preserved verbatim in the notes under the triage heading and are not promoted here. No eligible independent study set was assembled, so this synthesis states no consensus.

## Digest-proposed tests (reproduced; neither executed nor adopted)

- **Multi-seed RLVR variance, wrapper-isolation, and coverage audit at 7B+ scale:** Replicate the 10-seed protocol of [What Standard Evaluation Misses in Small-Model RLVR](https://arxiv.org/pdf/2612.04560v1) at 7B+ scale on verifiable math and code tasks with multi-seed pass@k sampling and explicit separation of format compliance from flexible correctness, pairing it with an auxiliary grounded-premise update penalty on multi-turn agents from [RLVR Makes Agents Win More, but Not Necessarily Reason More Reliably](https://arxiv.org/pdf/2612.06002v1) to test whether late-turn temporal-consistency decay can be eliminated without losing task reward.
- **Recipe-controlled mechanistic interpretability benchmarks:** Re-evaluate neuron-count and direction-count scaling from [Language Model Circuits Use Fewer Neurons at Higher Learning Rates](https://arxiv.org/pdf/2612.05505v1) on strictly disjoint prompt splits (>= 5 seeds) and benchmark frozen-mask sparse transcoder attributions from [What a Full Patch Can Tell Us About a Sparse Transcoder](https://arxiv.org/pdf/2612.06206v1) against 4-point native Jacobian integration (IG4) and task-FIT-centered native neurons across multi-layer circuits at matched precision (FP32 vs. BF16).
- **Combined cold-pruning + trigger-free defense against autonomous weight surgery and MoE payloads:** Test whether combining blind 1% dead-expert pruning and layer-normalized spectral screening from [Compiling Deterministic and Continuous Programs into Pretrained Transformer Weights](https://arxiv.org/pdf/2612.04520v1) with small trigger-free safety/unlearning passes neutralizes both cold-expert and shared-entangled payloads—and test whether white-box spectral/near-trigger audits detect the dense rank-one and 6,144-parameter single-neuron edits from [Autonomous Parameter Surgery](https://arxiv.org/pdf/2611.27920v2) and closed-loop edits from [Can LLM Agents Program Model Safety?](https://arxiv.org/pdf/2612.05484v1).
- **End-to-end adaptive attacks on DP-Bits + handle fillers, and combined TMin hardening + anti-cheating judges:** Run adaptive prompt-injection attacks simultaneously targeting both the reader and handle-filler shield in [DP-Bits](https://arxiv.org/pdf/2612.05556v1) across non-Qwen model families, and run 3-seed 500-step replications of [TMin](https://arxiv.org/pdf/2612.04874v1) combining hardened environments with human-audited anti-cheating judges.
- **Compute-matched TRIP vs. CPT & hard-capped Ark routing:** Benchmark [Thoughtful Prediction for Data-Efficient Pretraining](https://arxiv.org/pdf/2612.05253v1) against compute-matched (including thought-sampling and RL rollout FLOPs) CPT on downstream reasoning benchmarks, and test [Not Every Token Deserves Softmax](https://arxiv.org/pdf/2612.06276v1) under strict hard-cap KV inference eviction budgets alongside long-context (>8K–32K) standardized benchmarks for [Hybrid-Recast](https://arxiv.org/pdf/2612.04818v1).
- **Non-autonomous depth conditioning & mirror EoS bias test:** Train a time-conditioned weight-tied ConvNeXt-T stage (`f(x, t)`) under the exact setup of [What Extra Euler Steps Reveal About Residual Networks](https://arxiv.org/pdf/2612.06303v1) to test whether non-autonomy closes the 1.40-point accuracy gap, and simulate the mirror central flow of [The Edge of Stability Modifies Non-Euclidean Mirror Descent Geometries](https://arxiv.org/pdf/2612.04880v1) quantitatively across all four mirror maps to test whether hypentropy EoS amplification measurably shifts sparsity relative to small-step mirror flow.

## Provenance

- Frozen artifact: `attachments/arxiv-digest-20261204/digest.md` SHA-256 `7eabfb69b61d8bc4c7a2817361a9d197f0fc53ccabcb6f8b134121540bdbb784`; annotations, appendix, coverage and receipt frozen beside it (`SOURCE.json` binds every hash).
- Identity captures: `.cache/arxiv-digest-20261130-20261209/20261204/` (and `shared/` for cross-run overlap IDs); every note records the SHA-256 of its own captures.
- Corpus binding: `corpus-92b04db81c08890e2d3e26df`, the exact id in [[Corpus Snapshot Receipt]].

## Claim boundary

- No note here is evidence for a claim. `positive_evidence_eligible: false` and `scientific_claim_eligibility: not-assessed` are set on every new note.
- Digest finding and relevance cells are first-party triage, not independently audited paper findings.
- Repository DOIs establish no journal publication and no peer review.
- The recall gate stays blocked: this import authorizes no experiment and no spend.

## Verdict

Retrieved evidence pattern, not consensus. Imported with a closed arXiv denominator of 81 identities (71 new active notes, 0 withdrawn-ineligible, 2 pre-existing reused, 8 reused within import) plus 5 LessWrong/AF URL-only resources. Nothing here establishes a scientific claim.

## Related work

- [[maps/Literature Map]] — dated digest entries.
- [[syntheses/README]] — synthesis index.
- [[papers/digest-20261204/README]] — the collection index for this digest.

