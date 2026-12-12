---
type: paper
provenance: external-literature
paper_id: PPR-DOI-5263F15E3BD2CC34
title: "GALA: Geometry-Aware Latent Action Modeling for Vision-Language-Action Model Pretraining across Embodiments"
authors: ["Yichen Liu", "Puzhen Yuan", "Xiang Zhu", "Yanjiang Guo", "Jianyu Chen"]
year: 2026
doi: "10.48550/arxiv.2609.21948"
doi_type: arxiv-repository-doi
arxiv: "2609.21948v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2609.21948"
latest_url: "https://arxiv.org/abs/2609.21948"
identity_status: verified-arxiv+datacite-doi
publication_status: arxiv-preprint
eligibility_status: metadata-only-not-assessed
withdrawal_notice: null
peer_review_status: not-established-by-repository-doi
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.RO", "cs.CV"]
primary_category: "cs.RO"
digest_dates: ["2026-09-21"]
digest_status: "promote/watch"
digest_lane: "geometry-aware latent actions across embodiments"
source_paths: ["https://export.arxiv.org/api/query?id_list=2609.21948", "https://arxiv.org/abs/2609.21948", "https://arxiv.org/pdf/2609.21948", "https://api.datacite.org/dois/10.48550/arxiv.2609.21948"]
source_index_hit_count: 0
representative_source_path: null
representative_source_sha256: null
arxiv_abs_html_sha256: "eeee915e84b2c890f063d6fc63c18f78886262fed19193af5308fcc103fd108f"
arxiv_export_xml_sha256: "5582f23cf3ef1f1d417657da2636a23d5095c32b37a86b32f4eba38374b5fc7c"
datacite_json_sha256: "b17ea40bb4737bba9ba68c0c40216c4363fcc161c8e1238d659cf3a4dc52a616"
digest_artifact_sha256: "a835bb1baadd71d1624c258a53c8302e6821f4d9c7a46d64a1a4bf65a98e1613"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-21
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260921]]"
tags: [paper, external-literature, all-topics-arxiv-digest, metadata-only]
---

# GALA: Geometry-Aware Latent Action Modeling for Vision-Language-Action Model Pretraining across Embodiments

> **Verification boundary:** Identity, author order, year, current version/status, categories, author abstract, landing page, and arXiv repository DOI were checked against the live official arXiv record, the official arXiv export API, and DataCite. The repository DOI does not establish journal publication or peer review. The full paper, tables, figures, methods, and results have not been independently audited.

## Current record status

The current arXiv record is active. Scientific eligibility, comparability, independence, and peer-review status have not been assessed from metadata alone.

## Contribution

### Author-reported abstract

> Learning large-scale vision-language-action (VLA) models from multi-embodiment datasets remains challenging due to heterogeneous action spaces across end effectors. Although latent action models (LAMs) can learn embodiment-agnostic action representations from diverse video data, existing image-based LAMs often fail to capture fine-grained end-effector articulation, particularly finger-level geometric changes in human and dexterous robot hands. To address this limitation, we propose GALA, a Geometry-Aware Latent-Action modeling framework that augments image-based latent actions with 3D end-effector geometric motion. However, naively incorporating point clouds yields fine-grained action representations with limited shared semantics, hindering cross-embodiment pretraining. To address this issue, we introduce the Unified End-effector Motion Representation (UEMR), which preserves fine-grained motion information while improving the cross-embodiment generalizability of latent actions. Building upon UEMR, GALA combines visual latent actions that capture scene-level dynamics with geometric latent actions that capture shared fine-grained end-effector articulation, providing effective supervision for VLA pretraining from multi-embodiment data, including action-free ego-centric human videos. Experiments on fine-grained motion probing, cross-embodiment retrieval, and downstream VLA evaluation demonstrate GALA's effectiveness in modeling generalizable fine-grained motions across embodiments, achieving 68.3% RoboCasa-GR1 success rate and 75.5% real-world success rate. Code, appendix, and demos are available at https://puzhenyuan.github.io/GALA-website/.

## Digest context

This identity was nominated by the user-provided All-Topics arXiv Digest for 2026-09-21 (digest artifact SHA-256 `a835bb1baadd71d1624c258a53c8302e6821f4d9c7a46d64a1a4bf65a98e1613`). The digest's 9D interpretation is not attributed to the authors and is not imported here as paper-reported evidence.

### Digest classification

- Digest verdict: **promote/watch**
- Lane: **geometry-aware latent actions across embodiments**
- Digest section: promote/watch list

### Digest-provided relevance

The following interpretation came from the user-supplied Sep 21 digest; it is not a verified quotation or full-text finding.

**What it adds:** Learns geometry-aware latent actions for VLA pretraining across embodiments.

**9D read:** Watch for cross-embodiment latent action geometry.

**Caveat:** Latent action geometry is not closed-loop value.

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

- Current record page (fetched and hashed for this curation): https://arxiv.org/abs/2609.21948
- Latest versioned abstract: https://arxiv.org/abs/2609.21948v1
- Latest versioned PDF: https://arxiv.org/pdf/2609.21948v1
- Official export API record: https://export.arxiv.org/api/query?id_list=2609.21948
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.21948
- Published: `2026-09-18`; latest revision (v1): `2026-09-18`
- Version history: v1 (2026-09-18)
- Retrieved arXiv HTML SHA-256: `eeee915e84b2c890f063d6fc63c18f78886262fed19193af5308fcc103fd108f`
- Retrieved export API XML SHA-256: `5582f23cf3ef1f1d417657da2636a23d5095c32b37a86b32f4eba38374b5fc7c`
- Retrieved DataCite JSON SHA-256: `b17ea40bb4737bba9ba68c0c40216c4363fcc161c8e1238d659cf3a4dc52a616`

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
