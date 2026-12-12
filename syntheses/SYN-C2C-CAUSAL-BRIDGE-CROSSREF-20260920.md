---
type: synthesis
provenance: mixed
synthesis_id: SYN-C2C-CAUSAL-BRIDGE-CROSSREF-20260920
title: "C2C Causal Bridge: First-Party Evidence and External Literature Cross-Reference"
query: "Does external literature in the frozen canonical vault match the complete learned cross-model KV-bridge mechanism, and what does the first-party C2C evidence establish?"
query_scope: "Original 393-note canonical denominator, 14 included external papers, nine post-cut bibliography gaps, and current first-party S1-S4 custody"
source_roots: ["external-literature", "9d-learnability-research"]
corpus_snapshot: corpus-92c24eab30e4e33a6b31c1f2
curated_snapshot_original_external_cut: curated-8e120f3fb8e7de2e3984b6a8
original_external_denominator: 393
original_direct_matches: 0
original_close_changed_estimand: 2
original_mechanistically_useful: 12
original_near_misses: 66
original_other: 313
post_cut_gap_notes_added: 9
current_closed_world_status: not-reclassified-after-vault-expansion
consensus_status: not-assessed
created_on: 2026-09-20
tags: [synthesis, c2c, causal-bridge, kv-cache, mechanistic-interpretability, external-literature, first-party-evidence]
---

# C2C Causal Bridge: First-Party Evidence and External Literature Cross-Reference

## Decision

The original closed-world review found no external paper in the 393-note snapshot that matched the full C2C identity: frozen sender and receiver, same-prefix KV states, a learned cross-model projector, a gated receiver-cache write, later receiver-query readout, and a causal behavioral endpoint with donor/control structure. Two papers changed the estimand closely enough for rank 3, twelve supplied mechanisms or controls, and 66 were documented near misses.

That zero-direct result remains valid only for the original snapshot `curated-8e120f3fb8e7de2e3984b6a8`. This curation adds nine former source-bibliography gaps and 37 pseudospectra papers; the expanded canonical universe has not been reclassified end to end, so this note does not silently upgrade the old result into a current-vault absence claim.

## Frozen proposition

- **Models:** frozen Qwen3-4B sender and frozen Qwen3-0.6B receiver.
- **Intervention:** learned `C2C_Fuser` projector consumes aligned sender and receiver KV state and writes a gated residual into receiver cache.
- **Reader:** later receiver queries.
- **Comparator:** donor/control interventions preserving the specified C2C method identity.
- **Endpoint:** receiver behavior, not only representation similarity or decodability.
- **Exclusions:** same-model steering or patching, model stitching without receiver-cache causal endpoints, representation similarity alone, and first-party C2C evidence counted as external consensus.

## Original external-literature accounting

`0 + 2 + 12 + 66 + 313 = 393` canonical identities. The complete record-level classification is preserved at `generated/c2c-causal-bridge-393-classification-20260920.json`.

| Rank | Disposition | Canonical paper | Why it was included |
|---:|---|---|---|
| 3 | partial_changed_estimand | [[papers/PPR-ARXIV-2609.01081|StateSwap: Probing Support-Elimination Hidden States in Multiple-Choice Questions]] | StateSwap directly replaces residual-stream states between paired contexts and measures prediction changes. That satisfies the frozen rank-3 rule for same-model internal-state transfer with a behavioral endpoint; it remains below rank 4 because there is no cross-model projector or KV bridge. |
| 3 | partial_changed_estimand | [[papers/PPR-DOI-3EFA6D466C58A134|Where Should a Document Live: Context, Representations, or Parameters?]] | Cartridges explicitly inject learned KV-cache representations into a frozen LLM and evaluate downstream accuracy. That satisfies the frozen rank-3 rule for same-model KV-state transfer with a behavioral endpoint; it remains below rank 4 because the abstract does not establish a frozen sender-to-receiver projector, donor substitution, or the C2C control set. |
| 2 | mechanistically_relevant | [[papers/PPR-DOI-469EA3F7B55F05DF|Causal Abstraction: A Theoretical Foundation for Mechanistic Interpretability]] | Supplies the interchange/abstraction formalism (hard/soft mechanism replacement generalized to arbitrary mechanism transformation, unifying activation and path patching, causal scrubbing, causal tracing and steering) that C2C needs to justify and interpret transported-state interventions, while itself testing no cross-model cache transport and measuring no receiver behavior. |
| 2 | mechanistically_relevant | [[papers/PPR-ARXIV-2608.11025|Data Attribution of Emergent Misalignment with Persona Features]] | SAE-based model diffing across four open-weight models isolates persona features, and steering those individual features causally moves emergent-misalignment rates in both directions (up to 62% induced in aligned models; misaligned models re-aligned to near baseline), i.e. a directional intervention on internal representations with a behavioural endpoint. It supplies C2C-relevant mechanism and directional-control literature, but everything stays within one model family and no sender-derived state is ever transported to a receiver, so it is mechanism evidence rather than transport evidence; abstract-level only. |
| 2 | mechanistically_relevant | [[papers/PPR-ARXIV-2608.28806|Enhancing SAE-based Steering via Neighbor Integrated Feature Selection]] | NIFS shows that top-k statistical-score selection of SAE features misses effective steering features that sit in representationally adjacent, semantically similar groups, then selects features by representation similarity to steer LLMs, with steering-effect gains over conventional top-k across multiple SAE-based steering methods. SAE-feature selection for activation steering with behavioural effects is exactly the rank-2 mechanism family for C2C, but it is single-model and never transports state to a receiver. |
| 2 | mechanistically_relevant | [[papers/PPR-ARXIV-2608.29431|Evaluating the Semantic Specificity of Representation Steering in Language Models]] | Cross-Rule Transfer audits localized representation steering for contradiction blindness and shows the intervention is a global label bias rather than a circuit repair - applying the steering vector to rules the model already handles drops accuracy from 99.6% to 40.4% - using four controls including direct logit-bias equivalence, control-vector label flipping, cross-model grafting and early-layer steering checks. Steering with behavioural endpoints plus explicit directional/magnitude control methodology is rank-2 literature for C2C; the cross-model grafting is a diagnostic control, not sender-derived KV-state transport to a receiver. |
| 2 | mechanistically_relevant | [[papers/PPR-ARXIV-2609.01878|GAPS: Dimension-Level Gates for Conditional Activation Steering]] | Conditional dimension-level activation steering that gates which hidden dimensions receive a steering vector, evaluated on toxicity mitigation and concept removal against dense-vector conditional baselines; same-model steering with behavioral endpoints and gate ablations, not cross-model cache transport. |
| 2 | mechanistically_relevant | [[papers/PPR-ARXIV-2608.27510|How Do Linear Probes Emerge? A Circuit-Tracing Framework with Concept-Targeted Attribution]] | CTA trains transcoder attribution graphs against a linear probe direction and then causally ablates graph features: removing probe-relevant features lowers internal concept scores while largely preserving generated tokens, whereas removing logit-relevant features flips the generated token in 92-100% of cases with near-zero probe effect. That is activation-level ablation plus information-flow attribution with behavioural readouts - C2C mechanism/control literature - but it operates inside one model and never transports sender state to a receiver; evidence is abstract-level only. |
| 2 | mechanistically_relevant | [[papers/PPR-ARXIV-2608.30067|How do World Models and Policies Compose in LLM Agents? A Joint Spectral and Behavioral Account]] | Single-model LLM-agent study in which projection interventions that remove the world model's leading input directions change robustness/exploration behavior, and a training-free merge on the same input basis improves over an untreated baseline - a directional-ablation control with a behavioral endpoint comparable to C2C's write-direction vs write-magnitude controls. It is mechanism/control literature only: the ablated object is the additive parameter update rather than activations or KV writes, and no state is transported through any connector. |
| 2 | mechanistically_relevant | [[papers/PPR-DOI-A0041D7FDDDC1FCF|IMPACT-VLA: Interaction-aware Multimodal Propagation Attribution via Counterfactual Trajectories for Vision-Language-Action Policies]] | Supplies an attribution/control methodology that bears on the frozen question's path/context clause: phase-modality blocks as attribution units, closed-loop counterfactual re-execution scoring each block's contribution to final task success, cross-phase non-additive interaction and trajectory-propagation analysis, with a declared comparator (Static Action Perturbation) and behavioral (task-success) endpoints; it does not transport or intervene on internal activations or KV state and tests no cross-model cache transport, so it is capped at rank 2, and the claim here is abstract-level only. |
| 2 | mechanistically_relevant | [[papers/PPR-ARXIV-2609.01048|Lagged Coupling: Internal Representations Become Readable Before They Become Causal]] | Across Pythia checkpoints it contrasts probe readability of a target variable with steering along that same direction, finding write-in null-equivalent in 43/48 cells under a pre-registered protocol; this is same-model activation steering with readout/behavioral endpoints and representation-headroom magnitude context, not cross-model cache transport, but it supplies a readable-vs-causal comparator and null-equivalence control for C2C. |
| 2 | mechanistically_relevant | [[papers/PPR-DOI-2CAF1271793CACB1|Proxy Policy Steering]] | PPS trains two lightweight proxy policies and injects their calibrated velocity-space difference as a residual that steers a frozen base sampler at every denoising step, then measures downstream success (+53 percent absolute on 8 real and 4 simulated tasks, zero-to-one gains) against LoRA, specialists, residual policies and prior inference-time steering. This is a same-model activation/flow steering intervention with behavioral effects and explicit isolation conditions, but it transports no sender-derived cache or hidden state across models, so it is mechanistically relevant rather than direct. Evidence is abstract-only triage; rank is provisional. |
| 2 | mechanistically_relevant | [[papers/PPR-ARXIV-2608.30585|The Safety Relay in Roleplay Jailbreaks: A Component-Resolved Causal Analysis of Harm Recognition and Refusal]] | Same-model, component-resolved causal analysis: hidden-state contrasts are traced from request to final prompt state, wrapper operations are isolated with controlled counterfactuals, and intervening on / removing the associated activation directions in held-out requests restores refusal across three model families and four wrappers. That is a refusal-direction activation intervention with a compliance/refusal behavioral endpoint - the closest C2C control family in this half - but no state is transported between models or components, so it is not transport evidence. |
| 2 | mechanistically_relevant | [[papers/PPR-ARXIV-2609.02438|When Decodability Is Not Enough: Logical Validity Representations, Behavioral Dissociation, and Causal Tests in Language Models]] | Single-model study (five open-weight transformers) that decodes logical validity from hidden states and then intervenes along probe-derived validity directions against random controls with behavioral endpoints — the direction-specific vs nonspecific/random control family needed to interpret C2C transport, while explicitly reporting only weak, nonspecific intervention effects and doing no cross-model/cache transport. |

All 14 included paper notes were metadata-and-abstract-level at the original cut. They were not full-text claim audits and were not consensus-eligible.

## Post-cut source-bibliography gaps now curated

These nine identities were absent from the 393-note denominator. They now have verified arXiv + DataCite notes, but they are post-cut candidates rather than retroactive votes in the original classification.

| Gap | Canonical paper | Version | C2C relation and boundary |
|---|---|---|---|
| C2C-GAP-01 | [[papers/PPR-DOI-993BD8D019934DC2|Towards Best Practices of Activation Patching in Language Models: Metrics and Methods]] | `2309.16042v2` | Methodological reference for activation patching design and interpretation; post-cut C2C candidate, not a full cross-model KV-bridge match. |
| C2C-GAP-02 | [[papers/PPR-DOI-5D097D4E22509B72|Is This the Subspace You Are Looking for? An Interpretability Illusion for Subspace Activation Patching]] | `2311.17030v2` | Identifiability warning for cross-model representation comparison; post-cut C2C candidate, not evidence of causal state transport. |
| C2C-GAP-03 | [[papers/PPR-DOI-3390553485372085|Steering Language Models With Activation Engineering]] | `2308.10248v5` | Activation-engineering precedent for hidden-state intervention; post-cut C2C candidate, not a frozen sender-to-receiver KV projector. |
| C2C-GAP-04 | [[papers/PPR-DOI-C6A14FA753A5888D|KV Cache Steering for Controlling Frozen LLMs]] | `2507.08799v2` | KV-cache intervention precedent and the closest cache-surface gap in the source bibliography; post-cut candidate with a changed estimand. |
| C2C-GAP-05 | [[papers/PPR-DOI-38FAF306997B4BFF|Revisiting Model Stitching In the Foundation Model Era]] | `2603.12433v3` | Model-stitching precedent for learned cross-model connectors; post-cut candidate without the complete C2C donor/control and receiver-cache identity. |
| C2C-GAP-06 | [[papers/PPR-DOI-3FC5E21A23F4BA27|Grounding Functional Similarity by Invariance-Aware Model Stitching]] | `2505.20142v2` | Representation-alignment and stitching precedent; post-cut candidate rather than a direct causal bridge match. |
| C2C-GAP-07 | [[papers/PPR-DOI-F2CD8E504379E78A|The Platonic Representation Hypothesis]] | `2405.07987v5` | Cross-model representational-convergence context; post-cut candidate without a bridge intervention or causal receiver endpoint. |
| C2C-GAP-08 | [[papers/PPR-DOI-6EDA356FD90E741E|Sparse Feature Circuits: Discovering and Editing Interpretable Causal Graphs in Language Models]] | `2403.19647v3` | Causal feature-circuit intervention precedent; post-cut candidate on a different intervention surface. |
| C2C-GAP-09 | [[papers/PPR-DOI-2FF6AD2A5AFC09D9|Universal Neurons in GPT2 Language Models]] | `2401.12181v1` | Cross-model neuron-alignment precedent; post-cut candidate without learned KV transport or a causal receiver endpoint. |

## First-party mechanism and chronology

The sender does not produce a natural-language message. Both frozen models encode the same prompt prefix; the learned bridge combines sender and receiver KV states, writes a gated residual into the receiver cache across mapped layers, and later receiver queries read that altered cache.

- **S1:** operational stop because the cue failed to move the sender; this did not answer receiver-side style transfer.
- **S2:** completed. Replacing the rigid format block moved sender style, but receiver transfer was context-conditioned rather than general.
- **S3:** completed. The amended confirmation passed verification on 4,384 rows, 96 units, and 24 families with zero predicate mismatches. On the primary letter endpoint, the scaled control mean was -0.23958 with 95% interval [-0.36458, -0.12500], while the norm-matched random contrast mean was 0.03125 with interval [-0.12500, 0.18750]. The stored branch is `O3-norm`.
- **Failed S3/A1 precursor:** the earlier smoke attempt failed on a Float/BFloat16 mismatch before any unit completed; it is a failed allocation, not a negative scientific result.
- **S4:** the protocol and local checks are frozen, but no scientific result exists. The first allocation failed in setup on an absolute-path manifest dependency. The second reached smoke, reproduced all three checked S3 cache digests, then failed on a CPU/CUDA tensor mismatch after one unit-context and zero completed cells; it produced no verification or map output, and termination was confirmed.

## First-party evidence ledger

First-party evidence is retained separately from external literature and does not count as an independent paper vote.

| ID | Role | Disposition | Authoritative source | SHA-256 | Boundary |
|---|---|---|---|---|---|
| FP-C2C-ENGINE | implementation | directly-relevant | `/Users/jonathangorbachev/dev/9d-learnability-research/c2c_causal_audit/audit.py` | `b7539ff5e760cdbebefd861414e5a1991860cf401ee17872f71ceb766e769fb8` | Frozen Qwen sender/receiver engine and mapped KV bridge implementation. |
| FP-C2C-S1 | executed-result | operational-stop | `/Users/jonathangorbachev/dev/9d-learnability-research/c2c_causal_audit/style_transmission/COMPLETION.md` | `dfd4889b7d710dbc8b7a7967e6f55e0789282acda2f6931bad748b2dac0d9e22` | S1 manipulation did not move the sender; receiver-side style-transfer question remained untested under that manipulation. |
| FP-C2C-S2 | executed-result | completed-mixed | `/Users/jonathangorbachev/dev/9d-learnability-research/c2c_causal_audit/style_transmission/cue_placement/COMPLETION.md` | `e381c4f7e4f6d291d39291194365c0c78a4832c39025f54665b54f51b08c627f` | Format-line placement moved sender style; transfer was context-conditioned and not a general style-transmission result. |
| FP-C2C-S3 | executed-result | completed-o3-norm | `/Users/jonathangorbachev/dev/9d-learnability-research/c2c_causal_audit/common_effect/COMPLETION.md` | `9f8ec4484352b89218801dae9efd52dba93f06e7e3b571bd3145c5d408b107dc` | Current completion memo integrates the successful amended confirmation and keeps the O3-norm verdict. |
| FP-C2C-S3-AMENDED-ANALYSIS | executed-result | completed-o3-norm | `/Users/jonathangorbachev/dev/9d-learnability-research/c2c_causal_audit/common_effect/operations/c2c-s3-20260921-012257/retrieved/confirmation/ANALYSIS.json` | `45c619be9a2aba3b151d6e66f0f32d352b087d9aae698576ffaa4bb0f46fa372` | Amended confirmation: scaled norm control removes the primary letter effect while the norm-matched random control is not distinguishable from genuine on that endpoint. |
| FP-C2C-S3-AMENDED-VERIFICATION | verification | passed | `/Users/jonathangorbachev/dev/9d-learnability-research/c2c_causal_audit/common_effect/operations/c2c-s3-20260921-012257/retrieved/confirmation/VERIFICATION.json` | `9ff8c2ba1db8e398a57b3b5b9256e2b8820bd1c93ff6246df9eb0a9fd15efb3e` | Confirmation verification passed with 4,384 rows, 96 units, 24 families, and zero predicate mismatches. |
| FP-C2C-S3-A1-FAILED-ERROR | failed-allocation | invalidated-no-scientific-result | `/Users/jonathangorbachev/dev/9d-learnability-research/c2c_causal_audit/common_effect/operations/c2c-s3-20260921-010009/retrieved/smoke/ERROR.json` | `42bbb96d23f9d396aa142d48816621c5a640782f204f839bc4d4236995f93618` | Earlier A1 smoke failed on Float/BFloat16 dtype mismatch before any unit completed. |
| FP-C2C-S3-A1-FAILED-STATUS | failed-allocation | invalidated-no-scientific-result | `/Users/jonathangorbachev/dev/9d-learnability-research/c2c_causal_audit/common_effect/operations/c2c-s3-20260921-010009/retrieved/smoke/STATUS.json` | `aebb4dae331e9e5de56b70cc8e10c650ad67fc1dd20e20c8f8a0d7a1d57af856` | Failed attempt recorded zero completed decisions and zero completed units. |
| FP-C2C-S4-PROTOCOL | frozen-protocol | blocked | `/Users/jonathangorbachev/dev/9d-learnability-research/c2c_causal_audit/reader_paths/PROTOCOL.md` | `f6297ef4cc908804e8543abf748b692120cf56a2e4f6d4cf8f53b8ac75bd0634` | Reader-path intervention protocol; protocol existence and passed local checks are not empirical results. |
| FP-C2C-S4-CHECKS | preflight | passed | `/Users/jonathangorbachev/dev/9d-learnability-research/c2c_causal_audit/reader_paths/CHECKS.json` | `297d3c8c3382c5ba3dbb07df3224595008bb584970a6437ae8978b843bf1a2e6` | Local full checks passed; this is preflight evidence, not a model result. |
| FP-C2C-S4-FIRST-ALLOCATION | failed-allocation | invalidated-no-scientific-result | `/Users/jonathangorbachev/dev/9d-learnability-research/c2c_causal_audit/reader_paths/operations/c2c-s4-20260921-023850/lambda.json` | `0772922d6addf0a29cb16977c88687d79f675028aedafef86db8ef97b37c522d` | First S4 allocation exited 1 in setup because the flat VM could not resolve an absolute local manifest path. |
| FP-C2C-S4-FIRST-ERROR | failed-allocation | invalidated-no-scientific-result | `/Users/jonathangorbachev/dev/9d-learnability-research/c2c_causal_audit/reader_paths/operations/c2c-s4-20260921-023850/execution.log` | `024b36694553f4543e3919d0fa0a3f7d2c7cccb4907e96b15c355ea96730eb6e` | Execution log carries the FileNotFoundError that stopped setup; smoke and map results were never produced. |
| FP-C2C-S4-SECOND-ALLOCATION | failed-allocation | invalidated-no-scientific-result | `/Users/jonathangorbachev/dev/9d-learnability-research/c2c_causal_audit/reader_paths/operations/c2c-s4-20260921-033405/lambda.json` | `0f29b5f0819d49717ac54fa053e2bb0924d8a09084f41f14b72e7985ef3ca76c` | Second S4 allocation exited 1 in smoke after reaching one unit-context; no map stage or scientific result was produced. |
| FP-C2C-S4-SECOND-ERROR | failed-allocation | invalidated-no-scientific-result | `/Users/jonathangorbachev/dev/9d-learnability-research/c2c_causal_audit/reader_paths/operations/c2c-s4-20260921-033405/retrieved/smoke/ERROR.json` | `eba8e46b181715b3d80b94a447fc4210544baa9aee3b5cb363da64353b492c83` | Smoke failed because cache-edit norm subtraction mixed cuda:0 and CPU tensors. |
| FP-C2C-S4-SECOND-STATUS | failed-allocation | invalidated-no-scientific-result | `/Users/jonathangorbachev/dev/9d-learnability-research/c2c_causal_audit/reader_paths/operations/c2c-s4-20260921-033405/retrieved/smoke/STATUS.json` | `063daffb9f4eae9d024cf4434491fc85291e16cb21c8b01ac5789262038d818c` | The failed smoke recorded one completed unit-context, zero completed cells, no verification file, and no map output. |
| FP-C2C-S4-SECOND-TERMINATION | termination-proof | completed | `/Users/jonathangorbachev/dev/9d-learnability-research/c2c_causal_audit/reader_paths/operations/c2c-s4-20260921-033405/TERMINATION_CHECK.json` | `79c01085e34f473010d0bbb3e5a3f32b8f1ce50e4bd8b7d2939b934515a5aa9b` | Termination check found no remaining S4 instance. |

Machine-readable ledger: `generated/c2c-causal-bridge-first-party-ledger-20260921.json`.

## Limits

- No included or newly added external paper was full-text claim-audited in this curation.
- The original 393-note denominator was complete for `curated-8e120f3fb8e7de2e3984b6a8`, not for the expanded vault after this import.
- The nine gap papers and 37 pseudospectra papers require explicit classification before making a new current-vault direct-match count.
- S4 produced no claim-bearing output: both allocations were invalidated infrastructure failures, and neither failure is evidence about reader paths.
- First-party runs support bounded statements about this implementation and protocol, not external consensus or general cross-model communication.

## Coverage artifacts

- `generated/c2c-causal-bridge-literature-20260920-coverage.json`
- `generated/c2c-causal-bridge-393-classification-20260920.json`
- `generated/c2c-causal-bridge-first-party-ledger-20260921.json`
