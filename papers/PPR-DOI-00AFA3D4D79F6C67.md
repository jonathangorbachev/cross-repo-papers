---
type: paper
provenance: external-literature
paper_id: PPR-DOI-00AFA3D4D79F6C67
title: "HiPACE: Hierarchical Phase-Boundary Analysis and Controlled Evaluation of Feature Absorption in Sparse Autoencoders"
authors: ["Jinyuan Zhang", "Peng He", "Yin Yuan", "He Hu", "ShengShuo Jiao"]
year: 2026
doi: "10.48550/arXiv.2609.29551"
doi_type: arxiv-repository-doi
arxiv: "2609.29551v1"
arxiv_version: v1
prior_arxiv_versions: []
url: "https://doi.org/10.48550/arXiv.2609.29551"
latest_url: "https://arxiv.org/abs/2609.29551"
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
categories: ["cs.AI"]
primary_category: "cs.AI"
digest_dates: ["2026-09-25"]
digest_priority: "Read first"
digest_section: "Representation geometry, SAEs, spectral features, and optimizer mechanics"
digest_announcement: "New; v1; targeted full text"
digest_link_title: "HiPACE: Hierarchical Phase-Boundary Analysis and Controlled Evaluation of Feature Absorption in Sparse Autoencoders"
source_paths: ["https://export.arxiv.org/api/query?id_list=2609.29551", "https://arxiv.org/abs/2609.29551", "https://arxiv.org/pdf/2609.29551", "https://api.datacite.org/dois/10.48550/arXiv.2609.29551"]
source_index_hit_count: 0
arxiv_abs_html_sha256: "0675cf2bb29496da6232d41e739844809e9b2a717d67f336d9b4200707f9d0e4"
datacite_json_sha256: "1c1a65cc989374e6793c3f1131e5a74c0167e4baf8aadbb856719eaee431ce49"
digest_artifact_sha256: "9d33408f85d3495777f619c71ec5109b15bcc19b356e78724b9e1aa36f72c9bc"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-26
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260925]]"
c2c_relevance: "partial/changed estimand"
tags: [paper, external-literature, all-topics-arxiv-digest, metadata-only]
---

# HiPACE: Hierarchical Phase-Boundary Analysis and Controlled Evaluation of Feature Absorption in Sparse Autoencoders

> **Verification boundary:** Identity, author order, year, current version/status, categories, author abstract, landing page, and arXiv repository DOI were checked against the live official arXiv record, the official arXiv export API, and DataCite on 2026-09-26. The repository DOI does not establish journal publication or peer review. The full paper, tables, figures, methods, and results have not been independently audited here. The digest's "finding" column is user-supplied triage that reports targeted abstract/full-text checks by the digest author, not an audit performed for this note.

## Current record status

The current arXiv record is active (no withdrawal notice on the live abstract page). Scientific eligibility, comparability, independence, and peer-review status have not been assessed from metadata alone.

## Contribution

### Author-reported abstract

> Sparse autoencoders (SAEs) decompose LLM activations into sparse dictionary atoms, so that each distinct concept gets its own feature. One recurring behavior complicates this premise: feature absorption, in which a parent concept and its children--fruit and {apple, banana, pear}, say--collapse into a shared family direction. Prior work documents absorption empirically; missing is a closed-form prediction of when the shared direction is the cost-optimal representation of an active semantic family. This paper closes that gap. For a hierarchical Bernoulli generator with $k$ active children and residual scale $α$, the $L_0$-penalized reconstruction objective admits a closed-form phase boundary $λ_c(k,α)=α^2 k/(k-1)$: above it, pure parent absorption is strictly cheaper than pure child coding. Building on this boundary, we introduce HiPACE, an evaluation protocol that tests the boundary's structural consequence in real SAE dictionaries--measuring parent--child decoder structure over WordNet families, freezing the discovery-selected statistic before testing on unseen families, and contrasting genuine families against randomized sibling nulls. The boundary proves sharp in its native regime, predicting the synthetic transition within $\pm15%$ on all 30 tested cells. In Pythia-160m SAEs, the parent--child decoder gap recovers the predicted ordering with partial correlations up to $-0.93$ that sustain on the locked holdout and exclude sibling nulls ($p=0.002$). Controlled activation composition connects the theory's active-child count to the recovered family directions, and residual-stream interventions show that signed family directions increase parent-category logits, reversing under sign flip and vanishing under random controls--establishing causal sufficiency at the family-subspace level.

## Digest context

This identity was nominated by the user-provided All-Topics arXiv Digest for 2026-09-25 (digest artifact SHA-256 `9d33408f85d3495777f619c71ec5109b15bcc19b356e78724b9e1aa36f72c9bc`, frozen at [[attachments/digests/all-topics-arxiv-digest-20260925|attachments/digests/all-topics-arxiv-digest-20260925.md]]). The digest's 9D interpretation is not attributed to the authors and is not imported as paper-reported evidence.

### Digest classification

- Digest priority: **Read first**
- Ledger section: **Representation geometry, SAEs, spectral features, and optimizer mechanics**
- Listing status: New; v1; targeted full text
- Digest link title: "HiPACE: Hierarchical Phase-Boundary Analysis and Controlled Evaluation of Feature Absorption in Sparse Autoencoders"

### Digest-provided finding and assessment

The following came from the user-supplied Sep 25 digest; it is not a verified quotation from this note's own extraction.

**Digest finding:** HiPACE derives a parent/child SAE absorption crossover, tests held-out WordNet families, and uses signed residual-stream interventions for family-subspace sufficiency.

**Digest use / limitation:** A valuable structured feature hypothesis. Full text reports a failed instance-level proxy and an L0-theory versus TopK-SAE mismatch.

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
- Full-body substring scan of the indexed source corpus (4,320 documents) for `2609.29551`: `0`.
- Snapshot absence is a coverage boundary, not evidence about scientific support.

## Exact source locations

- Current record page (fetched and hashed for this curation): https://arxiv.org/abs/2609.29551
- Latest versioned abstract: https://arxiv.org/abs/2609.29551v1
- Latest versioned PDF: https://arxiv.org/pdf/2609.29551v1
- Official export API record: https://export.arxiv.org/api/query?id_list=2609.29551
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arXiv.2609.29551
- Published: `2026-08-26`; latest update: `2026-08-26`
- Version history on live page: v1
- Retrieved arXiv abstract-page HTML SHA-256: `0675cf2bb29496da6232d41e739844809e9b2a717d67f336d9b4200707f9d0e4`
- Retrieved DataCite JSON SHA-256: `1c1a65cc989374e6793c3f1131e5a74c0167e4baf8aadbb856719eaee431ce49`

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

- Disposition against the frozen proposition in [[SYN-C2C-LATENT-BRIDGE-INTERPRETABILITY-CONTINUATION-20260923]]: **partial/changed estimand**.
- Reason: Closed-form SAE parent/child absorption boundary λc(k,α)=α²k/(k−1) with held-out families and a failed preregistered instance-level proxy. Bears on why the two first-party feature-dictionary routes failed: one atom need not equal one concept, and family-level directions can be the cost-optimal code. Pythia-160m SAEs only.
- Limit: method or finding transfers; population/intervention differs from the frozen proposition
