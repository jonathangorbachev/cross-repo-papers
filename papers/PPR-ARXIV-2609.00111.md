---
type: paper
provenance: external-literature
paper_id: PPR-ARXIV-2609.00111
title: "Qwen-Drive-1.0: An Initial Step towards a Vision-Language Foundation Model for Autonomous Driving"
authors: ["Xin Zhou", "Zongchuang Zhao", "Zhibo Yang", "Mingsheng Li", "Humen Zhong", "Shuai Bai", "Du Chu", "Ruizhe Chen", "Zhaohai Li", "Jun Tang", "Qiuyue Wang", "Mingkun Yang", "Jiazhao Zhang", "Dayiheng Liu", "Dingkang Liang", "Xiang Bai"]
year: 2026
doi: null
arxiv: "2609.00111v1"
url: "https://arxiv.org/abs/2609.00111v1"
latest_url: "https://arxiv.org/abs/2609.00111"
identity_status: verified-arxiv
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.CV"]
primary_category: "cs.CV"
source_paths: ["https://export.arxiv.org/api/query?id_list=2609.00111", "https://arxiv.org/abs/2609.00111v1"]
extraction_status: metadata-and-abstract-verified-full-text-not-read
digest_status: watch
digest_label: "Qwen-Drive-1.0"
digest_lane: "driving VLM / 3D representation probing"
local_candidate_registry: absent
metadata_verified_on: 2026-09-02
created_from_corpus: corpus-7ca780b83ff718e813410163
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260902]]"
tags: [paper, external-literature, arxiv-digest]
---

# Qwen-Drive-1.0: An Initial Step towards a Vision-Language Foundation Model for Autonomous Driving

> **Verification boundary:** arXiv identity, version, authors, categories, and abstract were checked through the official API. The full paper, tables, figures, methods, and reported results have not been independently extracted.

## Contribution

### Author-reported abstract

> We present Qwen-Drive-1.0, an initial step towards a vision-language foundation model for autonomous driving. Qwen-Drive-1.0 retains the architecture of the pretrained vision-language model (VLM) and integrates 3D perception, visual question answering, and motion planning within a unified framework. An external bird's-eye-view (BEV) perception head jointly performs 3D object detection, semantic occupancy prediction, and BEV map segmentation. It serves as a probe of the 3D information accessible from the shared representations and provides an explicit, inspectable interface to 3D scene structure. A Planning Expert conditions on shared VLM representations to generate future ego trajectories. A staged training recipe combines driving supervision with general-purpose vision-language data to acquire driving-specific competence while helping preserve broad visual understanding and instruction-following capabilities. Experiments demonstrate strong 3D perception and driving scene understanding while largely preserving general vision-language capability. Comprehensive evaluations across open-loop, pseudo-closed-loop, and closed-loop settings further show highly competitive motion-planning performance.

## Digest classification

- Digest label: **Qwen-Drive-1.0**
- Digest role: **watch**
- Lane: **driving VLM / 3D representation probing**
- Local identifier ledger: **absent** at `corpus-7ca780b83ff718e813410163`

## Digest-provided relevance

The following interpretation came from the user-supplied Sep 2 digest; it is not a verified quotation or full-text finding.

**Why watch:** Adds an inspectable 3D BEV probe in a driving VLM and is relevant to representation/interface audits.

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

- Versioned abstract: https://arxiv.org/abs/2609.00111v1
- PDF: https://arxiv.org/pdf/2609.00111v1
- API metadata/abstract: https://export.arxiv.org/api/query?id_list=2609.00111
- Published: `2026-08-31T17:59:54Z`; updated: `2026-08-31T17:59:54Z`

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
