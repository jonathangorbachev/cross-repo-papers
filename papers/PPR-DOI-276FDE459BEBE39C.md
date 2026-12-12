---
type: "paper"
provenance: "external-literature"
paper_id: "PPR-DOI-276FDE459BEBE39C"
title: "FailureSpot: Label-Efficient Timestamp-Level Failure Detection for Vision-Language-Action Models"
aliases: ["FailureSpot: Label-Efficient Timestamp-Level Failure Detection for Vision-Language-Action Models", "2609.04277", "arXiv:2609.04277"]
authors: ["Jie Ma", "Zongxi Liu", "Yi Zhu"]
year: 2026
doi: "10.48550/arxiv.2609.04277"
doi_kind: "arxiv-repository-doi-not-journal-publication"
arxiv: "2609.04277v1"
url: "https://arxiv.org/abs/2609.04277v1"
provided_pdf_url: "https://arxiv.org/pdf/2609.04277"
identity_status: "verified-arxiv-api-and-datacite"
publication_status: "arxiv-preprint; no venue status in official metadata"
source_paths: ["https://arxiv.org/pdf/2609.04277v1", "https://api.datacite.org/dois/10.48550/arxiv.2609.04277", "/Users/jonathangorbachev/dev/cross-repo-papers/attachments/papers/2609.04277v1.pdf"]
extraction_status: "full-text-audited-v1"
metadata_verified_on: "2026-09-07"
pdf_sha256: "65ee71a7caad11398a2b5e1d2aab110b0a1490b9c39ac01f73947db514152e37"
extracted_text_sha256: "7e99708256c608dc1c69f1c41fb93fbe3499835c25ef476aa84c067f04ba0e0b"
created_from_corpus: "corpus-92b04db81c08890e2d3e26df"
independence_group: "ma-liu-zhu-failurespot-2026"
datasets: ["LIBERO-10 (LIBERO-Long)"]
models: ["pi0", "pi0-FAST", "OpenVLA", "MLP failure detector", "LSTM failure detector"]
tasks: ["timestamp-level failure detection"]
tags: ["paper", "external-literature", "vla", "failure-detection", "temporal-labels"]
---

# FailureSpot: Label-Efficient Timestamp-Level Failure Detection for Vision-Language-Action Models

## Verdict for the current experiment

Useful for **localizing which part of an attempt failed**, not for selecting a corrective action or proving that memory improved a retry. Borrow the distinction between episode outcome and failure-window labels. Do not turn this paper into a requirement to build another learned critic before finishing the existing full-memory integration.

## Contribution and setting

FailureSpot trains a lightweight MLP or LSTM on a VLA's internal representation available before the next action execution. The target is a timestamp-level failure probability. Action-derived weak supervision supplies initial soft labels; uncertainty-based active selection obtains human timestamp annotations for fine-tuning.

The weak signals concern action-chunk consistency, longer-term action patterns, and magnitude. They are heuristics, not externally verified task consequences and not corrective-action labels. The method changes a detector, not the underlying policy or persistent episodic memory.

- Benchmark: LIBERO-10 / LIBERO-Long, ten long-horizon manipulation tasks.
- Actors: π0, π0-FAST, and OpenVLA. **No π0.5 evaluation is reported.**
- Data: 50 trajectories per task per actor; three tasks are seen and seven held out as unseen tasks. Seen-task trajectories are split 60/40 for training/evaluation; the seven unseen tasks contribute 350 evaluation trajectories per actor. Results are averaged over three seeds.
- π0 predicts 50 actions and π0-FAST predicts 10; both execute five before replanning. OpenVLA predicts and executes one action. These are not interchangeable action interfaces.

## Empirical findings

Author-reported AUROC values in percent, not recovery success rates:

| Condition | FailureSpot result | Comparator | Source |
|---|---:|---:|---|
| π0, unseen tasks, timestamp AUROC | MLP 90.5 | SAFE-MLP 76.6 | Table 1, PDF p. 6 |
| π0-FAST, unseen tasks, timestamp AUROC | MLP 85.8 | STAC 83.9 | Table 1, PDF p. 6 |
| OpenVLA, unseen tasks, timestamp AUROC | LSTM 66.5 | SAFE-LSTM 67.7 | Table 1, PDF p. 6 |

The last row is an important limit: the method does not win every actor/split comparison. Table 2 reports 30.7 unseen timestamp AUROC for π0 weak-supervision-only MLP, versus 90.5 for the complete method. However, Figure 3 reports 78.8 for the apparently corresponding zero-annotation setting. The weak-only baseline is unresolved, not a settled quantitative failure; see the discrepancy below. Neither an AUROC value nor an action heuristic establishes calibrated failure truth or a corrective action.

The main π0 contrast is captured atomically in [[CLM-DOI-276FDE459BEBE39C-PI0-UNSEEN-TIMESTAMP-AUROC]].

### Figure 3 / Table 2 discrepancy

The [original Figure 3](https://arxiv.org/html/2609.04277v1/data_scaling_heatmap.png) was visually inspected and checked against the downloaded PDF. Its caption identifies rows as data used for weak-supervision pretraining and columns as timestamp annotation for fine-tuning. At the nominal 60% pretraining / 0% annotation setting, its unseen timestamp AUROC differs from Table 2's weak-only rows:

| Actor | Figure 3 MLP / LSTM | Table 2 MLP / LSTM |
|---|---:|---:|
| π0 | 78.8 / 71.2 | 30.7 / 42.0 |
| π0-FAST | 84.1 / 82.1 | 73.3 / 76.0 |
| OpenVLA | 54.6 / 53.7 | 61.3 / 64.8 |

Source: Figure 3 and its caption, PDF p. 6; Table 2, PDF p. 7. The text does not reconcile these values. Different data-fraction denominators or other unreported protocol differences could explain the mismatch, so exact condition parity must not be assumed. Do not choose whichever weak-only result supports a preferred conclusion, or treat the difference to the full method as a resolved effect size. This does not automatically invalidate Table 1's full-method comparisons.

Active selection is also not uniformly superior in the reported point estimates: Table 2's OpenVLA MLP unseen timestamp AUROC is 63.0 for the full method versus 63.9 for weak pretraining plus random fine-tuning. No significance claim follows from that difference.

## Label semantics worth retaining

The annotation protocol distinguishes a first clear deviation time `t_dev` from a recovery time `t_rec`:

- A final failure is labeled failed from `t_dev` onward, not for the entire trajectory.
- A recovered successful episode is labeled failed only in `[t_dev, t_rec)`.
- An uninterrupted successful episode has no failed interval.

Thus a successful grasp followed by failed placement is not evidence that the grasp action was bad. Conversely, a final success can contain an important failure-and-recovery episode. This is directly relevant to what HISTORY and LATEST_FAILURE preserve, but interval labels do not identify which new action will solve the problem.

The intervals are retrospective behavioral annotations. They do not establish action-specific causal blame or rule out an earlier action contributing to a later failure.

## Methods, controls, and limitations

- The comparison combines weak-supervision pretraining and active timestamp fine-tuning; it is not an isolated causal estimate of one annotation choice.
- The annotation-budget denominator is not fully consistent in the text: the data-split paragraph says 15% of seen-task trajectories, while the baseline/ablation paragraphs refer to training trajectories. Do not infer an exact annotation count from the headline percentage without clarification.
- Figure 2 sweeps 15 conformal significance levels and discusses the level with highest balanced accuracy. This is not a prospectively fixed operating point or a proven false-alarm guarantee on our target rollout.
- AUROC measures ranking of failure states. It does not establish calibrated consequence cost, successful intervention, prevention of physical failure, or memory-caused recovery.
- Timestamp samples within a trajectory are correlated. Three seeds and seven unseen tasks are not independent evidence across arbitrary checkpoints, embodiments, or benchmarks.
- The conclusion explicitly leaves failure intervention and recovery to future work.
- No runnable π0.5 detector integration, annotation transfer, or checkpoint compatibility was qualified in this curation.

## Exact source locations

- Detector inputs and timestamp-level classification: PDF p. 3.
- Weak supervision and active selection: PDF pp. 3–4.
- Human deviation/recovery labels and task partitions: PDF p. 5, “Timestamp-level annotation” and “Data splits.”
- Main comparisons: Table 1, PDF p. 6.
- Data-scaling/zero-annotation comparison: Figure 3 and caption, PDF p. 6; condition parity with Table 2 remains unresolved.
- Weak-only ablation: Table 2, PDF p. 7.
- Threshold sweep: Figure 2 and discussion, PDF p. 5.
- Future intervention/recovery boundary: “Conclusion,” PDF p. 7.

## Cross-reference

[[SYN-VLA-FAILURE-GROUNDING-RECOVERY-MEMORY-20260907]] separates this detector's role from conditional grounding, recovery-state evaluation, and long-term memory causality. [[PPR-DOI-374B3B97ACD4E46B|What Matters, When?]] asks what referent matters at that phase; [[PPR-DOI-CFEDB286429FF8CF|LIBERO-Recover]] evaluates what happens after failure.

## Source custody and extraction audit

- [Versioned primary PDF](https://arxiv.org/pdf/2609.04277v1); [local offline PDF](file:///Users/jonathangorbachev/dev/cross-repo-papers/attachments/papers/2609.04277v1.pdf).
- PDF SHA-256: `65ee71a7caad11398a2b5e1d2aab110b0a1490b9c39ac01f73947db514152e37`.
- [Extracted complete text](file:///Users/jonathangorbachev/dev/cross-repo-papers/.cache/curation/vla-recovery-20260907/papers/2609.04277v1.txt); SHA-256 `7e99708256c608dc1c69f1c41fb93fbe3499835c25ef476aa84c067f04ba0e0b`.
- Official arXiv metadata and DataCite DOI metadata agree on title, author order, year and arXiv landing page. The DOI is a repository identifier, not evidence of peer-reviewed publication.
- DOI and arXiv are one study, not two literature votes.
- Full v1 text, decisive tables, conditions, comparator limits and claim boundaries inspected. Numerical results are author-reported, not independently reproduced by us.
