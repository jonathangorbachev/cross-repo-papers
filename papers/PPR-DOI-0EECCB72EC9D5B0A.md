---
type: paper
provenance: external-literature
paper_id: PPR-DOI-0EECCB72EC9D5B0A
title: "HuRo: Robotizing Human Videos for Scalable VLA Pretraining"
authors: ["Jinho Jeong", "Se June Joo", "Jaehyun Kang", "Dongyun Kim", "Yena Kim", "Hanjung Kim", "Seon Joo Kim"]
year: 2026
doi: "10.48550/arxiv.2609.10706"
doi_type: arxiv-repository-doi
arxiv: "2609.10706v3"
arxiv_version: v3
prior_arxiv_versions: ["2609.10706v1", "2609.10706v2"]
url: "https://doi.org/10.48550/arxiv.2609.10706"
latest_url: "https://arxiv.org/abs/2609.10706"
identity_status: verified-arxiv+datacite-doi
publication_status: arxiv-preprint
eligibility_status: metadata-only-not-assessed
withdrawal_notice: null
peer_review_status: not-established-by-repository-doi
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.RO", "cs.CV", "cs.LG"]
primary_category: "cs.RO"
digest_dates: ["2026-09-21"]
digest_status: "promote/watch"
digest_lane: "robotized human-video VLA pretraining"
source_paths: ["https://export.arxiv.org/api/query?id_list=2609.10706", "https://arxiv.org/abs/2609.10706", "https://arxiv.org/pdf/2609.10706", "https://api.datacite.org/dois/10.48550/arxiv.2609.10706"]
source_index_hit_count: 0
representative_source_path: null
representative_source_sha256: null
arxiv_abs_html_sha256: "94b9ce57ed2ad36da43f9af5d48df7d39daf9dcdbe5f402e78188ceb354bdebd"
arxiv_export_xml_sha256: "ec893c9ed08a48aaad60e180d273f25cacef0ad48d6048d6bc33dbd9b3f4724e"
datacite_json_sha256: "ea10eeb5a98e7954d5ea47a5903431ed02ee053ce8c80dd301d565d3566c950f"
digest_artifact_sha256: "a835bb1baadd71d1624c258a53c8302e6821f4d9c7a46d64a1a4bf65a98e1613"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-21
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260921]]"
tags: [paper, external-literature, all-topics-arxiv-digest, metadata-only]
---

# HuRo: Robotizing Human Videos for Scalable VLA Pretraining

> **Verification boundary:** Identity, author order, year, current version/status, categories, author abstract, landing page, and arXiv repository DOI were checked against the live official arXiv record, the official arXiv export API, and DataCite. The repository DOI does not establish journal publication or peer review. The full paper, tables, figures, methods, and results have not been independently audited.

## Current record status

The current arXiv record is active. Scientific eligibility, comparability, independence, and peer-review status have not been assessed from metadata alone.

## Contribution

### Author-reported abstract

> Human video datasets offer an abundant and diverse source of interaction data that can complement expensive real-robot data. To bridge the human-to-robot embodiment gap, existing approaches either robotize videos in task-matched settings or address observation and action alignment separately at scale. In this work, we systematically examine whether robotized human videos can serve as an effective and scalable source of supervision for VLA pretraining. To this end, we develop a robotization pipeline that converts heterogeneous human videos into robot-aligned observations and action trajectories while inferring missing intermediate signals across annotation levels. Using this pipeline, we construct the HuRo dataset, comprising about 630K robotized episodes and 142M processed frames from five human-video sources. Across four real-world manipulation tasks, increasing the amount of robotized pretraining data improves overall completion from 51.5% to 80.3% and OOD completion under spatial and visual shifts from 34.9% to 72.2%. Ablations further show that visual robotization improves OOD robustness and that end-to-end pretraining with retargeted actions outperforms visual-only transfer. Project website: https://3587jjh.github.io/HuRo.

## Digest context

This identity was nominated by the user-provided All-Topics arXiv Digest for 2026-09-21 (digest artifact SHA-256 `a835bb1baadd71d1624c258a53c8302e6821f4d9c7a46d64a1a4bf65a98e1613`). The digest's 9D interpretation is not attributed to the authors and is not imported here as paper-reported evidence.

### Digest classification

- Digest verdict: **promote/watch**
- Lane: **robotized human-video VLA pretraining**
- Digest section: promote/watch list

### Digest-provided relevance

The following interpretation came from the user-supplied Sep 21 digest; it is not a verified quotation or full-text finding.

**What it adds:** Robotizes human videos as scalable supervision for VLA pretraining across the human-to-robot embodiment gap.

**9D read:** Watch for scalable pretraining data generation from human video.

**Caveat:** Robotization pipeline is not itself a value estimator.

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

- Current record page (fetched and hashed for this curation): https://arxiv.org/abs/2609.10706
- Latest versioned abstract: https://arxiv.org/abs/2609.10706v3
- Latest versioned PDF: https://arxiv.org/pdf/2609.10706v3
- Official export API record: https://export.arxiv.org/api/query?id_list=2609.10706
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.10706
- Published: `2026-09-09`; latest revision (v3): `2026-09-18`
- Version history: v1 (2026-09-09); v2 (2026-09-11); v3 (2026-09-18)
- arXiv comment field: Accepted at CoRL 2026
- Retrieved arXiv HTML SHA-256: `94b9ce57ed2ad36da43f9af5d48df7d39daf9dcdbe5f402e78188ceb354bdebd`
- Retrieved export API XML SHA-256: `ec893c9ed08a48aaad60e180d273f25cacef0ad48d6048d6bc33dbd9b3f4724e`
- Retrieved DataCite JSON SHA-256: `ea10eeb5a98e7954d5ea47a5903431ed02ee053ce8c80dd301d565d3566c950f`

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
