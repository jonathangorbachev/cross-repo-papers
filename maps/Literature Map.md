---
type: map
tags: [map, literature]
---

# Literature Map

This map is for external papers and paper-level empirical findings. First-party manuscripts and theory belong in [[Theory Map]] even when they live under a directory named `papers`.

## Pretraining and corrective-demonstration acquisition

[[PPR-DOI-A12D7FBD768C2DF9|FolDeX]] is a physical garment-manipulation benchmark for recovery-data reuse and cross-task/scene/embodiment transfer. Its [[CLM-DOI-A12D7FBD768C2DF9-RECOVERY-AUGMENTED-FOLDING|recovery-augmentation result]] is policy-training evidence, not frozen-actor memory causality or per-example data value. Public dataset/sample-code access is verified at pinned revisions; full release coverage and score-contract equivalence are not.

[[PPR-DOI-0DC18F0918373100|DISEIL]] is Jonathan's nominated reference for the pretraining pipeline's demonstration-acquisition stage. The note binds the versioned PDF, learner-conditioned failure-mode selection, exact comparison units, cost limitations and unresolved pseudocode/hyperparameter questions. It records intended use, not an implemented integration or a new experiment authorization.

[[PPR-DOI-A9C544E0590AAFD0|Improving Imitation Learning Efficiency for Manipulation through Geometric Prior Pretraining]] is a user-nominated v1 metadata/abstract record for geometric-prior initialization before task-specific robot demonstrations. Its reported transfer and efficiency claims remain author-abstract statements pending full-text audit.

## Learning from observation and video-to-action conditioning

[[PPR-DOI-A7A51EAFEBD87557|RoboReel]] is a source-checked v2 reference for calibrated human-video/simulated-robot evaluation, phase-aware demonstration sampling and jointly trained video-prefix conditioning. Its [[CLM-DOI-A7A51EAFEBD87557-ED-KEYFRAME-TABLE-ADVANTAGE|ED keyframe table claim]] preserves the table/prose count discrepancy. It informs memory-to-action design but does not establish frozen-actor or cross-attempt memory benefit; the official code/data release is still pending.

## π0.5 failure-memory relevance

[[SYN-ROBOT-MEMORY-FIVE-PAPER-GUIDE-20260909|Five-paper guide for the current robot experiment]] adds [[PPR-DOI-C98F39CF73868FD2|MEMOBench]] and [[PPR-DOI-5186AF2D0A26749C|Thermodynamic Learning Part II, corrected v3]] to the three-paper set below. Use process-level checkpoint diagnostics and target-specific accessibility as interpretation tools, not proofs of durable memory benefit. The v3 note explicitly preserves the withdrawal of older scalar-capacity claims.

[[SYN-VLA-FAILURE-GROUNDING-RECOVERY-MEMORY-20260907]] cross-references [[PPR-DOI-276FDE459BEBE39C|FailureSpot]], [[PPR-DOI-374B3B97ACD4E46B|What Matters, When?]], and [[PPR-DOI-CFEDB286429FF8CF|LIBERO-Recover]]. These are distinct detection, grounding and recovery contributions—not three replications of persistent-memory-caused success. Versioned PDFs, caveats and four atomic claims are linked from the paper notes.

## Initial high-yield corpora

See [[External Literature Corpora]] for canonical paths, roles, duplicate lineages, and ingestion priority.

- Learnability foundations: `foundations/lit.md` in the learnability family.
- Spectral memory paper notes: `memory/research/papers/` in `9d-spectral-research`.
- Reasoning and action-model literature: `action-models/lit.md`, `data-lit.md`, `citations/`, and `world-models/literature.md` in `9d-reasoning`.
- Bibliographies attached to first-party manuscripts and study projects.

## Identifier discovery

[[External Identifier Registry]] contains 1,984 unverified identity candidates extracted from the byte-deduplicated corpus: 1,808 arXiv IDs and 176 DOI strings. This is a discovery ceiling, not a study count. One paper may have both identifiers; the same ID may occur in many copied or first-party documents.

Evidence cuts: [[Corpus Snapshot Receipt|`corpus-7ca780b83ff718e813410163`]] and candidate ledger `candidates-298a42f2471c81b1d2456951`.

The full path-bearing ledger is `.cache/paper-candidates.jsonl`. Regenerate it with:

```bash
python3 scripts/paper_candidates.py --vault .
```

## Curated paper notes

Paper notes go in `papers/` and must use [[Paper Template]]. One paper gets one canonical note even if it appears in many source documents.

### Predictive-state, transport, and reachability geometries

- [[SYN-NONERGODIC-BELIEF-AND-LEARNING-GEOMETRIES-20260909|Nonergodic belief geometry, irreversible learning transport, and history-dependent reachability]] — query-scoped guide to three distinct geometries; retrieved evidence pattern, not a common-mechanism or consensus claim.
- [The Geometry of Nonergodic Composition](https://simplex.pub/nonergodic-geometry/) — URL-only Simplex research article; theoretical belief-state construction plus an initial synthetic transformer decodability result, with no invented `PPR-*` identity.
- [[PPR-DOI-AF47243091F179D8|A Thermodynamic Theory of Learning I]] — DOI-verified arXiv v2; full-text-audited ensemble-transport action bound and explicit assumptions.
- [[PPR-DOI-5186AF2D0A26749C|A Thermodynamic Theory of Learning Part II]] — reused current v3; history-dependent target reachability, explicit withdrawals, and exploratory negative pilot.

### Task- and model-conditioned data selection

- [[PPR-ARXIV-2505.21692|What Data Enables Optimal Decisions?]] — full-text-audited v1; exact task-conditioned span criterion for sufficient data in linear optimization.
- [[PPR-ARXIV-2511.21056|Bilevel Data Curation for LLM Fine-tuning]] — full-text-audited v2; target-validation-conditioned question weighting, response refinement, and online dynamic masking.
- [[PPR-ARXIV-2605.30651|LARK]] — full-text-audited v1; anchor-model learnability proxy, distribution-regularized support weighting, and bounded downstream SFT gains.
- [[SYN-TASK-CONDITIONED-SUFFICIENCY-DATA-CURRICULUM-20260904|9D data-curriculum cross-reference]] — the three-paper pattern plus direct first-party code/results supports task-, target-, model-, and set-conditioned architecture; the returned CIFAR assay finds small relation-feature information while the returned RoboMimic gate stops for inadequate resolvability, leaving held-partner transfer, matched-compute all-data superiority, and a calibrated dynamic curriculum unqualified.

### Causal abstraction and training-response learnability

The user-nominated reading set adds metadata/abstract-level records for [[PPR-DOI-469EA3F7B55F05DF|Causal Abstraction]], [[PPR-DOI-E32BADD7548E5651|RHO-LOSS]], [[PPR-DOI-56F63E63BAFEF02D|Patterning]], [[PPR-DOI-663CB864877A81BE|Data Shapley]], [[PPR-DOI-30D0356D3044B6D7|Data Value Embedding]], [[PPR-DOI-7ED1EC2A10847DBA|Datamodels]], and [[PPR-DOI-E80872B4E9E47329|DATAFARM]]. These records establish verified identities and author abstracts only; they do not import the supplied synthesis as paper evidence or constitute a full-text comparability audit.

Two further user-nominated records (2026-10-03), same depth:

- [[PPR-ARXIV-2607.13047|Targeted Recovery of Weight-Space Mechanisms From Neural Networks]] — targeted parameter decomposition (tPD) recovering input-specific weight-space mechanisms; component attribution inside a model, not data attribution or a training-response endpoint.
- [[PPR-ARXIV-2610.01509|Sharpening Tax in Post-Training]] — post-training sharpening as a measurable loss of test-time solution coverage (pass@1 versus pass@K) in LLM agents, with a Bayesian sampler proposed to reduce it; training-response learnability at the LLM/agentic level, not a robot-policy result.

### Pseudospectra and non-normal amplification

- [[SYN-PSEUDOSPECTRA-NONNORMAL-HIDDEN-AMPLIFICATION-20260920|Pseudospectra, Non-Normality, and Hidden Amplification]] — source-grounded 53-entry reading map with 37 canonical paper notes and 16 typed resources. It separates operator perturbation, transient state growth, and input-output response; it does not treat a pseudospectral contour as a semantic activation region or an executed model-inspection result.
- [[SYN-PSEUDOSPECTRA-ORIGINS-TO-MECH-INTERP-20260921|From the 1970s Origins to Deep Learning and Mechanistic Interpretability]] — 54-entry digest extending the Sep 20 map with the pre-Trefethen spine (Landau, Descloux–Nassif–Rappaz, Varah), Orr–Sommerfeld pseudospectra, nonsymmetric-iteration and Kreiss-theorem papers: 8 new identity/abstract-level notes; Varah 1967 and Godunov–Kirilyuk–Kostin 1990 remain bibliography-only. It adds no new neural or transformer identity and does not clear the recall gate for a ViT/CIFAR pseudospectra experiment.

### C2C causal bridge and adjacent intervention literature

- [[SYN-C2C-CAUSAL-BRIDGE-CROSSREF-20260920|C2C Causal Bridge: First-Party Evidence and External Literature Cross-Reference]] — original closed-world result over 393 canonical notes: zero full-identity matches, two close changed-estimand papers, twelve mechanism/control papers, and 66 near misses. Nine former bibliography gaps are now canonical post-cut candidates; the expanded vault has not been reclassified, and first-party C2C evidence remains separate from external literature.

### Steering vectors and persona variables

- [Some Intuitions on Steering Vectors](https://www.lesswrong.com/posts/rcEYQhAd45WaDrw2S/some-intuitions-on-steering-vectors) — URL-only LessWrong essay (David Africa, 2026-09-29; stated LLM-assisted drafting). Its mechanism claim is that steering reuses internal variables the model already writes to and reads from, working only as far as downstream machinery tolerates an unfamiliar value along a familiar axis. It surveys recent steering/persona evidence (Assistant Axis, emotion-vector side effects, prompt-unreachable steered activations, unreliable steerability per Tan et al. 2024) and frames activation steering as one route into persona-level variables. Mechanism discussion adjacent to activation-intervention work; not an executed 9D test. Local capture: `attachments/steering-vectors-20260929/external/some-intuitions-on-steering-vectors-20260929.txt` (SHA-256 in `attachments/steering-vectors-20260929/MANIFEST.sha256`); no invented `PPR-*` identity.

- [[PPR-DOI-116C1DC00C235022|Manifold Steering Reveals the Shared Geometry of Neural Network Representation and Behavior]] — steering along a fitted activation manifold follows the output (behavior) manifold, while linear steering "teleports" through off-manifold states; author-reported on Llama 3.1 8B concept tasks, in-context graphs and a small Mountain Car world model. Steering is recast as choosing a geometry rather than a direction.

### Learnability pipeline map

- [[SYN-LEARNABILITY-PIPELINE-LAYER-MAP-20260902|Learnability Literature by Pipeline Layer]] — 137 deduplicated paper identities mapped by their primary 9D insertion point. It distinguishes data-only proposals, frozen-learner signals, approximate counterfactual attribution, finite interventions, evaluator qualification, and implementation-only rows.
- The map is a `retrieved evidence pattern`, not consensus. Except for aeSFT v1, its new records are identity/abstract-level curation rather than full-paper result audits.

### Training-data attribution tooling — 2026-10-04

- [[PPR-DOI-456155BAA051BD30|Bergson: An Open Source Library for Data Attribution]] — EleutherAI library (MAGIC, SOURCE, TrackStar, EK-FAC/ASTRA, TRAK, GRPO attribution); author-run GPT-2/WikiText LDS ranking in [[CLM-DOI-456155BAA051BD30-GPT2-WIKITEXT-LDS-ORDER]]; relation to the 9D LLM (P7) and GR00T lanes in [[SYN-BERGSON-LIBRARY-AND-9D-PIPELINES-20261004]].

### Robot safety and harm attribution

- [[SYN-ROBOT-SAFETY-LITERATURE-PLAN-20260903|Robot Safety and Harm Attribution Literature from the 2026-09-03 Plan]] — complete, deduplicated identity inventory for the apparent robot-safety plan: 60 canonical papers and two URL-only scholarly manuscripts; metadata-level evidence only, not consensus.

### Training data that is harmful to a model: safety-endpoint identification

- [[SYN-HARMFUL-TRAINING-DATA-SAFETY-20260930|Papers on identifying training data that is harmful to a model, from a safety or alignment standpoint]] — closed-world sweep of all 621 curated paper identities: 23 directly relevant, 165 with a task/utility endpoint instead of a safety endpoint, 28 safety papers that never intervene on training data, 405 with no recovered relation, and five verified on-topic gaps absent from the collection.
- [[PPR-DOI-039CB18BAFC29D89|The Unequal Influence of Bad Advice]] — training-data attribution of emergent misalignment, validated by filtering and retraining; influence scores are model-conditioned and transfer imperfectly.
- [[PPR-DOI-5DBC07B14DD1A7C0|Anatomy of Post-Training]] — audits a real preference dataset for concepts that degrade safeguards and unifies four explaining-away interventions; reduction is statistically reliable only for the localizable behavior.
- [[PPR-DOI-1A3EB2CD75A992E9|Alignment Forecasting: Predicting Misalignment From Training Data]] — v1 preprint (the user-supplied author-site URL resolved to arXiv:2609.35805v1). The most direct instance of this lane's question: predict, before any fine-tuning, whether a dataset will induce broad misalignment. Over 5,000 forecasting questions across 17 models, 32 datasets and 16 failure modes; the decomposed data-reading forecaster reaches AUROC 0.801 on a doubly out-of-distribution split while frontier LLMs prompted directly span 0.48–0.65 and self-forecasting falls below chance; the authors disclose that the failure-mode base rate alone reaches 0.722 and argue it cannot rank datasets; filtering improves the MCQ proxy but the behavioural audit does not confirm it.
- [Interpreting Language Model Parameters](https://www.goodfire.com/research/interpreting-lm-parameters) — URL-only Goodfire research article (VPD, May 5 2026; Bushnaq, Braun, Clive-Griffin, Bussmann, Hu, Ivanitskiy, Linsefors, Sharkey). Decomposes a 67M-parameter model's 24 weight matrices into 38,912 rank-1 subcomponents, builds gradient attributions with stopped gradients, and edits a single subcomponent to change an emoticon behavior. It does **not** identify harmful training data: dataset attribution and projecting parameter gradients onto the subcomponent basis are stated future work, and its model-edit example is described by the authors as cherry-picked. Curated for its method adjacency to component-level attribution and for the first-party assessment at `9d-learnability-research/previous/others/goodfire/03_data_and_learnability_work.md`; no invented `PPR-*` identity. Local capture: `attachments/harmful-training-data-safety-20260930/external/goodfire-interpreting-lm-parameters-20260930.html`, text extraction and the official markdown (`...post.md`), all hashed in that directory's `MANIFEST.sha256`.

### Small-scale settings that predict large-LM phenomena — 2026-10-15

- [[SYN-SMALL-SCALE-PREDICTS-LARGE-LM-20261015|Small-scale settings that predict large-LM phenomena]] — retrieved evidence pattern over all 377 items of the frozen 2026-10-15 cross-reference, from C1 scaling extrapolation to C8 failures to transfer: 91 existing notes linked, 201 new metadata-level notes in `papers/crossref-small-to-large-20261015/`, 0 unresolved, 84 uncurated ids or URLs listed. Categories and results are agent triage, not audited findings; first-party 9D pointers are kept separate.
- [Neural Networks Are Already Clean](https://already-clean.goodfire.com/) — URL-only Goodfire research essay (Nick Cammarata, 2026; self-described as an informal research essay and working hypothesis; page last modified 2026-10-15 per the capture headers). It argues that the canonical polysemanticity evidence in early model organisms such as InceptionV1 came from ordinary, mostly fixable issues rather than superposition. It compares neurons across three ConvNeXt models spanning roughly 300× in size (92k to 28.6M parameters) and DINOv2, reports preliminary Qwen3-32B neuron audits (roughly 90% of neuron poles with one main job) and a neuron-only attribution graph of Kimi K3, and argues that the Toy Models of Superposition setting prices interference but not reuse, so packing found there need not describe real networks. Author-reported, preliminary and unaudited; curated because the cross-reference tagged it C4/C7/C8 (interpretability findings carried from small to large models, and a toy-model result argued not to transfer). Local capture: `attachments/crossref-small-to-large-20261015/external/neural-networks-are-already-clean-20261015.html`, its `.txt` extraction, the author's plain-text `essay.md` (saved as `neural-networks-are-already-clean-20261015.essay-md.txt`) and the response headers; SHA-256 in `attachments/crossref-small-to-large-20261015/MANIFEST.sha256`. No invented `PPR-*` identity.

### Re-emergence after ablation and the surrogate-loss question — 2026-11-10

- [[papers/sweep-20261110-reemergence/README|Re-emergence / surrogate-loss sweep collection]] — 13 metadata-level notes: capture → block → regrow ([[PPR-DOI-F8A2AB4E0199E9AE|BLOCK-EM]]), relocation after pruning ([[PPR-DOI-A0E26BFC6387E263|Lo, Cohen, Barez]]), hidden-not-removed unlearning ([[PPR-DOI-888BC1981C311677|Deeb, Roger]]), prevention by data filtering or fresh-initialisation distillation ([[PPR-DOI-5E814F8A30CCAA3B|Deep Ignorance]], [[PPR-DOI-93DE151950C999C0|UNDO]]), seed fragility ([[PPR-DOI-30F2575D03F21444|Overtrained, Not Misaligned]]), a pre-existing persona carrier ([[PPR-DOI-5BE0D25E9AC15498|2607.21356]]), the sensor's gradient path ([[PPR-DOI-D915004DFB778F98|Obfuscation Atlas]]), out-of-loss localisation ([[PPR-DOI-E8F14982D4499102|GRAFT]]), reward-difference weight extrapolation ([[PPR-DOI-41276CD24621645C|2605.28751]]) and estimator credit assignment ([[PPR-DOI-02C85B4F490A6D0C|Drori et al.]]); added 2026-11-11, gradient descent itself settling on fractured, entangled internals and a learned representation loss as the remedy ([[PPR-DOI-710EA3A6197BF08B|FER]], [[PPR-DOI-23F7F2BE3BFB3F1F|UFO]]). Agent triage (abstract-level for FER and UFO), not audited findings.
- [Training a Reward Hacker Despite Perfect Labels](https://www.lesswrong.com/posts/dbYEoG7jNZbeWX39o/training-a-reward-hacker-despite-perfect-labels) — URL-only LessWrong post (Azarbal, Gillioz, Turner, 2025-08-14): expert-iteration-style SFT on perfectly labelled outcomes still raises reward-hacking tendencies. Not captured locally. No invented `PPR-*` identity.
- First-party synthesis (outside the vault): [AQ user note](file:///Users/jonathangorbachev/dev/9d-learnability-research/workspaces/gradient-selection/interp_direct/fixlist_20261031/AQ/USER_NOTE_20261111.md), §4d.

### Dated digests

- [[SYN-DIGEST-20261217-THREE-TRACK|December 17, 2026 Three-Track Digest Extension (SafeRL · Tasks/Envs/Benchmarks/Verifiers · Remaining T1–T7)]] ([[papers/sweep-20261217-saferl-rlenvs/README|collection]]) — extends preserved base digest `f367bf1` ([[SYN-ALL-TOPICS-ARXIV-DIGEST-20261217]]) via 100% blind screening of all 1,488 Dec 17 arXiv records plus an automated live sweep across 47 company/lab/eval blog endpoints (`config/company_blogs.json`, `scripts/fetch_company_blogs.py`): **69 new** DOI-verified notes (`13` active full-text + `1` withdrawn SafeRL `2611.02888v2`; `55` active Track 2, `14` full-text) + **1 reused** note (`2612.19411` → `PPR-DOI-FE6BEF9BDE723464`), yielding **137** annotated arXiv identities (**71** total full-text reads, `0` `.pdf` saved), **18** full-text LessWrong/AF posts (URL-only), **20** full-text company/lab/eval blog posts (Dec 14–17, URL-only: `18` Track 2 + `2` Track 3), **17** live-verified GitHub repos, and unified three-track digest `attachments/arxiv-digest-20261217-three-track/digest-three-track.md`.
- [[SYN-ALL-TOPICS-ARXIV-DIGEST-20261217|Topic-Scoped arXiv & LessWrong Digest, December 17, 2026]] — 67 official-source-resolved arXiv identities (62 new metadata/abstract notes in `papers/digest-20261217/`, 5 already represented) plus 18 LessWrong/AF URL-only posts; counts reconciled, no full text vault-audited here.
- [[SYN-ALL-TOPICS-ARXIV-DIGEST-20261215|Topic-Scoped arXiv & LessWrong Digest, December 15, 2026]] — 154 official-source-resolved arXiv identities (132 new metadata/abstract notes in `papers/digest-20261215/`, 22 already represented) plus 11 LessWrong/AF URL-only posts; counts reconciled, no full text vault-audited here.
- [[SYN-RL-ENVIRONMENTS-AND-EVALS-UPDATE-20261214|RL Environments, Evals & Tasks — Dec 14 Update & Verified GitHub Directory]] ([[papers/sweep-20261214-rl-envs-update/README|collection]]) — 18 new Dec 14 arXiv notes (18 `PPR-DOI-*`, 0 `PPR-ARXIV-*`) + 12 cross-linked Dec 14 digest notes extending [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]], with 176 live-verified GitHub repos (`generated/rl-envs-github-repos-20261214.json`).
- [[SYN-SAFERL-P4-P5-COMPETITIVE-AND-NONSTATIONARY-20261214|SafeRL Open Problems P4 & P5 Targeted Sweep (2023–2026)]] ([[papers/sweep-20261214-saferl-p4-p5/README|collection]]) — 56 new metadata/abstract arXiv notes (56 `PPR-DOI-*`, 0 `PPR-ARXIV-*`; 0 reused) closing Section 6 P4 (Constrained Markov Games, GNE/CCE, CMFGs, Stackelberg & Adversarial SafeMARL) and P5 (COSRL, non-stationary CMDPs, time-varying topology & variable-agent-count SafeMARL) of [[PPR-DOI-C560051DB0DE15C8|2505.17342v2]].
- [[SYN-ALL-TOPICS-ARXIV-DIGEST-20261214|Topic-Scoped arXiv & LessWrong Digest, December 14, 2026]] — 54 official-source-resolved arXiv identities (52 new metadata/abstract notes in `papers/digest-20261214/`, 2 already represented) plus 3 LessWrong/AF URL-only posts; counts reconciled, no full text vault-audited here.
- [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213|RL Tasks, Environments, Verifiers & Evals Sweep (2024–2026)]] ([[papers/sweep-20261213-rl-envs/README|collection]]) — 142 new metadata/abstract arXiv notes (142 `PPR-DOI-*`, 0 `PPR-ARXIV-*`; 4 reused) across RL env/task synthesis, SWE gyms, self-play/UED, verifiers/rubrics, reward hacking, and benchmark engineering, paired with ~50 verified URL-only industry & frontier-lab engineering blogs.
- [[papers/sweep-20261213-saferl-latest/README|Latest SafeRL Papers (Nov 23 – Dec 10, 2026)]] — 10 new metadata/abstract arXiv notes (10 `PPR-DOI-*`, 0 `PPR-ARXIV-*`) extending [[SYN-SAFERL-LANDSCAPE-20261211]] with December 2026 SafeRL releases (`2612.17100`, `2612.17024`, `2612.12642`, `2612.07728`, `2611.30265`, and 5 SafeMARL/CBF works).
- [[SYN-SAFERL-LANDSCAPE-20261211|Safe Reinforcement Learning Landscape Sweep (2026-12-11)]] — 76 new metadata/abstract arXiv notes in `papers/sweep-20261211-saferl/` (76 `PPR-DOI-*`, 0 `PPR-ARXIV-*`; 0 reused) covering 2017–2025 SafeRL foundations (CPO, Shielding, Lyapunov, RCPO, FOCOPS, PCPO, CUP, OmniSafe, DSRL, SafeDreamer, Safe-RLHF, MACPO) and 2026 NeurIPS/ICML/ICLR/CoRL/COLM/RLC/UAI/AAMAS frontier papers across CMDPs, tail-risk, diffusion/HJ reachability, SafeMARL, and Constrained GRPO/Safe-RLHF.
- [[SYN-ALL-TOPICS-ARXIV-DIGEST-20261211|Topic-Scoped arXiv & LessWrong Digest, December 11, 2026]] — 61 official-source-resolved arXiv identities (53 new metadata/abstract notes in `papers/digest-20261211/`, 8 already represented) plus 10 LessWrong/AF URL-only posts; counts reconciled, no full text vault-audited here.
- [[PPR-DOI-C560051DB0DE15C8|A Survey of Safe Reinforcement Learning and Constrained MDPs]] (`2505.17342v2`, user-nominated 2026-12-11) — DOI-verified v2 technical survey of single-agent SafeRL, CMDPs, and SafeMARL (in-memory full-text extraction), detailing constraint taxonomies, CMDP duality, shielding/risk-sensitive methods, libraries, and five open safety problems (zero-violation exploration, partial observability, decentralized/competitive/non-stationary SafeMARL).
- [[SYN-SKYFALL-WORLD-MODELS-AND-CONTINUAL-RL-20261210|Skyfall AI Blog & Nominated Papers Sweep (2026-12-10)]] — 11 new DOI-verified arXiv notes in `papers/skyfall-20261210/` (Skyfall's [[PPR-DOI-B6371D6C4E0B341D|WoW]], [[PPR-DOI-300D8657EFD7AD0C|SCOPE]], [[PPR-DOI-175AB58B33A4768B|CASSANDRA]], [[PPR-DOI-96F8939F5C240B80|MAPs]] + [[PPR-DOI-FDDB36DEF9476537|Richens & Everitt]] and 6 cited world-model/recursive-LLM papers), plus URL-only [MORPHEUS](https://openreview.net/forum?id=31P1VAfLkJ) (user-nominated OpenReview `31P1VAfLkJ`, OpenReview browser-verification gate not bypassed, anchored to Skyfall's frozen blog text `attachments/skyfall-20261210/llms-are-not-continual-learners.txt`, no invented `PPR-*` identity) and 3 Skyfall blog-only reports (SKY-001, OpenRCT2, Steve v8.8).
- [[SYN-ALL-TOPICS-ARXIV-DIGEST-20261210|Topic-Scoped arXiv & LessWrong Digest, December 10, 2026]] — 75 official-source-resolved arXiv identities (59 new metadata/abstract notes in `papers/digest-20261210/`, 16 already represented) plus 4 LessWrong/AF URL-only posts; counts reconciled, no full text vault-audited here.
- [[SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|Topic-Scoped arXiv & LessWrong Digest, November 30–December 3, 2026]] — 457 official-source-resolved arXiv identities (451 new metadata/abstract notes in `papers/digest-20261130-20261203/`, 6 already represented) plus 36 LessWrong/AF URL-only posts; counts reconciled, no full text vault-audited here.
- [[SYN-ALL-TOPICS-ARXIV-DIGEST-20261204|Topic-Scoped arXiv & LessWrong Digest, December 4, 2026]] — 81 official-source-resolved arXiv identities (71 new metadata/abstract notes in `papers/digest-20261204/`, 10 already represented) plus 5 LessWrong/AF URL-only posts; counts reconciled, no full text vault-audited here.
- [[SYN-ALL-TOPICS-ARXIV-DIGEST-20261207|Topic-Scoped arXiv & LessWrong Digest, December 7, 2026]] — 81 official-source-resolved arXiv identities (72 new metadata/abstract notes in `papers/digest-20261207/`, 9 already represented) plus 9 LessWrong/AF URL-only posts; counts reconciled, no full text vault-audited here.
- [[SYN-ALL-TOPICS-ARXIV-DIGEST-20261208|Topic-Scoped arXiv & LessWrong Digest, December 8, 2026]] — 208 official-source-resolved arXiv identities (196 new metadata/abstract notes in `papers/digest-20261208/`, 12 already represented) plus 7 LessWrong/AF URL-only posts; counts reconciled, no full text vault-audited here.
- [[SYN-ALL-TOPICS-ARXIV-DIGEST-20261209|Topic-Scoped arXiv & LessWrong Digest, December 9, 2026]] — 80 official-source-resolved arXiv identities (70 new metadata/abstract notes in `papers/digest-20261209/`, 10 already represented) plus 6 LessWrong/AF URL-only posts; counts reconciled, no full text vault-audited here.
- [[SYN-ALL-TOPICS-ARXIV-DIGEST-20261109|All-Topics arXiv Digest for 9D Lanes, November 9, 2026]] — 190 official-source-resolved identities: 185 new metadata/abstract notes in `papers/digest-20261109/`, 5 already represented; counts reconciled, no full text audited here.
- [[SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|All-Topics arXiv Digest for 9D Lanes, November 10, 2026]] — 297 official-source-resolved identities: 287 new metadata/abstract notes in `papers/digest-20261110/`, 10 already represented; counts reconciled, no full text audited here.
- [[SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|All-Topics arXiv Digest for 9D Lanes, November 11, 2026]] — 174 official-source-resolved identities: 164 new metadata/abstract notes in `papers/digest-20261111/`, 10 already represented; counts reconciled, no full text audited here.
- [[SYN-ALL-TOPICS-ARXIV-DIGEST-20261007-20261008|All-Topics arXiv Digest for 9D Lanes, October 7–8, 2026]] — 275 official-source-resolved identities: 266 new metadata/abstract notes in `papers/digest-20261008/`, 8 identities already canonical and reused rather than duplicated, 1 identity reused within the import (`2610.07469`, COMPASS, noted in the October 7 collection); the digest's declared 275 annotated papers and 48 targeted full texts reconcile exactly with an independent enumeration. Metadata-only: no full text was audited here.
- [[SYN-ALL-TOPICS-ARXIV-DIGEST-20261007|All-Topics arXiv Digest for 9D Lanes, October 7, 2026]] — 172 official-source-resolved identities: 170 new metadata/abstract notes in `papers/digest-20261007/`, 2 identities already canonical and reused rather than duplicated, 1 withdrawn record (`2605.13335`) preserved as ineligible; the digest's declared 172 annotated papers and 38 targeted full texts reconcile exactly with an independent enumeration. Metadata-only: no full text was audited here.
- [[SYN-ALL-TOPICS-ARXIV-DIGEST-20261006|All-Topics arXiv Digest for 9D Lanes, October 6, 2026]] — 128 official-source-resolved identities: 124 new metadata/abstract notes in `papers/digest-20261006/`, 3 identities already canonical and reused rather than duplicated, 1 withdrawn record and 1 source-identity quarantine preserved as ineligible, 1 identity left without a note (publicationYear disagreement, recorded as observed); the digest's declared 126 annotated papers and 34 targeted full texts reconcile exactly with an independent enumeration. Metadata-only: no full text was audited here.
- [[SYN-ALL-TOPICS-ARXIV-DIGEST-20261001-20261002|All-Topics arXiv Digest for 9D Lanes, October 1–2, 2026]] — 219 official-source-resolved identities: 217 new metadata/abstract notes in `papers/digest-20261001-20261002/`, 2 identities already canonical and reused rather than duplicated, 1 withdrawn record preserved as ineligible; the digest's declared 215 annotated papers and 56 targeted full texts reconcile exactly with an independent enumeration. Metadata-only: no full text was audited here.
- [[SYN-ALL-TOPICS-ARXIV-DIGEST-20260925|All-Topics arXiv Digest for 9D Lanes, 2026-09-25]] — 68 official-source-resolved identities: 65 new metadata/abstract records, 3 withdrawn identities excluded from claim support; per-ID C2C disposition carried (1 direct, 5 partial).
- [[SYN-ALL-TOPICS-ARXIV-DIGEST-20260924|All-Topics arXiv Digest for 9D Lanes, 2026-09-24]] — 69 official-source-resolved identities: 68 new metadata/abstract records and 1 reused record; first digest import carrying a per-ID C2C-proposition disposition (3 direct: CMA 2609.27247, causally-load-bearing CoT 2609.27038, representational-change-vs-EAP 2609.21113).
- [[SYN-ALL-TOPICS-ARXIV-DIGEST-20260921|All-Topics arXiv Digest for 9D Lanes, 2026-09-21]] — 36 official-source-resolved identities: 34 new metadata/abstract records and 2 reused/version-updated records; first pseudospectra / non-normality lane audit (no direct neural pseudospectrum paper; adjacent hits only).
- [[SYN-FOLDED-ALL-TOPICS-ARXIV-DIGEST-20260918|Folded Sep 14–18 all-topics arXiv digest]] — 104 unique identities from the supplied artifact: 100 new metadata/abstract records, 4 existing notes reused, and 2 current withdrawals explicitly excluded from claim support.
- [[SYN-ALL-TOPICS-ARXIV-DIGEST-20260903|All-Topics arXiv Digest for 9D Lanes, 2026-09-03]] — 36 official-API-resolved candidate identities; 34 new, 2 reused/version-updated, five false positives excluded, and 119 reported shortlist records not enumerated in the supplied digest.
- [[SYN-ALL-TOPICS-ARXIV-DIGEST-20260902|All-Topics arXiv Digest for 9D Lanes, 2026-09-02]] — 37 official-API-resolved identities: 29 new and 8 reused; full texts and empirical claims remain unaudited.
- [[SYN-ALL-TOPICS-ARXIV-DIGEST-20260901|All-Topics arXiv Digest for 9D Lanes, 2026-09-01]] — 43 official-API-resolved identities organized as promote/watch/carry-forward; full texts and empirical claims remain unaudited.

## Retrieval rule

A filename containing `lit`, `paper`, `references`, or `.bib` is only a candidate. Inspect the content before assigning `provenance: external-literature`.


## Data selection versus internal attribution — 2026-09-30

[[PPR-DOI-039CB18BAFC29D89|The Unequal Influence of Bad Advice]] tests training-data influence by filtering and retraining. [[PPR-DOI-1861A27CF4007993|Matryoshka attribution]] learns internal-component rankings under counterfactual interventions. [[SYN-DATA-AND-COMPONENT-ATTRIBUTION-20260930]] relates these distinct estimands to the completed 9D gradient-herding study and its differing loss/accuracy results, without claiming per-datapoint calibration or memory-system validation.
