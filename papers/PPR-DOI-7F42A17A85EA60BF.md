---
type: paper
provenance: external-literature
paper_id: PPR-DOI-7F42A17A85EA60BF
title: "InfiNoVA: Infinite Novel View Augmentation for Viewpoint Invariant Robot Policies"
authors: ["Sai Puneeth Reddy Gottam", "Elmar Rueckert", "Vedant Dave"]
year: 2026
doi: "10.48550/arxiv.2609.27734"
doi_type: arxiv-repository-doi
arxiv: "2609.27734v1"
arxiv_version: v1
prior_arxiv_versions: []
url: "https://doi.org/10.48550/arxiv.2609.27734"
latest_url: "https://arxiv.org/abs/2609.27734"
identity_status: verified-arxiv+datacite-doi
datacite_title_agrees: true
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
digest_dates: ["2026-09-24"]
digest_priority: "Promote"
digest_section: "World models, robotics foundation models, and action representations"
digest_announcement: "New listing"
source_paths: ["https://export.arxiv.org/api/query?id_list=2609.27734", "https://arxiv.org/abs/2609.27734", "https://arxiv.org/pdf/2609.27734", "https://api.datacite.org/dois/10.48550/arxiv.2609.27734"]
source_index_hit_count: 0
arxiv_abs_html_sha256: "1582290a0346f6bea9a47c981185cce376e7854329639d17dd4187ee76b6e5a8"
datacite_json_sha256: "48159fecfa692fc971cfea3d27ab4d8edd5fdf5c700095ff2b9f44011f758b4d"
digest_artifact_sha256: "023b3acce6b5ef5c5f77c640e8987c24806ab5935ccd53c20ea490608a424e48"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-24
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260924]]"
c2c_relevance: "excluded"
tags: [paper, external-literature, all-topics-arxiv-digest, metadata-only]
---

# InfiNoVA: Infinite Novel View Augmentation for Viewpoint Invariant Robot Policies

> **Verification boundary:** Identity, author order, year, current version/status, categories, author abstract, landing page, and arXiv repository DOI were checked against the live official arXiv record, the official arXiv export API, and DataCite on 2026-09-24. The repository DOI does not establish journal publication or peer review. The full paper, tables, figures, methods, and results have not been independently audited here. The digest's "verified finding" column is user-supplied triage that reports targeted abstract/full-text checks by the digest author, not an audit performed for this note.

## Current record status

The current arXiv record is active (no withdrawal notice on the live abstract page). Scientific eligibility, comparability, independence, and peer-review status have not been assessed from metadata alone.

## Contribution

### Author-reported abstract

> Vision-Language-Action (VLA) policies often rely strongly on the camera viewpoints seen during training, causing substantial performance degradation when deployed from unseen perspectives. Collecting demonstrations from sufficiently diverse physical viewpoints is expensive and still provides only sparse coverage of the viewpoint space. We introduce InfiNoVA, a data-augmentation framework that converts synchronized multi-camera demonstrations into a dense distribution of geometrically consistent training views. InfiNoVA reconstructs each manipulation trajectory as a time-varying 3D Gaussian representation and renders novel observations from sampled camera poses while preserving the original state-action correspondence. This explicit scene representation improves frame-level fidelity and temporal consistency while reducing task-critical hallucinations observed in generative novel-view synthesis. Across four real-world manipulation tasks, policies trained with InfiNoVA achieve 5.4x higher average success under unseen randomized viewpoints than both VISTA-based augmentation and the unaugmented policy. InfiNoVA further achieves 1.7x higher success than training directly on all five physical camera views. These results show that dense, geometrically grounded viewpoint augmentation provides a practical route toward camera-robust robot policies without modifying the underlying policy architecture.

## Digest context

This identity was nominated by the user-provided All-Topics arXiv Digest for 2026-09-24 (digest artifact SHA-256 `023b3acce6b5ef5c5f77c640e8987c24806ab5935ccd53c20ea490608a424e48`, frozen at [[attachments/digests/all-topics-arxiv-digest-20260924|attachments/digests/all-topics-arxiv-digest-20260924.md]]). The digest's 9D interpretation is not attributed to the authors and is not imported as paper-reported evidence.

### Digest classification

- Digest priority: **Promote**
- Ledger section: **World models, robotics foundation models, and action representations**
- Listing status: New listing

### Digest-provided finding and assessment

The following came from the user-supplied Sep 24 digest; it is not a verified quotation from this note's own extraction.

**Digest "verified finding":** InfiNoVA creates temporally consistent novel views with dynamic 3D Gaussians while retaining state-action correspondence, improving unseen-view performance on four real tasks.

**Digest use / limitation:** A concrete augmentation action; compare benefit per rendering/training cost with collecting additional views.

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
- Full-body substring scan of the indexed source corpus (4,320 documents) for `2609.27734`: `0`.
- Snapshot absence is a coverage boundary, not evidence about scientific support.

## Exact source locations

- Current record page (fetched and hashed for this curation): https://arxiv.org/abs/2609.27734
- Latest versioned abstract: https://arxiv.org/abs/2609.27734v1
- Latest versioned PDF: https://arxiv.org/pdf/2609.27734v1
- Official export API record: https://export.arxiv.org/api/query?id_list=2609.27734
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.27734
- Published: `2026-09-23`; latest update: `2026-09-23`
- Version history on live page: v1
- Retrieved arXiv abstract-page HTML SHA-256: `1582290a0346f6bea9a47c981185cce376e7854329639d17dd4187ee76b6e5a8`
- Retrieved DataCite JSON SHA-256: `48159fecfa692fc971cfea3d27ab4d8edd5fdf5c700095ff2b9f44011f758b4d`

## Related work

- [[SYN-ALL-TOPICS-ARXIV-DIGEST-20260924|All-Topics arXiv Digest for 9D, 2026-09-24]]
- [[Literature Map]]

## Extraction audit

- [x] Metadata and submission history verified against the live official arXiv page
- [x] DOI/arXiv title, author order, year, and landing-page agreement checked through DataCite
- [x] Latest arXiv version and withdrawal status recorded
- [x] Author abstract copied from official export API metadata
- [x] Exact-ID source-index occurrence recorded (corpus snapshot bound)
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

## C2C relevance (classified 2026-09-24)

- Disposition against the frozen proposition in [[SYN-C2C-LATENT-BRIDGE-INTERPRETABILITY-CONTINUATION-20260923]]: **excluded**.
- Reason: outside the frozen C2C proposition: robotics/world-model lane
