---
type: paper
provenance: external-literature
paper_id: PPR-DOI-51B75E9E1CE5EF38
title: "ForeTac-VLA: A Forecasting-Based Tactile-Vision-Language-Action Model for Contact-Rich Robotic Manipulation"
authors: ["Zhengyu Tao", "Xin Li", "Xin Wang"]
year: 2026
doi: "10.48550/arxiv.2609.20980"
doi_type: arxiv-repository-doi
arxiv: "2609.20980v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2609.20980"
latest_url: "https://arxiv.org/abs/2609.20980"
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
digest_status: "promote/watch"
digest_lane: "forecasting-based tactile VLA"
source_paths: ["https://export.arxiv.org/api/query?id_list=2609.20980", "https://arxiv.org/abs/2609.20980", "https://arxiv.org/pdf/2609.20980", "https://api.datacite.org/dois/10.48550/arxiv.2609.20980"]
source_index_hit_count: 0
representative_source_path: null
representative_source_sha256: null
arxiv_abs_html_sha256: "0ec4b748d2a988f2bc7e19e8049b1b0415f5a275ab2eca6e80a57f7dcd162f19"
arxiv_export_xml_sha256: "053cab44c76c515278c9fce3533aaaf32f404dcfc954406dc0ec20cf7cadb965"
datacite_json_sha256: "f51158a74e7b50235150c1e16dd85154b76ed4e6c3066febcc8bfe2068c2dcbc"
digest_artifact_sha256: "a835bb1baadd71d1624c258a53c8302e6821f4d9c7a46d64a1a4bf65a98e1613"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-21
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260921]]"
tags: [paper, external-literature, all-topics-arxiv-digest, metadata-only]
---

# ForeTac-VLA: A Forecasting-Based Tactile-Vision-Language-Action Model for Contact-Rich Robotic Manipulation

> **Verification boundary:** Identity, author order, year, current version/status, categories, author abstract, landing page, and arXiv repository DOI were checked against the live official arXiv record, the official arXiv export API, and DataCite. The repository DOI does not establish journal publication or peer review. The full paper, tables, figures, methods, and results have not been independently audited.

## Current record status

The current arXiv record is active. Scientific eligibility, comparability, independence, and peer-review status have not been assessed from metadata alone.

## Contribution

### Author-reported abstract

> Vision-language-action (VLA) models have demonstrated strong capabilities in robotic manipulation, yet their reliance on visual perception limits robustness in contact-rich environments, where critical physical interaction states may not be visually observable. Existing tactile-enhanced VLA methods improve physical grounding using observed tactile feedback, but most remain largely reactive rather than explicitly modeling how contact may evolve. Therefore, we propose ForeTac-VLA, a forecasting-based tactile-vision-language fusion model that predicts future tactile states to guide action generation. Specifically, ForeTac-VLA encodes recent tactile observations into temporal representations and integrates them with vision-language features through bidirectional cross-attention. Further, a transformer-based forecasting module predicts multi-step future tactile states, enabling the model to reason jointly over observed and anticipated contact. Finally, the fused multimodal representations and predicted future tactile states are fed into the VLA backbone to condition action generation. To stabilize training, a ground-truth-to-prediction curriculum is employed when early forecasts are unreliable. Across four real-world contact-rich manipulation tasks, ForeTac-VLA achieves an average success rate of 95%, outperforming the fine-tuned VLA model by 36.25 percentage points and state-of-the-art tactile-enhanced VLA baselines by over 22 percentage points. ForeTac-VLA also maintains strong performance under low-illumination and visually cluttered conditions. Video demonstrations can be found on https://foretac-vla.github.io/

## Digest context

This identity was nominated by the user-provided All-Topics arXiv Digest for 2026-09-21 (digest artifact SHA-256 `a835bb1baadd71d1624c258a53c8302e6821f4d9c7a46d64a1a4bf65a98e1613`). The digest's 9D interpretation is not attributed to the authors and is not imported here as paper-reported evidence.

### Digest classification

- Digest verdict: **promote/watch**
- Lane: **forecasting-based tactile VLA**
- Digest section: promote/watch list

### Digest-provided relevance

The following interpretation came from the user-supplied Sep 21 digest; it is not a verified quotation or full-text finding.

**What it adds:** Adds a forecasting-based tactile-vision-language-action model for contact-rich robotic manipulation.

**9D read:** Watch as another contact-rich tactile VLA/WAM variant.

**Caveat:** Need full method details before promoting hard.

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

- Current record page (fetched and hashed for this curation): https://arxiv.org/abs/2609.20980
- Latest versioned abstract: https://arxiv.org/abs/2609.20980v1
- Latest versioned PDF: https://arxiv.org/pdf/2609.20980v1
- Official export API record: https://export.arxiv.org/api/query?id_list=2609.20980
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.20980
- Published: `2026-09-17`; latest revision (v1): `2026-09-17`
- Version history: v1 (2026-09-17)
- arXiv comment field: 8 pages, 7 figures
- Retrieved arXiv HTML SHA-256: `0ec4b748d2a988f2bc7e19e8049b1b0415f5a275ab2eca6e80a57f7dcd162f19`
- Retrieved export API XML SHA-256: `053cab44c76c515278c9fce3533aaaf32f404dcfc954406dc0ec20cf7cadb965`
- Retrieved DataCite JSON SHA-256: `f51158a74e7b50235150c1e16dd85154b76ed4e6c3066febcc8bfe2068c2dcbc`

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
