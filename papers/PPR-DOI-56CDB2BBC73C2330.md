---
type: paper
provenance: external-literature
paper_id: PPR-DOI-56CDB2BBC73C2330
title: "Fewer Steps, Better Actions: Rethinking Flow-Matching Inference for VLA Policies"
authors: ["Zhipeng Tang", "Xinda Chen", "Weining Rao", "Xiao Li", "Wenting Tan", "Yuning Wang", "Xiao Shi", "Xiaofang Zhao"]
year: 2026
doi: "10.48550/arxiv.2609.21216"
doi_type: arxiv-repository-doi
arxiv: "2609.21216v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2609.21216"
latest_url: "https://arxiv.org/abs/2609.21216"
identity_status: verified-arxiv+datacite-doi
publication_status: arxiv-preprint
eligibility_status: metadata-only-not-assessed
withdrawal_notice: null
peer_review_status: not-established-by-repository-doi
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.RO", "cs.AI"]
primary_category: "cs.RO"
digest_dates: ["2026-09-21"]
digest_status: "watch"
digest_lane: "flow-matching VLA inference"
source_paths: ["https://export.arxiv.org/api/query?id_list=2609.21216", "https://arxiv.org/abs/2609.21216", "https://arxiv.org/pdf/2609.21216", "https://api.datacite.org/dois/10.48550/arxiv.2609.21216"]
source_index_hit_count: 0
representative_source_path: null
representative_source_sha256: null
arxiv_abs_html_sha256: "219b583e383cc0aa2a501639ad1124673deda9d92d9318708a4281807a3f87fe"
arxiv_export_xml_sha256: "95390d571d31b5a68be63a20b6f7fde315cb2f912c120d12a48aaaacd3e45110"
datacite_json_sha256: "cc7bf794779dae4c1babf92d09a80a7e7cb220ce95367497de9bd442eabf0501"
digest_artifact_sha256: "a835bb1baadd71d1624c258a53c8302e6821f4d9c7a46d64a1a4bf65a98e1613"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-21
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260921]]"
tags: [paper, external-literature, all-topics-arxiv-digest, metadata-only]
---

# Fewer Steps, Better Actions: Rethinking Flow-Matching Inference for VLA Policies

> **Verification boundary:** Identity, author order, year, current version/status, categories, author abstract, landing page, and arXiv repository DOI were checked against the live official arXiv record, the official arXiv export API, and DataCite. The repository DOI does not establish journal publication or peer review. The full paper, tables, figures, methods, and results have not been independently audited.

## Current record status

The current arXiv record is active. Scientific eligibility, comparability, independence, and peer-review status have not been assessed from metadata alone.

## Contribution

### Author-reported abstract

> Vision-language-action (VLA) policies based on flow matching generate action chunks through repeated evaluations of an action expert. Increasing the number of integration steps raises inference cost, but does not necessarily improve closed-loop success. We propose Coda, which reallocates part of this integration budget to a single learned endpoint correction. A frozen policy first completes a few-step noise-to-action trajectory; a lightweight Transformer then predicts a demonstration-supervised residual using the candidate action, source noise, and shared observation-prefix cache. Only the corrector is trained. On 50 RoboTwin Easy tasks, five-step Coda improves success from 71.64% to 74.68% over the matched five-step baseline, while reducing forward latency by 30.2% relative to the default ten-step policy. A two-step configuration achieves 71.88% success with a 2.12$\times$ speedup. An independent 13-task control shows a 5.69-percentage-point gain at nearly equal latency, supporting correction as an effective alternative to additional integration. The same design also improves frozen official SmolVLA, raising two-step success from 60.8% to 69.4%. These results show that endpoint correction improves the quality-latency trade-off of frozen flow-matching policies.

## Digest context

This identity was nominated by the user-provided All-Topics arXiv Digest for 2026-09-21 (digest artifact SHA-256 `a835bb1baadd71d1624c258a53c8302e6821f4d9c7a46d64a1a4bf65a98e1613`). The digest's 9D interpretation is not attributed to the authors and is not imported here as paper-reported evidence.

### Digest classification

- Digest verdict: **watch**
- Lane: **flow-matching VLA inference**
- Digest section: promote/watch list

### Digest-provided relevance

The following interpretation came from the user-supplied Sep 21 digest; it is not a verified quotation or full-text finding.

**What it adds:** Rethinks flow-matching inference steps for VLA policies, targeting fewer steps and better actions.

**9D read:** Watch for inference-budget effects in VLA policies.

**Caveat:** Inference optimization, not data value.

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

- Current record page (fetched and hashed for this curation): https://arxiv.org/abs/2609.21216
- Latest versioned abstract: https://arxiv.org/abs/2609.21216v1
- Latest versioned PDF: https://arxiv.org/pdf/2609.21216v1
- Official export API record: https://export.arxiv.org/api/query?id_list=2609.21216
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.21216
- Published: `2026-09-18`; latest revision (v1): `2026-09-18`
- Version history: v1 (2026-09-18)
- arXiv comment field: 15 pages, 6 figures, 7 tables
- Retrieved arXiv HTML SHA-256: `219b583e383cc0aa2a501639ad1124673deda9d92d9318708a4281807a3f87fe`
- Retrieved export API XML SHA-256: `95390d571d31b5a68be63a20b6f7fde315cb2f912c120d12a48aaaacd3e45110`
- Retrieved DataCite JSON SHA-256: `cc7bf794779dae4c1babf92d09a80a7e7cb220ce95367497de9bd442eabf0501`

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
