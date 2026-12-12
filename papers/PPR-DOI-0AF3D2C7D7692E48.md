---
type: paper
provenance: external-literature
paper_id: PPR-DOI-0AF3D2C7D7692E48
title: "FAN: Foresight Action Normalization for Continual Adaptation of Vision-Language-Action Models"
authors: ["Yijun Hong", "Jiarun Zhu", "Xiaoquan Sun", "Le Xu", "Qijun He", "Xin Jin", "Mingqi Yuan", "Wenjun Zeng", "Jiayu Chen"]
year: 2026
doi: "10.48550/arxiv.2609.21358"
doi_type: arxiv-repository-doi
arxiv: "2609.21358v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2609.21358"
latest_url: "https://arxiv.org/abs/2609.21358"
identity_status: verified-arxiv+datacite-doi
publication_status: arxiv-preprint
eligibility_status: metadata-only-not-assessed
withdrawal_notice: null
peer_review_status: not-established-by-repository-doi
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.RO"]
primary_category: "cs.RO"
digest_dates: ["2026-09-21"]
digest_status: "promote hard"
digest_lane: "continual VLA adaptation / action normalization"
source_paths: ["https://export.arxiv.org/api/query?id_list=2609.21358", "https://arxiv.org/abs/2609.21358", "https://arxiv.org/pdf/2609.21358", "https://api.datacite.org/dois/10.48550/arxiv.2609.21358"]
source_index_hit_count: 0
representative_source_path: null
representative_source_sha256: null
arxiv_abs_html_sha256: "e1bc6b8312748b7ef41c140dbc3321cc01405d519342e913b26a9370363d97f4"
arxiv_export_xml_sha256: "158041a1dde62ba0d2aa0a6305a95148910bdce73563f76f7f7781f3b9b04c6e"
datacite_json_sha256: "dbafda53ab3e41538da6e92ed7d95edb34ebe97ad240c6a48884cc94ead70652"
digest_artifact_sha256: "a835bb1baadd71d1624c258a53c8302e6821f4d9c7a46d64a1a4bf65a98e1613"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-21
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260921]]"
tags: [paper, external-literature, all-topics-arxiv-digest, metadata-only]
---

# FAN: Foresight Action Normalization for Continual Adaptation of Vision-Language-Action Models

> **Verification boundary:** Identity, author order, year, current version/status, categories, author abstract, landing page, and arXiv repository DOI were checked against the live official arXiv record, the official arXiv export API, and DataCite. The repository DOI does not establish journal publication or peer review. The full paper, tables, figures, methods, and results have not been independently audited.

## Current record status

The current arXiv record is active. Scientific eligibility, comparability, independence, and peer-review status have not been assessed from metadata alone.

## Contribution

### Author-reported abstract

> Vision-Language-Action (VLA) models pre-trained on large-scale, closed datasets have demonstrated remarkable success across diverse robotic manipulation tasks. However, their long-term real-world deployment necessitates continuously acquiring new skills while retaining previously learned capabilities. While pioneering works have explored continual VLA adaptation using techniques such as experience replay and reinforcement fine-tuning, they overlook a foundational mechanism: action normalization, which determines the underlying coordinate system in which policies perceive and execute physical actions. To bridge this gap, we systematically evaluate five normalization strategies across four real-world task streams covering single-arm and bimanual manipulation. Our analysis reveals that existing protocols induce severe failure modes due to inter-task coordinate drift, limited motion coverage, or train-test coordinate mismatches. Motivated by these insights, we formulate three core design principles: consistency, coverage, and causality (3C), and introduce foresight action normalization (FAN). FAN estimates normalization statistics once from a small, task-independent calibration set prior to continual learning and freezes them throughout adaptation. Across all evaluated streams, FAN achieves the highest performance and demonstrates consistent robustness, providing insightful guidance for building stable action representations in achieving effective lifelong VLA adaptation.

## Digest context

This identity was nominated by the user-provided All-Topics arXiv Digest for 2026-09-21 (digest artifact SHA-256 `a835bb1baadd71d1624c258a53c8302e6821f4d9c7a46d64a1a4bf65a98e1613`). The digest's 9D interpretation is not attributed to the authors and is not imported here as paper-reported evidence.

### Digest classification

- Digest verdict: **promote hard**
- Lane: **continual VLA adaptation / action normalization**
- Digest section: promote/watch list

### Digest-provided relevance

The following interpretation came from the user-supplied Sep 21 digest; it is not a verified quotation or full-text finding.

**What it adds:** Makes action normalization a central mechanism for continual VLA adaptation and retention, treating coordinate choice as part of the learned physical-action representation.

**9D read:** Promote hard because it makes a mundane preprocessing choice into a model-state and retention variable; this belongs in \(H_t\) and update-condition metadata.

**Caveat:** No exact add/delete robot-data value.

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

- Current record page (fetched and hashed for this curation): https://arxiv.org/abs/2609.21358
- Latest versioned abstract: https://arxiv.org/abs/2609.21358v1
- Latest versioned PDF: https://arxiv.org/pdf/2609.21358v1
- Official export API record: https://export.arxiv.org/api/query?id_list=2609.21358
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.21358
- Published: `2026-09-18`; latest revision (v1): `2026-09-18`
- Version history: v1 (2026-09-18)
- arXiv comment field: 9 pages, 6 figures
- Retrieved arXiv HTML SHA-256: `e1bc6b8312748b7ef41c140dbc3321cc01405d519342e913b26a9370363d97f4`
- Retrieved export API XML SHA-256: `158041a1dde62ba0d2aa0a6305a95148910bdce73563f76f7f7781f3b9b04c6e`
- Retrieved DataCite JSON SHA-256: `dbafda53ab3e41538da6e92ed7d95edb34ebe97ad240c6a48884cc94ead70652`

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
