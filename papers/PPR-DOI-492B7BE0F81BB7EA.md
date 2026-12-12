---
type: paper
provenance: external-literature
paper_id: PPR-DOI-492B7BE0F81BB7EA
title: "Spectral Deflation for Factorization-Free Matrix Filtering in Muon and Semidefinite Programming"
authors: ["Haoran Sun", "Shucheng Kang", "Heng Yang"]
year: 2026
doi: "10.48550/arXiv.2609.21102"
doi_type: arxiv-repository-doi
arxiv: "2609.21102v2"
arxiv_version: v2
prior_arxiv_versions: ["2609.21102v1"]
url: "https://doi.org/10.48550/arXiv.2609.21102"
latest_url: "https://arxiv.org/abs/2609.21102"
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
categories: ["math.OC", "math.NA"]
primary_category: "math.OC"
digest_dates: ["2026-09-25"]
digest_priority: "Revisit theory / systems"
digest_section: "Representation geometry, SAEs, spectral features, and optimizer mechanics"
digest_announcement: "Revision; v2; abstract"
digest_link_title: "Spectral Deflation for Factorization-Free Matrix Filtering in Muon and Semidefinite Programming"
source_paths: ["https://export.arxiv.org/api/query?id_list=2609.21102", "https://arxiv.org/abs/2609.21102", "https://arxiv.org/pdf/2609.21102", "https://api.datacite.org/dois/10.48550/arXiv.2609.21102"]
source_index_hit_count: 0
arxiv_abs_html_sha256: "83b6e887d5c1aeb0967d74a8c6a8406c63da966736f813533302291d25e862a9"
datacite_json_sha256: "8cf752706e2e0822bb8a36a07cd808ce1112a4b6984e76cb65cfecf8a781b1dd"
digest_artifact_sha256: "9d33408f85d3495777f619c71ec5109b15bcc19b356e78724b9e1aa36f72c9bc"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-26
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260925]]"
c2c_relevance: "excluded"
tags: [paper, external-literature, all-topics-arxiv-digest, metadata-only]
---

# Spectral Deflation for Factorization-Free Matrix Filtering in Muon and Semidefinite Programming

> **Verification boundary:** Identity, author order, year, current version/status, categories, author abstract, landing page, and arXiv repository DOI were checked against the live official arXiv record, the official arXiv export API, and DataCite on 2026-09-26. The repository DOI does not establish journal publication or peer review. The full paper, tables, figures, methods, and results have not been independently audited here. The digest's "finding" column is user-supplied triage that reports targeted abstract/full-text checks by the digest author, not an audit performed for this note.

## Current record status

The current arXiv record is active (no withdrawal notice on the live abstract page). Scientific eligibility, comparability, independence, and peer-review status have not been assessed from metadata alone.

## Contribution

### Author-reported abstract

> GPU implementations of the Muon optimizer and of first-order semidefinite programming (SDP) solvers share one computational pattern: a matrix factorization is replaced by a fixed-depth polynomial filter applied after normalization. When a few dominant spectral components carry most of the input's scale, normalization pushes the remaining spectrum toward zero, where the filter is least accurate. We propose spectral deflation: estimate the dominant components, remove them, filter the normalized residual with the unchanged filter, and restore them. Deflation preserves the target matrix function, and we prove that it strictly reduces the finite-step error of the classical Newton--Schulz family. Implemented with batched randomized SVD for Muon and warm-started subspace tracking for ADMM, deflation consistently improves GPT-2 pretraining over the corresponding Muon baselines with both the Newton--Schulz and Polar Express mappings, also in wall-clock time, and lowers the KKT residuals of factorization-free ADMM on large-scale SDPs within a similar projection time.

## Digest context

This identity was nominated by the user-provided All-Topics arXiv Digest for 2026-09-25 (digest artifact SHA-256 `9d33408f85d3495777f619c71ec5109b15bcc19b356e78724b9e1aa36f72c9bc`, frozen at [[attachments/digests/all-topics-arxiv-digest-20260925|attachments/digests/all-topics-arxiv-digest-20260925.md]]). The digest's 9D interpretation is not attributed to the authors and is not imported as paper-reported evidence.

### Digest classification

- Digest priority: **Revisit theory / systems**
- Ledger section: **Representation geometry, SAEs, spectral features, and optimizer mechanics**
- Listing status: Revision; v2; abstract
- Digest link title: "Spectral Deflation for Factorization-Free Matrix Filtering in Muon and Semidefinite Programming"

### Digest-provided finding and assessment

The following came from the user-supplied Sep 25 digest; it is not a verified quotation from this note's own extraction.

**Digest finding:** Spectral deflation removes dominant components before a fixed-depth normalized polynomial filter, then restores them, reducing Newton-Schulz error and improving tested Muon training.

**Digest use / limitation:** Spectral tails and numerical filtering can affect update dynamics; distinguish optimizer changes from data changes.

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
- Full-body substring scan of the indexed source corpus (4,320 documents) for `2609.21102`: `0`.
- Snapshot absence is a coverage boundary, not evidence about scientific support.

## Exact source locations

- Current record page (fetched and hashed for this curation): https://arxiv.org/abs/2609.21102
- Latest versioned abstract: https://arxiv.org/abs/2609.21102v2
- Latest versioned PDF: https://arxiv.org/pdf/2609.21102v2
- Official export API record: https://export.arxiv.org/api/query?id_list=2609.21102
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arXiv.2609.21102
- Published: `2026-09-17`; latest update: `2026-09-23`
- Version history on live page: v1; v2
- Retrieved arXiv abstract-page HTML SHA-256: `83b6e887d5c1aeb0967d74a8c6a8406c63da966736f813533302291d25e862a9`
- Retrieved DataCite JSON SHA-256: `8cf752706e2e0822bb8a36a07cd808ce1112a4b6984e76cb65cfecf8a781b1dd`

## Related work

- [[SYN-ALL-TOPICS-ARXIV-DIGEST-20260925|All-Topics arXiv Digest for 9D, 2026-09-25]]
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

## C2C relevance (classified 2026-09-26)

- Disposition against the frozen proposition in [[SYN-C2C-LATENT-BRIDGE-INTERPRETABILITY-CONTINUATION-20260923]]: **excluded**.
- Reason: outside the frozen C2C proposition: representation/optimizer lane, no cross-model state transfer
