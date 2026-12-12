---
type: paper
provenance: external-literature
paper_id: PPR-ARXIV-2609.01081
title: "StateSwap: Probing Support-Elimination Hidden States in Multiple-Choice Questions"
authors: ["Chao Gao", "Haijiang Liu", "Qiyuan Li", "Caicai Guo", "Frank van Harmelen", "Jinguang Gu"]
year: 2026
doi: null
arxiv: "2609.01081v1"
url: "https://arxiv.org/abs/2609.01081v1"
latest_url: "https://arxiv.org/abs/2609.01081"
identity_status: verified-arxiv
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.CL", "cs.AI"]
primary_category: "cs.CL"
source_paths: ["https://export.arxiv.org/api/query?id_list=2609.01081", "https://arxiv.org/abs/2609.01081v1"]
extraction_status: metadata-and-abstract-verified-full-text-not-read
digest_status: watch
digest_label: "StateSwap"
digest_lane: "mechanistic intervention interface"
local_candidate_registry: absent
metadata_verified_on: 2026-09-02
created_from_corpus: corpus-7ca780b83ff718e813410163
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260902]]"
tags: [paper, external-literature, arxiv-digest]
---

# StateSwap: Probing Support-Elimination Hidden States in Multiple-Choice Questions

> **Verification boundary:** arXiv identity, version, authors, categories, and abstract were checked through the official API. The full paper, tables, figures, methods, and reported results have not been independently extracted.

## Contribution

### Author-reported abstract

> Large language models often answer the same multiple-choice question inconsistently when it is posed under support-oriented and elimination-oriented framings. We investigate whether these discrepancies arise from different internal representations induced by the two framings. We introduce a dual-framing protocol with minimally varied prompts that use either support- or elimination-oriented framing while keeping the evaluation target fixed. To probe the internal computation, we append an untrained special token, [STATE], and treat its residual-stream activation as an intervention interface. Across both models, the two framings induce separable [STATE] activations concentrated in intermediate layers. Swapping these activations between paired prompts systematically changes predictions and improves cross-framing agreement, providing intervention-based evidence that the activations are behaviorally relevant. Beyond instance-level substitution, mean-difference steering directions derived from the dual-framing contrast exhibit more bounded layer-wise responses than matched contrastive activation addition directions under the evaluated protocol.

## Digest classification

- Digest label: **StateSwap**
- Digest role: **watch**
- Lane: **mechanistic intervention interface**
- Local identifier ledger: **absent** at `corpus-7ca780b83ff718e813410163`

## Digest-provided relevance

The following interpretation came from the user-supplied Sep 2 digest; it is not a verified quotation or full-text finding.

**Why watch:** Uses special-token hidden-state interventions for support elimination; retain as a mechanistic-intervention interface watch item.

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

- Versioned abstract: https://arxiv.org/abs/2609.01081v1
- PDF: https://arxiv.org/pdf/2609.01081v1
- API metadata/abstract: https://export.arxiv.org/api/query?id_list=2609.01081
- Published: `2026-09-01T11:13:26Z`; updated: `2026-09-01T11:13:26Z`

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
