---
type: paper
provenance: external-literature
paper_id: PPR-DOI-A12D7FBD768C2DF9
title: "FolDeX: A Physical-World Benchmark for Long-Horizon Robotic Manipulation of Deformable Objects"
aliases: [FolDeX, FoldChallenge, Foldbench, arXiv:2609.10243]
authors: [Chenhuan Liu, Yi Xu, Feng Wu, Hanyang Wang, Wenxiao Kuai, Weihao Ding, Shan Wang, Yang Liu, Shuyong Gao, Wenqiang Zhang]
year: 2026
doi: 10.48550/arxiv.2609.10243
arxiv: '2609.10243'
arxiv_version: v1
url: https://arxiv.org/abs/2609.10243v1
independence_group: FolDeX-Fudan-Midea-CMU-2026
datasets: [FolDeX, Midea-AIRC-Foldbench]
models: [pi0, pi0-RTC, pi0.5-supplementary]
tasks: [long-horizon-garment-folding, bimanual-deformable-manipulation, recovery-data-reuse, cross-task-transfer, cross-scene-transfer, cross-embodiment-transfer]
source_paths:
  - /Users/jonathangorbachev/dev/cross-repo-papers/attachments/papers/2609.10243v1.pdf
source_sha256: 19d5934d2c2c3091d895846dd7c301b7b690b9ef02b669a4bf9296ae2cfda53a
extraction_status: full-text-reviewed-key-claims-and-public-resources-checked
created_from_corpus: corpus-92b04db81c08890e2d3e26df
verified_at: 2026-09-10
consensus_eligible: false
release_status: public-dataset-parts-and-inference-template-metadata-verified-contents-not-audited
tags: [paper, robotics, recovery, data-reuse, learnability, negative-transfer, deformable-objects, physical-evaluation]
---

# FolDeX: A Physical-World Benchmark for Long-Horizon Robotic Manipulation of Deformable Objects

## Decision for 9D

**Valuable, especially for our recovery-data and learner-conditioned data-reuse questions.** FolDeX explicitly asks how previously collected robot experience remains useful across new policies, tasks, scenes and embodiments. It provides a physical benchmark and reports recovery-augmented policy-training results, rather than assuming that collecting more heterogeneous data automatically improves behavior.[3]

Its strongest relevance is to [[Learnability Program]] and the training/evaluation side of [[Memory Program]]. It is not a spectral-memory method, a per-datapoint causal-value estimator, or evidence that a frozen actor improves through durable HISTORY/LATEST_FAILURE reads. Adding it to the vault does not modify or authorize an experiment.

**Practical distinction from a paper-only lead:** the official platform links a public, ungated Hugging Face dataset repository and a GitHub inference-service template. Those resources are real and their revisions were checked; the multi-part dataset archives, complete claimed data coverage and benchmark reproduction were **not** audited.[5][6][10]

## Contribution and system

The paper reports **2,000+ hours of real-robot data, 20+ tasks and 10+ embodiments**, centered on long-horizon garment folding, with smaller deformable and rigid-object task components. These are author-reported aggregate dataset claims, not totals independently established from the released archives.[3]

A complete folding episode starts with retrieving a garment from a basket, then proceeds through flattening, folding and final placement/stacking. The policy receives three synchronized RGB views, a task instruction and robot proprioception; the paper describes predicting future end-effector trajectories. The baseline experiments use π0, including training-time real-time chunking (RTC).[3]

### Four data-reuse tracks

| Track | Declared intervention | What it can clarify for our work |
|---|---|---|
| Recovery-data utilization | Add human intervention/recovery trajectories to demonstrations and train a policy | Whether corrective experience improves subsequent policy learning |
| Cross-task transfer | Joint/continued training across garment categories and rigid/deformable tasks | Positive transfer versus action interference |
| Cross-scene transfer | Change lighting, background and workspace layout | Robustness versus adaptation to a changed observation distribution |
| Cross-embodiment transfer | Reuse data across robots with different kinematics, sensors and action spaces | Whether shared data remain useful for a particular target learner/interface |

Definitions: PDF pp. 4–5.[3] The general recovery track describes a separately initialized policy trained on the augmented data; this is not a matched fixed-actor episodic-memory intervention.[3]

## Main source-checked empirical claim

[[CLM-DOI-A12D7FBD768C2DF9-RECOVERY-AUGMENTED-FOLDING]] records the result from Tables 2–3: the demo-only RTC multi-task π0 baseline reports **80.75% average success and 75.59 FoldScore**; recovery-augmented multi-task training reports **95.00% success and 82.53 FoldScore**. The computed differences are **14.25 percentage points** and **6.94 FoldScore points**, respectively.[3]

| Garment | Demo-only RTC multi-task SR (%) | Recovery-augmented SR (%) |
|---|---:|---:|
| Shirt | 93.00 | 90.00 |
| Skirt | 90.00 | 90.00 |
| Pants | 63.33 | 100.00 |
| Towel | 76.67 | 100.00 |
| Reported average | 80.75 | 95.00 |

The average gain is driven by Pants and Towel; Shirt decreases and Skirt is unchanged. Do not turn the average into a universal per-task benefit.[3] Values were checked against PDF page images and recomputed in `.cache/foldex-2609.10243/table-check.json`; raw robot trials were not reproduced.

The paper generally specifies **30 independent physical trials per garment category**, randomized garment configurations, and no human intervention during successful evaluation. Qualitative scores are assessed by at least two evaluators and accepted upon agreement. It reports training on 16 GPUs with batch size 16, without clarifying in this text whether that batch size is global or per device.[3]

### Interpretation limits

- Recovery augmentation changes data amount and composition. No matched-extra-expert-data or matched-random-addition comparison is supplied here; the result does not isolate the value of recovery content per example, per hour or per finite update.[3]
- The supplied paper does not provide training-seed variation, confidence intervals, exact added recovery-data counts, full optimization/update budgets or per-trial logs for the comparison. No statistical significance or reproducibility certificate is inferred.
- The published Shirt 93.00% does not resolve an exact integer success count under the stated default 30-trial denominator. Preserve the printed value rather than silently changing it to 93.33% or inventing trial counts.
- This is a physical policy-training result. It neither proves nor refutes our frozen-actor, memory-side-only adaptation mechanism.

## Other results worth retaining

**Naive data reuse is not automatically helpful.** The authors report that joint heterogeneous-task training introduces action interference, continued training can forget previous behaviors, and cross-embodiment transfer is more severely affected by mismatched kinematics, cameras and actions. Cross-scene variation is described as less disruptive.[3]

These are preliminary qualitative observations on the other transfer axes, not a complete quantitative transfer matrix, scaling law, or proof that such transfer is impossible. Their value is the explicit conditioning on the target learner and domain, which is consistent with the question our data-value program asks; they do not validate our particular estimator.

**Metric choice changes rankings.** RTC task-specific policies have the highest reported average success, while RTC multi-task has the highest FoldScore among the demo-only baselines. A better endpoint fraction and better overall fold quality/efficiency are different outcomes.[3]

**The supplementary π0.5 number is not directly comparable.** Its reported 100% Shirt success starts from a pre-flattened garment and covers only subsequent folding; the π0 inference-time RTC result covers the complete retrieval-to-placement task. The paper explicitly labels them supplementary rather than a head-to-head comparison.[3]

## Evaluation and scoring: useful design, unresolved contract

FoldChallenge is presented as a hosted real-robot evaluation service with held-out objects, controlled initialization, a common execution protocol and auditable rollouts.[3] The public frontend describes supplying a remotely reachable model API for evaluation; no policy was submitted or executed during this review.[5]

The paper's FoldScore is:

`35 × mean normalized final quality + 35 × complete-task success rate + 30 × max(0, 1 − successful-trial mean time / Tmax)`.[3]

The time term is zero when no trial succeeds. Neatness is described on six levels, 0–5. The paper refers to an Appendix for the detailed rubric and normalization, but the supplied PDF has nine pages ending with references and contains no such appendix.[3]

**Do not substitute the public scoring text without resolving the mismatch.** At the pinned dataset revision, `score.txt` instead describes four flatness levels, 0–3, and stage-weighted success across Pick/Flip/Fold/Place, rather than complete-task success. It first allocates component maxima 35/35/30 and then writes an additional 0.35/0.35/0.30 weighted total; taken literally, that totals at most **33.50**, not 100. This is an observed documentation/contract discrepancy, not proof that the paper's experiments used a broken scoring implementation.[9]

Missing definitions and different scoring versions limit exact reproduction of FoldScore. Retain the separately reported complete-task success results without conflating them with that unresolved composite score.

## Verified public resources

### Dataset

The official FoldChallenge frontend links [Midea-AIRC/Foldbench](https://huggingface.co/datasets/Midea-AIRC/Foldbench).[5]

- Revision: `b4fc38627b23ff1296f16038e507226367364061`.
- Public metadata reports `private=false`, `gated=false` and CC BY 4.0 in the dataset card. The pinned README consists only of the license frontmatter.[6][8]
- Metadata enumerates **71 files: 68 split ZIP parts, README, .gitattributes and score.txt**. File parts are not trajectories, tasks or hours; this does not independently verify the advertised 2,000+ hours, all embodiments, recovery labels or exact training partitions.
- No archive payload was downloaded, reconstructed or sampled. Recovery/failure metadata and target-domain action compatibility remain release-content questions, not established from filenames.

### Code and service interface

The official sample-code repository is [midea-ai/Foldbench](https://github.com/midea-ai/Foldbench), pinned to commit `e16aeb41f5694d20aadbd66f929db9619bc0a4fa`.[5][10]

At that commit, the tree contains README.md, client.py and server.py. It specifies an HTTP `POST /predict` service receiving a 14-dimensional joint state, task and three optional camera images, and returning a 14-dimensional bimanual joint/gripper action.[10] This is a concrete interface difference from the paper's future end-effector-trajectory description and from our LIBERO action interface; a conversion cannot be assumed.

The sample server's `load_model()` returns a `MockModel` producing random 14-dimensional actions. It is an integration template, **not** a released trained π0 baseline, training pipeline or complete evaluator. It was inspected as text and not executed.[11] Dataset-card licensing must not be assumed to license code or authorize hosting policy weights with the service.

### Access-check scope

The ordinary extractor returned only the Midea site shell. The browser tool could not start because its Chromium dependency was absent; no browser installation was attempted. The public hash-route JavaScript was inspected as text, and its actual dataset/code links were followed read-only. Thus resource linkage and public repository metadata were verified, but an interactive application submission or hosted evaluation was not.[5]

Preserve the full platform route `https://ai.midea.com/#/fold-challenge`; the hash fragment selects the application page. Public UI asset and metadata hashes are saved under `.cache/foldex-2609.10243/`.

## Relationship to existing vault references

- [[PPR-DOI-0DC18F0918373100|DISEIL]] concerns acquiring useful demonstrations. FolDeX supplies a complementary physical data-reuse/evaluation setting, not the same acquisition algorithm.
- [[PPR-DOI-A7A51EAFEBD87557|RoboReel]] concerns real human demonstrations with simulated robot evaluation. FolDeX instead centers real-robot deformable manipulation and recovery-augmented policy training.
- [[PPR-DOI-C98F39CF73868FD2|MEMOBench]] concerns history-dependent process checkpoints. FolDeX's complete-task quality/time scoring is not a direct measurement of latent memory operations.
- Our [historical target-domain correction audit](file:///Users/jonathangorbachev/dev/9d-memory/experiments/pi05_libero_persistent_failure_memory_retry_v9/IMPLEMENTATION_AUDIT.md) illustrates why a real cross-embodiment dataset does not automatically supply valid LIBERO action targets. It is first-party historical context, not external corroboration or a renewed stop rule for a different current experiment.

## Identity, provenance and source locations

Direct arXiv metadata and DataCite agree on title, ordered authors and v1. The DOI is the arXiv repository DOI, not an additional study or evidence of peer review.[1][2] The PDF's AAAI 2027 footer and review-anonymity wording are not treated as independent venue acceptance evidence.

- PDF pp. 1–3: motivation, data-reuse framing and platform claims.
- PDF pp. 4–5: interfaces, four tracks and FoldScore definition.
- PDF pp. 6–7: Tables 2–3, evaluation protocol, recovery results, transfer observations and limitations.
- PDF pp. 8–9: references; no appended scoring rubric is present.
- [Version-pinned local PDF](../attachments/papers/2609.10243v1.pdf).
- Metadata, exact/related retrieval records, public route assets, pinned resource texts, table arithmetic and custody: `.cache/foldex-2609.10243/`.

## Extraction audit

- [x] Current live version, DOI/arXiv alias and ordered authors checked.
- [x] Entire supplied nine-page paper read; Tables 2–3 visually checked.
- [x] Reported aggregate differences computed; heterogeneous per-task changes retained.
- [x] Policy/data intervention separated from frozen-actor persistent memory and causal per-example value.
- [x] Public dataset and code metadata pinned, without counting repositories as independent empirical evidence.
- [x] Paper/public scoring and action-interface discrepancies recorded rather than silently reconciled.
- [ ] Full dataset contents, schema/partitions, recovery labels and advertised coverage audited.
- [ ] Hosted execution protocol, scoring implementation and training reproduction verified.

Exact identity/title searches found no existing curated or indexed note before creation. The related-source search is bounded context retrieval, not a completeness or consensus claim. This note uses source snapshot `corpus-92b04db81c08890e2d3e26df`; the older identifier-candidate summary belongs to `candidates-298a42f2471c81b1d2456951` and its separate earlier source cut. No source repository, policy, model, experiment or persistent worker was modified.

## Sources

[1] https://arxiv.org/abs/2609.10243 — FolDeX arXiv metadata
[2] https://api.datacite.org/dois/10.48550/arXiv.2609.10243 — FolDeX DataCite identity
[3] https://arxiv.org/pdf/2609.10243v1 — FolDeX full paper v1
[5] https://ai.midea.com/aiopen-station/assets/FoldChallenge.CbJVln9c.js — Official FoldChallenge public UI route source
[6] https://huggingface.co/datasets/Midea-AIRC/Foldbench — Official Foldbench dataset repository
[8] https://huggingface.co/datasets/Midea-AIRC/Foldbench/raw/b4fc38627b23ff1296f16038e507226367364061/README.md — dataset-readme at pinned revision
[9] https://huggingface.co/datasets/Midea-AIRC/Foldbench/raw/b4fc38627b23ff1296f16038e507226367364061/score.txt — dataset-score at pinned revision
[10] https://raw.githubusercontent.com/midea-ai/Foldbench/e16aeb41f5694d20aadbd66f929db9619bc0a4fa/README.md — code-readme at pinned revision
[11] https://raw.githubusercontent.com/midea-ai/Foldbench/e16aeb41f5694d20aadbd66f929db9619bc0a4fa/server.py — Pinned Foldbench inference-server template
