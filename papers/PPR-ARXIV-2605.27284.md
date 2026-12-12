---
type: paper
provenance: external-literature
paper_id: PPR-ARXIV-2605.27284
title: "FineVLA: Fine-Grained Instruction Alignment for Steerable Vision-Language-Action Policies"
authors: ["Xintong Hu", "Xuhong Huang", "Jinyu Zhang", "Yutong Yao", "Yuchong Sun", "Qiuyue Wang", "Mingsheng Li", "Sicheng Xie", "Yitao Liu", "Junhao Chen", "Yixuan Chen", "Yingming Zheng", "Shuai Bai", "Tao Yu"]
year: 2026
doi: null
arxiv: "2605.27284v3"
url: "https://arxiv.org/abs/2605.27284v3"
latest_url: "https://arxiv.org/abs/2605.27284"
identity_status: verified-arxiv
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.RO", "cs.AI"]
primary_category: "cs.RO"
source_paths: ["https://export.arxiv.org/api/query?id_list=2605.27284", "https://arxiv.org/abs/2605.27284v3"]
extraction_status: metadata-and-abstract-verified-full-text-not-read
digest_status: replacement-carry-forward
digest_lane: "replacement carry-forward / fine-grained VLA alignment"
digest_replacement: true
local_candidate_registry: absent
metadata_verified_on: 2026-09-03
created_from_corpus: corpus-7ca780b83ff718e813410163
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260903]]"
tags: [paper, external-literature, arxiv-digest]
---

# FineVLA: Fine-Grained Instruction Alignment for Steerable Vision-Language-Action Policies

> **Verification boundary:** arXiv identity, current version, authors, categories, and abstract were checked through the official API. The full paper, tables, figures, methods, and reported results have not been independently extracted.

## Contribution

### Author-reported abstract

> Vision-Language-Action (VLA) models are increasingly expected to not only complete robot tasks, but also follow human instructions about how those tasks should be executed. However, existing robot datasets usually pair trajectories with coarse goal-level language, leaving execution-critical details such as active arm, approach direction, and contact region unspecified. This limits steerable policy learning and robotic video understanding. We introduce FineVLA, an open framework for action-aligned fine-grained VLA supervision. The framework includes: (1) a data construction tool that unifies 972,247 trajectories across 85K tasks from 10 open-source robot datasets and builds FineVLA-Data, a human-verified dataset of 47,159 fine-grained trajectories; (2) a held-out benchmark with 500 videos, 11,631 atomic facts, and 1,030 VQA questions; (3) a robotics-specialized VLM annotator for scalable fine-grained annotation; and (4) a steerable VLA policy trained with controlled mixtures of fine-grained and raw goal-level instructions. Our experiments yield three findings. First, fine-grained supervision does not sacrifice goal-level success: FG-only improves over Raw-only by +1.4 to +8.1 success-rate points across settings. Second, fine-grained and raw instructions are complementary, following a consistent inverted-U trend peaking at FG:Raw = 1:2 to 1:1. The best mixed setting reaches 86.8%/82.5% in RoboTwin simulation and 62.7/100 in real-world dual-arm manipulation (vs. 49.9 Raw-only). Third, fine-grained supervision improves steerable control: the largest real-world gains appear on pose (+23), color (+18), and approach direction (+18)--factors where goal-level instructions provide no guidance. Overall, fine-grained language should augment goal-level instructions: specifying how to execute alongside what to achieve. Project page: https://finevla.xlang.ai/

## Digest classification

- Digest role: **replacement-carry-forward**
- Lane: **replacement carry-forward / fine-grained VLA alignment**
- Digest-reported replacement: **yes**
- Local identifier ledger at `corpus-7ca780b83ff718e813410163`: **absent**

## Digest-provided relevance

The interpretation below comes from the user-supplied Sep 3 digest or, for title-only replacement rows, its replacement caveat. It is not a verified quotation or full-text finding.

**Why it matters:** Listed in the digest replacement caveat; current official identity is v3.

**9D read:** Retained as an updated fine-grained instruction-alignment candidate.

**Caveat:** No separate Sep 3 table assessment was supplied.

## System and setting

Not independently extracted beyond the official arXiv abstract.

## Empirical findings

No atomic external claim note has been created. Numerical, causal, or comparative statements from the digest remain ineligible for load-bearing synthesis until checked against the immutable full text.

## Methods and controls

Pending full-text extraction.

## Boundary conditions

No separate Sep 3 table assessment was supplied.

## Limitations

This record verifies identity and preserves a triage interpretation; it does not verify empirical effect sizes, comparator fidelity, uncertainty, scientific independence, or relevance outside the stated lane.

## Exact source locations

- Versioned abstract: https://arxiv.org/abs/2605.27284v3
- PDF: https://arxiv.org/pdf/2605.27284v3
- API metadata/abstract: https://export.arxiv.org/api/query?id_list=2605.27284
- Published: `2026-05-26T17:01:10Z`; updated: `2026-09-02T11:34:07Z`

## Related work

- [[SYN-ALL-TOPICS-ARXIV-DIGEST-20260903|All-Topics arXiv Digest for 9D Lanes, 2026-09-03]]

## Extraction audit

- [x] Metadata verified against the official arXiv API
- [x] Versioned arXiv identity recorded
- [x] Author abstract copied from the API
- [x] Digest role and caveat preserved
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
