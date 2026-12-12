---
type: paper
provenance: external-literature
paper_id: PPR-ARXIV-2609.00161
title: "IMPACT: Attention Is the Interaction Map for Scalable Interaction-Aware World Model Training"
authors: ["Rongze Tang", "Jianjie Fang", "Zhaolu Wang", "Ziyou Wang", "Xvyuan Liu", "Haisheng Su", "Xin Zhang", "Wei Wu", "Chen Gao", "Yong Li", "Zhibo Chen"]
year: 2026
doi: null
arxiv: "2609.00161v1"
url: "https://arxiv.org/abs/2609.00161v1"
latest_url: "https://arxiv.org/abs/2609.00161"
identity_status: verified-arxiv
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.AI", "cs.RO"]
primary_category: "cs.AI"
source_paths: ["https://export.arxiv.org/api/query?id_list=2609.00161", "https://arxiv.org/abs/2609.00161v1"]
extraction_status: metadata-and-abstract-verified-full-text-not-read
digest_status: watch
digest_label: "IMPACT"
digest_lane: "world-action models / interaction maps"
local_candidate_registry: absent
metadata_verified_on: 2026-09-02
created_from_corpus: corpus-7ca780b83ff718e813410163
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260902]]"
tags: [paper, external-literature, arxiv-digest]
---

# IMPACT: Attention Is the Interaction Map for Scalable Interaction-Aware World Model Training

> **Verification boundary:** arXiv identity, version, authors, categories, and abstract were checked through the official API. The full paper, tables, figures, methods, and reported results have not been independently extracted.

## Contribution

### Author-reported abstract

> World models have made remarkable progress in action-conditioned future prediction for embodied agents, yet still struggle to model physically plausible interactions. Existing approaches address this limitation by constraining the generation process with external representations encoding motion, geometry, or semantics. Obtaining these spatiotemporally dense representations typically requires auxiliary estimators or manual annotations, limiting training scalability. We instead revisit the training objective and identify a supervision-allocation mismatch under the globally averaged mean squared error (MSE) denoising objective: prevalent static content dominates the optimization signal, leaving sparse dynamic-object regions critical to interaction generation disproportionately under-supervised. Motivated by this observation, we introduce IMPACT, a scalable Interaction-aware Model training framework with Prior-guided Attention Calibration and Targeting. IMPACT uses cross-attention associated with manipulated-object tokens as an internal spatiotemporal prior for action-conditioned changes. It samples candidate regions from this prior, calibrates them with detached local prediction errors to construct an interaction map, and uses the map to reweight denoising supervision, requiring neither external representations nor inference-time modifications. Extensive experiments on robot-arm and human-hand manipulation, spanning diverse control modalities and DiT backbones, show that IMPACT consistently outperforms the corresponding MSE-trained baselines, improving interaction fidelity, physical plausibility, and visual quality.

## Digest classification

- Digest label: **IMPACT**
- Digest role: **watch**
- Lane: **world-action models / interaction maps**
- Local identifier ledger: **absent** at `corpus-7ca780b83ff718e813410163`

## Digest-provided relevance

The following interpretation came from the user-supplied Sep 2 digest; it is not a verified quotation or full-text finding.

**Why watch:** Uses attention as an interaction map for WAM training on robot-arm and human-hand manipulation; promising but not a value score.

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

- Versioned abstract: https://arxiv.org/abs/2609.00161v1
- PDF: https://arxiv.org/pdf/2609.00161v1
- API metadata/abstract: https://export.arxiv.org/api/query?id_list=2609.00161
- Published: `2026-08-31T18:00:36Z`; updated: `2026-08-31T18:00:36Z`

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
