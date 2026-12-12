---
type: paper
provenance: external-literature
paper_id: PPR-DOI-12A5152BCC6FFB83
title: "GaugeDefect: Detecting Surface Anomalies by Curvature of Feature Transport"
authors: ["Yefan Wang"]
year: 2026
doi: "10.48550/arxiv.2609.13282"
doi_type: arxiv-repository-doi
arxiv: "2609.13282v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2609.13282"
latest_url: "https://arxiv.org/abs/2609.13282"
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
digest_dates: ["2026-09-15"]
source_paths: ["https://arxiv.org/abs/2609.13282v1", "https://arxiv.org/pdf/2609.13282v1", "https://api.datacite.org/dois/10.48550/arxiv.2609.13282"]
source_index_hit_count: 0
representative_source_path: null
representative_source_sha256: null
arxiv_abs_html_sha256: "a8c78f0670b7d44efbc2ac0cf55ded2f87e6b2f53d4be2e8560b9886d6038594"
datacite_json_sha256: "8aab211d623e65657b87ceee7ddd749a251dbb26a4c31a0c9ab7c440ba45cdda"
folded_digest_sha256: "164d13f1097ce5d51a6e382e32ed1fa3b272e76499c8a00ee17c5113c5e94061"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-19
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-folded-arxiv-digest
tags: [paper, external-literature, folded-arxiv-digest, metadata-only]
---

# GaugeDefect: Detecting Surface Anomalies by Curvature of Feature Transport

> **Verification boundary:** Identity, author order, year, current version/status, categories, author abstract, landing page, and arXiv repository DOI were checked against the live official arXiv page and DataCite. The repository DOI does not establish journal publication or peer review. The full paper, tables, figures, methods, and results have not been independently audited.

## Current record status

The current arXiv record is active. Scientific eligibility, comparability, independence, and peer-review status have not been assessed from metadata alone.

## Contribution

### Author-reported abstract

> Industrial anomaly localization has advanced rapidly with feature-based, reconstruction-based, and distillation-based methods. Most of these methods score a region by asking how unusual its local appearance or feature representation is with respect to normal training images. This is a strong and practical formulation. In this work, we study a complementary geometric cue for cases where an abnormal region may still contain locally plausible visual features. Thin scratches, small dents, and disrupted repeated patterns often do not make every local patch individually abnormal; instead, they disturb how nearby features vary and connect across the surface. We propose GaugeDefect, a geometric method for surface anomaly localization based on the curvature of feature transport. Given a feature lattice, we estimate a local feature frame at each node and compute orthogonal transports between neighboring frames. The accumulated transport around a small closed loop gives a holonomy matrix, whose deviation from identity measures feature-transport curvature. After calibration on normal training images, unusually large curvature indicates a local inconsistency in the feature field. The curvature here is not the physical curvature of the inspected object, but a representation-space measure of neighborhood inconsistency. This makes the method applicable to curved surfaces, textured materials, and non-planar industrial objects. Its main role is to improve localization of subtle surface disruptions, while often producing sharper responses near defect boundaries as a natural consequence of the curvature signal.

## Folded-digest context

This identity was nominated by the user-provided folded Sep 14–18 all-topics digest on: 2026-09-15. The digest's 9D interpretation is not attributed to the authors and is not imported here as paper-reported evidence.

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
- Exact-ID FTS hits: `0`.
- This paper was nominated by the user-provided folded digest and is absent from the bound Sep 4 source snapshot.
- Snapshot absence is a coverage boundary, not evidence about scientific support.

## Exact source locations

- Versioned abstract: https://arxiv.org/abs/2609.13282v1
- Versioned PDF: https://arxiv.org/pdf/2609.13282v1
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.13282
- Published: `2026-09-08`; latest revision: `2026-09-08`
- Retrieved arXiv HTML SHA-256: `a8c78f0670b7d44efbc2ac0cf55ded2f87e6b2f53d4be2e8560b9886d6038594`
- Retrieved DataCite JSON SHA-256: `8aab211d623e65657b87ceee7ddd749a251dbb26a4c31a0c9ab7c440ba45cdda`

## Related work

- [[SYN-FOLDED-ALL-TOPICS-ARXIV-DIGEST-20260918|Folded Sep 14–18 arXiv digest index]]
- [[Literature Map]]

## Extraction audit

- [x] Metadata and submission history verified against the live official arXiv page
- [x] DOI/arXiv title, author order, year, and landing-page agreement verified through DataCite
- [x] Latest arXiv version and withdrawal status recorded
- [x] Author abstract copied from official page metadata
- [x] Exact-ID source-index occurrence recorded
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
