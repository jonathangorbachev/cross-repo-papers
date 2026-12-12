---
type: paper
provenance: external-literature
paper_id: PPR-ARXIV-2609.02159
title: "World-Coherent Decoding: Self-Verifying Test-Time Planning for World Action Models"
authors: ["Chuhan Zhang", "Seiji Ito", "Kenta Hoshino", "Satoshi Ikehata", "Ikuro Sato"]
year: 2026
doi: null
arxiv: "2609.02159v1"
url: "https://arxiv.org/abs/2609.02159v1"
latest_url: "https://arxiv.org/abs/2609.02159"
identity_status: verified-arxiv
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.CV"]
primary_category: "cs.CV"
source_paths: ["https://export.arxiv.org/api/query?id_list=2609.02159", "https://arxiv.org/abs/2609.02159v1"]
extraction_status: metadata-and-abstract-verified-full-text-not-read
digest_status: promote
digest_lane: "WAM test-time reliability / self-verification"
digest_replacement: false
local_candidate_registry: absent
metadata_verified_on: 2026-09-03
created_from_corpus: corpus-7ca780b83ff718e813410163
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260903]]"
tags: [paper, external-literature, arxiv-digest]
---

# World-Coherent Decoding: Self-Verifying Test-Time Planning for World Action Models

> **Verification boundary:** arXiv identity, current version, authors, categories, and abstract were checked through the official API. The full paper, tables, figures, methods, and reported results have not been independently extracted.

## Contribution

### Author-reported abstract

> World Action Models (WAMs) aim to control robots by stochastically generating visual futures and then decoding actions, but empirical observations indicate that the results can strongly depend on which future is selected. We propose World-Coherent-Decoding (WCD), a self-verifying test-time planning framework that treats WAM rollouts as falsifiable future--action hypotheses. At each decision step, WCD samples multiple candidates from a frozen WAM and ranks them using internal generative signals: flow-based video surprisal for visual plausibility and action path effort for action-generation stability. After execution, the realized observation audits the selected imagination, yielding an imagination--reality mismatch that trains a lightweight online predictor for future candidate selection. Thus, WCD converts delayed self-verification into pre-execution reliability estimation without updating the backbone model. On RoboTwin 2.0, WCD improves Hard success under limited randomized-scene supervision from $55.80\%$ to $60.90\%$, with a $+16.43$ gains on Horizon-3 tasks, and shows qualitative robustness on real Franka visual-shift tests. These results highlight a simple principle: test-time scaling for WAMs depends less on sampling more futures than on selecting reliable ones.

## Digest classification

- Digest role: **promote**
- Lane: **WAM test-time reliability / self-verification**
- Digest-reported replacement: **no**
- Local identifier ledger at `corpus-7ca780b83ff718e813410163`: **absent**

## Digest-provided relevance

The interpretation below comes from the user-supplied Sep 3 digest or, for title-only replacement rows, its replacement caveat. It is not a verified quotation or full-text finding.

**Why it matters:** Ranks frozen-WAM futures using generative consistency and execution mismatch.

**9D read:** Execution-settled read-side analogue; it does not value training datapoints.

**Caveat:** Test-time planning rather than learner-update value.

## System and setting

Not independently extracted beyond the official arXiv abstract.

## Empirical findings

No atomic external claim note has been created. Numerical, causal, or comparative statements from the digest remain ineligible for load-bearing synthesis until checked against the immutable full text.

## Methods and controls

Pending full-text extraction.

## Boundary conditions

Test-time planning rather than learner-update value.

## Limitations

This record verifies identity and preserves a triage interpretation; it does not verify empirical effect sizes, comparator fidelity, uncertainty, scientific independence, or relevance outside the stated lane.

## Exact source locations

- Versioned abstract: https://arxiv.org/abs/2609.02159v1
- PDF: https://arxiv.org/pdf/2609.02159v1
- API metadata/abstract: https://export.arxiv.org/api/query?id_list=2609.02159
- Published: `2026-09-02T06:21:36Z`; updated: `2026-09-02T06:21:36Z`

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
