---
type: paper
provenance: external-literature
paper_id: PPR-DOI-A500ADCCA605F9CA
title: "MT-WAM: Reorienting the One-Pass Predictive Representation Toward Action Generation"
authors: ["Yiguang Yang", "Jiankun Peng", "Xiaoming Wang", "Yiran Zhang", "Zhibo Fang"]
year: 2026
doi: "10.48550/arxiv.2609.21474"
doi_type: arxiv-repository-doi
arxiv: "2609.21474v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2609.21474"
latest_url: "https://arxiv.org/abs/2609.21474"
identity_status: verified-arxiv+datacite-doi
publication_status: arxiv-preprint
eligibility_status: metadata-only-not-assessed
withdrawal_notice: null
peer_review_status: not-established-by-repository-doi
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.CV", "cs.RO"]
primary_category: "cs.CV"
digest_dates: ["2026-09-21"]
digest_status: "watch"
digest_lane: "WAM action-generation representation"
source_paths: ["https://export.arxiv.org/api/query?id_list=2609.21474", "https://arxiv.org/abs/2609.21474", "https://arxiv.org/pdf/2609.21474", "https://api.datacite.org/dois/10.48550/arxiv.2609.21474"]
source_index_hit_count: 0
representative_source_path: null
representative_source_sha256: null
arxiv_abs_html_sha256: "9c77b8aefbcacc102a19123c932df2e81c059bbf11c9a960a3bfa9f191276187"
arxiv_export_xml_sha256: "29f584307e04b33392c3a0ea40648e0779d11cbf59b200989974b1405a1f0d48"
datacite_json_sha256: "e349e4d82a881724d1740c43840b1892ffc66873f6f8d4fb805f3bb7b96d6759"
digest_artifact_sha256: "a835bb1baadd71d1624c258a53c8302e6821f4d9c7a46d64a1a4bf65a98e1613"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-21
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260921]]"
tags: [paper, external-literature, all-topics-arxiv-digest, metadata-only]
---

# MT-WAM: Reorienting the One-Pass Predictive Representation Toward Action Generation

> **Verification boundary:** Identity, author order, year, current version/status, categories, author abstract, landing page, and arXiv repository DOI were checked against the live official arXiv record, the official arXiv export API, and DataCite. The repository DOI does not establish journal publication or peer review. The full paper, tables, figures, methods, and results have not been independently audited.

## Current record status

The current arXiv record is active. Scientific eligibility, comparability, independence, and peer-review status have not been assessed from metadata alone.

## Contribution

### Author-reported abstract

> Fast-WAM shows that video-action co-training improves control without generating future video at inference, making the representation from a single video diffusion Transformer forward central to action generation. However, future-observation prediction does not explicitly prioritize the future dynamics and visual structure needed for control. We present MT-WAM, which retains the original training objectives and adds complementary supervision for future two-dimensional point trajectories and visual features. A lightweight dual-stream branch copied from the video backbone's final blocks provides target-specific processing, while a structured attention mask prevents cross-stream attention. Motion-stream tokens supply additional dynamics conditions to the action expert. Future visual-feature prediction provides supervision in a feature space that captures object and spatial structure. This supervision trains the video backbone to provide more informative visual context for action generation under changing visual conditions, without adding visual-feature-stream tokens to action conditioning. At inference, MT-WAM uses video and motion caches computed once per replan and skips future-video prediction. Without additional embodied policy pretraining, MT-WAM achieves 98.2% success on LIBERO and 73.7% on LIBERO-Plus, exceeding Fast-WAM by 23.8 percentage points on the latter. On RoboTwin 2.0 Clean2Rand, Random success increases from 6.30% to 19.40%; across four real-world tasks, average success increases from 67.0% to 77.8%.

## Digest context

This identity was nominated by the user-provided All-Topics arXiv Digest for 2026-09-21 (digest artifact SHA-256 `a835bb1baadd71d1624c258a53c8302e6821f4d9c7a46d64a1a4bf65a98e1613`). The digest's 9D interpretation is not attributed to the authors and is not imported here as paper-reported evidence.

### Digest classification

- Digest verdict: **watch**
- Lane: **WAM action-generation representation**
- Digest section: promote/watch list

### Digest-provided relevance

The following interpretation came from the user-supplied Sep 21 digest; it is not a verified quotation or full-text finding.

**What it adds:** Reorients one-pass WAM predictive representations toward action generation and control-relevant future dynamics.

**9D read:** Watch for representation-to-action tension in WAMs.

**Caveat:** WAM representation design, not curriculum.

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

- Current record page (fetched and hashed for this curation): https://arxiv.org/abs/2609.21474
- Latest versioned abstract: https://arxiv.org/abs/2609.21474v1
- Latest versioned PDF: https://arxiv.org/pdf/2609.21474v1
- Official export API record: https://export.arxiv.org/api/query?id_list=2609.21474
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.21474
- Published: `2026-09-18`; latest revision (v1): `2026-09-18`
- Version history: v1 (2026-09-18)
- Retrieved arXiv HTML SHA-256: `9c77b8aefbcacc102a19123c932df2e81c059bbf11c9a960a3bfa9f191276187`
- Retrieved export API XML SHA-256: `29f584307e04b33392c3a0ea40648e0779d11cbf59b200989974b1405a1f0d48`
- Retrieved DataCite JSON SHA-256: `e349e4d82a881724d1740c43840b1892ffc66873f6f8d4fb805f3bb7b96d6759`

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
