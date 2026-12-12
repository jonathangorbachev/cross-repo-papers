---
type: paper
provenance: external-literature
paper_id: PPR-DOI-BA282337B15FED61
title: "Humanoid Locomotion with a Fly-Inspired Recurrent Controller"
authors: ["Isabel Guan", "Yuntian Zhao", "Dingyuan Zhang", "Shipeng Lyu"]
year: 2026
doi: "10.48550/arxiv.2609.27001"
doi_type: arxiv-repository-doi
arxiv: "2609.27001v1"
arxiv_version: v1
prior_arxiv_versions: []
url: "https://doi.org/10.48550/arxiv.2609.27001"
latest_url: "https://arxiv.org/abs/2609.27001"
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
categories: ["cs.RO"]
primary_category: "cs.RO"
digest_dates: ["2026-09-24"]
digest_priority: "Promote negative control"
digest_section: "Mechanistic interpretability, representation geometry, and causal diagnostics"
digest_announcement: "New listing"
source_paths: ["https://export.arxiv.org/api/query?id_list=2609.27001", "https://arxiv.org/abs/2609.27001", "https://arxiv.org/pdf/2609.27001", "https://api.datacite.org/dois/10.48550/arxiv.2609.27001"]
source_index_hit_count: 0
arxiv_abs_html_sha256: "1e1d1457d0d00d8a96a1ad4e372768a374fdb2815f8983bf5ee9889001bfc17d"
datacite_json_sha256: "334426dad7a0a58d405999d20f18f5fdc75d104e9b87e90693919df621b5cb47"
digest_artifact_sha256: "023b3acce6b5ef5c5f77c640e8987c24806ab5935ccd53c20ea490608a424e48"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-24
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260924]]"
c2c_relevance: "partial/changed estimand"
tags: [paper, external-literature, all-topics-arxiv-digest, metadata-only]
---

# Humanoid Locomotion with a Fly-Inspired Recurrent Controller

> **Verification boundary:** Identity, author order, year, current version/status, categories, author abstract, landing page, and arXiv repository DOI were checked against the live official arXiv record, the official arXiv export API, and DataCite on 2026-09-24. The repository DOI does not establish journal publication or peer review. The full paper, tables, figures, methods, and results have not been independently audited here. The digest's "verified finding" column is user-supplied triage that reports targeted abstract/full-text checks by the digest author, not an audit performed for this note.

## Current record status

The current arXiv record is active (no withdrawal notice on the live abstract page). Scientific eligibility, comparability, independence, and peer-review status have not been assessed from metadata alone.

## Contribution

### Author-reported abstract

> We investigate humanoid locomotion with a fly-inspired recurrent controller and identify the pathways supporting its deployed behavior. The controller couples 3,609 continuous neural states to a simulated Unitree G1 through body-observation projections, a motor-neuron-labelled readout, and joint servos. We formulate this neural-body feedback system and evaluate a fixed checkpoint across seven terrain instances, three speeds, and three initial yaw offsets. It completes 61/63 conditions under a survival-and-forward-progress criterion; a privileged reference completes 62/63. At nominal yaw, resetting the recurrent motor state before every policy call changes success from 19/21 to 0/21. Conversely, depth and upstream-state substitutions at 252 recorded states leave actions unchanged, with zero measured descending output throughout the intact rollouts. Recorded trajectories and state-matched images connect these findings to sustained movement, lateral drift, and termination events. The study characterizes an embodied recurrent control system whose tested locomotion is supported by direct body-and-command input and carried motor state, providing a concrete basis for subsequent comparisons of circuit structure and control resources.

## Digest context

This identity was nominated by the user-provided All-Topics arXiv Digest for 2026-09-24 (digest artifact SHA-256 `023b3acce6b5ef5c5f77c640e8987c24806ab5935ccd53c20ea490608a424e48`, frozen at [[attachments/digests/all-topics-arxiv-digest-20260924|attachments/digests/all-topics-arxiv-digest-20260924.md]]). The digest's 9D interpretation is not attributed to the authors and is not imported as paper-reported evidence.

### Digest classification

- Digest priority: **Promote negative control**
- Ledger section: **Mechanistic interpretability, representation geometry, and causal diagnostics**
- Listing status: New listing

### Digest-provided finding and assessment

The following came from the user-supplied Sep 24 digest; it is not a verified quotation from this note's own extraction.

**Digest "verified finding":** A fly-inspired recurrent humanoid controller succeeds in 61/63 simulated conditions; motor-state resets destroy nominal-yaw success while upstream substitutions leave actions unchanged.

**Digest use / limitation:** Architecture names do not establish a deployed mechanism. Strong example of separating available pathways from the state actually supporting control.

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
- Full-body substring scan of the indexed source corpus (4,320 documents) for `2609.27001`: `0`.
- Snapshot absence is a coverage boundary, not evidence about scientific support.

## Exact source locations

- Current record page (fetched and hashed for this curation): https://arxiv.org/abs/2609.27001
- Latest versioned abstract: https://arxiv.org/abs/2609.27001v1
- Latest versioned PDF: https://arxiv.org/pdf/2609.27001v1
- Official export API record: https://export.arxiv.org/api/query?id_list=2609.27001
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.27001
- Published: `2026-09-22`; latest update: `2026-09-22`
- Version history on live page: v1
- Retrieved arXiv abstract-page HTML SHA-256: `1e1d1457d0d00d8a96a1ad4e372768a374fdb2815f8983bf5ee9889001bfc17d`
- Retrieved DataCite JSON SHA-256: `334426dad7a0a58d405999d20f18f5fdc75d104e9b87e90693919df621b5cb47`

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

- Disposition against the frozen proposition in [[SYN-C2C-LATENT-BRIDGE-INTERPRETABILITY-CONTINUATION-20260923]]: **partial/changed estimand**.
- Reason: Resetting recurrent motor state before every policy call moves success 19/21 to 0/21 on a fixed checkpoint: a pathway audit of internal state with matched conditions. Robotics recurrent controller, not an LLM bridge.
- Limit: method or finding transfers; population/intervention differs from the frozen proposition
