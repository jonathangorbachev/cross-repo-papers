---
type: paper
provenance: external-literature
paper_id: PPR-DOI-A7A51EAFEBD87557
title: "Monkey See, Can Monkey Do? A Benchmark for Evaluating Robot Skill Learning by Observation"
aliases: [RoboReel, arXiv:2609.08209]
authors: [Weiwei Gu, Anmol Gupta, Anant Sah, Ryan Varghese, Lalitha Shreya Vanam, Prabhath Adireddi, Peter Karkus, Nakul Gopalan]
year: 2026
doi: 10.48550/arxiv.2609.08209
arxiv: '2609.08209'
arxiv_version: v2
url: https://arxiv.org/abs/2609.08209v2
independence_group: RoboReel-ASU-NVIDIA-2026
datasets: [RoboReel]
models: [pi0.5-base, video-conditioned-pi0.5, VLM-pi0.5, SeeDo, Vid2Robot, UniSkill, PointPolicy]
tasks: [learning-from-observation, human-to-robot-transfer, distractor-robustness, long-horizon-manipulation, precision-manipulation]
source_paths:
  - /Users/jonathangorbachev/dev/cross-repo-papers/attachments/papers/2609.08209v2.pdf
source_sha256: 4f0b2629e1e663390e169e7ae24496406246958dbec7bb20f3973de31a9e34ff
extraction_status: full-text-reviewed-key-claims-checked
created_from_corpus: corpus-92b04db81c08890e2d3e26df
verified_at: 2026-09-10
consensus_eligible: false
release_status: official-project-code-and-data-soon
relevance: useful-method-and-evaluation-reference-not-current-memory-validation
tags: [paper, robotics, learning-from-observation, video-conditioning, memory, pi05, keyframes, calibration, maniskill]
---

# Monkey See, Can Monkey Do? A Benchmark for Evaluating Robot Skill Learning by Observation

## Decision for 9D

**Valuable: retain as a method/evaluation reference and a release watch, not as a reason to replace the current experiment.** RoboReel connects real human demonstration videos to robot action learning in corresponding simulated scenes. It is relevant to our memory-to-action interface, keyframe/phase representation and simulator-based assessment of whether useful behavior follows from a representation. It does **not** demonstrate frozen-actor, persistent failure-memory recovery.[4]

The key difference for our current V8/learned-v2 discussion is the training signal: their stronger video-prefix π0.5 variants jointly fine-tune the VLM expert, action expert and demonstration encoder on robot actions using flow matching. A frozen SigLIP feature cache does not make the actor frozen.[4] Our V8 prefix-reconstruction adapter and frozen actor are therefore not a replication of this method. Learned-v2's outcome-trained candidate ranking is a different intervention again.

**Availability:** the live official project page explicitly displays **“Code Soon” and “Data Soon.”** No released code/data payload or executable reproduction was verified. This is not presently a download-ready corrective-data source.[3]

## Contribution and system

RoboReel defines ten tabletop manipulation tasks with corresponding real human recordings and simulated environments built on ManiSkill 3/SAPIEN with a single Franka Panda arm. It compares language-mediated, latent-video-conditioned and keypoint-based learning-from-observation approaches.[4]

The tasks include bowl-on-plate, drawer closing, basket emptying, lid opening, cube picking, toaster pressing, cube pushing, cup stacking, toys-in-basket and toy-in-drawer followed by closing. The paper varies object articulation, task horizon and precision.[4] Sharing a bowl/plate task name with our LIBERO-PRO case does not align assets, action units, actor exposure or evaluator semantics.

Human videos are calibrated multi-view recordings. Simulated robot trajectories are generated using grasp proposals, motion planning and task-specific solvers, then verified against task success before recording.[4] “Paired” here establishes corresponding tasks/scenes and data modalities; it must not be promoted to verified frame-aligned or counterfactual-matched human/robot action pairs without inspecting a release.

### Evaluation suites

| Suite | Training/evaluation distinction | Value to our interpretation |
|---|---|---|
| ND — No Distraction | Clean human/robot training data; clean evaluation | Baseline task competence |
| WD — With Distraction | Distractors during training and evaluation | In-distribution clutter robustness |
| ED — Evaluation Distraction | Clean training; distractors in both the demo and environment at evaluation | Distribution shift, not just persistent-memory demand |
| PD — Pose Defined | Train from calibrated keypoint demonstrations; no human demo provided at inference | Geometry/retargeting and motor precision |

Definitions: §3.1 and Appendix D.4.[4] PD changes the information interface and uses task-specific training; it is not merely the same video policy with an alternative encoder.[4]

## The architecture and training distinction that matters most

Appendix B describes a demonstration prefix of **512 tokens**, constructed from **32 front-view frames**, each pooled to **16 SigLIP tokens**. Two learned projection layers map the cached visual features and spatiotemporal encoding into the π0.5 token space. The prefix is prepended to robot-observation and language tokens.[4]

- The base is `pi05_base`; both VLM and action experts are jointly fine-tuned with the demonstration encoder. The actor is **not frozen**.[4]
- Video-conditioned variants use a generic prompt, **“complete the task”**, rather than a task-specific action instruction.[4]
- The demonstrated skill is supplied as an external human video, not recovered from an agent's own accumulated failures after a process reset.[4]
- The BPP-inspired variant includes annotated keyframes and samples other frames preferentially near them. Appendix C.4 uses GPT-5.4-mini over videos downsampled to 2 fps; the annotation prompt includes a task description. Thus keyframe selection uses an additional annotated/VLM-assisted signal, not a free information-neutral replacement for uniform sampling.[4]
- Uniform and keyframe variants share the described architecture and 50,000-step training recipe, batch size 64 and default training seed 42. They use the original flow-matching action loss.[4]
- The language-conditioned π0.5 comparison instead describes a frozen VLM expert, trained action expert, a different implementation and 30,000 steps with batch size 32. Its text says “fully fine-tune” before specifying that narrower trainable scope. Do not attribute the full language-versus-video performance gap solely to representation: training scope, budget and implementation also differ.[4]

These are concrete reasons this paper informs our architecture judgment without proving that more memory tokens, or actor fine-tuning, would solve our current failure.

## Empirical findings and their limits

### Keyframe comparison

[[CLM-DOI-A7A51EAFEBD87557-ED-KEYFRAME-TABLE-ADVANTAGE]] records the bounded result: recounting the printed Table 4 means gives **eight task wins, one tie and one loss** for keyframe versus uniform video-conditioned π0.5 in ED. The paper's §4.3 prose and project page say seven of ten; the discrepancy is preserved rather than silently repaired.[4][3]

Examples, all from PDF p. 6:[4]

| Condition/task | Uniform success (%) | Keyframe success (%) | Interpretation |
|---|---:|---:|---|
| ND, bowl in plate | 31.7 ± 3.3 | 46.7 ± 6.0 | Keyframe higher in this clean cell |
| WD, bowl in plate | 86.7 ± 4.4 | 88.3 ± 7.3 | Similar reported means relative to uncertainty |
| ED, bowl in plate | 31.7 ± 4.4 | 25.0 ± 5.0 | Keyframe is not uniformly better |
| ED, push cube | 6.7 ± 4.4 | 31.7 ± 3.3 | Large descriptive difference under shift |
| ED, stack cups | 5.0 ± 2.9 | 11.7 ± 4.4 | Higher, but completion remains low |

These are author-reported results, not locally reproduced robot experiments. Appendix D.4 defines the ± quantity as **SEM over three evaluation runs**, each with 20 rollouts, using **one trained checkpoint per class/configuration**. They are not three independent training seeds.[4] The project page labels the uncertainty “std”; that disagreement is retained.[3]

### Precision and horizon

Appendix A reports that PointPolicy can approach the right region yet fail precise grasping, attributing this to keypoint correspondence drift and an approximately 2–3 cm action-recovery precision floor. Non-prehensile pushing/drawer tasks are more tolerant. This is the authors' diagnosis, not an isolated causal intervention on those mechanisms.[4]

Long-horizon and precision tasks remain weak across the tested methods; PointPolicy reports zero success on its five extended tasks. Intermediate movement or lifting is therefore not equivalent to final task completion.[4] These findings are relevant to our failure localization, but they do not identify the cause of the cookie-box failure or establish failure of memory theory.

## Evaluation design worth retaining

The described evaluation banks retain full initial simulator state and distractor identities and admit only states from which a task-specific oracle solver succeeds. Models then replay the same starting configurations.[4] This is a useful separation of **task solvability** from **policy competence**. Oracle solvability does not show that our frozen actor's particular candidate menu contains a successful action.

ND/WD/ED use an 80/20 split of human demonstration clips per condition. The same 20 heldout clips are paired with different environment configurations across evaluation passes. PD uses its 100 keypoint demonstrations for training and receives only environment observations at test time.[4] Evaluation remains on the benchmark's trained task set, not demonstrated zero-shot learning of unseen task families.

## Cross-reference to our programs

- **V8 and learned-v2:** use this paper to distinguish representation compatibility from action-supervised conditioning. It is mechanistically relevant, not a matched experiment. The existing [cookie-box cross-reference](file:///Users/jonathangorbachev/research-artifacts/memory-post-remediation-diagnosis-20260910T061625Z/cookie-box-cross-reference-20260910T161106Z/CROSS_REFERENCE.md) binds the actual first-party method difference; it is not external evidence for RoboReel.
- **Spectral/procedural memory:** event/phase-aware frame selection is adjacent to preserving action-relevant information. RoboReel's heuristic keyframe sampling does not establish spectral sufficiency, K_M validity, durable memory, causal content-specific retrieval or finite-update improvement from failures.
- **Data learnability:** the aligned training/evaluation setting and frame-selection comparison are useful methodology. The paper does not supply per-example keep/delete/reweight causal values or an adaptive data-value controller.
- **Failure and grounding references:** compare with [[PPR-DOI-374B3B97ACD4E46B|What Matters, When?]], [[PPR-DOI-CFEDB286429FF8CF|LIBERO-Recover]] and [[PPR-DOI-C98F39CF73868FD2|MEMOBench]]. These respectively concern grounding, recovery scenes and history-dependent process checkpoints; none is another independent replication of RoboReel or our memory system.

No experiment change, new benchmark adoption, worker prompt or compute spend follows from this curation.

## Release, reporting and adoption caveats

1. **Code/data pending.** The official page exposes no working code/data download link and labels both “Soon.” The paper's release statements are promises, not inspected archive contents.[3][4]
2. **Dataset denominator requires reconciliation.** Main text/project describe 2,000 human demos; Appendix Tables 5–6 describe 3,000 including 1,000 PD demos, and Figure 1 also displays 2,500 episodes. ND+WD versus ND+WD+PD is a plausible explanation for part of the difference, not a release-manifest verification. Appendix D.1 describes 3,000 demos / 12,000 view files and roughly nine front-view hours, whereas the main presentation emphasizes over seven hours.[4][3]
3. **Video resolution differs across descriptions.** Appendix D.1 says 1280×720 robot RGB recordings, while D.3's saved-data format says 512×512. Bind the actual release before ingestion.[4]
4. **Bank size is ambiguous.** D.4 describes collecting 100 environment seeds, using 60, and also an evaluation bank of 300 entries per task/distractor setting. These counts require implementation clarification.[4]
5. **No ready-made failure→correction corpus.** The robot-data pipeline saves solver-verified successful trajectories; the paper is not an audited collection of policy failures with “why” and corrective-action labels.[4]
6. **Simulator and embodiment limits.** Manipulation evaluation is in ManiSkill/SAPIEN, with rigid/articulated objects and a single arm. Human videos being real does not make the reported robot-success tables physical-robot trials, nor does it supply bimanual evidence.[4]
7. **Venue and identity.** Direct arXiv and DataCite agree on title, ordered authors and v2. The project/metadata label CoRL 2026; this curation verifies the arXiv preprint identity, not an independent venue acceptance record. The repository DOI is an alias of the same paper, not an additional study.[1][3][5]

## Exact source locations

- PDF pp. 2–5: benchmark overview, tasks, collection and digital twins.
- PDF p. 6: Tables 2–4, visually checked; 30 uniform/keyframe task contrasts parsed and recounted in `.cache/roboreel-2609.08209/table-recount.json`.
- PDF pp. 7–9: baseline assumptions, analysis and stated limitations.
- PDF p. 17: PointPolicy failure analysis; pp. 17–21, Appendix B: prefix architecture and trainable components.
- PDF pp. 21–24, Appendix C: training and VLM annotation protocols; p. 24: Tables 5–6.
- PDF pp. 25–29: data format, geometry, task predicates and solvers; pp. 29–30: evaluation units and banks.
- [Local version-pinned PDF](../attachments/papers/2609.08209v2.pdf).
- Retrieval, direct-origin page snapshots, DOI metadata, citations, version-text diff and SHA-256 custody: `.cache/roboreel-2609.08209/`.

## Extraction audit

- [x] Title, ordered authors, DOI/arXiv identity and current version checked against direct arXiv and DataCite.
- [x] Full v2 text read, including appendices; claim-bearing results checked against layout extraction and rendered Table 4.
- [x] Actual trainable components, data roles, evaluation unit and comparator differences captured.
- [x] Reported table/prose and release-description discrepancies preserved.
- [x] Exact-ID/title/alias searches checked curated notes, the identifier ledger and the source index before creating this canonical note.
- [x] Related source-corpus retrieval recorded separately; first-party historical context was reopened and not promoted to external corroboration.
- [ ] Released code/data content, licensing and runnable reproduction audited — pending release.

The initial versionless web extractor returned stale v1 metadata. Direct arXiv HTML and DataCite identified v2, which is the version actually reviewed and attached. The source-corpus cut is `corpus-92b04db81c08890e2d3e26df`; the older identifier-candidate summary still belongs to `candidates-298a42f2471c81b1d2456951` / `corpus-7ca780b83ff718e813410163`. Neither old index contains this newly nominated identity. This is a query-scoped paper assessment, not a corpus-consensus claim.

## Sources

[1] https://arxiv.org/abs/2609.08209 — RoboReel arXiv metadata
[3] https://roboreel.github.io — RoboReel project and resources
[4] https://arxiv.org/pdf/2609.08209v2 — RoboReel current full paper v2
[5] https://api.datacite.org/dois/10.48550/arXiv.2609.08209 — DataCite DOI metadata and version history
