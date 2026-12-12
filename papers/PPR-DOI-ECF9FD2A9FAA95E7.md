---
type: paper
provenance: external-literature
paper_id: PPR-DOI-ECF9FD2A9FAA95E7
title: "QuadraSHAP: Stable and Scalable Shapley Values for Product Games via Gauss-Legendre Quadrature"
authors: ["Majid Mohammadi", "Grigory Reznikov", "Pavel Sinitcyn", "Krikamol Muandet", "Siu Lun Chau"]
year: 2026
doi: "10.48550/arxiv.2605.05870"
doi_type: arxiv-repository-doi
arxiv: "2605.05870v3"
arxiv_version: v3
prior_arxiv_versions: ["2605.05870v1", "2605.05870v2"]
url: "https://doi.org/10.48550/arxiv.2605.05870"
latest_url: "https://arxiv.org/abs/2605.05870"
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
categories: ["cs.LG"]
primary_category: "cs.LG"
digest_dates: ["2026-09-24"]
digest_priority: "Revisit theory"
digest_section: "Data value, curriculum, acquisition, and learnability"
digest_announcement: "Revision"
source_paths: ["https://export.arxiv.org/api/query?id_list=2605.05870", "https://arxiv.org/abs/2605.05870", "https://arxiv.org/pdf/2605.05870", "https://api.datacite.org/dois/10.48550/arxiv.2605.05870"]
source_index_hit_count: 0
arxiv_abs_html_sha256: "2f5c33fbc8d1b2438234ae85fb7ff72fc78055b94e102cff1e7c6c76d8066a3c"
datacite_json_sha256: "dfe5a192ba0996b7ecd76394422d597b0b2f5d78a049e95abd2e5aaccb2e4006"
digest_artifact_sha256: "023b3acce6b5ef5c5f77c640e8987c24806ab5935ccd53c20ea490608a424e48"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-24
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260924]]"
c2c_relevance: "excluded"
tags: [paper, external-literature, all-topics-arxiv-digest, metadata-only]
---

# QuadraSHAP: Stable and Scalable Shapley Values for Product Games via Gauss-Legendre Quadrature

> **Verification boundary:** Identity, author order, year, current version/status, categories, author abstract, landing page, and arXiv repository DOI were checked against the live official arXiv record, the official arXiv export API, and DataCite on 2026-09-24. The repository DOI does not establish journal publication or peer review. The full paper, tables, figures, methods, and results have not been independently audited here. The digest's "verified finding" column is user-supplied triage that reports targeted abstract/full-text checks by the digest author, not an audit performed for this note.

## Current record status

The current arXiv record is active (no withdrawal notice on the live abstract page). Scientific eligibility, comparability, independence, and peer-review status have not been assessed from metadata alone.

## Contribution

### Author-reported abstract

> We study the efficient computation of Shapley values for \emph{product games} -- cooperative games in which the coalition value factorizes as a product of per-player terms. Such games arise in machine learning explainability whenever the value function inherits a multiplicative structure from the underlying model, as in kernel methods with product kernels and tree-based models. Our key result is that the Shapley value of each player in a product game admits an exact one-dimensional integral representation: the weighted sum over exponentially many feature coalitions collapses to the integral of a degree-$(d-1)$ polynomial over $[0,1]$, where $d$ is the total number of features. This yields a Gauss--Legendre quadrature scheme that is \emph{provably exact} whenever the number of nodes satisfies $m_q \geq \lceil d/2 \rceil$, and otherwise provides a \emph{near-exact} approximation with error provably decaying geometrically in $m_q$. In practice, a few hundred nodes can achieve highly precise estimates even with thousands of features. Building on this formulation, we derive a numerically stable implementation via log-space evaluation, together with an efficient parallel implementation based on associative scan primitives that achieves $O(d\,m_q)$ total work and $O(\log d)$ parallel time. Experiments show that \textsc{QuadraSHAP} is the fastest numerically stable method across all tested configurations.

## Digest context

This identity was nominated by the user-provided All-Topics arXiv Digest for 2026-09-24 (digest artifact SHA-256 `023b3acce6b5ef5c5f77c640e8987c24806ab5935ccd53c20ea490608a424e48`, frozen at [[attachments/digests/all-topics-arxiv-digest-20260924|attachments/digests/all-topics-arxiv-digest-20260924.md]]). The digest's 9D interpretation is not attributed to the authors and is not imported as paper-reported evidence.

### Digest classification

- Digest priority: **Revisit theory**
- Ledger section: **Data value, curriculum, acquisition, and learnability**
- Listing status: Revision

### Digest-provided finding and assessment

The following came from the user-supplied Sep 24 digest; it is not a verified quotation from this note's own extraction.

**Digest "verified finding":** QuadraSHAP reduces product-game Shapley computation to a one-dimensional polynomial integral; Gauss-Legendre quadrature is exact with at least ceil(d/2) nodes.

**Digest use / limitation:** Important qualification to 'all Shapley estimators inherit permutation noise.' The shortcut requires product-game structure; arbitrary retraining utilities need not have it.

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
- Full-body substring scan of the indexed source corpus (4,320 documents) for `2605.05870`: `0`.
- Snapshot absence is a coverage boundary, not evidence about scientific support.

## Exact source locations

- Current record page (fetched and hashed for this curation): https://arxiv.org/abs/2605.05870
- Latest versioned abstract: https://arxiv.org/abs/2605.05870v3
- Latest versioned PDF: https://arxiv.org/pdf/2605.05870v3
- Official export API record: https://export.arxiv.org/api/query?id_list=2605.05870
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2605.05870
- Published: `2026-05-07`; latest update: `2026-09-23`
- Version history on live page: v1; v2; v3
- Retrieved arXiv abstract-page HTML SHA-256: `2f5c33fbc8d1b2438234ae85fb7ff72fc78055b94e102cff1e7c6c76d8066a3c`
- Retrieved DataCite JSON SHA-256: `dfe5a192ba0996b7ecd76394422d597b0b2f5d78a049e95abd2e5aaccb2e4006`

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
- Reason: outside the frozen C2C proposition: data-value/curriculum lane
