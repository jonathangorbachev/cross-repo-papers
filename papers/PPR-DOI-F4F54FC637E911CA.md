---
type: paper
provenance: external-literature
paper_id: PPR-DOI-F4F54FC637E911CA
title: "Learning a Flow to Self-Supervised Representations"
authors: ["Yuling Jiao", "Wensen Ma", "Houduo Qi", "Defeng Sun"]
year: 2026
doi: "10.48550/arXiv.2609.29350"
doi_type: arxiv-repository-doi
arxiv: "2609.29350v1"
arxiv_version: v1
prior_arxiv_versions: []
url: "https://doi.org/10.48550/arXiv.2609.29350"
latest_url: "https://arxiv.org/abs/2609.29350"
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
categories: ["cs.CV", "cs.LG", "stat.ML"]
primary_category: "cs.CV"
digest_dates: ["2026-09-25"]
digest_priority: "Watch"
digest_section: "Representation geometry, SAEs, spectral features, and optimizer mechanics"
digest_announcement: "New; v1; abstract"
digest_link_title: "Learning a Flow to Self-Supervised Representations"
source_paths: ["https://export.arxiv.org/api/query?id_list=2609.29350", "https://arxiv.org/abs/2609.29350", "https://arxiv.org/pdf/2609.29350", "https://api.datacite.org/dois/10.48550/arXiv.2609.29350"]
source_index_hit_count: 0
arxiv_abs_html_sha256: "a015b789347130d3314e6261e12e8cb9facbfc308620dca5c1494cc9d469a7cd"
datacite_json_sha256: "09ed6587c95dd42d8f4bf6170b1e0a5dddd17fd433b40f63c3923e821124d888"
digest_artifact_sha256: "9d33408f85d3495777f619c71ec5109b15bcc19b356e78724b9e1aa36f72c9bc"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-26
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260925]]"
c2c_relevance: "excluded"
tags: [paper, external-literature, all-topics-arxiv-digest, metadata-only]
---

# Learning a Flow to Self-Supervised Representations

> **Verification boundary:** Identity, author order, year, current version/status, categories, author abstract, landing page, and arXiv repository DOI were checked against the live official arXiv record, the official arXiv export API, and DataCite on 2026-09-26. The repository DOI does not establish journal publication or peer review. The full paper, tables, figures, methods, and results have not been independently audited here. The digest's "finding" column is user-supplied triage that reports targeted abstract/full-text checks by the digest author, not an audit performed for this note.

## Current record status

The current arXiv record is active (no withdrawal notice on the live abstract page). Scientific eligibility, comparability, independence, and peer-review status have not been assessed from metadata alone.

## Contribution

### Author-reported abstract

> Explicit geometric references offer a direct way to structure self-supervised representations. Existing adversarial distribution-matching formulations, however, require costly encoder-critic optimization. We introduce Flow-Based Distribution Matching (FBDM), a non-adversarial framework that learns this reference-directed geometry through spherical conditional velocity regression. An ETF-inspired reference allows its number of components K' to exceed the auxiliary flow dimension d* while retaining structured geometric separation. We assign both augmented views of each image to the same target, while limiting how many images each reference center can receive. An explicit alignment loss further pulls the two views' representations closer together. Experiments across benchmarks ranging from CIFAR to ImageNet show that FBDM achieves performance nearly on par with DM and remains competitive with existing SSL methods. Matched training-cost comparisons show a 1.48- to 1.83-fold speedup over DM with a negligible increase in GPU memory usage. We also provide a theoretical explanation for the usefulness of the learned representations: under stated conditions, we bound the downstream misclassification rate in terms of the FBDM pretraining loss.

## Digest context

This identity was nominated by the user-provided All-Topics arXiv Digest for 2026-09-25 (digest artifact SHA-256 `9d33408f85d3495777f619c71ec5109b15bcc19b356e78724b9e1aa36f72c9bc`, frozen at [[attachments/digests/all-topics-arxiv-digest-20260925|attachments/digests/all-topics-arxiv-digest-20260925.md]]). The digest's 9D interpretation is not attributed to the authors and is not imported as paper-reported evidence.

### Digest classification

- Digest priority: **Watch**
- Ledger section: **Representation geometry, SAEs, spectral features, and optimizer mechanics**
- Listing status: New; v1; abstract
- Digest link title: "Learning a Flow to Self-Supervised Representations"

### Digest-provided finding and assessment

The following came from the user-supplied Sep 25 digest; it is not a verified quotation from this note's own extraction.

**Digest finding:** FBDM learns self-supervised reference-directed geometry through spherical conditional velocity regression, achieving performance near adversarial distribution matching with lower matched training cost.

**Digest use / limitation:** Useful flow-based alternative for organizing features. The downstream bound has stated assumptions and is not a causal training-value theorem.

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
- Full-body substring scan of the indexed source corpus (4,320 documents) for `2609.29350`: `0`.
- Snapshot absence is a coverage boundary, not evidence about scientific support.

## Exact source locations

- Current record page (fetched and hashed for this curation): https://arxiv.org/abs/2609.29350
- Latest versioned abstract: https://arxiv.org/abs/2609.29350v1
- Latest versioned PDF: https://arxiv.org/pdf/2609.29350v1
- Official export API record: https://export.arxiv.org/api/query?id_list=2609.29350
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arXiv.2609.29350
- Published: `2026-09-24`; latest update: `2026-09-24`
- Version history on live page: v1
- Retrieved arXiv abstract-page HTML SHA-256: `a015b789347130d3314e6261e12e8cb9facbfc308620dca5c1494cc9d469a7cd`
- Retrieved DataCite JSON SHA-256: `09ed6587c95dd42d8f4bf6170b1e0a5dddd17fd433b40f63c3923e821124d888`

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
