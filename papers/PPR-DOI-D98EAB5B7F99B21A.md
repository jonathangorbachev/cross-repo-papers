---
type: paper
provenance: external-literature
paper_id: PPR-DOI-D98EAB5B7F99B21A
title: "Visual Representation and History Modeling for Navigation World Models"
authors: ["Guangfu Guo", "Xiaoqian Lu", "Rui Liu", "Yutong Chen", "Kunpeng Liu", "Long Cheng"]
year: 2026
doi: "10.48550/arXiv.2609.29555"
doi_type: arxiv-repository-doi
arxiv: "2609.29555v1"
arxiv_version: v1
prior_arxiv_versions: []
url: "https://doi.org/10.48550/arXiv.2609.29555"
latest_url: "https://arxiv.org/abs/2609.29555"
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
categories: ["cs.CV", "cs.RO"]
primary_category: "cs.CV"
digest_dates: ["2026-09-25"]
digest_priority: "Promote"
digest_section: "Representation geometry, SAEs, spectral features, and optimizer mechanics"
digest_announcement: "New; v1; abstract"
digest_link_title: "Visual Representation and History Modeling for Navigation World Models"
source_paths: ["https://export.arxiv.org/api/query?id_list=2609.29555", "https://arxiv.org/abs/2609.29555", "https://arxiv.org/pdf/2609.29555", "https://api.datacite.org/dois/10.48550/arXiv.2609.29555"]
source_index_hit_count: 0
arxiv_abs_html_sha256: "d9b720117d5a1c29582f22edfa2e56ee9f803760614bf01c37e40a71ec43425b"
datacite_json_sha256: "70333ffb28d18b685d76191a465be4971787af24cba6b199308cc073b0ad4f58"
digest_artifact_sha256: "9d33408f85d3495777f619c71ec5109b15bcc19b356e78724b9e1aa36f72c9bc"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-26
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260925]]"
c2c_relevance: "excluded"
tags: [paper, external-literature, all-topics-arxiv-digest, metadata-only]
---

# Visual Representation and History Modeling for Navigation World Models

> **Verification boundary:** Identity, author order, year, current version/status, categories, author abstract, landing page, and arXiv repository DOI were checked against the live official arXiv record, the official arXiv export API, and DataCite on 2026-09-26. The repository DOI does not establish journal publication or peer review. The full paper, tables, figures, methods, and results have not been independently audited here. The digest's "finding" column is user-supplied triage that reports targeted abstract/full-text checks by the digest author, not an audit performed for this note.

## Current record status

The current arXiv record is active (no withdrawal notice on the live abstract page). Scientific eligibility, comparability, independence, and peer-review status have not been assessed from metadata alone.

## Contribution

### Author-reported abstract

> Navigation World Models (NWMs) predict action-conditioned visual futures for planning. Two practical challenges are central to their design: selecting a suitable visual representation and efficiently modeling observation history for repeated candidate queries. Standard Global-Softmax attention provides flexible interactions but repeatedly processes the same history, leading to increasing computation and memory costs for long contexts and multi-query planning. We study both problems within a unified conditional flow-transformer framework. We first compare five frozen visual representations under the same dynamics model and evaluation. To reduce redundant history computation, we design Cached-Linear, a hybrid architecture that combines local and shifted-window attention for target mixing with linear attention for reusable history access. We further develop Balanced Gated Delta Network (GDN), which augments this design with frame-wise recurrent memory for temporal history modeling. Experiments on RECON, SACSoN, and SCAND show that representation choice depends on the prediction objective: PAE-L performs best for reconstruction, RAE-B for direct prediction, and V-JEPA for long-horizon rollout. Under shared-history workloads, Cached-Linear substantially reduces computation and memory compared with Global-Softmax, while Balanced GDN improves selected direct-prediction endpoints with efficient context reuse. Overall, we systematically study visual representation and history modeling for NWMs and develop hybrid reusable-history architectures for efficient long-context and multi-query prediction.

## Digest context

This identity was nominated by the user-provided All-Topics arXiv Digest for 2026-09-25 (digest artifact SHA-256 `9d33408f85d3495777f619c71ec5109b15bcc19b356e78724b9e1aa36f72c9bc`, frozen at [[attachments/digests/all-topics-arxiv-digest-20260925|attachments/digests/all-topics-arxiv-digest-20260925.md]]). The digest's 9D interpretation is not attributed to the authors and is not imported as paper-reported evidence.

### Digest classification

- Digest priority: **Promote**
- Ledger section: **Representation geometry, SAEs, spectral features, and optimizer mechanics**
- Listing status: New; v1; abstract
- Digest link title: "Visual Representation and History Modeling for Navigation World Models"

### Digest-provided finding and assessment

The following came from the user-supplied Sep 25 digest; it is not a verified quotation from this note's own extraction.

**Digest finding:** A matched navigation-world-model study finds different representation winners for reconstruction, direct prediction, and long-horizon rollout; cached and recurrent history designs reduce repeated work.

**Digest use / limitation:** Do not choose one encoder metric for every observable. History reuse is a separate architecture axis.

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
- Full-body substring scan of the indexed source corpus (4,320 documents) for `2609.29555`: `0`.
- Snapshot absence is a coverage boundary, not evidence about scientific support.

## Exact source locations

- Current record page (fetched and hashed for this curation): https://arxiv.org/abs/2609.29555
- Latest versioned abstract: https://arxiv.org/abs/2609.29555v1
- Latest versioned PDF: https://arxiv.org/pdf/2609.29555v1
- Official export API record: https://export.arxiv.org/api/query?id_list=2609.29555
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arXiv.2609.29555
- Published: `2026-08-26`; latest update: `2026-08-26`
- Version history on live page: v1
- Retrieved arXiv abstract-page HTML SHA-256: `d9b720117d5a1c29582f22edfa2e56ee9f803760614bf01c37e40a71ec43425b`
- Retrieved DataCite JSON SHA-256: `70333ffb28d18b685d76191a465be4971787af24cba6b199308cc073b0ad4f58`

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
