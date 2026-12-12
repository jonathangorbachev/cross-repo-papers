---
type: paper
provenance: external-literature
paper_id: PPR-DOI-420C4E8D75ACEC6F
title: "ME-Dex 1.0: Bringing Heterogeneous Tactile Sensing into World Action Modeling"
authors: ["Xuancheng Zhang", "Xuetao Liu", "Qianying Tang", "Jizhe Wang", "Zhijing Cheng", "Bochen Lin", "Haoran Wen", "Ming Li", "Kun Zhan", "Yu Liu"]
year: 2026
doi: "10.48550/arxiv.2609.21449"
doi_type: arxiv-repository-doi
arxiv: "2609.21449v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2609.21449"
latest_url: "https://arxiv.org/abs/2609.21449"
identity_status: verified-arxiv+datacite-doi
publication_status: arxiv-preprint
eligibility_status: metadata-only-not-assessed
withdrawal_notice: null
peer_review_status: not-established-by-repository-doi
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.CV"]
primary_category: "cs.CV"
digest_dates: ["2026-09-21"]
digest_status: "promote"
digest_lane: "heterogeneous tactile sensing / WAM"
source_paths: ["https://export.arxiv.org/api/query?id_list=2609.21449", "https://arxiv.org/abs/2609.21449", "https://arxiv.org/pdf/2609.21449", "https://api.datacite.org/dois/10.48550/arxiv.2609.21449"]
source_index_hit_count: 0
representative_source_path: null
representative_source_sha256: null
arxiv_abs_html_sha256: "3f919edad5db302ef7881f83f53fe5e863818316ff1d6a92f9db67c066acc11d"
arxiv_export_xml_sha256: "788a75d2542c39fa5501ed6fc55e1c167995b4d67745f8906a36850ee2af816b"
datacite_json_sha256: "396587912f93b406cce799727db66e1a0d2e9bcd0cb178c4c49f7a5baeb8601e"
digest_artifact_sha256: "a835bb1baadd71d1624c258a53c8302e6821f4d9c7a46d64a1a4bf65a98e1613"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-21
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260921]]"
tags: [paper, external-literature, all-topics-arxiv-digest, metadata-only]
---

# ME-Dex 1.0: Bringing Heterogeneous Tactile Sensing into World Action Modeling

> **Verification boundary:** Identity, author order, year, current version/status, categories, author abstract, landing page, and arXiv repository DOI were checked against the live official arXiv record, the official arXiv export API, and DataCite. The repository DOI does not establish journal publication or peer review. The full paper, tables, figures, methods, and results have not been independently audited.

## Current record status

The current arXiv record is active. Scientific eligibility, comparability, independence, and peer-review status have not been assessed from metadata alone.

## Contribution

### Author-reported abstract

> World Action Models bring the predictive capabilities of video models into robot action generation, providing a rich foundation for modeling future visual states. Tactile sensing complements this foundation with direct measurements of physical interaction. Some existing methods use tactile features as conditioning inputs without jointly predicting future tactile states, visual observations, and actions. Our key insight is that tactile signals, like video, provide observations of the evolving world state and should be modeled as future observations alongside video. We present ME-Dex-1.0 (MachEmbodied-Dex-1.0), a unified World Action Tactile Model for joint visual, tactile, and action learning. ME-Dex-1.0 adopts a Mixture-of-Transformers architecture comprising a Video Expert, a Tactile Expert, and an Action Expert, all trained with flow matching. We use shared attention connects the experts in intermediate layers, allowing action generation to draw on learned representations of visual and tactile dynamics during joint denoising. To support multi-source heterogeneous tactile inputs, a Canonical Hand Model and a Unified Tactile Autoencoder map tactile observations from different embodiments and sensing layouts into shared spatial and latent spaces. To address the limited availability of paired visual, tactile, and action data, we develop the Agentic Tactile Data Engine, an agent-based data production platform. It supplements RoboTwin and DexJoCo with tactile data recorded directly from force sensors during trajectory replay in simulation. Experiments on the RoboTwin, DexJoCo, and ManiFeel simulation platforms, together with real robot evaluations, demonstrate improved manipulation performance using both grippers and dexterous hands equipped with tactile sensing.

## Digest context

This identity was nominated by the user-provided All-Topics arXiv Digest for 2026-09-21 (digest artifact SHA-256 `a835bb1baadd71d1624c258a53c8302e6821f4d9c7a46d64a1a4bf65a98e1613`). The digest's 9D interpretation is not attributed to the authors and is not imported here as paper-reported evidence.

### Digest classification

- Digest verdict: **promote**
- Lane: **heterogeneous tactile sensing / WAM**
- Digest section: promote/watch list

### Digest-provided relevance

The following interpretation came from the user-supplied Sep 21 digest; it is not a verified quotation or full-text finding.

**What it adds:** Introduces a unified heterogeneous tactile-sensing resource for bringing tactile signals into WAM-style dexterous policies.

**9D read:** Promote because tactile heterogeneity is becoming a data substrate, not just a sensor detail.

**Caveat:** Dataset/platform-like, not a scoring method.

## System and setting

Not independently extracted beyond the author-reported abstract.

## Empirical findings

No atomic external claim note has been created. Numerical, causal, or comparative claims remain ineligible for load-bearing synthesis until checked against immutable full text.

## Methods and controls

Pending full-text extraction.

## Boundary conditions

This record establishes identity and discoverability only. It does not establish proposition-level comparability with a 9D experiment, scientific independence, external consensus, or implementation readiness.

## Limitations

Metadata-level curation cannot verify intervention fidelity, comparator adequacy, uncertainty, effect sizes, implementation details, or research-group and dataset lineage.

## Local corpus occurrence

- Corpus snapshot: `[[Corpus Snapshot Receipt|corpus-92b04db81c08890e2d3e26df]]`.
- Exact-ID FTS phrase hits: `0`.
- Full-body substring scan of the indexed corpus (4,320 documents): `0`.
- This paper was nominated by the user-provided Sep 21 digest and is absent from the bound Sep 4 source snapshot.
- Snapshot absence is a coverage boundary, not evidence about scientific support.

## Exact source locations

- Current record page (fetched and hashed for this curation): https://arxiv.org/abs/2609.21449
- Latest versioned abstract: https://arxiv.org/abs/2609.21449v1
- Latest versioned PDF: https://arxiv.org/pdf/2609.21449v1
- Official export API record: https://export.arxiv.org/api/query?id_list=2609.21449
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.21449
- Published: `2026-09-18`; latest revision (v1): `2026-09-18`
- Version history: v1 (2026-09-18)
- Retrieved arXiv HTML SHA-256: `3f919edad5db302ef7881f83f53fe5e863818316ff1d6a92f9db67c066acc11d`
- Retrieved export API XML SHA-256: `788a75d2542c39fa5501ed6fc55e1c167995b4d67745f8906a36850ee2af816b`
- Retrieved DataCite JSON SHA-256: `396587912f93b406cce799727db66e1a0d2e9bcd0cb178c4c49f7a5baeb8601e`

## Related work

- [[SYN-ALL-TOPICS-ARXIV-DIGEST-20260921|All-Topics arXiv Digest for 9D Lanes, 2026-09-21]]
- [[Literature Map]]

## Extraction audit

- [x] Metadata and submission history verified against the live official arXiv page
- [x] DOI/arXiv title, author order, year, and landing-page agreement checked through DataCite
- [x] Latest arXiv version and withdrawal status recorded
- [x] Author abstract copied from official page metadata
- [x] Exact-ID source-index occurrence recorded (corpus snapshot bound)
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
