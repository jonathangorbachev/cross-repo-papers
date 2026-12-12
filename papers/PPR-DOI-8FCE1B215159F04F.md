---
type: paper
provenance: external-literature
paper_id: PPR-DOI-8FCE1B215159F04F
title: "AlayaVista: Streaming World Modeling from Panoramic States to Perspective Video"
authors: ["Jiaming Tan", "Mingliang Zhai", "Zhen Li", "Yuwei Wu", "Chuanhao Li", "Kaipeng Zhang"]
year: 2026
doi: "10.48550/arxiv.2609.14462"
doi_type: arxiv-repository-doi
arxiv: "2609.14462v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2609.14462"
latest_url: "https://arxiv.org/abs/2609.14462"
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
source_paths: ["https://arxiv.org/abs/2609.14462v1", "https://arxiv.org/pdf/2609.14462v1", "https://api.datacite.org/dois/10.48550/arxiv.2609.14462"]
source_index_hit_count: 0
representative_source_path: null
representative_source_sha256: null
arxiv_abs_html_sha256: "87b74f24b610813296a553713e7ac42db36b96b21429420a917c55f354a92d40"
datacite_json_sha256: "b0111ea5536947bf0558b819900f9d2fae8e1cbff432be167dbe117960d509c5"
folded_digest_sha256: "164d13f1097ce5d51a6e382e32ed1fa3b272e76499c8a00ee17c5113c5e94061"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-19
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-folded-arxiv-digest
tags: [paper, external-literature, folded-arxiv-digest, metadata-only]
---

# AlayaVista: Streaming World Modeling from Panoramic States to Perspective Video

> **Verification boundary:** Identity, author order, year, current version/status, categories, author abstract, landing page, and arXiv repository DOI were checked against the live official arXiv page and DataCite. The repository DOI does not establish journal publication or peer review. The full paper, tables, figures, methods, and results have not been independently audited.

## Current record status

The current arXiv record is active. Scientific eligibility, comparability, independence, and peer-review status have not been assessed from metadata alone.

## Contribution

### Author-reported abstract

> Interactive video world models must maintain broad scene context under camera motion while producing high-fidelity observations with low latency. Existing approaches face a representation trade-off: perspective models operate on local views and must preserve off-screen content over long rollouts, whereas broader spatial coverage is typically obtained by synthesizing full-sphere videos or constructing explicit 3D representations. Motivated by the complementary roles of global context and selective local acuity in visual perception, we present AlayaVista, a camera-controllable streaming video world model that decouples panoramic world evolution from perspective observation synthesis. Given a single perspective image, AlayaVista constructs a 360-degree scene prior using a pretrained panorama expansion model and then evolves the scene as a camera-conditioned panoramic latent state. A latent viewport renderer maps this state to the requested perspective video latents, while a perspective refiner restores details, suppresses artifacts, and performs super-resolution. To support efficient streaming, we adapt the panoramic generator to chunk-autoregressive generation and distill both panoramic generation and perspective refinement into few-step processes. To provide the supervision required by this design, we construct MUGEN, a large-scale real-world panoramic video dataset containing 1,318 hours of videos at resolutions of at least 4K, together with rich semantic and geometric annotations.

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

- Versioned abstract: https://arxiv.org/abs/2609.14462v1
- Versioned PDF: https://arxiv.org/pdf/2609.14462v1
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.14462
- Published: `2026-09-13`; latest revision: `2026-09-13`
- Retrieved arXiv HTML SHA-256: `87b74f24b610813296a553713e7ac42db36b96b21429420a917c55f354a92d40`
- Retrieved DataCite JSON SHA-256: `b0111ea5536947bf0558b819900f9d2fae8e1cbff432be167dbe117960d509c5`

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
