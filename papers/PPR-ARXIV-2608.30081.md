---
type: paper
provenance: external-literature
paper_id: PPR-ARXIV-2608.30081
title: "Tracing Generated Samples to Training-Data Clusters in Flow-Matching Models"
authors: ["Rania Briq", "Ohad Fried", "Michael Kamp", "Stefan Kesselheim"]
year: 2026
doi: null
arxiv: "2608.30081v2"
url: "https://arxiv.org/abs/2608.30081v2"
latest_url: "https://arxiv.org/abs/2608.30081"
prior_arxiv_versions: ["2608.30081v1"]
identity_status: verified-arxiv
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.LG", "cs.CV"]
primary_category: "cs.LG"
source_paths: ["https://export.arxiv.org/api/query?id_list=2608.30081", "https://arxiv.org/abs/2608.30081v1", "https://arxiv.org/abs/2608.30081v2"]
extraction_status: metadata-and-abstract-verified-full-text-not-read
digest_status: promote
digest_lane: "data attribution / generative trajectories"
digest_replacement: true
local_candidate_registry: absent
metadata_verified_on: 2026-09-03
created_from_corpus: corpus-7ca780b83ff718e813410163
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260901]]"
additional_digest_sources: ["[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260903]]"]
tags: [paper, external-literature, arxiv-digest]
---

# Tracing Generated Samples to Training-Data Clusters in Flow-Matching Models

> **Verification boundary:** arXiv identity, version, authors, categories, and abstract were checked through the official API. The full paper, tables, figures, methods, and reported results have not been independently extracted.

## Contribution

### Author-reported abstract

> Understanding which training samples influence a generated image is an important problem in generative modeling. In flow matching, training samples influence the generated image through the velocity field along the generation trajectory. Removing samples to examine their counterfactual influence changes the velocity field, and the resulting effect on the final image depends on how the change propagates through the trajectory. Consequently, local changes in the velocity field do not necessarily predict the final counterfactual effect. This work investigates attribution in flow-matching models through a hybrid analytical--learned approach, and uses it to derive trajectory-based attribution scores at the cluster level. We evaluate these attribution scores using independently retrained leave-one-cluster-out (LOCO) models, and compare with several attribution baselines using two different flow-matching latent spaces. Our experiments show that semantic similarity constitutes a strong baseline, while the closed-form trajectory-based attribution is competitive in some metrics without requiring counterfactual retraining or model gradients. Our results show that attribution in flow matching depends not only on semantic similarity to training samples, but also on the latent representation, trajectory dynamics, and how influence is propagated to the final output.

## Digest classification

- Digest role: **promote**
- Lane: **data attribution / generative trajectories**
- Local identifier ledger: **absent** at `corpus-7ca780b83ff718e813410163`

## Digest-provided relevance

The following interpretation came from the user-supplied Sep 1 digest; it is not a verified quotation or full-text finding.

**Why it matters:** States the optimizer-faithfulness problem: local velocity-field changes need not predict final counterfactual generative effects.

**9D read:** Response-operator bias can depend on the full generative trajectory and latent representation rather than local gradient or semantic similarity.

**Caveat:** Cluster-level image generation rather than robot-policy value.

## System and setting

Not independently extracted beyond the arXiv abstract.

## Empirical findings

No atomic external claim note has been created. Any numerical or causal statement in the digest remains ineligible for synthesis until checked against the versioned paper.

## Methods and controls

Pending full-text extraction.

## Boundary conditions

Cluster-level image generation rather than robot-policy value.

## Limitations

This record verifies identity and preserves a triage interpretation; it does not verify empirical effect sizes, comparator fidelity, uncertainty, or independence.

## Exact source locations

- Current versioned abstract: https://arxiv.org/abs/2608.30081v2
- Current PDF: https://arxiv.org/pdf/2608.30081v2
- Prior version used by the Sep 1 digest: https://arxiv.org/abs/2608.30081v1
- API metadata/abstract: https://export.arxiv.org/api/query?id_list=2608.30081
- Published: `2026-08-30T23:08:04Z`; updated: `2026-09-02T13:59:39Z`

## Version history

- Sep 1 curation used `2608.30081v1`.
- Sep 3 replacement check resolved `2608.30081v2`; title and authors are unchanged, while the official abstract changes the leave-one-cluster-out acronym from `LOO` to `LOCO`.

## Related work

- [[SYN-ALL-TOPICS-ARXIV-DIGEST-20260901|All-Topics arXiv Digest for 9D Lanes, 2026-09-01]]
- [[SYN-ALL-TOPICS-ARXIV-DIGEST-20260903|All-Topics arXiv Digest for 9D Lanes, 2026-09-03]]

## Extraction audit

- [x] Metadata verified against the arXiv source
- [x] Versioned arXiv identity recorded
- [x] Author abstract copied from the API
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
