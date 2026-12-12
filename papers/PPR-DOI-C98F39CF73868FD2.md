---
type: paper
provenance: external-literature
paper_id: PPR-DOI-C98F39CF73868FD2
title: "MEMOBench: A Process Level Memory Benchmark for Robotic Manipulation"
aliases: [MEMOBench, arXiv:2609.07047]
authors: [Haiyang Sun, Haoxiao Wang, Junming Chen, Weicheng Fang, Zihao Su, Jingkun Yi, Wenyou Yi, Hao Chen, Zhou Zhao]
year: 2026
doi: 10.48550/arxiv.2609.07047
arxiv: '2609.07047'
arxiv_version: v1
url: https://arxiv.org/abs/2609.07047v1
independence_group: MEMOBench-Zhejiang-2026
datasets: [MEMOBench]
models: [pi0, pi0.5, OpenVLA-OFT, MemoryVLA, HiF-VLA, RoboMME-memory-module]
tasks: [history-dependent-manipulation, process-level-memory-evaluation]
source_paths:
  - /Users/jonathangorbachev/dev/cross-repo-papers/attachments/papers/2609.07047v1.pdf
source_sha256: 7bd60d616b8d5e4506f3165a619c8bd04b6b8f209932c177f51682819fc16b2a
extraction_status: full-text-reviewed-key-claims-checked
created_from_corpus: corpus-92b04db81c08890e2d3e26df
verified_at: 2026-09-09
consensus_eligible: false
tags: [paper, robotics, memory, libero, pi05, process-diagnostics]
---

# MEMOBench: A Process Level Memory Benchmark for Robotic Manipulation

## Contribution

A useful diagnostic companion to our robot experiment, not evidence that our persistent memory works. MEMOBench measures task success alongside simulator-checkable checkpoints labelled **Storage, Update, or Compression**, so a final failure is not the only available observation.[3] These labels concern memory-dependent behavior; they are **not direct readings of latent memory state**.[3]

The benchmark contains 30 history-dependent tasks, 1,500 expert demonstrations, and 4,200 demonstration-level checkpoint instances derived from 84 templates. Tasks are built on LIBERO/robosuite and span temporal, spatial, object and procedural memory.[3] Checkpoint instances are not independent learning attempts or independent studies.

## System and setting

The main evaluation uses 50 simulator episodes per task, a 1,200-step horizon after 10 stabilization steps, and replan intervals 5, 20, 35 and 50 out of 50-action predictions.[3] All main model rows are fine-tuned on MEMOBench. In the controlled alignment runs, the VLM expert, action expert, memory parameters and alignment heads are trainable; the SigLIP vision backbone is frozen. The final 80,000-update checkpoint is used, and training random keys are independently sampled rather than fixed to evaluation seed 7.[3]

This differs materially from our frozen-π0.5, memory-side-only, cross-attempt learning contract. Sharing π0.5 and LIBERO does not make the two experiments matched.

## Empirical findings

- [[CLM-DOI-C98F39CF73868FD2-ALIGNMENT-SR-REPLAN5]]: at replan 5, contrastive memory alignment reports **34.7% average SR versus 31.9%** for the unaligned RoboMME memory module; the computed difference is 2.8 percentage points. Table 3 reports a macro average over applicable memory types, not a pooled success fraction across 1,500 equally weighted episodes.[3]
- The best unaligned memory-module row is 31.9% average SR at replan 5, compared with standard π0.5 at 30.4%. The same memory-module row has MSR 58.1%, MUR 16.5% and MCR 7.8%, illustrating why a storage score alone cannot certify useful update or compression.[3]
- This is not a universal alignment improvement: at replan 20 and 35, contrastive SR is 29.7 and 26.9 versus the unaligned 29.9 and 27.9, respectively.[3] No run-level uncertainty interval for these table contrasts is provided.

## Methods and controls

For operation `o`, the task metric averages the binary simulator predicate over all evaluation episodes and checkpoints assigned that operation; absent operations are N/A and excluded from the relevant macro average. The raw logger records whether a predicate was ever satisfied. Sequence-aware summaries additionally require prefix completion. A pooled, reach-conditioned, or prefix-gated variant is a different metric and must be labelled as such.[3]

Important controls and their boundaries:

- **Oracle memory**: the same backbone is **fine-tuned and evaluated** with ground-truth memory text appended at replanning. This is privileged information plus a changed training condition, not an inference-only intervention in a fixed checkpoint.[3]
- **Shuffled subgoals**: temporal subgoals are shuffled **during training** in one stove-task setting. It is not the same intervention as our test-time wrong/shuffled durable-memory controls.[3]
- **Alignment objectives**: semantic, bidirectional contrastive, and framewise memory/text losses are auxiliary training objectives; alignment target text is not supplied during ordinary rollout.[3]
- **MemER**: Appendix G explicitly treats its checkpoint-supervised hierarchical setup as a privileged reference rather than a matched main-table baseline.[3]

## Use for the current robot experiment

See [[SYN-ROBOT-MEMORY-FIVE-PAPER-GUIDE-20260909]] for the joint interpretation with FailureSpot, What Matters, When?, LIBERO-Recover and the revised thermodynamic paper.

Apply its distinction when reading existing evidence:

1. **Store**: did the relevant failure event, entity and phase survive the writer exit and fresh-reader reload?
2. **Update**: did subsequent physical evidence revise the stale consequence or latest-failure state, and did the next attempt actually consume that revision?
3. **Compress**: did consolidation preserve distinctions required for the next decision, rather than merely increase event count or change a spectrum?
4. **Use and execute**: did the resulting memory change a native candidate decision, and did that decision achieve the verified physical predicate?

These are our source-guided questions, **not certified MEMOBench MSR/MUR/MCR scores**. A missing field in current logs remains unmeasured. Do not retrofit new checkpoint predicates, denominators, training objectives, tasks or pass criteria into an already-running contract.

## Boundary conditions and limitations

- Within-episode history-dependent memory is not the same estimand as accumulating experience across process resets.
- Executable checkpoints improve localization but still mix memory utilization, perception, reachability and motor execution. High process scores suggest a bottleneck; they do not establish its cause.
- Compression labels mean aggregation of history, not a measured byte ratio, spectral rank or information-theoretic sufficiency certificate.[3]
- Simulator evaluation is not physical-robot validation. Shared π0.5/LIBERO and RoboMME lineage also precludes treating every model row as independent evidence.[3]
- Adoption of the released dataset would require a separate custody/content audit. No dataset replacement, model run or installation was performed for this note.

## Release and identity custody

The paper-linked repository README was read at commit `9f5c8511697ef427d6340f7b5eba9d1f710f6995`. It describes BDDL/checkpoint metadata, the evaluator and a Hugging Face dataset/assets link; that verifies the published instructions, not successful installation or the contents of the dataset archives.[8] The README states CC BY-NC 4.0; the arXiv article landing page lists CC BY-NC-SA 4.0.[8][1] Treat article, code and dataset licensing separately.

Title, ordered authors, year and landing URL were cross-checked between live arXiv metadata and DataCite. The repository DOI is an alias of this preprint, not evidence of journal publication or peer review. Identity and source receipts are under `.cache/curation/robot-memory-five-papers-20260909/`.

## Public evaluator and release caveats — verified follow-up

An independent source review flagged these differences; the parent reopened the pinned evaluator, repository license, live dataset metadata and original paper before adding them:

- **Horizon mismatch:** `src/eval.py:32` defaults to `max_steps=400`; the paper's §5.1/Table 11 protocol specifies 1,200 policy steps.[12][3] Running the public script with defaults is therefore not a reproduction of the reported setting.
- **Aggregation mismatch:** `compute_operation_rates` at lines 71–77 and reporting at 350–357 pool checkpoint records; total SR at 346–347 pools episodes. The paper tables instead report applicable-task/type macro averages.[12][3] Use the actual denominator when interpreting a run; do not relabel default script output as a paper-table metric.
- **Order and stopping:** lines 271–275 independently latch each predicate once it is ever true, and lines 281–282 allow termination when all such flags are true, even without current task success.[12] A conjunction of ever-satisfied flags, including Appendix D's prefix expression, does not by itself prove chronological checkpoint order.[3] This is a source-level verifier limitation, not evidence that the published numerical table is wrong or that our own robot run uses this evaluator.
- **Artifacts are listed, not content-audited:** Hugging Face metadata for revision `f47f4e799b80bd2b447f726b7cfcba0262e1ed36` lists public, ungated `MEMOBench.zip` and `assets.zip` files.[14] Their contents were not downloaded or validated here.
- **Release-license discrepancy:** the paper's Ethics Statement announces planned Apache-2.0 code and CC BY 4.0 data/task specifications/annotations; the inspected repository LICENSE and dataset-card metadata instead state CC BY-NC 4.0.[3][13][14] Do not treat the paper's planned permissive terms as the current release license. Article licensing remains a separate matter.

The pinned source URLs and SHA-256 values are recorded in `.cache/curation/robot-memory-five-papers-20260909/late-review-primary-sources.json`. No external code was executed, no archives were downloaded, and no active experiment was modified.

## Exact source locations

- PDF pp. 3–4: §3 taxonomy, task suite and checkpoints.
- PDF p. 5: §4 metrics and §5.1 evaluation setup.
- PDF p. 6: Table 2 and §5.2.
- PDF p. 7: Table 3 alignment comparison and Table 4 oracle caption; table page rendered and checked.
- PDF p. 8: §§5.4–5.7, oracle, shuffled-training control and alignment interpretation.
- PDF pp. 13–14: Appendices B–D checkpoint/annotation limits and denominator definitions.
- PDF pp. 15–16: privileged MemER comparison and Table 11 training settings.
- Versioned PDF: [[attachments/papers/2609.07047v1.pdf]].
- Page selectors and hashes: `.cache/curation/robot-memory-five-papers-20260909/pdf-page-anchors.json` and `external-evidence-manifest.json`.

## Related work

[[Memory Program]] · [[Literature Map]] · [[PPR-DOI-276FDE459BEBE39C|FailureSpot]] · [[PPR-DOI-374B3B97ACD4E46B|What Matters, When?]] · [[PPR-DOI-CFEDB286429FF8CF|LIBERO-Recover]] · [[PPR-DOI-5186AF2D0A26749C|History-Dependent Reachability]]

## Extraction audit

- [x] Metadata verified against live official sources; v1 pinned.
- [x] Main metric definitions, controls, limitations and training settings reopened.
- [x] Cited Table 3 cells checked on rendered PDF p. 7.
- [x] Fine-tuning versus frozen-actor mismatch preserved.
- [x] Dataset/model/research-group lineage recorded; no consensus claim.
- [x] Primary PDF retained with SHA-256; no benchmark reproduction claimed.

## Sources

[1] https://arxiv.org/abs/2609.07047
[3] https://arxiv.org/pdf/2609.07047v1
[8] https://raw.githubusercontent.com/Collab-Gen/MEMOBench/9f5c8511697ef427d6340f7b5eba9d1f710f6995/README.md
[12] https://raw.githubusercontent.com/Collab-Gen/MEMOBench/9f5c8511697ef427d6340f7b5eba9d1f710f6995/src/eval.py
[13] https://raw.githubusercontent.com/Collab-Gen/MEMOBench/9f5c8511697ef427d6340f7b5eba9d1f710f6995/LICENSE
[14] https://huggingface.co/api/datasets/SunSeaLucky/MEMOBench
