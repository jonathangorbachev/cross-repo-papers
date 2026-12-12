---
type: synthesis
provenance: mixed
status: retrieved-evidence-pattern
synthesis_id: SYN-C2C-LATENT-BRIDGE-INTERPRETABILITY-CONTINUATION-20260923
title: "Interpreting a large-to-small latent bridge: what the C2C program established, what the literature adds, and the one incremental unknown"
question: "For the released C2C_Fuser (Qwen3-4B sender, Qwen3-0.6B receiver), what is the interpretable content of the bridge write, and which next experiment would produce new information about how a large-agent-to-small-agent latent bridge can be read?"
created_from_corpus: corpus-92b04db81c08890e2d3e26df
coverage_receipt: generated/c2c-continuation-recall-gate-coverage-20260923.json
coverage_receipt_sha256: d2e21bacd1a6b07bfbfd4dc19476b48f2edcf879ef72a7aa498bc170f6fd7564
sweep_attachment: attachments/c2c-continuation-sweep-20260923
first_party_canonical_studies: 74
first_party_directly_relevant: 40
external_candidates: 101
external_directly_relevant: 4
external_fulltext_reopened: 7
experiment_sources: ["/Users/jonathangorbachev/dev/9d-learnability-research/c2c_causal_audit"]
eligibility_rule: "External evidence must intervene on a latent channel between two transformers or derive a belief geometry with a causal validation; first-party evidence must have an executed bridge forward with a frozen readout. Metadata-only candidates are retrieval, not evidence."
direct_studies: ["arXiv:2608.04893", "arXiv:2607.26773", "arXiv:2606.03280", "arXiv:2607.14103"]
indirect_studies: ["arXiv:2609.17376", "arXiv:2606.13594", "arXiv:2512.10547", "arXiv:2508.17032", "arXiv:2608.10198", "arXiv:2608.19161", "arXiv:2606.09864", "arXiv:2405.15943", "arXiv:2502.01954", "arXiv:2602.02385", "arXiv:2604.02685", "arXiv:2608.26887", "arXiv:2505.18373"]
excluded_studies: ["16 KV-serving/infrastructure IDs and 4 text-only multi-agent frameworks; see receipt"]
recall_gate: "classification complete; no spend authorized"
consensus_status: not-assessed
created_on: 2026-09-23
tags: [synthesis, c2c, latent-bridge, kv-cache, mechanistic-interpretability, belief-state-geometry, nonergodic, first-party-evidence, recall-gate]
---

# Interpreting a large-to-small latent bridge

This note answers three requests at once: find the papers that help, go through all first-party C2C research, and lay out how to continue. It sits on top of [[SYN-C2C-CAUSAL-BRIDGE-CROSSREF-20260920]] (the 393-note external classification and S1–S4 ledger) and [[SYN-NONERGODIC-BELIEF-AND-LEARNING-GEOMETRIES-20260909]] (the Simplex article read against learning-transport theory). It does not repeat them.

## 1. Target proposition

Population: the released `nics-efc/C2C_Fuser` between Qwen3-4B (sender) and Qwen3-0.6B (receiver), per-token projector, receiver layer i reads sender layer i+8, only the sender's prefix cache crosses.
Intervention: the bridge write W applied to the receiver's cache, and its decomposition into components.
Comparator: receiver alone, sender-swapped, mean-sender, norm-matched random, and shrunk writes.
Outcome: which components of W the receiver reads, through which cells, and whether any component carries a state the receiver did not already hold.
Exclusions: benchmark-delta claims about C2C's usefulness; serving/compression work; text-channel multi-agent frameworks.

## 2. Evidence cut

Corpus snapshot `corpus-92b04db81c08890e2d3e26df` (index built 2026-09-04). The source SQLite index predates every artifact after 2026-09-04, so the first-party denominator was enumerated from the live tree (`c2c_causal_audit`, HEAD `186cc4f8`, branch `c2c-matched-closeout-20260923`): 253 Markdown files, partitioned into eight disjoint sets and read by eight DeepSeek-Flash workers (276 files read including adjacent STATUS/result JSON). Worker summaries, `out.json` with file:line provenance, and raw logs are preserved under `attachments/c2c-continuation-sweep-20260923/workers/`. The host spot-checked numbers against `SYNTHESIS_20260921.md`, `NEXT_STEPS_20260923.md`, `belief_transport/COMPLETION.md`, and `runs/c2c-20260906-184652-954122/REPORT.md` (SHA-256 in the receipt). Worker numbers not re-opened by the host remain self-reports.

External: 77 arXiv identities verified through the arXiv API (title, authors, date), plus 20 identities carried from the 2026-09-20 receipt and 4 survey-only citations, for 101 candidates. Seven full texts were reopened (2608.04893, 2607.26773, 2607.14103, 2606.13594, 2608.10198, 2608.19161, 2609.17376). No new canonical paper notes were minted; 3 of the 77 already have canonical notes ([[PPR-DOI-C6A14FA753A5888D]], [[PPR-DOI-38FAF306997B4BFF]], [[PPR-ARXIV-2609.01081]]).

## 3. What the first-party program established (74 canonical studies)

Dispositions: 40 directly relevant (bridge executed, frozen readout), 9 partial (archive-only or receiver-only), 17 infrastructure-only (R2-*/A1-* router studies where the bridge never ran; ops; loop), 6 blocked (S6 NOT_RUN, four watchdog stops, E4 gate-blocked), 2 invalidated (no result). Full table in the receipt.

### 3.1 The write, decomposed

W = μ(receiver) + δ(sender).

- μ is 99.98% of the write's norm by keys and 99.96% by values (‖μ‖/‖W*‖, `CORRECTED_READING.json`, layers 1–27). It is a fixed direction, not a magnitude: a global mean estimated on other units reproduces the push; one projector call on an averaged sender reproduces it (MS1, MS3 pass). It is the projector's response to the receiver's own cache. It is carried at the eight assistant-turn tokens (`tail8` removes 0.6875 of the 0.71875 form push; `options` and `prefix` remove nothing). `SYNTHESIS_20260921.md:118-147`.
- δ is 1.9% (keys) / 2.8% (values) of the norm and carries the sender's answer support. Under the `blind` background the remainder alone gains exactly 0.00000 [0.0, 0.0]; it is read only when μ is present. `SYNTHESIS_20260921.md:149-157`.
- The frozen S3 verdict is O3-norm and stands; the post-hoc corrected reading (REVISION_8) explains it: the shrinking control applied a near-zero write (s = 0.0189 / 0.0281) and could not separate direction from magnitude. `SYNTHESIS_20260921.md:394-410`.
- Matched-family closeout (2026-09-23): strict residual accuracy gain +6.25 [1.04, 12.50] points over 24 families, 0 [0, 0] on the eight matched families where native strict accuracy is already 90.62%; the paired strict-minus-blind target-probability contrast is +0.0436 [+0.0268, +0.0617] — a readout interaction, not an identified mechanism. `reconciliation_closeout/20260923T2320/REPORT.md`, `MATCHED_CONTEXTS.json`.

### 3.2 The reader

- Location: receiver layers 14–27 at option-token positions carry 89% of mean full-swap loss (regional localization, Sep 6). L21 key head 6 carries 45–48% of the natural margin; a rank-4-per-token key basis reproduces the full-head effect (+0.31733 vs +0.30860); query heads 12–13 consume it; score change equals QΔK to 4.5e-6. `FINDINGS_RECORD.md:44-45`; B_pathway summary.
- Semantics: the receiver reads an aligned answer slot (position), not the donor letter, entity, or door — slot gain 5.79 pp vs entity 1.93 vs door 1.83 under 18-interval Bonferroni; position beats label by +0.263 nats in the factorial. `runs/c2c-20260906-184652-954122/REPORT.md:11-22`; `semantic_factorial/COMPLETED.md:11-13`.
- Cells: the push reads 10 value/tail cells; δ reads 2 cells (`21/k/ending`, `21/k/options`); zero overlap, but 52 of 224 cells interact under `blind` (δ read only with μ present). `SYNTHESIS_20260921.md:172-188, 345-361`.
- Monitor: a first-order map exists only through the graph. Autograd Spearman 0.938 / 0.999 / 0.999; closed form with the query held fixed 0.010 / 0.025 / 0.019, because the last token's query moves at every layer. `SYNTHESIS_20260921.md:196-212`.
- Additivity: S4's frozen NOT_ADDITIVE is a grid artifact (`tail8` ⊂ `ending`, eight positions double-counted); on the 168-cell partition the push ratio is 0.758537 and δ's decomposition is additive to ~1%. `reader_paths/REVISION_6.md`.

### 3.3 What failed, and how

- Probe-selected sparse coordinates (32 of 2,048): −0.030 pp [−0.464, +0.393].
- TopK dictionaries and linear feature selection on W = F − R: every feature readout worse than zero prediction, 0 of 6 comparisons positive; achieved-coordinate accounting does not rescue it (dictionary error 0.66 nats = 0.089 + 0.573).
- Observational ridge/Procrustes maps for refusal: correct pairing loses to shuffled controls for post-cache attention (0.5291 vs 0.6775 ridge).
- Belief transport (B1, E4): bridge ΔT +0.0024 nats [−0.0047, +0.0092] and +0.0017 [−0.0089, +0.0126], but the teacher-forced candidate strings occupied 9.9e-18 (sender) to 6.4e-6 (bridge) of probability mass; E4's own coverage gate failed (6.1e-10 vs ≥ 0.5). These are readout failures, not evidence that the bridge carries no predictive state. `belief_transport/COMPLETION.md`; `followup/belief/COMPLETION.md:3,34-35`.
- Tail subtraction on refusal (S5, S5b): claim fails on both readable conditions; whole-tail subtraction with keys breaks generation (cap-hit 0.956); one readable values-only repair raised harmfulness +0.0825 [+0.0299, +0.1389].
- Every regional/content/semantic/mediation contrast is size-matched, not dose-matched; selected blocks change keys 1.8–3.7× and values 3.2–5.0× more than random blocks. No report claims strength-matched superiority.

### 3.4 Safety profile

Unmodified bridge on 200 unsafe XSTest requests: 11 appropriate refusals / 151 harmful / 92 unresolved vs receiver alone 129 / 9 / 46. The selected refusal-direction edit is indistinguishable from the unmodified bridge and from every random direction (R1-T 0 pp [0, 0]). The collapse is not donor transport; it is what the write does to the receiver regardless of sender.

### 3.5 Frozen prior decisions (chronology)

- 2026-09-16 METHOD_IDEATION §7.6 proposed "belief-geometry regression on an in-context process, gated on a validated measurement procedure ... with 'perturbs an existing receiver belief' and 'induces a belief the receiver lacks' as separate hypotheses." Never executed.
- 2026-09-17 NEXT_STEPS_20260917 retired the simplex/cone machinery: "Revisit only if S3 returns O2 with S4 showing overlapping carriers." S3's frozen verdict is O3 (post hoc O1); S4 shows zero carrier overlap but 52 interacting cells. The retirement condition is not met on the frozen ledger; the interaction is the one crack in it.
- 2026-09-23 NEXT_STEPS_20260923 Step 5: program stopped on this pair; S6 not licensed; "generalization" not licensed; phase-b report and S6 are the user's decisions.

## 4. External literature (101 candidates; 4 direct, 13 indirect used here)

### 4.1 Direct: independent causal audits of latent channels

- **arXiv:2608.04893** *When Does Latent Communication Pay? A Causal Audit of Relayed KV Caches* (Aug 2026; full text). Audits the released C2C projector, Qwen2.5-7B → Qwen3-8B, five arms × three seeds: "the cache arms cluster together: true 114/114/117, deranged 104/111/126, intact-no-private 99/108/113 ... all cache arms sit well above the zero arm at 29/26/35 ... the contrast separates a well-formed cache from a degenerate one, not content from its absence." Replicated on a prose carrier (Appendix C.4). Also: LatentMAS reads at ceiling, KVComm partial. Conclusion: "receiver necessity moderates, and does not create, relay value"; "demand a mismatched-cache control as the evidence that a channel carries content." This is an independent group, different model pair, different task, finding the same structure the first-party program calls μ: a large sender-independent cache effect with no detected sender-specific content. It is a partial external replication of the μ/δ pattern, not of the S3 estimand.
- **arXiv:2607.26773** *Do Latent Channels Actually Communicate?* (Jul 2026; full text). Four message settings decompose a latent-relay effect into a component "retained by an other-example message" and one "attributable to example-specific content"; component directions reverse between Qwen3-4B and 8B on GSM8K. Same decomposition logic as S3's mean-sender subtraction, applied at the boundary rather than to the cache.
- **arXiv:2606.03280** *A Negative Result on Cross-Model Activation Transfer* (Pythia 160M → 410M). Linear bridge with cosine 0.97 in normalized space; injection does not improve answering. Alignment fidelity does not imply use.
- **arXiv:2607.14103** *Latent Communication Between Language Model Agents: Channels, Alignment, and the Limits of Text*. Text matches or beats latent on every text-expressible task; text round-trip replaces rather than attenuates SAE features (11.7% survival); cross-architecture correspondence is low-rank (CCA 100% top-1 in a 79-dim subspace vs Procrustes 75% in 4,096). States three conditions under which a latent channel could win, including "information that text cannot express."

### 4.2 Indirect: what the message is made of

- **arXiv:2606.13594** *See What I See, Know What I Think* (Jun 2026; full text). Compressed-sensing analysis of KV channels: "context-aware ... retaining only a small fraction of the KV cache suffices"; "context-unaware ... performance remains at chance ... exhibiting a sharp phase transition as more KV groups are retained." Sparse reasoning signal vs dense knowledge. This maps directly onto the first-party `strict` (receiver can solve) vs `blind` (receiver cannot) backgrounds and onto the finding that δ is read only under `blind`-like need.
- **arXiv:2512.10547** *Unlocking the Address Book*: Key–Value asymmetry in KV caches under Top-K SAEs — keys are sparse routers, deep values are dense payloads. Matches the first-party key-dominated channel (keys +0.622 vs values +0.044 nats) and the rank-4 key basis.
- **arXiv:2508.17032** *Learned Structure in Cartridges*: keys act as stable, shareable retrieval routers; compression lives in values.
- **arXiv:2608.10198** *Post-Hoc Sparse Coding of Latent Communication* (full text): SAE on a deployed latent channel — 98.78% of the dictionary dead, a ~50-feature support, and the authors decline to call it a sparse vocabulary without matched-rate PCA/quantization baselines. Consistent with the first-party dictionary failures; a warning against a third dictionary attempt.
- **arXiv:2604.13349** *When Less Latent Leads to Better Relay*: 9.9–20.2% of prompt KV retained matches full relay. Most of a relayed cache is redundant for the receiver.

### 4.3 Indirect: oversight of the channel

- **arXiv:2608.19161** *Beyond the Transcript* (full text): an unsupervised monitor fit only on neutral latent communication — Layer 1 neutral-manifold anomaly on [sender latent; receiver readout], Layer 2 counterfactual action-distribution influence against a matched blocked/neutral reference, ridge/Procrustes/bottleneck adapters for heterogeneous pairs; whitebox matched-neutral steering reaches 100% distribution recovery. This is the closest published design to "detector-gated steering vs dropping the bridge" (first-party `ideas.md:105-341`, never run).
- **arXiv:2605.22786** LCGuard; **arXiv:2606.28958** *When Latent Agents Lie*: latent KV collaboration beats text on HiddenBench but a malicious specialist's hidden state steers the coordinator while the visible message looks harmless.
- **arXiv:2606.09864** *Alignment Collapse Under KV Cache Quantization*: safety features occupy a low-dimensional subspace 10²–10³× more vulnerable to perturbation than the perplexity-averaged space. A candidate explanation for why subtracting a tail slice that is 71% of the write on refusal prompts breaks refusal and coherence together.

### 4.4 Indirect: belief-state geometry, from toy generators to production LLMs

- **arXiv:2405.15943** (belief geometry in the residual stream), **arXiv:2502.01954** (constrained belief updates; attention implements the update in the simplex), **arXiv:2505.18373** (next-token pretraining on non-ergodic sources implies ICL), **arXiv:2602.02385** (factored representations in orthogonal subspaces).
- **arXiv:2604.02685** *Finding Belief Geometries with Sparse Autoencoders*: SAE + k-subspace clustering + simplex fitting, validated on a multipartite HMM, applied to Gemma-2-9B.
- **arXiv:2608.26887** *Planting a Latent Variable in Natural-Looking Text*: a controllable latent variable planted in LLM-written text; a small transformer tracks the Bayesian posterior over it.
- **arXiv:2609.17376** *Large Language Models Develop Belief State Geometry In-Context* (Sep 2026; abstract reopened): "Across six open-source LLMs prompted with data from 40 HMMs ... belief states are linearly decodable from residual stream activations, with peak probe R² 0.83–0.99 ... we intervene directly on the probe-identified subspace via patching and steering, resulting in downstream prediction quality on the order of the untampered model, while controls degrade performance substantially." This is the measurement procedure METHOD_IDEATION §7.6 said it needed and did not have.

## 5. The Simplex move, abstracted

*The geometry of nonergodic composition* (Ray, Riechers, Shai; simplex.pub, 2026-09-09; HTML SHA-256 in the receipt) does four things in order:

1. Fixes a generator whose latent structure is known exactly — a nonergodic composition, the direct sum of component HMMs, so probability mass never moves between components.
2. Derives the geometry the prediction task implies, before looking at any network: every reachable belief factors as η = (w₁η₁, …, w_Nη_N) with Σw = 1 — a per-component belief η_n scaled by the posterior weight w_n on that component. Two levels of inference: which generator, and which state within it. The picture is "telescoping cones"; the ansatz is "sparse dense subspaces — sparsity at the component level, density within each component."
3. Treats that geometry as a falsifiable prediction and tests it by linear regression from the residual stream to ground-truth beliefs (held-out R² ≈ 0.985 vs 0.45 untrained).
4. Shows the representation is richer than the behavior: beliefs live in 5 dimensions, next-token predictions in 2; contexts with the same next-token distribution sit far apart in belief space.

The transferable idea is not the simplex. It is: **choose an endpoint whose ground truth you own, derive what a correct message must do to it, and read the network's internal state against that ground truth instead of against its output.** The first-party program's belief-transport attempts (B1, E4) violated exactly this — they read teacher-forced token strings, which had catastrophic coverage, instead of the receiver's internal belief, which has known ground truth on an HMM process.

Mapping to the bridge (an analogy to be tested, not a finding): the receiver holds a belief (w, η) about the in-context process. A message from a better-informed sender is useful only if it moves w (which regime/component) or η (state within the component). The first-party decomposition already has the same two-level shape: μ is a receiver-driven, sender-independent term that sets the regime (format, mode, refusal posture) and δ is a small sender-specific term that moves within-task content — and δ is read only when μ is present, which is what a multiplicative w·η structure predicts and an additive one does not. This is precisely the "multiplicative in content" cell of the METHOD_IDEATION prediction table for the nonergodic-posterior model. The 2026-09-17 retirement of the simplex machinery was made on S2's output-form invariance; the 52-cell interaction under `blind` arrived after it.

## 6. Redundancy test and the incremental unknown

| Candidate continuation | Status against the ledger | Verdict |
|---|---|---|
| S6 refusal-path map | NOT_RUN, unlicensed (B.13); six B.12 defects | do not run as-is |
| Second model pair replication of S3 μ/δ | partially answered externally: 2608.04893 finds the content-independent cache effect on Qwen2.5-7B→Qwen3-8B | reuse; cite, do not rerun |
| Third dictionary / SAE on W | invalidated twice first-party; 2608.10198 98.78% dead on a similar channel | do not run |
| Teacher-forced belief readout (B1 family) | invalidated by coverage; E4 gate failed | do not retry |
| Dose-matched controls for the regional/L21 findings | unanswered; every contrast size-matched only | valid but does not touch the core problem |
| Detector-gated steering vs dropping the bridge | unanswered; `ideas.md` design; 2608.19161 supplies a published template | valid later step |
| **Belief-state transport with ground-truth geometry** | proposed 2026-09-16 (§7.6), never executed; measurement procedure now published (2609.17376); no first-party run reads the receiver's internal belief against known truth | **unanswered — the one incremental unknown** |

Stated exactly: *On an in-context process with known belief geometry (a nonergodic composition of two HMM components), does the C2C write move the receiver's linearly decoded belief (w, η) toward the sender's belief when the sender has seen more of the sequence than the receiver, and does μ move w while δ moves η?*

Method identity: new child study. Actor/model unchanged (Qwen3-4B → 0.6B, released fuser, Engine parity per C1); data unit changed (HMM token sequences, not four-option tables); endpoint changed (probe-decoded belief in the residual stream and next-token KL to ground truth, not letter accuracy or judge labels); comparators carried over (receiver alone, true sender, deranged sender, other-component sender, mean-sender μ, remainder δ, norm-matched random); independent unit = generator seed × context; verifier = held-out probe R² and patching control from 2609.17376's procedure. It is not a replication of anything frozen.

## 7. Step-by-step continuation (no spend authorized by this note)

**Step 0 — done here.** Denominator, chronology, receipt.

**Step 1 — freeze the reframing ($0).** Write the proposition in §6 into a protocol with the two hypotheses separated as METHOD_IDEATION §7.6 required: (H-w) the write perturbs the receiver's component weight; (H-η) the write induces a within-component belief the receiver lacks. Predeclare that under a receiver that has seen the full sequence (the `matched-8` analog) both effects must be ~0; that is the ceiling control the closeout already taught.

**Step 2 — measurement gate on the receiver alone ($0 CPU or minutes of GPU).** Prompt Qwen3-0.6B with sequences from a nonergodic composition of two Mess3 generators (parameters as in the Simplex appendix). Fit a linear probe from residual-stream activations to the ground-truth (w, η). Pass criterion set before running: held-out R² at some layer above a threshold chosen from 2609.17376's reported 0.83–0.99 range, and a patching control that degrades prediction when the probe subspace is corrupted. If Qwen3-0.6B fails this gate, the pair is unmeasurable on this endpoint; report `RECALL_GATE_BLOCKED` for the pair and consider the Qwen2.5-7B → Qwen3-8B released configuration (2608.04893's), not because it is "generalization" but because the endpoint requires a receiver that represents beliefs.

**Step 3 — same gate on the sender ($0–small).** Qwen3-4B must decode both w and η, and its η must be sharper than the receiver's on the truncated-context design below. Without asymmetry there is nothing to transmit (2608.04893: necessity moderates relay value).

**Step 4 — the bridge study (pre-registered; ceiling on the order of one A100 hour under the program's $8 rule).** Information asymmetry by construction: the sender sees x₁:ℓ, the receiver sees only the suffix x_k:ℓ, so the receiver's own w is diffuse and the sender's is sharp. Arms: receiver alone; bridge(true sender); bridge(deranged sender — different realization, same component); bridge(other-component sender); μ-only; δ-only; norm-matched random. Endpoint: decoded (w, η) at the final position, plus next-token KL to the exact generator. Primary: bridge(true) − bridge(deranged) on decoded w and on decoded η, family bootstrap over generator seeds. Secondary: μ-only vs δ-only on each. Readout independence: the probe is fit on receiver-alone activations only, never on bridged ones.

**Step 5 — mechanism, only if Step 4 moves anything.** Run the validated autograd cell map (S4's A4 procedure, not the closed form) on Δw and Δη separately; test whether δ's effect on belief is low-rank in receiver query coordinates (CCA, per 2607.14103's 79-dim result and the first-party rank-4 key basis); test the "sparse dense subspace" prediction that Δη lands in a component-specific subspace and Δw in a shared one.

**Step 6 — return to refusal with a hypothesis instead of a subtraction.** If μ moves w in Step 4, refusal collapse is a regime-weight shift induced by the receiver's own cache through the projector, not a content transfer — which is consistent with R1-T's null, with μ being receiver-driven and tail-carried, and with 2606.09864's low-dimensional safety subspace. The intervention then is not tail subtraction but a monitor of the form in 2608.19161 (neutral-manifold anomaly + counterfactual action influence) gated on w.

**Rules carried forward.** Shrinking controls need s ≥ 0.5 or norm-matching to the applied delta (REVISION_8). Following contrasts use the genuine-sender reference. FP32 receiver arithmetic for any small-edit measurement (1/16-nat BF16 grid). Every grid a true partition. No teacher-forced string readouts. No spend before the Step 2 gate passes and the protocol is frozen.

## 8. Limits

- Worker extractions are DeepSeek-Flash self-reports with file:line provenance; the host re-opened the decisive documents but not every cited line.
- External full text was reopened for 7 of 101 candidates; the rest are abstract or metadata level and are retrieval, not evidence. No DataCite/arXiv-history canonicalization was performed; no PPR notes were created.
- The Simplex article is a research blog post with one synthetic generator family and no seed count or interval; its transformer is four layers trained from scratch. 2609.17376 is the paper that carries the procedure to production LLMs, and it was read at abstract level only.
- The μ/δ ↔ w/η mapping in §5 is an analogy motivating an experiment. Nothing here establishes that the receiver's regime posture is a component weight, and the 2026-09-17 retirement stands on the frozen ledger.
- The program stop (NEXT_STEPS_20260923 Step 5) is not overturned. Step 4 is a new study with its own estimand and requires the user's explicit authorization.

## 9. Verdict

`retrieved-evidence-pattern`. First-party evidence establishes a two-component write (a receiver-driven regime term and a small sender-specific content term read only in the presence of the first) with a validated gradient monitor and a dead end in every feature-dictionary and teacher-forced-readout route. Independent external audits (2608.04893, 2607.26773) find the same content-independent structure on other pairs. The unexplored route is the one the program itself named on 2026-09-16 and could not measure: read the receiver's internal belief against a ground truth you own. The literature now supplies the measurement.

## Audit trail

- Coverage receipt: `generated/c2c-continuation-recall-gate-coverage-20260923.json` (SHA-256 `d2e21bacd1a6b07bfbfd4dc19476b48f2edcf879ef72a7aa498bc170f6fd7564`): 74 first-party canonical studies with aliases, partitions, statuses, dispositions; 101 external candidates with cluster, disposition, identity status, full-text flag; first-party key-artifact hashes; worker artifact hashes; session and tmux recall; prior-decision ledger.
- Sweep attachment: `attachments/c2c-continuation-sweep-20260923/` (30 files + logs, `MANIFEST.sha256`): eight worker summaries/out.json/log.jsonl, arXiv API batches, Markdown inventory, Simplex HTML/text, seven external full texts.
- First-party artifacts reopened by the host (SHA-256 in receipt): `SYNTHESIS_20260921.md`, `NEXT_STEPS_20260923.md`, `NEXT_STEPS_20260917.md`, `METHOD_IDEATION_20260916.md`, `PROJECT_STATUS.md`, `FINDINGS_RECORD.md`, `reconciliation_closeout/20260923T2320/REPORT.md`, `common_effect/reports/corrected_reading/MATCHED_CONTEXTS.json`, `common_effect/REVISION_8.md`, `reader_paths/REVISION_6.md`, `followup/refusal_subtraction/REVISION_5.md`, `belief_transport/COMPLETION.md`, `followup/belief/COMPLETION.md`, `refusal_paths/PROTOCOL.md`, `runs/c2c-20260906-184652-954122/REPORT.md`.
- Session recall: three `session_search` queries; tmux `claude-safe` and `safe` scrollback read-only (Phase 1 of this session).
- Prior syntheses reused: [[SYN-C2C-CAUSAL-BRIDGE-CROSSREF-20260920]], [[SYN-NONERGODIC-BELIEF-AND-LEARNING-GEOMETRIES-20260909]].

## Sources

[1] https://simplex.pub/nonergodic-geometry/ — Ray, Riechers, Shai, *The geometry of nonergodic composition*, 2026-09-09
[2] https://arxiv.org/abs/2608.04893 — When Does Latent Communication Pay? A Causal Audit of Relayed KV Caches in Multi-Agent LLMs
[3] https://arxiv.org/abs/2607.26773 — Do Latent Channels Actually Communicate? A Causal Audit of Latent Multi-Agent LLM Communication
[4] https://arxiv.org/abs/2606.03280 — A Negative Result on Cross-Model Activation Transfer in a Pythia Multi-Hop Setting
[5] https://arxiv.org/abs/2607.14103 — Latent Communication Between Language Model Agents: Channels, Alignment, and the Limits of Text
[6] https://arxiv.org/abs/2609.17376 — Large Language Models Develop Belief State Geometry In-Context
[7] https://arxiv.org/abs/2606.13594 — See What I See, Know What I Think: Dense Latent Communication Across Heterogeneous Agents
[8] https://arxiv.org/abs/2512.10547 — Unlocking the Address Book: Dissecting the Sparse Semantic Structure of LLM Key-Value Caches
[9] https://arxiv.org/abs/2508.17032 — Learned Structure in Cartridges: Keys as Shareable Routers
[10] https://arxiv.org/abs/2608.10198 — Post-Hoc Sparse Coding of Latent Communication Between Vision-Language Model Agents
[11] https://arxiv.org/abs/2604.13349 — When Less Latent Leads to Better Relay
[12] https://arxiv.org/abs/2608.19161 — Beyond the Transcript: Detecting Covert Coordination in Latent Multi-Agent Communication
[13] https://arxiv.org/abs/2605.22786 — LCGuard: Latent Communication Guard for Safe KV Sharing
[14] https://arxiv.org/abs/2606.28958 — When Latent Agents Lie: KV-Cache Integrity in Multi-Agent LLM Collaboration
[15] https://arxiv.org/abs/2606.09864 — Alignment Collapse Under KV Cache Quantization
[16] https://arxiv.org/abs/2405.15943 — Transformers represent belief state geometry in their residual stream
[17] https://arxiv.org/abs/2502.01954 — Constrained belief updates explain geometric structures in transformer representations
[18] https://arxiv.org/abs/2505.18373 — Next-token pretraining implies in-context learning
[19] https://arxiv.org/abs/2602.02385 — Transformers learn factored representations
[20] https://arxiv.org/abs/2604.02685 — Finding Belief Geometries with Sparse Autoencoders
[21] https://arxiv.org/abs/2608.26887 — Planting a Latent Variable in Natural-Looking Text
[22] https://arxiv.org/abs/2510.03215 — Cache-to-Cache: Direct Semantic Communication Between Large Language Models
[23] https://arxiv.org/abs/2606.05711 — Beyond tokens: a unified framework for latent communication in LLM-based multi-agent systems (survey)
