---
type: paper
provenance: external-literature
paper_id: PPR-ARXIV-2609.02046
title: "Modeling What Changes: Sparse, Residual World Models for Object-Centric Manipulation"
authors: ["Param Thakkar", "Parsika Paresh Shah", "Manisha Sushant Gote"]
year: 2026
doi: null
arxiv: "2609.02046v1"
url: "https://arxiv.org/abs/2609.02046v1"
latest_url: "https://arxiv.org/abs/2609.02046"
identity_status: verified-arxiv
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.RO", "cs.AI"]
primary_category: "cs.RO"
source_paths: ["https://export.arxiv.org/api/query?id_list=2609.02046", "https://arxiv.org/abs/2609.02046v1"]
extraction_status: metadata-and-abstract-verified-full-text-not-read
digest_status: promote
digest_lane: "object-centric world models / representation-change prediction"
digest_replacement: false
local_candidate_registry: absent
metadata_verified_on: 2026-09-03
created_from_corpus: corpus-7ca780b83ff718e813410163
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260903]]"
tags: [paper, external-literature, arxiv-digest]
---

# Modeling What Changes: Sparse, Residual World Models for Object-Centric Manipulation

> **Verification boundary:** arXiv identity, current version, authors, categories, and abstract were checked through the official API. The full paper, tables, figures, methods, and reported results have not been independently extracted.

## Contribution

### Author-reported abstract

> Monolithic world models predict the entire next state at every step, spending capacity re-predicting the static majority of a scene and injecting error into it. We ask whether explicitly modeling change (a per-object change gate plus a residual delta head that perturbs only the objects the gate flags) is a more effective and interpretable bias for physical prediction and control. On a MuJoCo tabletop pushing benchmark scaling from 3 to 8 objects, the sparse/residual model predicts next-state poses 2.5 to 4.6 times more accurately than a dense multilayer perceptron at 8.6 to 11.1 times fewer parameters, sustains change-detection F1 of 0.80 to 0.87 where the dense baseline is degenerate, transfers across object counts with zero retraining (99.4 percent F1 retention), and reaches about 90 percent of its full-data accuracy with a quarter of the data. In autoregressive rollout it compounds far less error, hugging the no-motion floor while the dense model drifts. Finally, inside a sampling-based planner, prediction-only models fail (though a true-simulator oracle solves the task with the identical planner, confirming the planner is sound), but once featurized and trained for the states a planner visits, the sparse model begins to plan (0.23 plus or minus 0.06 success over three seeds) while the dense monolith stays at zero at every seed. Modeling what changes, rather than re-predicting the whole world, is a simple, effective bias for object-centric physical AI; code, data generators, and all checkpoints will be released upon publication.

## Digest classification

- Digest role: **promote**
- Lane: **object-centric world models / representation-change prediction**
- Digest-reported replacement: **no**
- Local identifier ledger at `corpus-7ca780b83ff718e813410163`: **absent**

## Digest-provided relevance

The interpretation below comes from the user-supplied Sep 3 digest or, for title-only replacement rows, its replacement caveat. It is not a verified quotation or full-text finding.

**Why it matters:** Uses per-object change gates and residual delta heads rather than full-state prediction; the digest reports scaling, efficiency, F1, and data-efficiency gains.

**9D read:** Closest new substrate for predicting a structured sparse delta rather than a scalar value.

**Caveat:** Digest and author-abstract level; reported numbers not full-text checked.

## System and setting

Not independently extracted beyond the official arXiv abstract.

## Empirical findings

No atomic external claim note has been created. Numerical, causal, or comparative statements from the digest remain ineligible for load-bearing synthesis until checked against the immutable full text.

## Methods and controls

Pending full-text extraction.

## Boundary conditions

Digest and author-abstract level; reported numbers not full-text checked.

## Limitations

This record verifies identity and preserves a triage interpretation; it does not verify empirical effect sizes, comparator fidelity, uncertainty, scientific independence, or relevance outside the stated lane.

## Exact source locations

- Versioned abstract: https://arxiv.org/abs/2609.02046v1
- PDF: https://arxiv.org/pdf/2609.02046v1
- API metadata/abstract: https://export.arxiv.org/api/query?id_list=2609.02046
- Published: `2026-09-02T03:20:09Z`; updated: `2026-09-02T03:20:09Z`

## Related work

- [[SYN-ALL-TOPICS-ARXIV-DIGEST-20260903|All-Topics arXiv Digest for 9D Lanes, 2026-09-03]]

## Extraction audit

- [x] Metadata verified against the official arXiv API
- [x] Versioned arXiv identity recorded
- [x] Author abstract copied from the API
- [x] Digest role and caveat preserved
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
