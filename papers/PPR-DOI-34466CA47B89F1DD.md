---
type: paper
provenance: external-literature
paper_id: PPR-DOI-34466CA47B89F1DD
title: "Representation World Model: Learning States, Transition and Executable Plans in Representation"
authors: ["Yijun Yuan", "Weicheng Zheng", "Weibang Wang", "Minghui Qin", "Chang Sun", "Junhao Huang", "Kenan Li", "Anmin Liu", "Yicheng Yao", "Hang Zhao"]
year: 2026
doi: "10.48550/arXiv.2609.29171"
doi_type: arxiv-repository-doi
arxiv: "2609.29171v1"
arxiv_version: v1
prior_arxiv_versions: []
url: "https://doi.org/10.48550/arXiv.2609.29171"
latest_url: "https://arxiv.org/abs/2609.29171"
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
categories: ["cs.RO", "cs.CV"]
primary_category: "cs.RO"
digest_dates: ["2026-09-25"]
digest_priority: "Promote"
digest_section: "Robotics foundation models, world models, planning, and embodied adaptation"
digest_announcement: "New; v1; abstract"
digest_link_title: "Representation World Model: Learning States, Transition and Executable Plans in Representation"
source_paths: ["https://export.arxiv.org/api/query?id_list=2609.29171", "https://arxiv.org/abs/2609.29171", "https://arxiv.org/pdf/2609.29171", "https://api.datacite.org/dois/10.48550/arXiv.2609.29171"]
source_index_hit_count: 0
arxiv_abs_html_sha256: "00e23ccac43bb7ccd527b49308e1ef63ad3b945f30290bb5a1c4046ebc9a11e6"
datacite_json_sha256: "59d6c7916616d598b8613e78c54c58a72b71aac925de93db65144f948a688bdb"
digest_artifact_sha256: "9d33408f85d3495777f619c71ec5109b15bcc19b356e78724b9e1aa36f72c9bc"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-26
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260925]]"
c2c_relevance: "excluded"
tags: [paper, external-literature, all-topics-arxiv-digest, metadata-only]
---

# Representation World Model: Learning States, Transition and Executable Plans in Representation

> **Verification boundary:** Identity, author order, year, current version/status, categories, author abstract, landing page, and arXiv repository DOI were checked against the live official arXiv record, the official arXiv export API, and DataCite on 2026-09-26. The repository DOI does not establish journal publication or peer review. The full paper, tables, figures, methods, and results have not been independently audited here. The digest's "finding" column is user-supplied triage that reports targeted abstract/full-text checks by the digest author, not an audit performed for this note.

## Current record status

The current arXiv record is active (no withdrawal notice on the live abstract page). Scientific eligibility, comparability, independence, and peer-review status have not been assessed from metadata alone.

## Contribution

### Author-reported abstract

> We propose the Representation World Model (RWM), which learns states, transitions, and executable plans directly in representation space. Unlike existing world models that typically learn latent representations together with explicit dynamics models and perform planning through search, optimization, or policy-based prediction, RWM directly incorporates planning into the learned representation geometry. RWM learns the representation geometry by applying inverse-dynamics supervision locally along latent paths constructed from endpoint representations, requiring these paths to preserve task-relevant state and transition information. At inference, planning is performed by directly constructing a latent path between the current and goal representations, with inverse dynamics used to recover the corresponding actions, without recursive rollouts or action-space search. Experiments on continuous-control benchmarks demonstrate the effectiveness of RWM for direct planning, while results on robotic manipulation further show its potential to extend to more complex embodied control tasks. These results suggest that planning directly in representation space provides a promising alternative to conventional world-model planning.

## Digest context

This identity was nominated by the user-provided All-Topics arXiv Digest for 2026-09-25 (digest artifact SHA-256 `9d33408f85d3495777f619c71ec5109b15bcc19b356e78724b9e1aa36f72c9bc`, frozen at [[attachments/digests/all-topics-arxiv-digest-20260925|attachments/digests/all-topics-arxiv-digest-20260925.md]]). The digest's 9D interpretation is not attributed to the authors and is not imported as paper-reported evidence.

### Digest classification

- Digest priority: **Promote**
- Ledger section: **Robotics foundation models, world models, planning, and embodied adaptation**
- Listing status: New; v1; abstract
- Digest link title: "Representation World Model: Learning States, Transition and Executable Plans in Representation"

### Digest-provided finding and assessment

The following came from the user-supplied Sep 25 digest; it is not a verified quotation from this note's own extraction.

**Digest finding:** Representation World Model trains latent paths with inverse-dynamics supervision and recovers executable actions without recursive rollout or action-space search.

**Digest use / limitation:** Closest geometric planning formulation today; it plans environment actions rather than points in training-data space.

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
- Full-body substring scan of the indexed source corpus (4,320 documents) for `2609.29171`: `0`.
- Snapshot absence is a coverage boundary, not evidence about scientific support.

## Exact source locations

- Current record page (fetched and hashed for this curation): https://arxiv.org/abs/2609.29171
- Latest versioned abstract: https://arxiv.org/abs/2609.29171v1
- Latest versioned PDF: https://arxiv.org/pdf/2609.29171v1
- Official export API record: https://export.arxiv.org/api/query?id_list=2609.29171
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arXiv.2609.29171
- Published: `2026-09-24`; latest update: `2026-09-24`
- Version history on live page: v1
- Retrieved arXiv abstract-page HTML SHA-256: `00e23ccac43bb7ccd527b49308e1ef63ad3b945f30290bb5a1c4046ebc9a11e6`
- Retrieved DataCite JSON SHA-256: `59d6c7916616d598b8613e78c54c58a72b71aac925de93db65144f948a688bdb`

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
- Reason: outside the frozen C2C proposition: robotics/world-model lane
