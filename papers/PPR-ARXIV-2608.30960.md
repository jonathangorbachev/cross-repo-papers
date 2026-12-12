---
type: paper
provenance: external-literature
paper_id: PPR-ARXIV-2608.30960
title: "Singular Curvature in ReLU Training:Differentiation and the Gradient-Flow Limit Need Not Commute"
authors: ["Xiaoyang Li", "Runni Zhou"]
year: 2026
doi: null
arxiv: "2608.30960v1"
url: "https://arxiv.org/abs/2608.30960v1"
latest_url: "https://arxiv.org/abs/2608.30960"
identity_status: verified-arxiv
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.LG"]
primary_category: "cs.LG"
source_paths: ["https://export.arxiv.org/api/query?id_list=2608.30960", "https://arxiv.org/abs/2608.30960v1"]
extraction_status: metadata-and-abstract-verified-full-text-not-read
digest_status: promote
digest_lane: "optimizer dynamics / singularity"
local_candidate_registry: absent
metadata_verified_on: 2026-09-01
created_from_corpus: corpus-7ca780b83ff718e813410163
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260901]]"
tags: [paper, external-literature, arxiv-digest]
---

# Singular Curvature in ReLU Training:Differentiation and the Gradient-Flow Limit Need Not Commute

> **Verification boundary:** arXiv identity, version, authors, categories, and abstract were checked through the official API. The full paper, tables, figures, methods, and reported results have not been independently extracted.

## Contribution

### Author-reported abstract

> Gradient descent (GD) is explicit Euler for gradient flow, but a state-accurate continuous-time surrogate need not remain accurate after differentiation. At every fixed nonresonant step size, ordinary automatic differentiation exactly differentiates the executed hard-ReLU GD program. We prove that, over a fixed finite horizon, the GD states converge and these exact discrete derivatives approach an event-free regional propagator, whereas the derivative of the limiting flow also contains speed-normalized activation-event transfers. A prepoint Stieltjes representation separates the absolutely continuous regional Hessian from atomic interface curvature; one nonzero gradient jump produces an exactly rank-one endpoint discrepancy, and global convexity prevents complete multi-event cancellation whenever an event is strict. Nevertheless, a standard family of globally 1-strongly convex residual-ReLU squared-loss risks realizes arbitrarily large reciprocal sensitivity ratios on open initialization sets, with a uniform transversality margin. The same discrete-versus-flow decomposition extends to parameters and reverse-mode adjoints; resolved smoothing in the scalar or autonomous-normal regime and consistent event localization recover the flow sensitivity. The results concern deterministic full-batch, finite-horizon dynamics with a stable finite itinerary of separated same-direction transverse events; they are consistency theorems, not prevalence claims for large-scale training.

## Digest classification

- Digest role: **promote**
- Lane: **optimizer dynamics / singularity**
- Local identifier ledger: **absent** at `corpus-7ca780b83ff718e813410163`

## Digest-provided relevance

The following interpretation came from the user-supplied Sep 1 digest; it is not a verified quotation or full-text finding.

**Why it matters:** Gives a precise optimizer-faithfulness warning: state convergence need not imply derivative convergence.

**9D read:** Condition the response operator on the optimizer that actually ran rather than a convenient continuous-time surrogate.

**Caveat:** Finite-horizon deterministic theory; not evidence of large-scale empirical prevalence.

## System and setting

Not independently extracted beyond the arXiv abstract.

## Empirical findings

No atomic external claim note has been created. Any numerical or causal statement in the digest remains ineligible for synthesis until checked against the versioned paper.

## Methods and controls

Pending full-text extraction.

## Boundary conditions

Finite-horizon deterministic theory; not evidence of large-scale empirical prevalence.

## Limitations

This record verifies identity and preserves a triage interpretation; it does not verify empirical effect sizes, comparator fidelity, uncertainty, or independence.

## Exact source locations

- Versioned abstract: https://arxiv.org/abs/2608.30960v1
- PDF: https://arxiv.org/pdf/2608.30960v1
- API metadata/abstract: https://export.arxiv.org/api/query?id_list=2608.30960
- Published: `2026-08-31T15:26:59Z`; updated: `2026-08-31T15:26:59Z`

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
