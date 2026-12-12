---
type: paper
provenance: external-literature
paper_id: PPR-DOI-D515EEF2016B42CF
title: "Persistent Memory Through Triple-Loop Consolidation Under Stochastic Unit Turnover"
authors: ["Jianwei Lou"]
year: 2026
doi: "10.48550/arXiv.2603.27188"
doi_type: arxiv-repository-doi
arxiv: "2603.27188v3"
arxiv_version: v3
prior_arxiv_versions: ["2603.27188v1", "2603.27188v2"]
url: "https://doi.org/10.48550/arXiv.2603.27188"
latest_url: "https://arxiv.org/abs/2603.27188"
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
categories: ["cs.NE", "q-bio.NC"]
primary_category: "cs.NE"
digest_dates: ["2026-09-25"]
digest_priority: "Revisit"
digest_section: "Memory systems, persistence, retrieval scope, and retention"
digest_announcement: "Revision; v3; abstract"
digest_link_title: "Persistent Memory Through Triple-Loop Consolidation Under Stochastic Unit Turnover"
source_paths: ["https://export.arxiv.org/api/query?id_list=2603.27188", "https://arxiv.org/abs/2603.27188", "https://arxiv.org/pdf/2603.27188", "https://api.datacite.org/dois/10.48550/arXiv.2603.27188"]
source_index_hit_count: 0
arxiv_abs_html_sha256: "b53871a35ffd72afa71ff4edb5b0fb2f14d0abd40e35552e21d1eaff1b392688"
datacite_json_sha256: "4d268dbeab47e8de15b53c3cbc212c188bfc4df0d60b79703e7a39e84d40e9a8"
digest_artifact_sha256: "9d33408f85d3495777f619c71ec5109b15bcc19b356e78724b9e1aa36f72c9bc"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-26
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260925]]"
c2c_relevance: "excluded"
tags: [paper, external-literature, all-topics-arxiv-digest, metadata-only]
---

# Persistent Memory Through Triple-Loop Consolidation Under Stochastic Unit Turnover

> **Verification boundary:** Identity, author order, year, current version/status, categories, author abstract, landing page, and arXiv repository DOI were checked against the live official arXiv record, the official arXiv export API, and DataCite on 2026-09-26. The repository DOI does not establish journal publication or peer review. The full paper, tables, figures, methods, and results have not been independently audited here. The digest's "finding" column is user-supplied triage that reports targeted abstract/full-text checks by the digest author, not an audit performed for this note.

## Current record status

The current arXiv record is active (no withdrawal notice on the live abstract page). Scientific eligibility, comparability, independence, and peer-review status have not been assessed from metadata alone.

## Contribution

### Author-reported abstract

> Dissipative cognitive architectures maintain computation through continuous energy expenditure, where units that exhaust their energy are stochastically replaced with fresh random state. This creates a fundamental challenge: how can persistent, context-specific memory survive when all learnable state is periodically destroyed? Existing memory mechanisms -- including elastic weight consolidation, synaptic intelligence, and surprise-driven gating -- rely on gradient computation and are inapplicable to systems that do not perform it. We introduce Deep Memory (DM), a backpropagation-free persistent memory mechanism operating through a triple-loop consolidation cycle: (1) recording of expert-specific content centroids, (2) seeding of replaced units with stored representations, and (3) stabilization through continuous re-entry. Discrete expert routing via Mixture-of-Experts (MoE) gating is required, in the regimes tested, to prevent the centroid convergence that would render stored memories identical. We derive a Foster-Lyapunov drift bound for the full triple loop, showing that seeding rescales the turnover noise floor. Across $1{,}007$ simulation runs over thirteen blocks: (i) removing stable context-expert binding removes specialization ($\mathrm{MI}=1.10$ vs. $0.001$; $n=91$); (ii) DM achieves $R=0.984$ vs. $0.385$ without memory ($n=16$); (iii) continuous seeding reconstructs representations after interference ($R_\mathrm{recon}=0.978$; one-shot fails; $n=30$); (iv) the mechanism operates within a characterized $(K,p)$ envelope ($n=350$); (v) recording $\times$ seeding is the minimal critical dyad ($n=40$); (vi) associative and reservoir baselines (Hopfield, ESN) are compared under matched turnover ($n=370$). DM is thus a falsifiable, bounded mechanism for persistent memory in backpropagation-free cognitive systems, with functional parallels to hippocampal consolidation.

## Digest context

This identity was nominated by the user-provided All-Topics arXiv Digest for 2026-09-25 (digest artifact SHA-256 `9d33408f85d3495777f619c71ec5109b15bcc19b356e78724b9e1aa36f72c9bc`, frozen at [[attachments/digests/all-topics-arxiv-digest-20260925|attachments/digests/all-topics-arxiv-digest-20260925.md]]). The digest's 9D interpretation is not attributed to the authors and is not imported as paper-reported evidence.

### Digest classification

- Digest priority: **Revisit**
- Ledger section: **Memory systems, persistence, retrieval scope, and retention**
- Listing status: Revision; v3; abstract
- Digest link title: "Persistent Memory Through Triple-Loop Consolidation Under Stochastic Unit Turnover"

### Digest-provided finding and assessment

The following came from the user-supplied Sep 25 digest; it is not a verified quotation from this note's own extraction.

**Digest finding:** Triple-loop consolidation records context centroids, seeds replacement units, and stabilizes through re-entry; matched turnover experiments and a drift bound delimit persistence.

**Digest use / limitation:** Backpropagation-free is not equivalent to non-gradient: the paper explicitly corrects its earlier EMA-related terminology.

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
- Full-body substring scan of the indexed source corpus (4,320 documents) for `2603.27188`: `0`.
- Snapshot absence is a coverage boundary, not evidence about scientific support.

## Exact source locations

- Current record page (fetched and hashed for this curation): https://arxiv.org/abs/2603.27188
- Latest versioned abstract: https://arxiv.org/abs/2603.27188v3
- Latest versioned PDF: https://arxiv.org/pdf/2603.27188v3
- Official export API record: https://export.arxiv.org/api/query?id_list=2603.27188
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arXiv.2603.27188
- Published: `2026-03-28`; latest update: `2026-09-24`
- Version history on live page: v1; v2; v3
- Retrieved arXiv abstract-page HTML SHA-256: `b53871a35ffd72afa71ff4edb5b0fb2f14d0abd40e35552e21d1eaff1b392688`
- Retrieved DataCite JSON SHA-256: `4d268dbeab47e8de15b53c3cbc212c188bfc4df0d60b79703e7a39e84d40e9a8`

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
- Reason: outside the frozen C2C proposition: agent/robot memory lane, text or symbolic channel
