---
type: paper
provenance: external-literature
paper_id: PPR-ARXIV-2608.28718
title: "RoboPhys-3D: A Comprehensive Embodied World Model Evaluation via 3D Reconstruction"
authors: ["Tianyi Wang", "Jiazhou Chen", "Yiming Xu", "Xiangyu Li", "Tianyi Zeng", "Chih-Hsien Chou", "Ning Lu", "Liang Peng", "Junfeng Jiao", "Christian Claudel"]
year: 2026
doi: null
arxiv: "2608.28718v1"
url: "https://arxiv.org/abs/2608.28718v1"
latest_url: "https://arxiv.org/abs/2608.28718"
identity_status: verified-arxiv
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.RO", "cs.AI", "cs.CV", "cs.ET", "eess.SY"]
primary_category: "cs.RO"
source_paths: ["https://export.arxiv.org/api/query?id_list=2608.28718", "https://arxiv.org/abs/2608.28718v1"]
extraction_status: metadata-and-abstract-verified-full-text-not-read
digest_status: promote
digest_lane: "embodied world-model benchmark"
local_candidate_registry: absent
metadata_verified_on: 2026-09-01
created_from_corpus: corpus-7ca780b83ff718e813410163
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260901]]"
tags: [paper, external-literature, arxiv-digest]
---

# RoboPhys-3D: A Comprehensive Embodied World Model Evaluation via 3D Reconstruction

> **Verification boundary:** arXiv identity, version, authors, categories, and abstract were checked through the official API. The full paper, tables, figures, methods, and reported results have not been independently extracted.

## Contribution

### Author-reported abstract

> Video world models increasingly serve as data engines, action planners, and simulators for embodied AI, but conventional embodied world model (EWM) benchmarks lack a unified 3D-grounded protocol for establishing whether generated rollouts preserve the underlying 3D scene state or translate into executable actions. We introduce RoboPhys-3D, a 3D-grounded EWM benchmark built on RoboTwin 2.0, covering 50 manipulation tasks across four regimes, with 5,000 episodes and 25,000 multi-view ground-truth videos. A defining feature of RoboPhys-3D is that generated and ground-truth videos are processed through the same 3D reconstruction pipeline, enabling reconstruction-induced error to be distinguished from generation-induced error. The RoboPhys-3D benchmark organizes 50 complementary metrics into 18 sub-dimensions across four levels: pixel-level fidelity, 3D geometry consistency, state-level understanding, and task-level completeness. We further introduce Average Full Score, a hierarchical score averaging all 50 metrics for comprehensive evaluation, and RoboPhyscore, a compact task-aligned score averaging the metrics most strongly correlated with task success. Among the four representative video world models, Cosmos 3 achieves the highest RoboPhyscore (0.6330, 92.7% of ground truth), while state- and execution-grounded metrics reveal substantial failures that perceptual and vision-language model-based judgments fail to capture. RoboPhyscore further exhibits strong agreement with human evaluation (Pearson r = 0.9761 and Spearman \r{ho} = 0.8962), demonstrating the importance of grounded, execution-aware evaluation for EWM capability.

## Digest classification

- Digest role: **promote**
- Lane: **embodied world-model benchmark**
- Local identifier ledger: **absent** at `corpus-7ca780b83ff718e813410163`

## Digest-provided relevance

The following interpretation came from the user-supplied Sep 1 digest; it is not a verified quotation or full-text finding.

**Why it matters:** The digest reports 50 manipulation tasks, 5,000 episodes, 25,000 multi-view videos, 50 metrics, and high RoboPhyscore agreement with human evaluation.

**9D read:** Benchmark primitive for separating perceptual fidelity, state fidelity, and execution-grounded failure in HFN/WAM audits.

**Caveat:** World-model evaluation, not data valuation; counts and correlations require full-text checking.

## System and setting

Not independently extracted beyond the arXiv abstract.

## Empirical findings

No atomic external claim note has been created. Any numerical or causal statement in the digest remains ineligible for synthesis until checked against the versioned paper.

## Methods and controls

Pending full-text extraction.

## Boundary conditions

World-model evaluation, not data valuation; counts and correlations require full-text checking.

## Limitations

This record verifies identity and preserves a triage interpretation; it does not verify empirical effect sizes, comparator fidelity, uncertainty, or independence.

## Exact source locations

- Versioned abstract: https://arxiv.org/abs/2608.28718v1
- PDF: https://arxiv.org/pdf/2608.28718v1
- API metadata/abstract: https://export.arxiv.org/api/query?id_list=2608.28718
- Published: `2026-08-28T09:44:13Z`; updated: `2026-08-28T09:44:13Z`

## Related work

- [[SYN-ALL-TOPICS-ARXIV-DIGEST-20260901|All-Topics arXiv Digest for 9D Lanes, 2026-09-01]]

## Extraction audit

- [x] Metadata verified against the arXiv source
- [x] Versioned arXiv identity recorded
- [x] Author abstract copied from the API
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
