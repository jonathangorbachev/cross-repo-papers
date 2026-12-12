---
type: "paper"
provenance: "external-literature"
paper_id: "PPR-DOI-CFEDB286429FF8CF"
title: "LIBERO-RECOVER: Beyond Task Success Towards Failure Recovery in Robotic Manipulation Models"
aliases: ["LIBERO-RECOVER: Beyond Task Success Towards Failure Recovery in Robotic Manipulation Models", "2609.05178", "arXiv:2609.05178"]
authors: ["Lin Liu", "Zhicheng Bao", "Lu Zhang", "Ziying Song", "Wu Yang", "Shuai Tao", "Wulong Liu", "Huchuan Lu"]
year: 2026
doi: "10.48550/arxiv.2609.05178"
doi_kind: "arxiv-repository-doi-not-journal-publication"
arxiv: "2609.05178v1"
url: "https://arxiv.org/abs/2609.05178v1"
provided_pdf_url: "https://arxiv.org/pdf/2609.05178"
identity_status: "verified-arxiv-api-and-datacite"
publication_status: "arxiv-preprint; no venue status in official metadata"
source_paths: ["https://arxiv.org/pdf/2609.05178v1", "https://api.datacite.org/dois/10.48550/arxiv.2609.05178", "/Users/jonathangorbachev/dev/cross-repo-papers/attachments/papers/2609.05178v1.pdf"]
extraction_status: "full-text-audited-v1"
metadata_verified_on: "2026-09-07"
pdf_sha256: "5aa17752c2f5ea62fb3c6596d73c6ec0f7f17d80379d3e2ec78709750feed61d"
extracted_text_sha256: "28bbfcae872e5c40a01b535a0192f2fc4807c038e68518a4c2107e03b54025b8"
created_from_corpus: "corpus-92b04db81c08890e2d3e26df"
independence_group: "liu-bao-zhang-song-yang-tao-liu-lu-libero-recover-2026"
datasets: ["LIBERO-Recover", "LIBERO"]
models: ["pi0", "pi0.5", "OpenVLA", "OpenVLA-OFT", "GR00T", "Wan-Policy", "Cosmos-Policy"]
tasks: ["failure recovery", "recovery evaluation"]
tags: ["paper", "external-literature", "vla", "libero", "recovery", "temporal-context"]
---

# LIBERO-RECOVER: Beyond Task Success Towards Failure Recovery in Robotic Manipulation Models

## Verdict for the current experiment

A relevant **recovery-scenario resource and evaluation lens**, not an implementation of persistent learning across attempts. Keep recovery from a saved failed state distinct from retrying the original task with remembered experience. Neither a benchmark switch nor recovery-policy fine-tuning repairs a missing memory-to-native-action connection.

This updates the earlier repository assessment with full-PDF checks, including an internal scenario-count inconsistency and the recovery-training transfer limitation.

## Contribution and resources

The benchmark distinguishes four recovery levels: Action Retry, Action Adaptation, Object State Recovery, and Environmental Recovery. It evaluates task completion after policy-generated failures rather than only success from standard initial states.

The source release separates scene assets, expert recovery demonstrations, and pre-failure LIBERO-10 history. Those are three different roles: evaluation starting states, corrective supervision, and possible memory content. Complete episode/state/action joins and target-checkpoint compatibility were **not** audited across the downloadable corpus here.

The paper's §3.5 reports **2,178 scenarios from 130 subtasks**. §4.1 reports **3,184 human recovery demonstrations across 413 scenarios**, collected by four teleoperators. These are author-reported inventories, not our verified release census.

## Construction and outcome semantics

- §3.4 uses embodied-policy executions as failure sources rather than manually injected failures in the source collection stage.
- Qwen3.5-27B-Instruct identifies deviation windows and characterizes recovery type/difficulty. Simulator state/object poses are then retrieved at the localized times.
- These model-generated annotations are not automatically human-verified failure explanations, and they are not corrective labels for our new π0.5 episode.
- Recovery Success Rate means completing the original task from a failure scenario. The paper also defines Recovery Degradation and reports difficulty-conditioned results.
- Human recovery demonstrations are used for fine-tuning; §4.1 also says fine-tuned models regenerate failure scenarios. Source-model, scene-bank and split identities require explicit inspection before treating a comparison as a fixed held-out benchmark.

## Results relevant to our question

**Ordinary task success does not guarantee recovery.** Table 2 reports high standard LIBERO performance alongside much lower recovery performance for the listed models. This establishes a distinct evaluation problem, not that persistent memory is necessary to solve it.

**Recovery fine-tuning has a transfer limit.** With mixed original/recovery training, OpenVLA-OFT's reported average recovery success increases from 20.8% to 25.4%, while average ordinary LIBERO success changes from 97.1% to 96.6% (§5, Table 2, PDF p. 10). This is an important reason not to assume that adding recovery demonstrations will make a policy recover from its own errors online. It is not a statistical proof of negative transfer on every task.

**A simple temporal reference matters.** Providing the initial task frame increases OpenVLA-OFT's reported average recovery success from 20.8% to 26.8%; LIBERO-100 changes from 10.3% to 24.7% (Table 3, PDF p. 10). [[CLM-DOI-CFEDB286429FF8CF-INITIAL-FRAME-RECOVERY]] records the bounded comparison. This makes qualified initial-frame/short-history conditioning a serious alternative explanation for a future “memory” gain. It is not a durable write/reset/read test, and the paper does not fully specify all checkpoint/prompt-training details needed to assume exact frozen-interface parity with our system.

## Paper and release limits

1. **Conflicting scenario totals:** §3.5 says 2,178, but Figure 5 displays 2,117. Its displayed suite counts (678, 578, 184, 309, 368) sum to 2,117. Do not silently choose one as the verified total.
2. **Source-generator count ambiguity:** §3.4 lists six model families, whereas §3.5 says failures are generated by three models. Per-scenario provenance must resolve which models populated the evaluated bank.
3. **Four categories versus five suite slices:** LIBERO-100 is discussed through LIBERO-10 and LIBERO-90 slices. Do not count overlapping suite labels as independent datasets.
4. **Release coverage remains open:** the earlier pinned README inventory totaled 880 listed scenes; that was not a census of all downloadable assets. None of these totals establishes complete public availability or source/history/demo linkage.
5. Repeated trials, perturbed versions of one scene and copied task families are not independent scientific replications. No persistent-memory causal inference follows from the taxonomy level alone.

## Pinned evaluator integration cautions

The earlier source inspection is pinned to repository commit `4027d2bb4bef3902575d53fad1cfa399bbb580bb`:

- The custom-scene evaluator has a 520-policy-step cap, open/closed gripper trial groups, XY object perturbations and gripper-settling steps. These differ from our retained 220-action LIBERO-PRO fixture and must not be compared as if they were the same experiment.
- It obtains `obs` before gripper settling and does not explicitly refresh it before the first default policy call. This is a reset/observation qualification concern, not evidence that all published results are invalid.
- Its generic image/language client does not establish compatibility with our pinned OpenPI proprioception and explicit-noise interface.

Source: [pinned evaluator](https://github.com/liulin815/LIBERO-Recovery/blob/4027d2bb4bef3902575d53fad1cfa399bbb580bb/examples/LIBERO/eval_files/eval_libero_custom_scene.py). No modified evaluator or new run is proposed or authorized by this note.

## Exact source locations

- Recovery definitions/taxonomy: §3, PDF pp. 3–5.
- Source collection, localization and characterization: §3.4, PDF p. 6.
- Conflicting inventories: §3.5 and Figure 5, PDF p. 6.
- Human recovery dataset and metrics: §4, PDF p. 7.
- Main benchmark comparison: Table 1, PDF p. 8.
- Recovery-data transfer and initial-frame comparisons: Table 2/3 and Key Findings 6/7, PDF p. 10.

## Cross-reference

[[SYN-VLA-FAILURE-GROUNDING-RECOVERY-MEMORY-20260907]] maps scenario recovery to the current full-memory claim. [[PPR-DOI-276FDE459BEBE39C|FailureSpot]] addresses failure timing; [[PPR-DOI-374B3B97ACD4E46B|What Matters, When?]] addresses phase/state-dependent referent selection.

Project: https://liulin815.github.io/LIBERO-Recovery/  
Code: https://github.com/liulin815/LIBERO-Recovery

## Source custody and extraction audit

- [Versioned primary PDF](https://arxiv.org/pdf/2609.05178v1); [local offline PDF](file:///Users/jonathangorbachev/dev/cross-repo-papers/attachments/papers/2609.05178v1.pdf).
- PDF SHA-256: `5aa17752c2f5ea62fb3c6596d73c6ec0f7f17d80379d3e2ec78709750feed61d`.
- [Extracted complete text](file:///Users/jonathangorbachev/dev/cross-repo-papers/.cache/curation/vla-recovery-20260907/papers/2609.05178v1.txt); SHA-256 `28bbfcae872e5c40a01b535a0192f2fc4807c038e68518a4c2107e03b54025b8`.
- Official arXiv metadata and DataCite DOI metadata agree on title, author order, year and arXiv landing page. The DOI is a repository identifier, not evidence of peer-reviewed publication.
- DOI and arXiv are one study, not two literature votes.
- Full v1 text, decisive tables, conditions, comparator limits and claim boundaries inspected. Numerical results are author-reported, not independently reproduced by us.
