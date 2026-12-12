---
type: paper
provenance: external-literature
paper_id: PPR-DOI-F5DED40B7783294C
title: "LOCKR: A Hidden-State Trajectory-Guided Planner for Detecting and Repairing Stable-but-Wrong Lock-In in Diffusion Language Models"
authors: ["Guoshenghui Zhao", "Tan Yu", "Weijie Zhao"]
year: 2026
doi: "10.48550/arxiv.2609.27220"
doi_type: arxiv-repository-doi
arxiv: "2609.27220v1"
arxiv_version: v1
prior_arxiv_versions: ["2609.27220v2"]
url: "https://doi.org/10.48550/arxiv.2609.27220"
latest_url: "https://arxiv.org/abs/2609.27220"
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
categories: ["cs.CL"]
primary_category: "cs.CL"
digest_dates: ["2026-09-24"]
digest_priority: "Promote"
digest_section: "Mechanistic interpretability, representation geometry, and causal diagnostics"
digest_announcement: "New listing"
source_paths: ["https://export.arxiv.org/api/query?id_list=2609.27220", "https://arxiv.org/abs/2609.27220", "https://arxiv.org/pdf/2609.27220", "https://api.datacite.org/dois/10.48550/arxiv.2609.27220"]
source_index_hit_count: 0
arxiv_abs_html_sha256: "ead13e45ed3fa5cc92b07287a64e5460840ae5be5f0fba95ab3600ed076578f1"
datacite_json_sha256: "d29b5d0f8b29b7823db935d7903efc521453ed28718e1acba2e881065ed1e9ce"
digest_artifact_sha256: "023b3acce6b5ef5c5f77c640e8987c24806ab5935ccd53c20ea490608a424e48"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-24
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260924]]"
c2c_relevance: "excluded"
tags: [paper, external-literature, all-topics-arxiv-digest, metadata-only]
---

# LOCKR: A Hidden-State Trajectory-Guided Planner for Detecting and Repairing Stable-but-Wrong Lock-In in Diffusion Language Models

> **Verification boundary:** Identity, author order, year, current version/status, categories, author abstract, landing page, and arXiv repository DOI were checked against the live official arXiv record, the official arXiv export API, and DataCite on 2026-09-24. The repository DOI does not establish journal publication or peer review. The full paper, tables, figures, methods, and results have not been independently audited here. The digest's "verified finding" column is user-supplied triage that reports targeted abstract/full-text checks by the digest author, not an audit performed for this note.

## Current record status

The current arXiv record is active (no withdrawal notice on the live abstract page). Scientific eligibility, comparability, independence, and peer-review status have not been assessed from metadata alone.

## Contribution

### Author-reported abstract

> Diffusion language models generate text through iterative denoising, exposing intermediate trajectories before final answers are produced. We identify a recurring reasoning failure, stable-but-wrong lock-in, where an answer stabilizes early around an incorrect value while substantial denoising remains. Surface-level decoding signals such as confidence, entropy, margin, and answer stability are insufficient to reliably distinguish correct from erroneous lock-in. We formulate selective reasoning repair as a lightweight test-time planning problem and propose LOCKR, a hidden-state trajectory-guided planner that decides when to allocate additional computation, expands a structured set of targeted repair branches, and selects the most promising continuation using trajectory-aware verification. Across two diffusion language models and three mathematical reasoning benchmarks, hidden-state trajectories consistently outperform surface signals and single hidden snapshots for both wrong-lock-in detection and repair selection. On natural evaluation distributions, LOCKR yields absolute accuracy gains of 2.21--5.37 percentage points across all five evaluated settings, with repair rates ranging from 22% to 41%. These results establish hidden diffusion trajectories as actionable signals for selective test-time reasoning repair.

## Digest context

This identity was nominated by the user-provided All-Topics arXiv Digest for 2026-09-24 (digest artifact SHA-256 `023b3acce6b5ef5c5f77c640e8987c24806ab5935ccd53c20ea490608a424e48`, frozen at [[attachments/digests/all-topics-arxiv-digest-20260924|attachments/digests/all-topics-arxiv-digest-20260924.md]]). The digest's 9D interpretation is not attributed to the authors and is not imported as paper-reported evidence.

### Digest classification

- Digest priority: **Promote**
- Ledger section: **Mechanistic interpretability, representation geometry, and causal diagnostics**
- Listing status: New listing

### Digest-provided finding and assessment

The following came from the user-supplied Sep 24 digest; it is not a verified quotation from this note's own extraction.

**Digest "verified finding":** LOCKR uses hidden denoising trajectories to detect stable-but-wrong reasoning and allocate targeted repairs; reports 2.21–5.37-point accuracy gains.

**Digest use / limitation:** Positive precedent for trajectories beating single hidden snapshots in a controller, but the controlled action is inference repair, not training-data selection.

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
- Full-body substring scan of the indexed source corpus (4,320 documents) for `2609.27220`: `0`.
- Snapshot absence is a coverage boundary, not evidence about scientific support.

## Exact source locations

- Current record page (fetched and hashed for this curation): https://arxiv.org/abs/2609.27220
- Latest versioned abstract: https://arxiv.org/abs/2609.27220v1
- Latest versioned PDF: https://arxiv.org/pdf/2609.27220v1
- Official export API record: https://export.arxiv.org/api/query?id_list=2609.27220
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.27220
- Published: `2026-09-23`; latest update: `2026-09-23`
- Version history on live page: v1; v2
- Retrieved arXiv abstract-page HTML SHA-256: `ead13e45ed3fa5cc92b07287a64e5460840ae5be5f0fba95ab3600ed076578f1`
- Retrieved DataCite JSON SHA-256: `d29b5d0f8b29b7823db935d7903efc521453ed28718e1acba2e881065ed1e9ce`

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
- Reason: dLLM hidden-state trajectory planner: single-model decoding intervention, outside the bridge proposition
