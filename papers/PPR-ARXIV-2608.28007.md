---
type: paper
provenance: external-literature
paper_id: PPR-ARXIV-2608.28007
title: "Exact Risk Ratios for Weighted Data Selection in Linear Regression"
authors: ["Guangjian Zhang"]
year: 2026
doi: null
arxiv: "2608.28007v1"
url: "https://arxiv.org/abs/2608.28007v1"
latest_url: "https://arxiv.org/abs/2608.28007"
identity_status: verified-arxiv
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.LG", "math.ST"]
primary_category: "cs.LG"
source_paths: ["https://export.arxiv.org/api/query?id_list=2608.28007", "https://arxiv.org/abs/2608.28007v1"]
extraction_status: metadata-and-abstract-verified-full-text-not-read
digest_status: carry-forward
digest_lane: "budget-conditioned selection theory"
local_candidate_registry: present
metadata_verified_on: 2026-09-01
created_from_corpus: corpus-7ca780b83ff718e813410163
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260901]]"
additional_digest_sources: ["[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260902]]"]
metadata_rechecked_on: 2026-09-02
tags: [paper, external-literature, arxiv-digest]
---

# Exact Risk Ratios for Weighted Data Selection in Linear Regression

> **Verification boundary:** arXiv identity, version, authors, categories, and abstract were checked through the official API. The full paper, tables, figures, methods, and reported results have not been independently extracted.

## Contribution

### Author-reported abstract

> Hanneke, Moran, Shlimovich and Yehudayoff (COLT 2025) posed the following open problem. A selector sees a finite dataset $D \subseteq \mathbb{R}^d \times \mathbb{R}$, picks at most $n$ examples together with nonnegative weights, and hands the weighted least squares objective to the minimum-norm ERM. Writing $F_w(d,n)$ for the worst-case ratio between the loss of the returned predictor on all of $D$ and the optimal loss, they proved $F_w(d,n)=\infty$ for $n<d$, $F_w(d,d)=d+1$ and $F_w(d,n)=1$ for $n \ge 2d$, and asked for the value in the open regime $d<n<2d$. We determine this value in several cases. For every $d$ we prove $F_w(d,2d-1)=1+1/d$, which confirms a claim stated without proof in the original note. We further prove $F_w(3,4)=5/3$ and $F_w(4,5)=2$, the two smallest cells not covered by the endpoint formula. For every intermediate budget $n=d+k$ we prove the lower bound $F_w(d,d+k) \ge 1+Γ_{d,k}$, where $Γ_{d,k}$ is an explicit harmonic quantity over balanced partitions, and we show that this bound is the exact minimax value over the class of datasets whose whitened gradient systems carry an orthogonal circuit-block structure. All three exact values match $1+Γ_{d,k}$, and we conjecture that equality holds throughout the open regime. The upper bound proofs run on a common geometric spine: a rigidity theorem for positive spanning configurations of loss gradients, classifications and structural reductions of small positive bases in $\mathbb{R}^3$ and $\mathbb{R}^4$, and a dimension-free extremal-basis argument that converts sign-cone geometry into five-point selections. We also give explicit counterexamples showing that several shorter routes fail, and constructive polynomial-time selection algorithms for all proved cases.

## Digest classification

- Digest role: **carry-forward**
- Lane: **budget-conditioned selection theory**
- Local identifier ledger: **present** at `corpus-7ca780b83ff718e813410163`

## Digest-provided relevance

The following interpretation came from the user-supplied Sep 1 digest; it is not a verified quotation or full-text finding.

**Why it matters:** Gives formal risk ratios for weighted selection under budget constraints.

**9D read:** Retain as support for resolution- and budget-conditioned estimands.

**Caveat:** Linear-regression theory; not newly discovered in the Sep 1 scan.

## Sep 2 carry-forward classification

The following interpretation came from the user-supplied Sep 2 digest; it is not a verified quotation or full-text finding.

- Digest label: **Exact Risk Ratios**
- Digest role: **carry-forward**
- Family: **resolution theory**
- Why it remains: Still the clean theoretical support for budget-conditioned selection risk.
- 9D read: Retain as the resolution- and budget-conditioned selection anchor.
- Boundary: Not a Sep 2 discovery; existing canonical note and immutable version are reused.

## System and setting

Not independently extracted beyond the arXiv abstract.

## Empirical findings

No atomic external claim note has been created. Any numerical or causal statement in the digest remains ineligible for synthesis until checked against the versioned paper.

## Methods and controls

Pending full-text extraction.

## Boundary conditions

Linear-regression theory; not newly discovered in the Sep 1 scan.

## Limitations

This record verifies identity and preserves a triage interpretation; it does not verify empirical effect sizes, comparator fidelity, uncertainty, or independence.

## Exact source locations

- Versioned abstract: https://arxiv.org/abs/2608.28007v1
- PDF: https://arxiv.org/pdf/2608.28007v1
- API metadata/abstract: https://export.arxiv.org/api/query?id_list=2608.28007
- Published: `2026-08-28T07:19:17Z`; updated: `2026-08-28T07:19:17Z`

## Related work

- [[SYN-ALL-TOPICS-ARXIV-DIGEST-20260901|All-Topics arXiv Digest for 9D Lanes, 2026-09-01]]
- [[SYN-ALL-TOPICS-ARXIV-DIGEST-20260902|All-Topics arXiv Digest for 9D Lanes, 2026-09-02]]

## Extraction audit

- [x] Metadata verified against the arXiv source
- [x] Versioned arXiv identity recorded
- [x] Author abstract copied from the API
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
