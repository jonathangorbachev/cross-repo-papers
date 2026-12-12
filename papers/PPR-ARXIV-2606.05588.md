---
type: paper
provenance: external-literature
paper_id: PPR-ARXIV-2606.05588
title: "Auditing Demonstration Curation Metrics: Action-Only Scorers Fail on the Structural Defects That Degrade Imitation Policies"
authors: ["Aarav Bedi"]
year: 2026
doi: null
arxiv: "2606.05588v1"
url: "https://arxiv.org/abs/2606.05588v1"
latest_url: "https://arxiv.org/abs/2606.05588"
identity_status: verified-arxiv
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.RO", "cs.LG"]
primary_category: "cs.RO"
source_paths: ["https://export.arxiv.org/api/query?id_list=2606.05588", "https://arxiv.org/abs/2606.05588v1"]
extraction_status: metadata-and-abstract-verified-full-text-not-read
digest_status: carry-forward
digest_lane: "robot curation audit"
local_candidate_registry: present
metadata_verified_on: 2026-09-01
created_from_corpus: corpus-7ca780b83ff718e813410163
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260901]]"
additional_digest_sources: ["[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260902]]"]
metadata_rechecked_on: 2026-09-02
tags: [paper, external-literature, arxiv-digest]
---

# Auditing Demonstration Curation Metrics: Action-Only Scorers Fail on the Structural Defects That Degrade Imitation Policies

> **Verification boundary:** arXiv identity, version, authors, categories, and abstract were checked through the official API. The full paper, tables, figures, methods, and reported results have not been independently extracted.

## Contribution

### Author-reported abstract

> Imitation-learning policies inherit the quality of the demonstrations they are trained on, and a growing set of curation metrics promise to score and filter low-quality demonstrations automatically. These metrics are each validated on different data with different protocols, so it is unclear which of them actually identify the demonstrations that harm a policy. We build a controlled testbed in which demonstration defects are injected with known type, and audit seven curation metrics along two axes: how well each separates defective from clean demonstrations, and whether training a behavior-cloning policy on each metric's curated subset improves task success. We study two defect regimes. Subtle perturbations (correlated action noise, tremor, truncation) are detectable by multivariate outlier scoring and, once removed, recover the full downstream gap. Structural errors, where the demonstration executes a wrong action at a key moment, are invisible to every action-only metric we test, and two of them are inverted: they score defective demonstrations as higher quality and, used for curation, tend to leave the policy at or below the uncurated baseline rather than above it. Only metrics that examine the state trajectory detect structural errors, and even the best of them recovers just a third of the downstream gap. High detection accuracy does not guarantee downstream improvement. We release the testbed and all curation implementations.

## Digest classification

- Digest role: **carry-forward**
- Lane: **robot curation audit**
- Local identifier ledger: **present** at `corpus-7ca780b83ff718e813410163`

## Digest-provided relevance

The following interpretation came from the user-supplied Sep 1 digest; it is not a verified quotation or full-text finding.

**Why it matters:** Shows curation-metric AUROC can decouple from policy success and therefore motivates rollout-linked ground truth.

**9D read:** Retain as an anchor for evaluator/selector mismatch.

**Caveat:** Not newly discovered in the Sep 1 scan.

## Sep 2 carry-forward classification

The following interpretation came from the user-supplied Sep 2 digest; it is not a verified quotation or full-text finding.

- Digest label: **Auditing Demonstration Curation Metrics**
- Digest role: **carry-forward**
- Family: **robot curation audit**
- Why it remains: Still the cleanest warning that high curation AUROC can diverge from realized policy success and therefore keeps rollout-linked truth in the ledger.
- 9D read: Retain as the evaluator/selector mismatch anchor.
- Boundary: Not a Sep 2 discovery; existing canonical note and immutable version are reused.

## System and setting

Not independently extracted beyond the arXiv abstract.

## Empirical findings

No atomic external claim note has been created. Any numerical or causal statement in the digest remains ineligible for synthesis until checked against the versioned paper.

## Methods and controls

Pending full-text extraction.

## Boundary conditions

Not newly discovered in the Sep 1 scan.

## Limitations

This record verifies identity and preserves a triage interpretation; it does not verify empirical effect sizes, comparator fidelity, uncertainty, or independence.

## Exact source locations

- Versioned abstract: https://arxiv.org/abs/2606.05588v1
- PDF: https://arxiv.org/pdf/2606.05588v1
- API metadata/abstract: https://export.arxiv.org/api/query?id_list=2606.05588
- Published: `2026-06-04T02:07:27Z`; updated: `2026-06-04T02:07:27Z`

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
