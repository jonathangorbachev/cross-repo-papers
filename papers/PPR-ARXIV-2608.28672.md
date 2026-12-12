---
type: paper
provenance: external-literature
paper_id: PPR-ARXIV-2608.28672
title: "FrameScope: Temporal Data Valuation for Stream Active Learning in Autonomous Vehicle Systems"
authors: ["Yuheng Zhu", "Man-Ki Yoon"]
year: 2026
doi: null
arxiv: "2608.28672v1"
url: "https://arxiv.org/abs/2608.28672v1"
latest_url: "https://arxiv.org/abs/2608.28672"
identity_status: verified-arxiv-doi-alias-unresolved-year-conflict
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.CV", "cs.LG"]
primary_category: "cs.CV"
source_paths: ["https://export.arxiv.org/api/query?id_list=2608.28672", "https://arxiv.org/abs/2608.28672v1"]
extraction_status: metadata-and-abstract-verified-full-text-not-read
digest_status: promote
digest_lane: "datapoint valuation / stream active learning"
local_candidate_registry: absent
metadata_verified_on: 2026-09-01
created_from_corpus: corpus-7ca780b83ff718e813410163
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260901]]"
doi_candidate: "10.1145/3769102.3770611"
tags: [paper, external-literature, arxiv-digest]
---

# FrameScope: Temporal Data Valuation for Stream Active Learning in Autonomous Vehicle Systems

> **Verification boundary:** arXiv identity, version, authors, categories, and abstract were checked through the official API. The full paper, tables, figures, methods, and reported results have not been independently extracted.

## Contribution

### Author-reported abstract

> Autonomous vehicles operate in dynamic, ever-changing environments where new scenarios and edge cases constantly emerge. As a result, static learning models are inadequate for ensuring safe and reliable operation. Continuous learning is essential for adapting to these evolving conditions and maintaining robust performance across diverse real-world settings. However, autonomous vehicles generate massive streams of visual data during operation, and existing continuous learning approaches typically rely on heuristic sampling methods that fail to capture temporal dynamics, often overlooking critical learning opportunities or selecting redundant frames. In this paper, we introduce FrameScope, a temporal data valuation framework for continuous learning in autonomous vehicles. FrameScope extends neural tangent kernel theory to temporal domains, enabling principled valuation of streaming visual data. Unlike cloud-centric methods that transmit all video data for processing, our approach performs principled, local frame selection on the vehicle and queries a cloud-based oracle model only for labels of those high-value frames. Extensive experiments across multiple domain shifts show that FrameScope consistently outperforms existing methods, achieving higher sample efficiency and significantly reducing catastrophic forgetting in autonomous vehicle perception. By valuing data on the vehicle and querying only labels for selected frames, FrameScope reduces bandwidth requirements, enabling scalable operation with a lightweight cloud labeling service.

## Digest classification

- Digest role: **promote**
- Lane: **datapoint valuation / stream active learning**
- Local identifier ledger: **absent** at `corpus-7ca780b83ff718e813410163`

## Digest-provided relevance

The following interpretation came from the user-supplied Sep 1 digest; it is not a verified quotation or full-text finding.

**Why it matters:** Extends NTK-style valuation to streaming visual data and selects high-value local frames before querying a cloud oracle.

**9D read:** Direct temporal-valuation hit with bandwidth constraints and forgetting concerns, but not per-robot-episode closed-loop value.

**Caveat:** Autonomous-vehicle perception rather than manipulation return; DOI alias has a year mismatch and remains unresolved.

## System and setting

Not independently extracted beyond the arXiv abstract.

## Empirical findings

No atomic external claim note has been created. Any numerical or causal statement in the digest remains ineligible for synthesis until checked against the versioned paper.

## Methods and controls

Pending full-text extraction.

## Boundary conditions

Autonomous-vehicle perception rather than manipulation return; DOI alias has a year mismatch and remains unresolved.

## Limitations

This record verifies identity and preserves a triage interpretation; it does not verify empirical effect sizes, comparator fidelity, uncertainty, or independence.

## Identity boundary

The arXiv API reports DOI `10.1145/3769102.3770611`. Crossref matches the title and authors but reports publication year 2025 while arXiv reports 2026. The DOI is therefore retained as an unresolved alias candidate and is not used as the canonical ID.

## Exact source locations

- Versioned abstract: https://arxiv.org/abs/2608.28672v1
- PDF: https://arxiv.org/pdf/2608.28672v1
- API metadata/abstract: https://export.arxiv.org/api/query?id_list=2608.28672
- Published: `2026-08-24T21:26:23Z`; updated: `2026-08-24T21:26:23Z`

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
