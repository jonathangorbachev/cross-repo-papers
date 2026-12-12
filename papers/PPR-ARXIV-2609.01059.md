---
type: paper
provenance: external-literature
paper_id: PPR-ARXIV-2609.01059
title: "Dyn-3D: Unveiling and Resolving Ego-Motion Ambiguity in Vision-Language Models"
authors: ["Jiayu Ding", "Zhuodong Liu", "Lei Zhang", "Manyu Xiong", "Hongbo Jin", "Haoran Tang", "Hongbo Zhang", "Changen Zhu", "Wenbo Xing"]
year: 2026
doi: null
arxiv: "2609.01059v1"
url: "https://arxiv.org/abs/2609.01059v1"
latest_url: "https://arxiv.org/abs/2609.01059"
identity_status: verified-arxiv
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.CV"]
primary_category: "cs.CV"
source_paths: ["https://export.arxiv.org/api/query?id_list=2609.01059", "https://arxiv.org/abs/2609.01059v1"]
extraction_status: metadata-and-abstract-verified-full-text-not-read
digest_status: watch
digest_label: "Dyn-3D"
digest_lane: "counterfactual 3D / intervention audit"
local_candidate_registry: absent
metadata_verified_on: 2026-09-02
created_from_corpus: corpus-7ca780b83ff718e813410163
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260902]]"
tags: [paper, external-literature, arxiv-digest]
---

# Dyn-3D: Unveiling and Resolving Ego-Motion Ambiguity in Vision-Language Models

> **Verification boundary:** arXiv identity, version, authors, categories, and abstract were checked through the official API. The full paper, tables, figures, methods, and reported results have not been independently extracted.

## Contribution

### Author-reported abstract

> As Vision-Language Models (VLMs) tackle dynamic 3D spatial reasoning, ego-motion perception becomes essential to resolve monocular scale ambiguity. However, current models often overfit to smooth trajectory priors rather than genuinely understanding physical motion. Consequently, their spatial reasoning degrades severely under large displacements, a phenomenon we term Kinematic Collapse. This failure stems from spurious visual-motion correlations in natural videos and a lack of explicit physical supervision. To evaluate this, we introduce Dyn-3D, a benchmark using counterfactual 3D rendering to rigorously decouple visual changes from true kinematic properties. Furthermore, we propose the TempoVista framework, featuring the Kinematic-GSPO algorithm. By embedding metric physical ground truth into policy optimization, TempoVista explicitly grounds visual representations in 3D space. Experiments demonstrate that our approach significantly improves both motion estimation and robust spatial reasoning by utilizing camera dynamics as an effective geometric calibration signal.

## Digest classification

- Digest label: **Dyn-3D**
- Digest role: **watch**
- Lane: **counterfactual 3D / intervention audit**
- Local identifier ledger: **absent** at `corpus-7ca780b83ff718e813410163`

## Digest-provided relevance

The following interpretation came from the user-supplied Sep 2 digest; it is not a verified quotation or full-text finding.

**Why watch:** Provides a counterfactual 3D-rendering benchmark for ego-motion ambiguity and a useful intervention-audit pattern.

**Caveat:** Abstract-level metadata only; full text has not been independently extracted or replicated.

## System and setting

Not independently extracted beyond the arXiv abstract.

## Empirical findings

No atomic external claim note has been created. Numerical, causal, or comparative statements from the digest remain ineligible for synthesis until checked against the versioned paper.

## Methods and controls

Pending full-text extraction.

## Boundary conditions

Abstract-level metadata only; full text has not been independently extracted or replicated.

## Limitations

This record verifies identity and preserves a triage interpretation; it does not verify empirical effect sizes, comparator fidelity, uncertainty, or independence.

## Exact source locations

- Versioned abstract: https://arxiv.org/abs/2609.01059v1
- PDF: https://arxiv.org/pdf/2609.01059v1
- API metadata/abstract: https://export.arxiv.org/api/query?id_list=2609.01059
- Published: `2026-09-01T10:54:27Z`; updated: `2026-09-01T10:54:27Z`

## Related work

- [[SYN-ALL-TOPICS-ARXIV-DIGEST-20260902|All-Topics arXiv Digest for 9D Lanes, 2026-09-02]]

## Extraction audit

- [x] Metadata verified against the arXiv source
- [x] Versioned arXiv identity recorded
- [x] Author abstract copied from the API
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
