---
type: paper
provenance: external-literature
paper_id: PPR-DOI-6DAC064A89C573E9
title: "VLA-Scope: Shift-Aware Failure Prediction for Vision-Language-Action Models"
authors: ["Kaiwen Zhu", "Dongfang Liu", "Liangkai Liu"]
year: 2026
doi: "10.48550/arxiv.2609.21246"
doi_type: arxiv-repository-doi
arxiv: "2609.21246v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2609.21246"
latest_url: "https://arxiv.org/abs/2609.21246"
identity_status: verified-arxiv+datacite-doi
publication_status: arxiv-preprint
eligibility_status: metadata-only-not-assessed
withdrawal_notice: null
peer_review_status: not-established-by-repository-doi
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.RO", "cs.AI", "cs.CV", "eess.SY"]
primary_category: "cs.RO"
digest_dates: ["2026-09-21"]
digest_status: "promote hard"
digest_lane: "VLA failure prediction / OOD rollouts"
source_paths: ["https://export.arxiv.org/api/query?id_list=2609.21246", "https://arxiv.org/abs/2609.21246", "https://arxiv.org/pdf/2609.21246", "https://api.datacite.org/dois/10.48550/arxiv.2609.21246"]
source_index_hit_count: 0
representative_source_path: null
representative_source_sha256: null
arxiv_abs_html_sha256: "8da8564b042ddcb68840ee4c397bd28ccee942ff7272a2c6c21bba1c61f2a4a3"
arxiv_export_xml_sha256: "02f254c118745167a75be3f93dc20eb3d68642ee153fb2945b515c4872dc9d57"
datacite_json_sha256: "da073d5ea1eb205d917802d19e44ec7dac20a4d893c96b589511ffddf8daa56a"
digest_artifact_sha256: "a835bb1baadd71d1624c258a53c8302e6821f4d9c7a46d64a1a4bf65a98e1613"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-21
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260921]]"
tags: [paper, external-literature, all-topics-arxiv-digest, metadata-only]
---

# VLA-Scope: Shift-Aware Failure Prediction for Vision-Language-Action Models

> **Verification boundary:** Identity, author order, year, current version/status, categories, author abstract, landing page, and arXiv repository DOI were checked against the live official arXiv record, the official arXiv export API, and DataCite. The repository DOI does not establish journal publication or peer review. The full paper, tables, figures, methods, and results have not been independently audited.

## Current record status

The current arXiv record is active. Scientific eligibility, comparability, independence, and peer-review status have not been assessed from metadata alone.

## Contribution

### Author-reported abstract

> Vision-language-action (VLA) models map visual observations and natural-language instructions to robotic actions, but distribution shifts can compromise their reliability. Because these models may still succeed under out-of-distribution (OOD) conditions, detecting OOD inputs alone is insufficient to predict execution failure. In this paper, we introduce VLA-Scope, a two-stage framework that combines input-shift characterization with execution history to predict failure during OOD rollouts. The first stage uses pooled image and language representations to detect OOD inputs and classify their shift categories. For inputs flagged as OOD, the second stage combines the predicted category, action-prefix features, and execution progress features. A logistic regression model shared across shift categories updates failure risk as execution proceeds. We evaluate the framework with OpenVLA on ten LIBERO-Spatial tasks using leave-one-group-out cross-validation. OOD detection achieves a ROC-AUC of 0.9454, and shift classification achieves 91% accuracy. Evaluated independently of the OOD gate on all 1,400 OOD rollouts, the failure predictor achieves a ROC-AUC of 0.8497 after 60 executed actions, compared with 0.7906 without execution progress features. It also achieves a higher ROC-AUC than the evaluated ActProbe and SAFE-MLP baselines. These results suggest that combining action features with temporally aggregated execution step representations improves failure prediction under input shifts.

## Digest context

This identity was nominated by the user-provided All-Topics arXiv Digest for 2026-09-21 (digest artifact SHA-256 `a835bb1baadd71d1624c258a53c8302e6821f4d9c7a46d64a1a4bf65a98e1613`). The digest's 9D interpretation is not attributed to the authors and is not imported here as paper-reported evidence.

### Digest classification

- Digest verdict: **promote hard**
- Lane: **VLA failure prediction / OOD rollouts**
- Digest section: promote/watch list

### Digest-provided relevance

The following interpretation came from the user-supplied Sep 21 digest; it is not a verified quotation or full-text finding.

**What it adds:** Predicts execution failure in OOD VLA rollouts using action features and temporally aggregated execution-step representations.

**9D read:** Promote hard as a failure-prediction primitive for VLA rollouts; it helps decide when a trajectory or update is unsafe or unpromising.

**Caveat:** Failure prediction is not a curation policy unless tied to update actions.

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

- Current record page (fetched and hashed for this curation): https://arxiv.org/abs/2609.21246
- Latest versioned abstract: https://arxiv.org/abs/2609.21246v1
- Latest versioned PDF: https://arxiv.org/pdf/2609.21246v1
- Official export API record: https://export.arxiv.org/api/query?id_list=2609.21246
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.21246
- Published: `2026-09-18`; latest revision (v1): `2026-09-18`
- Version history: v1 (2026-09-18)
- arXiv comment field: 9 pages, 3 figures
- Retrieved arXiv HTML SHA-256: `8da8564b042ddcb68840ee4c397bd28ccee942ff7272a2c6c21bba1c61f2a4a3`
- Retrieved export API XML SHA-256: `02f254c118745167a75be3f93dc20eb3d68642ee153fb2945b515c4872dc9d57`
- Retrieved DataCite JSON SHA-256: `da073d5ea1eb205d917802d19e44ec7dac20a4d893c96b589511ffddf8daa56a`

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
