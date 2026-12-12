---
type: paper
provenance: external-literature
paper_id: PPR-ARXIV-2607.17117
title: "Persistent Sparse Autoencoders: Learning Feature-Specific Timescales in Language Model Representations"
authors: ["Haoyan Luo", "Mateo Espinosa Zarlenga", "Mateja Jamnik"]
year: 2026
doi: null
arxiv: "2607.17117v2"
url: "https://arxiv.org/abs/2607.17117v2"
latest_url: "https://arxiv.org/abs/2607.17117"
identity_status: verified-arxiv
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.LG", "cs.CL"]
primary_category: "cs.LG"
source_paths: ["https://export.arxiv.org/api/query?id_list=2607.17117", "https://arxiv.org/abs/2607.17117v2", "/Users/jonathangorbachev/dev/9d-reasoning/citations/citations.md"]
extraction_status: metadata-and-abstract-verified-full-text-not-read
digest_status: replacement-carry-forward
digest_lane: "replacement carry-forward / persistent sparse features"
digest_replacement: true
local_candidate_registry: present
metadata_verified_on: 2026-09-03
created_from_corpus: corpus-7ca780b83ff718e813410163
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260903]]"
tags: [paper, external-literature, arxiv-digest]
---

# Persistent Sparse Autoencoders: Learning Feature-Specific Timescales in Language Model Representations

> **Verification boundary:** arXiv identity, current version, authors, categories, and abstract were checked through the official API. The full paper, tables, figures, methods, and reported results have not been independently extracted.

## Contribution

### Author-reported abstract

> Sparse autoencoders (SAEs) decompose language model activations into sparse features, yet these models traditionally encode each token independently, failing to expose information that persists across a sequence. We first show that temporal persistence can naturally emerge in standard SAE features: after a feature activates, the hidden state remains aligned with its direction, and past activations help reconstruct later hidden states. How long this lasts varies widely across features. We therefore introduce Persistent Sparse Autoencoders (Persistent SAEs), an extension of standard SAEs that learns a persistence coefficient for each feature, allowing the model to learn feature-specific timescales from reconstruction alone. Our experiments show that Persistent SAEs retain competitive reconstruction quality while learning a spectrum of timescales: short-timescale (fast) features stay locally interpretable, whereas long-timescale (slow) features accumulate information that identifies the current context. Moreover, we show in a prompt-injection monitoring case study that slow features preserve injection-related signals and remain causally effective over long contexts. These results suggest that Persistent SAEs offer new opportunities for interpreting and monitoring language models via persistent sparse features.

## Digest classification

- Digest role: **replacement-carry-forward**
- Lane: **replacement carry-forward / persistent sparse features**
- Digest-reported replacement: **yes**
- Local identifier ledger at `corpus-7ca780b83ff718e813410163`: **present**

## Digest-provided relevance

The interpretation below comes from the user-supplied Sep 3 digest or, for title-only replacement rows, its replacement caveat. It is not a verified quotation or full-text finding.

**Why it matters:** Listed in the digest replacement caveat; current official identity is v2.

**9D read:** Retained as a temporal feature-timescale candidate.

**Caveat:** No separate Sep 3 table assessment was supplied.

## System and setting

Not independently extracted beyond the official arXiv abstract.

## Empirical findings

No atomic external claim note has been created. Numerical, causal, or comparative statements from the digest remain ineligible for load-bearing synthesis until checked against the immutable full text.

## Methods and controls

Pending full-text extraction.

## Boundary conditions

No separate Sep 3 table assessment was supplied.

## Limitations

This record verifies identity and preserves a triage interpretation; it does not verify empirical effect sizes, comparator fidelity, uncertainty, scientific independence, or relevance outside the stated lane.

## Exact source locations

- Versioned abstract: https://arxiv.org/abs/2607.17117v2
- PDF: https://arxiv.org/pdf/2607.17117v2
- API metadata/abstract: https://export.arxiv.org/api/query?id_list=2607.17117
- Published: `2026-07-19T08:07:32Z`; updated: `2026-09-02T11:15:48Z`
- Prior local bibliography candidate: `/Users/jonathangorbachev/dev/9d-reasoning/citations/citations.md`, lines 947–949, SHA-256 `7ec32cacf4aaa530f15378a9e9d81345007471a1ad9da30fc486ffca41d353a5`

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
