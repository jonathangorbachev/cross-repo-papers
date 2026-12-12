---
type: paper
provenance: external-literature
paper_id: PPR-ARXIV-2609.02285
title: "Entangled Representations Amplify Collateral Damage in Unlearning"
authors: ["Evžen Wybitul", "Tim G. J. Rudner", "Christian Schroeder de Witt"]
year: 2026
doi: null
arxiv: "2609.02285v1"
url: "https://arxiv.org/abs/2609.02285v1"
latest_url: "https://arxiv.org/abs/2609.02285"
identity_status: verified-arxiv
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.LG", "cs.CL"]
primary_category: "cs.LG"
source_paths: ["https://export.arxiv.org/api/query?id_list=2609.02285", "https://arxiv.org/abs/2609.02285v1"]
extraction_status: metadata-and-abstract-verified-full-text-not-read
digest_status: promote
digest_lane: "representation entanglement / unlearning collateral damage"
digest_replacement: false
local_candidate_registry: absent
metadata_verified_on: 2026-09-03
created_from_corpus: corpus-7ca780b83ff718e813410163
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260903]]"
tags: [paper, external-literature, arxiv-digest]
---

# Entangled Representations Amplify Collateral Damage in Unlearning

> **Verification boundary:** arXiv identity, current version, authors, categories, and abstract were checked through the official API. The full paper, tables, figures, methods, and reported results have not been independently extracted.

## Contribution

### Author-reported abstract

> A long-held intuition in interpretability research is that representational entanglement, the sharing of structure between knowledge domains in a neural network, makes unlearning harder. While the intuition is widespread, it has never been directly tested in a controlled experiment. We present a way to do so: by repurposing Selective Gradient Masking (SGTM), we train a suite of six 254M-parameter language models on English Wikipedia with graded levels of disentanglement between biology and non-biology knowledge. Applying three standard unlearning methods to every model in the suite, we find that more disentangled models consistently achieve better retain-forget trade-offs: at a fixed level of forgetting, the most disentangled models incur roughly $4\times$ lower retain cost under two of the three methods, and $1.3\times$ lower under the third. Because our intervention changes only the model, not the data or the unlearning algorithm, this is direct evidence that representational entanglement is one of the causes of collateral damage in unlearning, as interpretability researchers have long suspected. A similar design could be used to test other structural claims from interpretability.

## Digest classification

- Digest role: **promote**
- Lane: **representation entanglement / unlearning collateral damage**
- Digest-reported replacement: **no**
- Local identifier ledger at `corpus-7ca780b83ff718e813410163`: **absent**

## Digest-provided relevance

The interpretation below comes from the user-supplied Sep 3 digest or, for title-only replacement rows, its replacement caveat. It is not a verified quotation or full-text finding.

**Why it matters:** Controlled models with graded domain disentanglement test whether entanglement worsens unlearning collateral damage.

**9D read:** Entanglement may be a conditioning variable for useful versus collateral representation change.

**Caveat:** Language-model unlearning, not robot data valuation; full text not checked.

## System and setting

Not independently extracted beyond the official arXiv abstract.

## Empirical findings

No atomic external claim note has been created. Numerical, causal, or comparative statements from the digest remain ineligible for load-bearing synthesis until checked against the immutable full text.

## Methods and controls

Pending full-text extraction.

## Boundary conditions

Language-model unlearning, not robot data valuation; full text not checked.

## Limitations

This record verifies identity and preserves a triage interpretation; it does not verify empirical effect sizes, comparator fidelity, uncertainty, scientific independence, or relevance outside the stated lane.

## Exact source locations

- Versioned abstract: https://arxiv.org/abs/2609.02285v1
- PDF: https://arxiv.org/pdf/2609.02285v1
- API metadata/abstract: https://export.arxiv.org/api/query?id_list=2609.02285
- Published: `2026-09-02T08:35:14Z`; updated: `2026-09-02T08:35:14Z`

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
