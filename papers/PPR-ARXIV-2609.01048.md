---
type: paper
provenance: external-literature
paper_id: PPR-ARXIV-2609.01048
title: "Lagged Coupling: Internal Representations Become Readable Before They Become Causal"
authors: ["Xining Xun"]
year: 2026
doi: null
arxiv: "2609.01048v1"
url: "https://arxiv.org/abs/2609.01048v1"
latest_url: "https://arxiv.org/abs/2609.01048"
identity_status: verified-arxiv
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.CL", "cs.AI"]
primary_category: "cs.CL"
source_paths: ["https://export.arxiv.org/api/query?id_list=2609.01048", "https://arxiv.org/abs/2609.01048v1"]
extraction_status: metadata-and-abstract-verified-full-text-not-read
digest_status: promote
digest_label: "Lagged Coupling"
digest_lane: "mechanistic interpretability / readable-vs-causal lag"
local_candidate_registry: absent
metadata_verified_on: 2026-09-02
created_from_corpus: corpus-7ca780b83ff718e813410163
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260902]]"
tags: [paper, external-literature, arxiv-digest]
---

# Lagged Coupling: Internal Representations Become Readable Before They Become Causal

> **Verification boundary:** arXiv identity, version, authors, categories, and abstract were checked through the official API. The full paper, tables, figures, methods, and reported results have not been independently extracted.

## Contribution

### Author-reported abstract

> Across the full Pythia suite (160M-12B, eight checkpoints, four task families), a linear probe can read a target variable from the residual stream as early as step 1,000 at every scale -- yet steering along that same reading direction remains null-equivalent in 43 of 48 model-checkpoint cells. Internal readability systematically outruns causal efficacy, and the lag does not shrink with scale. We call this structure lagged coupling and decompose it into three dissociable tracks: (i) internal readability, saturated (AUROC >= 0.990) from the first checkpoint everywhere; (ii) behavioral readability, which develops gradually and progressively later at larger scales (12B reaches 0.909 only at the final checkpoint); (iii) causal efficacy, almost always null-equivalent, occasionally counterproductive early, with one isolated positive pulse (12B, step 8,000, z = +2.49) our grid cannot resolve. The ordering is dominantly read-before-write (11/11 units, no inversion). Representation headroom along the probe direction grows up to 57x with training and scale while causal write-in stays below 0.11% of headroom -- the variable is increasingly written into the representation and increasingly ignored by the readout. Under a fully pre-registered protocol, both single-onset hypotheses resolve INDETERMINATE (scale slope +0.24, 95% CI [-0.60, +0.87]; time vote 3:3) -- a disciplined negative explained by the three-track decomposition. A pre-registered OLMo-2 replication preserves the direction at attenuated magnitude. Our results caution against inferring steerability from probe accuracy and establish a developmental bottleneck: representation formation reliably outpaces causal readout consolidation.

## Digest classification

- Digest label: **Lagged Coupling**
- Digest role: **promote**
- Lane: **mechanistic interpretability / readable-vs-causal lag**
- Local identifier ledger: **absent** at `corpus-7ca780b83ff718e813410163`

## Digest-provided relevance

The following interpretation came from the user-supplied Sep 2 digest; it is not a verified quotation or full-text finding.

**Why it matters:** Across Pythia scales, the digest reports that probe readability appears before beneficial steering, with causal write-in below 0.11% of representation headroom.

**9D read:** Strong comparator for the dynamical-invariant versus decodable-correlate distinction.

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

- Versioned abstract: https://arxiv.org/abs/2609.01048v1
- PDF: https://arxiv.org/pdf/2609.01048v1
- API metadata/abstract: https://export.arxiv.org/api/query?id_list=2609.01048
- Published: `2026-09-01T10:46:42Z`; updated: `2026-09-01T10:46:42Z`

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
