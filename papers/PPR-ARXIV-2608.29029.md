---
type: paper
provenance: external-literature
paper_id: PPR-ARXIV-2608.29029
title: "Flow-JEPA: Flow Matching for Robust Latent Dynamics in JEPA World Models"
authors: ["Yanchen Huo", "Ziying Song", "Yadan Luo"]
year: 2026
doi: null
arxiv: "2608.29029v1"
url: "https://arxiv.org/abs/2608.29029v1"
latest_url: "https://arxiv.org/abs/2608.29029"
identity_status: verified-arxiv
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.LG", "cs.AI"]
primary_category: "cs.LG"
source_paths: ["https://export.arxiv.org/api/query?id_list=2608.29029", "https://arxiv.org/abs/2608.29029v1"]
extraction_status: metadata-and-abstract-verified-full-text-not-read
digest_status: watch
digest_lane: "JEPA world models"
local_candidate_registry: absent
metadata_verified_on: 2026-09-01
created_from_corpus: corpus-7ca780b83ff718e813410163
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260901]]"
tags: [paper, external-literature, arxiv-digest]
---

# Flow-JEPA: Flow Matching for Robust Latent Dynamics in JEPA World Models

> **Verification boundary:** arXiv identity, version, authors, categories, and abstract were checked through the official API. The full paper, tables, figures, methods, and reported results have not been independently extracted.

## Contribution

### Author-reported abstract

> Joint-Embedding Predictive Architectures (JEPAs) have shown strong potential for learning compact predictive representations, and LeWorldModel (LeWM) extends this paradigm to reconstruction-free latent world modeling from pixels. However, its deterministic autoregressive predictor generates future states through repeated one-step transitions, which can accumulate errors and remain sensitive to task-irrelevant visual perturbations. In this work, we propose Flow-JEPA (F-JEPA), a conditional flow matching dynamics model that jointly generates a sequence of future latent states conditioned on the current observation and actions. A Gaussian distribution serves as the flow source, exposing the vector field to perturbed latent trajectories as it learns to transport them toward clean future representations. This formulation retains the reconstruction-free JEPA framework while replacing point-wise transition regression with stochastic trajectory-level prediction. F-JEPA raises mean success from $86\%$ to $92\%$ under clean observations and from $67\%$ to $86\%$ under noisy conditions, suggesting that conditional flow matching provides a promising alternative to deterministic autoregressive dynamics in JEPA world models.

## Digest classification

- Digest role: **watch**
- Lane: **JEPA world models**
- Local identifier ledger: **absent** at `corpus-7ca780b83ff718e813410163`

## Digest-provided relevance

The following interpretation came from the user-supplied Sep 1 digest; it is not a verified quotation or full-text finding.

**Why it matters:** Replaces deterministic one-step latent prediction with flow-matching trajectory prediction and reports clean/noisy improvements.

**9D read:** Relevant world-action baseline for HFN/JEPA comparisons.

**Caveat:** Not valuation.

## System and setting

Not independently extracted beyond the arXiv abstract.

## Empirical findings

No atomic external claim note has been created. Any numerical or causal statement in the digest remains ineligible for synthesis until checked against the versioned paper.

## Methods and controls

Pending full-text extraction.

## Boundary conditions

Not valuation.

## Limitations

This record verifies identity and preserves a triage interpretation; it does not verify empirical effect sizes, comparator fidelity, uncertainty, or independence.

## Exact source locations

- Versioned abstract: https://arxiv.org/abs/2608.29029v1
- PDF: https://arxiv.org/pdf/2608.29029v1
- API metadata/abstract: https://export.arxiv.org/api/query?id_list=2608.29029
- Published: `2026-08-29T03:40:06Z`; updated: `2026-08-29T03:40:06Z`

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
