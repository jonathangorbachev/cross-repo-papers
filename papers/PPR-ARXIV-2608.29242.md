---
type: paper
provenance: external-literature
paper_id: PPR-ARXIV-2608.29242
title: "AnyWorld: Factorized Egocentric World Models for Cross-Embodiment Generalization"
authors: ["Cheng Chen", "Jerry Bai", "Jiacheng Wei", "Boyu Chen", "Xiaoji Zheng", "Fan Wu", "Minghao Yang", "Tianrun Chen", "Ruibo Li", "Xiaoyu Yue", "Xiaoyang Guo", "Yixiao Ge", "Guosheng Lin", "Fayao Liu"]
year: 2026
doi: null
arxiv: "2608.29242v2"
url: "https://arxiv.org/abs/2608.29242v2"
latest_url: "https://arxiv.org/abs/2608.29242"
identity_status: verified-arxiv
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.RO"]
primary_category: "cs.RO"
source_paths: ["https://export.arxiv.org/api/query?id_list=2608.29242", "https://arxiv.org/abs/2608.29242v2"]
extraction_status: metadata-and-abstract-verified-full-text-not-read
digest_status: promote
digest_lane: "data generation / cross-embodiment"
local_candidate_registry: absent
metadata_verified_on: 2026-09-01
created_from_corpus: corpus-7ca780b83ff718e813410163
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260901]]"
tags: [paper, external-literature, arxiv-digest]
---

# AnyWorld: Factorized Egocentric World Models for Cross-Embodiment Generalization

> **Verification boundary:** arXiv identity, version, authors, categories, and abstract were checked through the official API. The full paper, tables, figures, methods, and reported results have not been independently extracted.

## Contribution

### Author-reported abstract

> Collecting contact-rich robot experiences at scale remains a major bottleneck for generalizable manipulation. Beyond data quantity, robot learning also requires diverse experiences across embodiments, viewpoints, and scenes. Human egocentric videos provide abundant physical interactions, but each video captures only a narrow slice of experience under a single body, camera trajectory, and environment. We propose AnyWorld, a cross-embodiment world modeling framework that expands a single human interaction into diverse robot-native rollouts without paired human-robot demonstrations. Our model factorizes an interaction into action, camera, and embodiment: action controls capture the motion structure, camera controls specify viewpoint evolution, and the target embodiment context defines the acting body and its interaction geometry. This formulation enables independent recomposition of embodiment, viewpoint, and scene factors, allowing a single model to generate many robot-domain experiences while preserving the underlying dynamics and object interactions. We train the model with large-scale human interaction pretraining followed by mixed-embodiment fine-tuning. Experiments show that our model supports controllable recomposition across embodiments, viewpoints, and scenes, and we further demonstrate that the generated data can improve manipulation performance on the RoboCasa GR1 tabletop benchmark and a real IRON humanoid robot. Beyond aggregate gains, we test whether unpaired human experience can be recomposed into robot-native video-action pairs that target a policy gap. Controlled IRON interventions correct a spurious completion prior and establish language-grounded spatial target selection; an action-only counterfactual intervention fails to learn the latter reliably, showing that both action calibration and visual recomposition are necessary.

## Digest classification

- Digest role: **promote**
- Lane: **data generation / cross-embodiment**
- Local identifier ledger: **absent** at `corpus-7ca780b83ff718e813410163`

## Digest-provided relevance

The following interpretation came from the user-supplied Sep 1 digest; it is not a verified quotation or full-text finding.

**Why it matters:** Claims generated data improves RoboCasa GR1 and real IRON humanoid manipulation, with interventions on action calibration and visual recomposition.

**9D read:** Treat synthetic-data usefulness as factor-conditional rather than a function of volume alone.

**Caveat:** Needs full-paper reading before generated-data gains are treated as robust.

## System and setting

Not independently extracted beyond the arXiv abstract.

## Empirical findings

No atomic external claim note has been created. Any numerical or causal statement in the digest remains ineligible for synthesis until checked against the versioned paper.

## Methods and controls

Pending full-text extraction.

## Boundary conditions

Needs full-paper reading before generated-data gains are treated as robust.

## Limitations

This record verifies identity and preserves a triage interpretation; it does not verify empirical effect sizes, comparator fidelity, uncertainty, or independence.

## Exact source locations

- Versioned abstract: https://arxiv.org/abs/2608.29242v2
- PDF: https://arxiv.org/pdf/2608.29242v2
- API metadata/abstract: https://export.arxiv.org/api/query?id_list=2608.29242
- Published: `2026-08-29T12:55:15Z`; updated: `2026-09-01T11:29:01Z`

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
